import streamlit as st
import pandas as pd
from joblib import load

st.title("¿Qué vacuna recibió?")
st.write("Llena los datos de la persona y los modelos predicen el fabricante de la vacuna.")

# 1. Cargar los 3 modelos guardados
modelos = {
    "Logistic Regression": load("Modelos/Logistic Regression.joblib"),
    "Decision Tree Classifier": load("Modelos/Decision Tree Classifier.joblib"),
    "SVC": load("Modelos/SVC.joblib")
}

# 2. Sacar las opciones de texto desde el modelo
encoder = modelos["SVC"].named_steps["preprocessor"].named_transformers_["cat"]
opciones = dict(zip(encoder.feature_names_in_, encoder.categories_))

# 3. El formulario
with st.form("formulario"):
    genero = st.selectbox("Género", opciones["desc_genero"])
    edad = st.number_input("Edad (años)", min_value=0, max_value=111, value=35)
    dosis = st.selectbox("Dosis aplicada", opciones["dosis_aplicada"])
    grupo = st.selectbox("Grupo de riesgo", opciones["gruporiesgo"])
    establecimiento = st.selectbox("Establecimiento", opciones["establecimiento"])
    anio = st.selectbox("Año de vacunación", [2021, 2022, 2023, 2024])
    mes = st.number_input("Mes de vacunación (1 - 12)", min_value=1, max_value=12, value=8)
    boton = st.form_submit_button("Predecir con los modelos")

# 4. Cuando presionan el botón
if boton:
    datos = pd.DataFrame({
        "desc_genero": [genero],
        "anioedad_atencion": [edad],
        "dosis_aplicada": [dosis],
        "gruporiesgo": [grupo],
        "establecimiento": [establecimiento],
        "anio": [anio],
        "mes": [mes]
    })

    st.subheader("Resultado")
    for nombre, modelo in modelos.items():
        prediccion = modelo.predict(datos)[0]
        st.success(f"{nombre}: {prediccion}")