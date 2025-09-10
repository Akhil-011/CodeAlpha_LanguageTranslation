# app.py (Language Translation Tool)
import streamlit as st
from googletrans import Translator

st.set_page_config(page_title="Language Translation Tool", layout="centered")
st.title("CodeAlpha - Language Translation Tool")

# Language choices
LANGS = {
    "Auto-Detect": "auto", "English": "en", "Hindi": "hi",
    "Spanish": "es", "French": "fr", "German": "de", "Chinese": "zh-cn"
}

src = st.selectbox("Source language", list(LANGS.keys()), index=0)
dest = st.selectbox("Target language", list(LANGS.keys()), index=1)
text = st.text_area("Enter text to translate", height=150)

if st.button("Translate"):
    if not text.strip():
        st.warning("Please enter text.")
    else:
        try:
            translator = Translator()
            res = translator.translate(text, src=LANGS[src] if src != "Auto-Detect" else None,
                                       dest=LANGS[dest])
            st.subheader("Translated Text")
            st.write(res.text)
            st.caption(f"Detected Language: {res.src}")
        except Exception as e:
            st.error("Translation failed.")
            st.write(e)
