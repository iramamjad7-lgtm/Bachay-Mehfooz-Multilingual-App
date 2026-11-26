"""Streamlit wrapper for the Bachay Mehfooz prototype.

Streamlit Community Cloud runs Python apps, so this small app simply shows the
clickable prototype page (index.html, in the same folder) inside Streamlit.

Run it on your computer:
    pip install -r requirements.txt
    streamlit run streamlit_app.py

The prototype sends nothing and stores nothing. It is a research design
illustration, not a service for reporting real cases.
"""
from pathlib import Path

import streamlit as st

st.set_page_config(
    page_title="Bachay Mehfooz Prototype",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Give the page the full width and hide Streamlit's own menu and footer.
st.markdown(
    """
    <style>
      #MainMenu, footer {visibility: hidden;}
      .block-container {padding: 0.5rem 0.5rem 0 0.5rem; max-width: 100%;}
    </style>
    """,
    unsafe_allow_html=True,
)

PAGE = Path(__file__).parent / "index.html"

if not PAGE.exists():
    st.error("index.html is missing. Put it in the same folder as streamlit_app.py.")
    st.stop()

if hasattr(st, "iframe"):
    # Current Streamlit: embed the local page directly.
    st.iframe(PAGE, height=1200)
else:
    # Older Streamlit versions only have the components helper.
    import streamlit.components.v1 as components

    components.html(PAGE.read_text(encoding="utf-8"), height=1200, scrolling=True)
