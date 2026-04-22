"""Miraka Automation Carousel Generator."""

from __future__ import annotations

import json
import os
import re
from pathlib import Path

import google.generativeai as genai
import streamlit as st

from carousel import (
    ASSETS_DIR,
    LOGO_PATH,
    OUTPUT_DIR,
    PROFILE_PATH,
    CarouselContent,
    Tip,
    render,
)

API_KEY = os.environ.get("GOOGLE_API_KEY", "AIzaSyBxX39tCCErwpkeqC2Yf-esem5Wc-DciHc")
genai.configure(api_key=API_KEY)
MODEL = genai.GenerativeModel("gemini-1.5-flash")

PROMPT_TEMPLATE = """Je ekspert marketingu për Miraka Automation.
Krijo përmbajtjen e një carousel-i në SHQIP për temën: "{topic}".

Kthe VETËM JSON valid (pa markdown, pa koment), në strukturën e mëposhtme:

{{
  "topic_label": "Kategoria kryesore me 1 fjalë (p.sh. MARKETING, SHITJE, AUTOMATIZIM)",
  "title": "Titulli kryesor i shkurtër dhe tërheqës (max 50 karaktere)",
  "subtitle": "Nëntitull që përshkruan vlerën (max 80 karaktere)",
  "tips": [
    {{
      "category": "Etiketë e shkurtër me 1 fjalë",
      "title": "Këshillë veprimi 3-6 fjalë",
      "description": "Shpjegim i shkurtër 1-2 fjali me arsyetim konkret",
      "result": "Rezultati i matshëm (p.sh. '4x më shumë përgjigje')"
    }}
  ]
}}

Kërkesa:
- Gjenero saktësisht {n} elemente në listën "tips"
- Shkruaj vetëm në SHQIP
- Kategoritë të jenë të ndryshme për çdo tip
- Përshkrimet të kenë numra/statistika konkrete
- Rezultatet gjithmonë të fillojnë me një numër ose përqindje
"""


def _extract_json(text: str) -> dict:
    text = text.strip()
    match = re.search(r"\{.*\}", text, re.DOTALL)
    if not match:
        raise ValueError("Gemini nuk ktheu JSON valid.")
    return json.loads(match.group(0))


def generate_content(topic: str, n_tips: int) -> CarouselContent:
    response = MODEL.generate_content(PROMPT_TEMPLATE.format(topic=topic, n=n_tips))
    data = _extract_json(response.text)
    tips = [Tip(**t) for t in data["tips"][:n_tips]]
    return CarouselContent(
        topic_label=data["topic_label"],
        title=data["title"],
        subtitle=data["subtitle"],
        tips=tips,
    )


def _asset_status() -> list[str]:
    missing = []
    if not LOGO_PATH.exists():
        missing.append(f"`{LOGO_PATH.name}` (logo Miraka)")
    if not PROFILE_PATH.exists():
        missing.append(f"`{PROFILE_PATH.name}` (foto profili)")
    return missing


st.set_page_config(page_title="Miraka Carousel Generator", page_icon="🎠", layout="wide")

st.title("🎠 Miraka Automation — Carousel Generator")
st.caption(
    "Fut një temë dhe gjenero carousel-in në stilin Miraka me AI. "
    "Vendos `image1.png` (logo) dhe `image2.jpeg` (foto profili) në folderin `assets/`."
)

missing = _asset_status()
if missing:
    st.warning(
        "Asete që mungojnë në `assets/`: " + ", ".join(missing)
        + " — carousel-i do të gjenerohet, por me placeholder."
    )

col_left, col_right = st.columns([1, 1])

with col_left:
    topic = st.text_input(
        "Tema e carousel-it",
        value="5 mënyra për 3x më shumë klientë",
        placeholder="p.sh. Si të rritësh shitjet online",
    )
    n_tips = st.slider("Numri i këshillave", min_value=3, max_value=5, value=5)
    handle = st.text_input("Handle", value="@edisiol_miraka")
    brand = st.text_input("Brand", value="Miraka Automation")
    cta = st.text_input("CTA (butoni)", value="Lëre numrin për konsultim falas")

    if st.button("Gjenero carousel", type="primary", use_container_width=True):
        if not topic.strip():
            st.error("Fut një temë së pari.")
        else:
            with st.spinner("Po gjenerohet përmbajtja me Gemini..."):
                try:
                    content = generate_content(topic, n_tips)
                except Exception as exc:
                    st.error(f"Gabim gjatë gjenerimit: {exc}")
                    st.stop()
            content.handle = handle
            content.brand = brand
            content.cta = cta
            with st.spinner("Po vizatohet PNG..."):
                slug = re.sub(r"[^a-z0-9]+", "-", topic.lower()).strip("-")[:60]
                out_path = OUTPUT_DIR / f"{slug or 'carousel'}.png"
                render(content, out_path)
            st.session_state["last_path"] = str(out_path)
            st.session_state["last_content"] = content

with col_right:
    path = st.session_state.get("last_path")
    if path and Path(path).exists():
        st.image(path, caption="Paraafishim", use_column_width=True)
        with open(path, "rb") as fh:
            st.download_button(
                "⬇️ Shkarko PNG",
                data=fh,
                file_name=Path(path).name,
                mime="image/png",
                use_container_width=True,
            )
        content = st.session_state.get("last_content")
        if content:
            with st.expander("Përmbajtja e gjeneruar"):
                st.json(
                    {
                        "topic_label": content.topic_label,
                        "title": content.title,
                        "subtitle": content.subtitle,
                        "tips": [t.__dict__ for t in content.tips],
                    }
                )
    else:
        st.info("Paraafishimi do të shfaqet këtu pas gjenerimit.")

with st.expander("Si ta përdor"):
    st.markdown(
        "1. Vendos `image1.png` (logo) dhe `image2.jpeg` (foto profili) në folderin "
        f"`{ASSETS_DIR.name}/`.\n"
        "2. Shkruaj temën dhe kliko **Gjenero carousel**.\n"
        "3. Shkarko PNG dhe ngarko në Instagram/LinkedIn."
    )
