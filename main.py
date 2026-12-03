import streamlit as st

st.set_page_config(page_title="ML Vacunas", layout="wide")

pg = st.navigation([
    st.Page("formClassifier.py", title="Modelo Clasificación")
])

pg.run()