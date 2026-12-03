import streamlit as st
import pandas as pd
from joblib import load

st.title("🎂 ¿Qué edad tiene la persona vacunada?")
st.write("Llena los datos de la vacunación y los modelos predicen la edad aproximada.")

modelos = {
    "Linear Regression": load("Modelos/Linear Regression.joblib"),
    "Decision Tree Regressor": load("Modelos/Decision Tree Regressor.joblib"),
    "Random Forest Regressor": load("Modelos/Random Forest Regressor.joblib")
}

encoder = modelos["Random Forest Regressor"].named_steps["preprocessor"].named_transformers_["cat"]
opciones = dict(zip(encoder.feature_names_in_, encoder.categories_))

with st.form("formulario_regresion"):
    genero = st.selectbox("Género", opciones["desc_genero"])
    dosis = st.selectbox("Dosis aplicada", opciones["dosis_aplicada"])
    establecimiento = st.selectbox("Establecimiento", opciones["establecimiento"])
    fabricante = st.selectbox("Fabricante de la vacuna", opciones["Fabricante_Abrev"])
    anio = st.selectbox("Año de vacunación", [2021, 2022, 2023, 2024])
    mes = st.number_input("Mes de vacunación (1 - 12)", min_value=1, max_value=12, value=8)
    boton = st.form_submit_button("Predecir la edad")

if boton:
    datos = pd.DataFrame({
        "desc_genero": [genero],
        "dosis_aplicada": [dosis],
        "establecimiento": [establecimiento],
        "Fabricante_Abrev": [fabricante],
        "anio": [anio],
        "mes": [mes]
    })

    st.subheader("Resultado")
    for nombre, modelo in modelos.items():
        edad = modelo.predict(datos)[0]
        st.success(f"{nombre}: {edad:.0f} años")