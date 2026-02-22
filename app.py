import streamlit as st
import os
import shutil
from src.procesador import procesar_apuntes
from src.consultor import generar_respuesta

st.set_page_config(page_title="La Bendición Pro", page_icon="⚡", layout="centered")

# --- ESTILOS PERSONALIZADOS ---
st.markdown("""
    <style>
    .stButton>button { width: 100%; border-radius: 20px; }
    .stChatMessage { border-radius: 15px; }
    </style>
    """, unsafe_allow_html=True)

st.title(" Lector de pdf: La Bendición")

# --- LÓGICA DE LIMPIEZA ---
def reiniciar_todo():
    if os.path.exists("./vectorstore"):
        shutil.rmtree("./vectorstore")
    if os.path.exists("temp.pdf"):
        os.remove("temp.pdf")
    st.session_state.mensajes = []
    st.session_state.procesado = False
    st.rerun() # Esto refresca la página automáticamente

# --- BARRA LATERAL ---
with st.sidebar:
    st.header("📂 Gestión de Archivos")
    archivo_subido = st.file_uploader("Sube tu PDF", type="pdf")
    
    if st.button("🗑️ Borrar todo y empezar de cero"):
        reiniciar_todo()

# --- PROCESAMIENTO ---
if archivo_subido:
    # Si el archivo cambió, guardamos el nuevo
    with open("temp.pdf", "wb") as f:
        f.write(archivo_subido.getbuffer())
    
    if st.button("🚀 Analizar Nuevo Documento"):
        with st.spinner("Entrenando a la IA con tus apuntes..."):
            # Borramos la base de datos vieja para no mezclar temas
            if os.path.exists("./vectorstore"):
                shutil.rmtree("./vectorstore")
            
            procesar_apuntes("temp.pdf")
            st.session_state.procesado = True
            st.success("¡Análisis completo!")

# --- CHAT INTERACTIVO ---
if "mensajes" not in st.session_state:
    st.session_state.mensajes = []

# Mostrar el historial
for m in st.session_state.mensajes:
    with st.chat_message(m["role"]):
        st.markdown(m["content"])

# Entrada de preguntas
if pregunta := st.chat_input("¿Qué quieres saber?"):
    if not os.path.exists("./vectorstore"):
        st.error("⚠️ Primero debes subir y analizar un PDF.")
    else:
        st.session_state.mensajes.append({"role": "user", "content": pregunta})
        with st.chat_message("user"):
            st.markdown(pregunta)

        with st.chat_message("assistant"):
            # Aquí implementaremos el efecto de "escribir" mañana
            respuesta = generar_respuesta(pregunta)
            st.markdown(respuesta)
            st.session_state.mensajes.append({"role": "assistant", "content": respuesta})