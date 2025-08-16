import streamlit as st

# Diccionario de ejemplo (puedes ampliarlo con más organismos)
nombres_cientificos = {
    "perro": "Canis lupus familiaris",
    "gato": "Felis catus",
    "caballo": "Equus ferus caballus",
    "ser humano": "Homo sapiens",
    "maíz": "Zea mays",
    "arroz": "Oryza sativa",
    "papa": "Solanum tuberosum",
    "tomate": "Solanum lycopersicum",
}

st.set_page_config(page_title="Generador de Nombres Científicos", page_icon="🌱")

st.title("🌱 Generador de Nombres Científicos")
st.write("Ingresa el nombre común de un organismo y obtén su nombre científico.")

# Entrada de texto
organismo = st.text_input("Escribe el nombre común del organismo:")

# Botón para generar nombre científico
if st.button("Buscar nombre científico"):
    if organismo.strip().lower() in nombres_cientificos:
        st.success(f"✅ El nombre científico de **{organismo}** es: *{nombres_cientificos[organismo.strip().lower()]}*")
    else:
        st.error("⚠️ No se encontró el nombre científico en la base de datos.")

# Botón para refrescar la página (limpiar entrada)
if st.button("Ingresar un nuevo organismo"):
    st.experimental_rerun()
