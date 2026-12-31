import streamlit as st
import networkx as nx
import matplotlib.pyplot as plt
import pint
import os

# Inicializar el registro de unidades (Pint)
ureg = pint.UnitRegistry()

# Configuración de página con diseño ancho
st.set_page_config(
    page_title="Procesos Industriales - Ciclo Rankine",
    layout="wide",
    page_icon="⚙️"
)

# ---------------------------------------------------------
# CABECERA CON EL LOGO PERSONALIZADO
# ---------------------------------------------------------
logo_path = "11423503987661953241.png"

col_logo, col_title = st.columns([1, 4])
with col_logo:
    if os.path.exists(logo_path):
        st.image(logo_path, width=160)
    else:
        # Placeholder si aún no se subió el archivo
        st.markdown("### ⚙️ PROCESOS")

with col_title:
    st.markdown("""
    <div style="padding-top: 10px;">
        <h1 style="margin: 0; color: #1E3A8A; font-size: 2.2rem;">PROCESOS INDUSTRIALES</h1>
        <h4 style="margin: 0; color: #4B5563; font-weight: 500;">Universidad de Lima • Facultad de Ingeniería</h4>
        <p style="margin: 3px 0 0 0; color: #F59E0B; font-weight: 600;">Semana 4: Ciclo Rankine Ideal — Tutor Interactivo de Grafos y Unidades</p>
    </div>
    """, unsafe_allow_html=True)

st.divider()

# ---------------------------------------------------------
# BARRA LATERAL: CONTROLES DE DATOS, ZOOM Y VISOR
# ---------------------------------------------------------
st.sidebar.markdown("### 🛠️ Controles del Grafo")
st.sidebar.caption("Personaliza la visualización y distribución de nodos:")

# Controles de tamaño, zoom y espaciado
zoom_level = st.sidebar.slider("🔍 Zoom / Escala del Grafo", min_value=0.5, max_value=2.0, value=1.0, step=0.1)
node_spacing_x = st.sidebar.slider("↔️ Separación Horizontal", min_value=1.0, max_value=3.5, value=2.0, step=0.2)
node_spacing_y = st.sidebar.slider("↕️ Separación Vertical", min_value=1.0, max_value=3.5, value=2.0, step=0.2)
show_edge_labels = st.sidebar.checkbox("Mostrar fórmulas en las flechas", value=True)

st.sidebar.divider()
st.sidebar.markdown("### 📥 Datos de Entrada (Problema 9)")

p1_val = st.sidebar.number_input("Presión Caldera (P1 = P4)", value=125.0, step=1.0)
p1_unit = st.sidebar.selectbox("Unidad P1", ["bar", "MPa", "kPa"], index=0)

p3_val = u_p3 = st.sidebar.number_input("Presión Condensador (P2 = P3)", value=0.05, step=0.01, format="%.3f")
p3_unit = st.sidebar.selectbox("Unidad P3", ["bar", "MPa", "kPa"], index=0)

w_net_val = st.sidebar.number_input("Potencia Neta (W_net)", value=20.0, step=1.0)
w_net_unit = st.sidebar.selectbox("Unidad Potencia", ["MW", "kW", "W"], index=0)

st.sidebar.markdown("### 📖 Valores de Tablas (Agua)")
h1_val = st.sidebar.number_input("h1 (kJ/kg) [Tabla A-6]", value=3341.8)
h3_val = st.sidebar.number_input("h3 (kJ/kg) [Tabla A-5]", value=137.82)
v3_val = st.sidebar.number_input("v3 (m³/kg) [Tabla A-5]", value=0.001005, format="%.6f")
x2_val = st.sidebar.number_input("Calidad x2 (salida turbina)", value=0.756, step=0.01, format="%.3f")
h2_val = st.sidebar.number_input("h2 (kJ/kg) [Mezcla]", value=1979.14)

# ---------------------------------------------------------
# CÁLCULOS RIGUROSOS CON PINT
# ---------------------------------------------------------
P1 = (p1_val * ureg(p1_unit)).to("kPa")
P3 = (p3_val * ureg(p3_unit)).to("kPa")
W_net = (w_net_val * ureg(w_net_unit)).to("kW")

h1 = h1_val * ureg("kJ/kg")
h2 = h2_val * ureg("kJ/kg")
h3 = h3_val * ureg("kJ/kg")
v3 = v3_val * ureg("m^3/kg")

# Fórmulas del Ciclo Rankine
w_bomba = (v3 * (P1 - P3)).to("kJ/kg")
h4 = h3 + w_bomba
q_in = h1 - h4
q_out = h2 - h3
w_turbina = h1 - h2
w_neto = w_turbina - w_bomba

eficiencia = (w_neto / q_in).to("dimensionless").magnitude
bwr = (w_bomba / w_turbina).to("dimensionless").magnitude
m_vapor = (W_net / w_neto).to("kg/s")

# ---------------------------------------------------------
# RENDERIZADO DEL GRAFO INTERACTIVO (NetworkX + HTML/JS Visor)
# ---------------------------------------------------------
col_grafo, col_resultados = st.columns([1.3, 1])

with col_grafo:
    st.subheader("🗺️ Grafo de Dependencias del Ciclo")
    st.caption("Usa los deslizadores de la izquierda para expandir, separar o ajustar la escala de los nodos.")
    
    # Construcción de posiciones base escalables según los inputs del usuario
    pos = {
        "P1, T1": (0.0, 3.0 * node_spacing_y),
        "P3 (x3=0)": (0.0, 1.5 * node_spacing_y),
        "W_net (MW)": (0.0, 0.0),
        "Estado 1\n(h1, s1)": (1.2 * node_spacing_x, 3.0 * node_spacing_y),
        "Estado 3\n(h3, v3)": (1.2 * node_spacing_x, 1.5 * node_spacing_y),
        "Estado 4\n(w_bomba, h4)": (2.4 * node_spacing_x, 2.5 * node_spacing_y),
        "Estado 2\n(x2, h2)": (2.4 * node_spacing_x, 1.2 * node_spacing_y),
        "q_in / q_out": (3.8 * node_spacing_x, 2.4 * node_spacing_y),
        "w_turb / w_neto": (3.8 * node_spacing_x, 1.0 * node_spacing_y),
        "Eficiencia (η)": (5.2 * node_spacing_x, 2.0 * node_spacing_y),
        "Flujo Vapor (ṁ)": (5.2 * node_spacing_x, 0.6 * node_spacing_y),
    }

    G = nx.DiGraph()
    for node, coords in pos.items():
        G.add_node(node, pos=coords)

    # Relaciones y etiquetas
    edges = [
        ("P1, T1", "Estado 1\n(h1, s1)", "Tabla A-6"),
        ("P3 (x3=0)", "Estado 3\n(h3, v3)", "Tabla A-5"),
        ("Estado 3\n(h3, v3)", "Estado 4\n(w_bomba, h4)", "v3·ΔP"),
        ("P1, T1", "Estado 4\n(w_bomba, h4)", "P4=P1"),
        ("Estado 1\n(h1, s1)", "Estado 2\n(x2, h2)", "s2=s1"),
        ("P3 (x3=0)", "Estado 2\n(x2, h2)", "P2=P3"),
        ("Estado 1\n(h1, s1)", "q_in / q_out", ""),
        ("Estado 4\n(w_bomba, h4)", "q_in / q_out", ""),
        ("Estado 2\n(x2, h2)", "q_in / q_out", ""),
        ("Estado 3\n(h3, v3)", "q_in / q_out", ""),
        ("Estado 1\n(h1, s1)", "w_turb / w_neto", ""),
        ("Estado 2\n(x2, h2)", "w_turb / w_neto", ""),
        ("Estado 4\n(w_bomba, h4)", "w_turb / w_neto", ""),
        ("q_in / q_out", "Eficiencia (η)", "η = w/q"),
        ("w_turb / w_neto", "Eficiencia (η)", ""),
        ("w_turb / w_neto", "Flujo Vapor (ṁ)", "ṁ = W/w"),
        ("W_net (MW)", "Flujo Vapor (ṁ)", ""),
    ]
    G.add_edges_from([(u, v) for u, v, _ in edges])

    # Dibujo con ajuste de tamaño dinámico según zoom
    base_size = 10 * zoom_level
    fig, ax = plt.subplots(figsize=(base_size, base_size * 0.7), facecolor='#F8FAFC')
    ax.set_facecolor('#F8FAFC')

    node_colors = []
    for n in G.nodes:
        if "P1" in n or "P3" in n or "W_net" in n:
            node_colors.append("#A8DADC")
        elif "Estado 1" in n or "Estado 3" in n:
            node_colors.append("#457B9D")
        elif "Estado 4" in n or "Estado 2" in n:
            node_colors.append("#F4A261")
        elif "q_in" in n or "w_turb" in n:
            node_colors.append("#E9C46A")
        else:
            node_colors.append("#2A9D8F")

    nx.draw_networkx_nodes(G, pos, node_color=node_colors, node_size=2400 * zoom_level,
                           edgecolors="#1E293B", linewidths=1.5, ax=ax)
    nx.draw_networkx_labels(G, pos, font_size=8 * zoom_level, font_weight="bold", font_color="#0F172A", ax=ax)
    nx.draw_networkx_edges(G, pos, edge_color="#64748B", width=1.5 * zoom_level,
                           arrows=True, arrowsize=15 * zoom_level, connectionstyle="arc3,rad=0.1", ax=ax)

    if show_edge_labels:
        edge_labels = {(u, v): l for u, v, l in edges if l}
        nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_size=7 * zoom_level, font_color="#334155", ax=ax)

    ax.axis("off")
    st.pyplot(fig)

with col_resultados:
    st.subheader("📊 Resultados de Ingeniería")
    
    st.metric("Trabajo Bomba (w_bomba)", f"{w_bomba.magnitude:.2f} kJ/kg")
    st.metric("Entrada de Calor (q_in)", f"{q_in.magnitude:.2f} kJ/kg", delta="Ref: 3191.42 kJ/kg")
    st.metric("Eficiencia Térmica (η)", f"{eficiencia * 100:.2f} %", delta="Ref: 42.3%")
    st.metric("Flujo Másico Vapor (ṁ_vapor)", f"{m_vapor.magnitude:.2f} kg/s", delta="Ref: 14.82 kg/s")
    
    st.divider()
    st.subheader("🛡️ Linter de Física y Unidades")

    # Validación 1: Calidad en la turbina
    if 0 <= x2_val <= 1:
        if x2_val < 0.85:
            st.warning(f"⚠️ Calidad x2 = {x2_val:.3f}: Humedad elevada (>15%). Riesgo de erosión en álabes.")
        else:
            st.success(f"✅ Calidad válida: x2 = {x2_val:.3f} en rango normal.")
    else:
        st.error(f"❌ Error Físico: Calidad x2 = {x2_val} no puede ser menor a 0 ni mayor a 1.")

    # Validación 2: Segunda Ley
    if 0 < eficiencia < 1:
        st.success(f"✅ Eficiencia lógica: η = {eficiencia*100:.1f}% cumple con la Segunda Ley.")
    else:
        st.error("❌ Error Termodinámico: La eficiencia debe estar entre 0% y 100%. Verifica h1, h2 y h4.")

    # Validación 3: Back Work Ratio
    if 0.001 <= bwr <= 0.05:
        st.success(f"✅ BWR normal: {bwr*100:.2f}% (Típico en Rankine: 0.5% - 2%).")
    else:
        st.error(f"❌ Alerta de Unidades: BWR = {bwr*100:.2f}%. Fuera de rango típico. ¿Presión en kPa?")