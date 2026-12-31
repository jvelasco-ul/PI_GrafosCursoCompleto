import streamlit as st
import streamlit.components.v1 as components
import networkx as nx
import pint
import json
import os

# Inicializar motor de unidades (Pint)
ureg = pint.UnitRegistry()

# Configuración de página
st.set_page_config(
    page_title="Procesos Industriales - Ciclo Rankine",
    layout="wide",
    page_icon="⚙️"
)

# ---------------------------------------------------------
# 1. TEMA OSCURO Y COLORES DE TU INDEX.HTML
# ---------------------------------------------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Roboto:wght@300;400;700&display=swap');

    .stApp {
        background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%);
        color: #e2e8f0;
        font-family: 'Roboto', sans-serif;
    }
    h1, h2, h3, .stSubheader {
        font-family: 'Orbitron', sans-serif !important;
        color: #ff6600 !important;
        letter-spacing: 1px;
    }

    /* --- BARRA LATERAL (Colores uniformes y legibles) --- */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0f172a 0%, #16213e 100%);
        border-right: 1px solid rgba(255, 102, 0, 0.25);
    }
    section[data-testid="stSidebar"] label p,
    section[data-testid="stSidebar"] label {
        color: #e2e8f0 !important;
        font-weight: 500 !important;
        font-size: 0.9rem !important;
    }
    section[data-testid="stSidebar"] h3 {
        color: #ff9933 !important;
        font-size: 1rem !important;
        border-bottom: 1px solid rgba(255, 153, 51, 0.3);
        padding-bottom: 4px;
        margin-top: 12px;
    }

    /* Cajas numéricas (fondo + botones - / + unificados) */
    section[data-testid="stSidebar"] div[data-baseweb="input"],
    section[data-testid="stSidebar"] div[data-testid="stNumberInputContainer"] {
        background-color: #1e293b !important;
        border: 1px solid rgba(255, 255, 255, 0.2) !important;
        border-radius: 8px !important;
    }
    section[data-testid="stSidebar"] input {
        color: #ffffff !important;
        background-color: transparent !important;
        -webkit-text-fill-color: #ffffff !important;
    }
    section[data-testid="stSidebar"] div[data-testid="stNumberInputContainer"] button {
        background-color: #334155 !important;
        color: #ff9933 !important;
        border: none !important;
    }
    section[data-testid="stSidebar"] div[data-testid="stNumberInputContainer"] button:hover {
        background-color: #ff6600 !important;
        color: #ffffff !important;
    }

    /* --- SELECTBOX CERRADO (Unidad seleccionada) --- */
    section[data-testid="stSidebar"] div[data-baseweb="select"],
    section[data-testid="stSidebar"] div[data-baseweb="select"] > div {
        background-color: #1e293b !important;
        border: 1px solid rgba(255, 255, 255, 0.2) !important;
        border-radius: 8px !important;
    }
    section[data-testid="stSidebar"] div[data-baseweb="select"] div,
    section[data-testid="stSidebar"] div[data-baseweb="select"] span,
    section[data-testid="stSidebar"] div[data-baseweb="select"] input {
        color: #ffffff !important;
        -webkit-text-fill-color: #ffffff !important;
        background-color: transparent !important;
    }
    section[data-testid="stSidebar"] div[data-baseweb="select"] svg {
        fill: #ff9933 !important;
    }

    /* --- MENÚ DESPLEGABLE (Opciones al abrir) --- */
    div[data-baseweb="popover"],
    div[data-baseweb="popover"] > div,
    div[data-baseweb="menu"],
    ul[role="listbox"] {
        background-color: #1e293b !important;
        border: 1px solid rgba(255, 102, 0, 0.4) !important;
    }
    li[role="option"],
    li[role="option"] div,
    li[role="option"] span {
        background-color: transparent !important;
        color: #f8fafc !important;
        -webkit-text-fill-color: #f8fafc !important;
    }
    li[role="option"]:hover,
    li[aria-selected="true"] {
        background-color: #ff6600 !important;
    }
    li[role="option"]:hover *,
    li[aria-selected="true"] * {
        color: #ffffff !important;
        -webkit-text-fill-color: #ffffff !important;
    }

    /* --- TARJETAS DE RESULTADOS (Mismo marco, contraste 100% garantizado) --- */
    .result-card {
        background: rgba(255, 255, 255, 0.06);
        border: 1px solid rgba(255, 255, 255, 0.12);
        border-left: 4px solid #ff6600;
        padding: 12px 16px;
        border-radius: 10px;
        margin-bottom: 12px;
    }
    .result-label {
        color: #cbd5e1;
        font-size: 0.9rem;
        font-weight: 600;
        margin-bottom: 4px;
    }
    .result-value {
        color: #ffffff;
        font-family: 'Orbitron', sans-serif;
        font-size: 1.65rem;
        font-weight: 700;
    }
    .result-ref {
        color: #38bdf8;
        font-size: 0.8rem;
        margin-top: 3px;
        font-weight: 500;
    }

    .header-box {
        background: rgba(0, 0, 0, 0.75);
        border-bottom: 3px solid #ff6600;
        padding: 15px 25px;
        border-radius: 10px;
        margin-bottom: 18px;
    }
    .header-title {
        font-family: 'Orbitron', sans-serif;
        font-weight: 900;
        font-size: 2rem;
        background: linear-gradient(45deg, #ff6600, #ff9933);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin: 0;
    }
    /* Menú desplegable de unidades (fondo oscuro + texto blanco) */
    div[data-baseweb="popover"] ul,
    ul[role="listbox"] {
        background-color: #1e293b !important;
        border: 1px solid rgba(255, 102, 0, 0.4) !important;
    }
    div[data-baseweb="popover"] li,
    li[role="option"] {
        background-color: #1e293b !important;
        color: #f8fafc !important;
    }
    li[role="option"]:hover,
    li[aria-selected="true"] {
        background-color: #ff6600 !important;
        color: #ffffff !important;
    }
</style>
""", unsafe_allow_html=True)
# ---------------------------------------------------------
# 2. CABECERA CON TU LOGO
# ---------------------------------------------------------
logo_path = "11423503987661953241.png"

col_logo, col_title = st.columns([1, 5])
with col_logo:
    if os.path.exists(logo_path):
        st.image(logo_path, width=130)
    else:
        st.markdown("### ⚙️")
with col_title:
    st.markdown("""
    <div class="header-box">
        <div class="header-title">PROCESOS INDUSTRIALES</div>
        <div style="color:#cbd5e1; font-size:0.95rem; margin-top:4px;">
            Universidad de Lima • Facultad de Ingeniería • <b style="color:#ff9933;">Semana 4: Ciclo Rankine Ideal (Problema 9)</b>
        </div>
    </div>
    """, unsafe_allow_html=True)

# ---------------------------------------------------------
# 3. BARRA LATERAL: DATOS DE ENTRADA Y UNIDADES (PINT)
# ---------------------------------------------------------
st.sidebar.markdown("### 📥 Datos de Entrada")
p1_val = st.sidebar.number_input("Presión Caldera (P1 = P4)", value=125.0, step=1.0)
p1_unit = st.sidebar.selectbox("Unidad P1", ["bar", "MPa", "kPa"], index=0)

p3_val = st.sidebar.number_input("Presión Condensador (P2 = P3)", value=0.05, step=0.01, format="%.3f")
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
# 4. CÁLCULOS RIGUROSOS CON PINT
# ---------------------------------------------------------
P1 = (p1_val * ureg(p1_unit)).to("kPa")
P3 = (p3_val * ureg(p3_unit)).to("kPa")
W_net = (w_net_val * ureg(w_net_unit)).to("kW")

h1 = h1_val * ureg("kJ/kg")
h2 = h2_val * ureg("kJ/kg")
h3 = h3_val * ureg("kJ/kg")
v3 = v3_val * ureg("m^3/kg")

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
# 5. CONSTRUCCIÓN DE NODOS Y ARISTAS PARA CYTOSCAPE.JS
# ---------------------------------------------------------
elements = [
    # Nodos de Entrada
    {"data": {"id": "p1", "label": f"P1 = {P1.magnitude:.0f} kPa\nT1 = 500°C", "type": "Variable"}, "position": {"x": 80, "y": 80}},
    {"data": {"id": "p3", "label": f"P3 = {P3.magnitude:.1f} kPa\nx3 = 0 (Líq. Sat)", "type": "Variable"}, "position": {"x": 80, "y": 240}},
    {"data": {"id": "wnet_in", "label": f"W_net\n{W_net.magnitude:.0f} kW", "type": "Variable"}, "position": {"x": 80, "y": 400}},

    # Nodos de Estados (Tablas / Cálculo)
    {"data": {"id": "e1", "label": f"Estado 1 (Turb. Ent)\nh1 = {h1.magnitude:.1f} kJ/kg", "type": "Estado"}, "position": {"x": 300, "y": 80}},
    {"data": {"id": "e3", "label": f"Estado 3 (Cond. Sal)\nh3 = {h3.magnitude:.1f} kJ/kg", "type": "Estado"}, "position": {"x": 300, "y": 240}},
    {"data": {"id": "e4", "label": f"Estado 4 (Bomba Sal)\nw_b = {w_bomba.magnitude:.2f} kJ/kg\nh4 = {h4.magnitude:.2f}", "type": "Equipo"}, "position": {"x": 540, "y": 140}},
    {"data": {"id": "e2", "label": f"Estado 2 (Turb. Sal)\nx2 = {x2_val:.3f}\nh2 = {h2.magnitude:.1f} kJ/kg", "type": "Equipo"}, "position": {"x": 540, "y": 290}},

    # Nodos de Energía / Trabajo
    {"data": {"id": "qin", "label": f"Calor Entrada\nq_in = {q_in.magnitude:.1f} kJ/kg", "type": "Ecuacion"}, "position": {"x": 780, "y": 120}},
    {"data": {"id": "wneto", "label": f"Trabajo Neto\nw_neto = {w_neto.magnitude:.1f} kJ/kg", "type": "Ecuacion"}, "position": {"x": 780, "y": 290}},

    # Nodos Finales (KPIs)
    {"data": {"id": "eta", "label": f"Eficiencia (η)\n{eficiencia*100:.2f} %", "type": "KPI"}, "position": {"x": 1020, "y": 150}},
    {"data": {"id": "mvap", "label": f"Flujo Vapor (ṁ)\n{m_vapor.magnitude:.2f} kg/s", "type": "KPI"}, "position": {"x": 1020, "y": 320}},

    # Aristas (Dependencias)
    {"data": {"source": "p1", "target": "e1", "label": "Tabla A-6"}},
    {"data": {"source": "p3", "target": "e3", "label": "Tabla A-5"}},
    {"data": {"source": "e3", "target": "e4", "label": "v3·ΔP"}},
    {"data": {"source": "p1", "target": "e4", "label": "P4=P1"}},
    {"data": {"source": "e1", "target": "e2", "label": "s2=s1"}},
    {"data": {"source": "p3", "target": "e2", "label": "P2=P3"}},
    {"data": {"source": "e1", "target": "qin", "label": "h1"}},
    {"data": {"source": "e4", "target": "qin", "label": "h4"}},
    {"data": {"source": "e1", "target": "wneto", "label": "h1"}},
    {"data": {"source": "e2", "target": "wneto", "label": "h2"}},
    {"data": {"source": "e4", "target": "wneto", "label": "w_bomba"}},
    {"data": {"source": "qin", "target": "eta", "label": "w/q"}},
    {"data": {"source": "wneto", "target": "eta", "label": ""}},
    {"data": {"source": "wneto", "target": "mvap", "label": "W/w"}},
    {"data": {"source": "wnet_in", "target": "mvap", "label": ""}},
]

elements_json = json.dumps(elements)

# HTML + Cytoscape.js (basado en tu index.html)
cytoscape_html = f"""
<!DOCTYPE html>
<html>
<head>
<script src="https://unpkg.com/cytoscape@3.29.2/dist/cytoscape.min.js"></script>
<style>
    body {{ margin: 0; padding: 0; background: transparent; font-family: 'Roboto', sans-serif; overflow: hidden; }}
    #cy {{
        width: 100%; height: 390px;
        background: radial-gradient(circle at center, rgba(0, 102, 204, 0.14), rgba(15, 23, 42, 0.9) 80%);
        border: 1px solid rgba(255, 255, 255, 0.15);
        border-radius: 12px;
    }}
    .controls {{
        position: absolute; top: 12px; right: 14px; z-index: 99; display: flex; gap: 6px;
    }}
    .btn {{
        background: rgba(0, 0, 0, 0.7); color: #fff; border: 1px solid #ff6600;
        border-radius: 6px; padding: 5px 10px; font-size: 12px; cursor: pointer; font-weight: bold;
    }}
    .btn:hover {{ background: #ff6600; }}
    .hint {{
        position: absolute; bottom: 10px; left: 14px; color: #94a3b8; font-size: 11px; pointer-events: none;
    }}
</style>
</head>
<body>
<div class="controls">
    <button class="btn" onclick="cy.zoom(cy.zoom()*1.25)">+</button>
    <button class="btn" onclick="cy.zoom(cy.zoom()*0.8)">-</button>
    <button class="btn" onclick="cy.fit(cy.elements(), 35)">Encajar Todo (0)</button>
</div>
<div id="cy"></div>
<div class="hint">🖱️ Arrastra cualquier nodo | Rueda del ratón: Zoom | Doble clic en el fondo: Centrar</div>
<script>
    var cy = cytoscape({{
        container: document.getElementById('cy'),
        elements: {elements_json},
        wheelSensitivity: 0.25,
        layout: {{ name: 'preset' }},
        style: [
            {{
                selector: 'node',
                style: {{
                    'label': 'data(label)',
                    'shape': 'round-rectangle',
                    'width': 135, 'height': 62,
                    'color': '#fff', 'font-size': 11, 'font-weight': 600,
                    'text-wrap': 'wrap', 'text-max-width': 125,
                    'text-valign': 'center', 'text-halign': 'center',
                    'border-width': 2, 'border-color': '#ffffff',
                    'background-color': '#0284c7'
                }}
            }},
            {{ selector: 'node[type = "Estado"]', style: {{ 'background-color': '#0891b2' }} }},
            {{ selector: 'node[type = "Equipo"]', style: {{ 'background-color': '#f97316' }} }},
            {{ selector: 'node[type = "Ecuacion"]', style: {{ 'background-color': '#1d4ed8' }} }},
            {{ selector: 'node[type = "KPI"]', style: {{ 'background-color': '#059669', 'border-color': '#00cc66' }} }},
            {{ selector: 'node:selected', style: {{ 'border-width': 4, 'border-color': '#ff6600' }} }},
            {{
                selector: 'edge',
                style: {{
                    'width': 2, 'line-color': 'rgba(255,255,255,0.45)',
                    'target-arrow-color': 'rgba(255,255,255,0.65)', 'target-arrow-shape': 'triangle',
                    'curve-style': 'bezier', 'label': 'data(label)',
                    'font-size': 9, 'color': '#ff9933',
                    'text-background-color': '#1a1a2e', 'text-background-opacity': 0.9, 'text-background-padding': 2
                }}
            }}
        ]
    }});
    cy.fit(cy.elements(), 35);
    cy.on('dblclick', function(evt) {{
        if (evt.target === cy) cy.fit(cy.elements(), 35);
    }});
</script>
</body>
</html>
"""

# ---------------------------------------------------------
# 6. INTERFAZ PRINCIPAL: GRAFO + LINTER | RESULTADOS
# ---------------------------------------------------------
col_grafo, col_res = st.columns([2.3, 1])

with col_grafo:
    st.subheader("🗺️ Grafo Interactivo (Arrastrable)")
    components.html(cytoscape_html, height=405)

    # Linter de Física y Unidades justo debajo del grafo
    st.subheader("🛡️ Análisis de Física y Unidades")
    l1, l2, l3 = st.columns(3)

    with l1:
        if 0 <= x2_val <= 1:
            if x2_val < 0.85:
                st.warning(f"⚠️ **Calidad x2 = {x2_val:.3f}**: Humedad >15%. Riesgo de erosión.")
            else:
                st.success(f"✅ **Calidad válida:** x2 = {x2_val:.3f}.")
        else:
            st.error(f"❌ **Error Físico:** x2 = {x2_val} fuera de [0, 1].")

    with l2:
        if 0 < eficiencia < 1:
            st.success(f"✅ **Eficiencia lógica:** {eficiencia*100:.1f}% cumple 2da Ley.")
        else:
            st.error("❌ **Error:** η fuera de (0%, 100%).")

    with l3:
        if 0.001 <= bwr <= 0.05:
            st.success(f"✅ **BWR normal:** {bwr*100:.2f}% (típico 0.5%–2%).")
        else:
            st.error(f"❌ **Unidades:** BWR = {bwr*100:.2f}%. Revisa presiones.")

with col_res:
    st.subheader("📊 Resultados Validados")

    st.markdown(f"""
    <div class="result-card">
        <div class="result-label">Trabajo Bomba (w_bomba)</div>
        <div class="result-value">{w_bomba.magnitude:.2f} kJ/kg</div>
    </div>
    <div class="result-card">
        <div class="result-label">Entrada de Calor (q_in)</div>
        <div class="result-value">{q_in.magnitude:.2f} kJ/kg</div>
        <div class="result-ref">↑ Ref: 3191.42 kJ/kg</div>
    </div>
    <div class="result-card">
        <div class="result-label">Eficiencia Térmica (η)</div>
        <div class="result-value">{eficiencia * 100:.2f} %</div>
        <div class="result-ref">↑ Ref: 42.3%</div>
    </div>
    <div class="result-card">
        <div class="result-label">Flujo Másico Vapor (ṁ)</div>
        <div class="result-value">{m_vapor.magnitude:.2f} kg/s</div>
        <div class="result-ref">↑ Ref: 14.82 kg/s</div>
    </div>
    """, unsafe_allow_html=True)
