import streamlit as st
import streamlit.components.v1 as components
from pathlib import Path

st.set_page_config(page_title="Oʻzbekiston retro suratlari", page_icon="🗺️", layout="wide")

# Streamlit sahifasining ortiqcha bo'sh joylarini olib tashlaymiz
st.markdown(
    """
    <style>
      header[data-testid="stHeader"], footer {display:none;}
      .block-container {padding:0 !important; max-width:100% !important;}
    </style>
    """,
    unsafe_allow_html=True,
)

html = Path(__file__).with_name("index.html").read_text(encoding="utf-8")

# Streamlit ichida "Galereya" tugmasi yangi oynada ochilmasin, shu yerning o'zida ochilsin
html = html.replace(
    'var w=window.open(u,"_blank");if(!w)location.hash="gallery"',
    'location.hash="gallery"',
)

components.html(html, height=860, scrolling=True)
