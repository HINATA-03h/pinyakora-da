
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="7か月記念日 ❤️",
    layout="wide"
)

with open("celebrate/celebrate.html", "r", encoding="utf-8") as f:
    html = f.read()

components.html(
    html,
    height=800,
    scrolling=False
)
