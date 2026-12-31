import streamlit as st
import os

def aplicar_estilos():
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

        /* --- BARRA LATERAL --- */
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

        /* Cajas numéricas */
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

        /* Selectbox cerrado y menú desplegable */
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

        /* Tarjetas de resultados */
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

        /* Cabecera */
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
    </style>
    """, unsafe_allow_html=True)


def render_cabecera(subtitulo: str, logo_path: str = "11423503987661953241.png"):
    col_logo, col_title = st.columns([1, 5])
    with col_logo:
        if os.path.exists(logo_path):
            st.image(logo_path, width=130)
        else:
            st.markdown("### ⚙️")
    with col_title:
        st.markdown(f"""
        <div class="header-box">
            <div class="header-title">PROCESOS INDUSTRIALES</div>
            <div style="color:#cbd5e1; font-size:0.95rem; margin-top:4px;">
                Universidad de Lima • Facultad de Ingeniería • <b style="color:#ff9933;">{subtitulo}</b>
            </div>
        </div>
        """, unsafe_allow_html=True)


def render_tarjetas(resultados: list):
    """Recibe una lista de dicts: [{'label': ..., 'value': ..., 'ref': ...}]"""
    html = ""
    for r in resultados:
        ref_html = f'<div class="result-ref">{r["ref"]}</div>' if r.get("ref") else ""
        html += f"""
        <div class="result-card">
            <div class="result-label">{r['label']}</div>
            <div class="result-value">{r['value']}</div>
            {ref_html}
        </div>
        """
    st.markdown(html, unsafe_allow_html=True)
