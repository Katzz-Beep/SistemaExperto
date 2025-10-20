import streamlit as stl
from textblob import TextBlob

stl.title("Análisis de Sentimientos Textual")
stl.write("Escriba la frase a analizar:")

texto = stl.text_area("Ingrese el texto")

if stl.button("Analizar"):
    if texto.strip():
        analizer = TextBlob(texto)
        polaridad = analizer.sentiment.polarity

        if polaridad > 0:
            sentimiento = "Positivo"
            stl.success(f"Sentimiento: {sentimiento}")
        elif polaridad < 0:
            sentimiento = "Negativo"
            stl.error(f"Sentimiento: {sentimiento}")
        else:
            sentimiento = "Neutral"
            stl.info(f"Sentimiento: {sentimiento}")

        stl.write(f"Polaridad: {polaridad}")
    else:
        stl.warning("Por favor, ingrese un texto antes de analizar.")
