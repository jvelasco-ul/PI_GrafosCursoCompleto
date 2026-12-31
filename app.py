import streamlit as st
import importlib.util
import os

from ui_styles import aplicar_estilos, render_cabecera, render_tarjetas
from graph_viewer import render_grafo

st.set_page_config(
    page_title="Procesos Industriales - Grafos Termodinámicos",
    layout="wide",
    page_icon="⚙️"
)

aplicar_estilos()

# Descubrir automáticamente todos los módulos dentro de /problemas
def cargar_problemas(carpeta="problemas"):
    modulos = {}
    if not os.path.isdir(carpeta):
        return modulos
    for archivo in sorted(os.listdir(carpeta)):
        if archivo.endswith(".py") and not archivo.startswith("_"):
            ruta = os.path.join(carpeta, archivo)
            nombre_mod = archivo[:-3]
            spec = importlib.util.spec_from_file_location(nombre_mod, ruta)
            mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod)
            if hasattr(mod, "META") and hasattr(mod, "render_inputs") and hasattr(mod, "calcular"):
                modulos[mod.META["nombre"]] = mod
    return modulos

problemas = cargar_problemas()

if not problemas:
    st.error("No se encontraron módulos en la carpeta `problemas/`.")
    st.stop()

# Selector automático en la barra lateral
st.sidebar.markdown("### 📚 Selector de Problema")
prob_sel = st.sidebar.selectbox("Elige la clase / problema", list(problemas.keys()))
modulo = problemas[prob_sel]

# Cabecera dinámica
render_cabecera(modulo.META["subtitulo"])

# Entradas y cálculos del módulo seleccionado
datos = modulo.render_inputs()
salida = modulo.calcular(datos)

# Interfaz principal (exactamente tu layout actual)
col_grafo, col_res = st.columns([2.3, 1])

with col_grafo:
    st.subheader("🗺️ Grafo Interactivo (Arrastrable)")
    render_grafo(salida["elements"], height=405)

    st.subheader("🛡️ Análisis de Física y Unidades")
    cols_linter = st.columns(len(salida["linter"]))
    for col, (tipo, mensaje) in zip(cols_linter, salida["linter"]):
        with col:
            getattr(st, tipo)(mensaje)  # llama a st.success, st.warning o st.error

with col_res:
    st.subheader("📊 Resultados Validados")
    render_tarjetas(salida["resultados"])
