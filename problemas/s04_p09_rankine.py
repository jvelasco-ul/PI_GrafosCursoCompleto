import streamlit as st
import pint

ureg = pint.UnitRegistry()

# Metadatos que lee app.py automáticamente
META = {
    "nombre": "S04 - Problema 9 (Ciclo Rankine Ideal)",
    "subtitulo": "Semana 4: Ciclo Rankine Ideal (Problema 9)",
}

def render_inputs():
    st.sidebar.markdown("### 📥 Datos de Entrada")
    p1_val = st.sidebar.number_input("Presión Caldera (P1 = P4)", value=125.0, step=1.0, key="s04p09_p1")
    p1_unit = st.sidebar.selectbox("Unidad P1", ["bar", "MPa", "kPa"], index=0, key="s04p09_p1u")

    p3_val = st.sidebar.number_input("Presión Condensador (P2 = P3)", value=0.05, step=0.01, format="%.3f", key="s04p09_p3")
    p3_unit = st.sidebar.selectbox("Unidad P3", ["bar", "MPa", "kPa"], index=0, key="s04p09_p3u")

    w_net_val = st.sidebar.number_input("Potencia Neta (W_net)", value=20.0, step=1.0, key="s04p09_wn")
    w_net_unit = st.sidebar.selectbox("Unidad Potencia", ["MW", "kW", "W"], index=0, key="s04p09_wnu")

    st.sidebar.markdown("### 📖 Valores de Tablas (Agua)")
    h1_val = st.sidebar.number_input("h1 (kJ/kg) [Tabla A-6]", value=3341.8, key="s04p09_h1")
    h3_val = st.sidebar.number_input("h3 (kJ/kg) [Tabla A-5]", value=137.82, key="s04p09_h3")
    v3_val = st.sidebar.number_input("v3 (m³/kg) [Tabla A-5]", value=0.001005, format="%.6f", key="s04p09_v3")
    x2_val = st.sidebar.number_input("Calidad x2 (salida turbina)", value=0.756, step=0.01, format="%.3f", key="s04p09_x2")
    h2_val = st.sidebar.number_input("h2 (kJ/kg) [Mezcla]", value=1979.14, key="s04p09_h2")

    return {
        "p1_val": p1_val, "p1_unit": p1_unit,
        "p3_val": p3_val, "p3_unit": p3_unit,
        "w_net_val": w_net_val, "w_net_unit": w_net_unit,
        "h1_val": h1_val, "h3_val": h3_val, "v3_val": v3_val,
        "x2_val": x2_val, "h2_val": h2_val,
    }

def calcular(d):
    P1 = (d["p1_val"] * ureg(d["p1_unit"])).to("kPa")
    P3 = (d["p3_val"] * ureg(d["p3_unit"])).to("kPa")
    W_net = (d["w_net_val"] * ureg(d["w_net_unit"])).to("kW")

    h1 = d["h1_val"] * ureg("kJ/kg")
    h2 = d["h2_val"] * ureg("kJ/kg")
    h3 = d["h3_val"] * ureg("kJ/kg")
    v3 = d["v3_val"] * ureg("m^3/kg")
    x2_val = d["x2_val"]

    w_bomba = (v3 * (P1 - P3)).to("kJ/kg")
    h4 = h3 + w_bomba
    q_in = h1 - h4
    w_turbina = h1 - h2
    w_neto = w_turbina - w_bomba

    eficiencia = (w_neto / q_in).to("dimensionless").magnitude
    bwr = (w_bomba / w_turbina).to("dimensionless").magnitude
    m_vapor = (W_net / w_neto).to("kg/s")

    # 1. Nodos y aristas del grafo
    elements = [
        {"data": {
            "id": "p1", "label": f"P1 = {P1.magnitude:.0f} kPa\nT1 = 500°C", "type": "Variable",
            "supuestos": "Condición de entrada a turbina (vapor sobrecalentado).",
            "fuente": "Enunciado Problema 9"
        }, "position": {"x": 80, "y": 80}},
        {"data": {
            "id": "p3", "label": f"P3 = {P3.magnitude:.1f} kPa\nx3 = 0 (Líq. Sat)", "type": "Variable",
            "supuestos": "Condensador ideal sin caída de presión (P2 = P3).",
            "fuente": "Enunciado Problema 9"
        }, "position": {"x": 80, "y": 240}},
        {"data": {
            "id": "wnet_in", "label": f"W_net\n{W_net.magnitude:.0f} kW", "type": "Variable",
            "supuestos": "Potencia neta requerida en régimen estacionario."
        }, "position": {"x": 80, "y": 400}},
        {"data": {
            "id": "e1", "label": f"Estado 1 (Turb. Ent)\nh1 = {h1.magnitude:.1f} kJ/kg", "type": "Estado",
            "expr": r"h_1 = h(P_1, T_1)",
            "supuestos": "Vapor sobrecalentado. Se lee entalpía y entropía.",
            "fuente": "Tabla A-6 (Agua sobrecalentada)"
        }, "position": {"x": 300, "y": 80}},
        {"data": {
            "id": "e3", "label": f"Estado 3 (Cond. Sal)\nh3 = {h3.magnitude:.1f} kJ/kg", "type": "Estado",
            "expr": r"h_3 = h_f(P_3), \quad v_3 = v_f(P_3)",
            "supuestos": "Líquido saturado (x3 = 0).",
            "fuente": "Tabla A-5 (Agua saturada)"
        }, "position": {"x": 300, "y": 240}},
        {"data": {
            "id": "e4", "label": f"Estado 4 (Bomba Sal)\nw_b = {w_bomba.magnitude:.2f} kJ/kg\nh4 = {h4.magnitude:.2f}", "type": "Equipo",
            "expr": r"\begin{aligned} w_{\text{bomba}} &= v_3 (P_4 - P_3) \\ h_4 &= h_3 + w_{\text{bomba}} \end{aligned}",
            "supuestos": "Bomba adiabática reversible (isentrópica), líquido incompresible (v ≈ cte), ΔEC = ΔEP = 0."
        }, "position": {"x": 540, "y": 140}},
        {"data": {
            "id": "e2", "label": f"Estado 2 (Turb. Sal)\nx2 = {x2_val:.3f}\nh2 = {h2.magnitude:.1f} kJ/kg", "type": "Equipo",
            "expr": r"\begin{aligned} x_2 &= \frac{s_2 - s_f}{s_{fg}} \\ h_2 &= h_f + x_2 \cdot h_{fg} \end{aligned}",
            "supuestos": "Turbina adiabática reversible (s2 = s1), mezcla líquido-vapor.",
            "fuente": "Tabla A-5 (a P2 = P3)"
        }, "position": {"x": 540, "y": 290}},
        {"data": {
            "id": "qin", "label": f"Calor Entrada\nq_in = {q_in.magnitude:.1f} kJ/kg", "type": "Ecuacion",
            "expr": r"q_{\text{in}} = h_1 - h_4",
            "supuestos": "Caldera isobárica (P4 = P1), sin pérdidas de calor al ambiente, ΔEC = ΔEP = 0."
        }, "position": {"x": 780, "y": 120}},
        {"data": {
            "id": "wneto", "label": f"Trabajo Neto\nw_neto = {w_neto.magnitude:.1f} kJ/kg", "type": "Ecuacion",
            "expr": r"w_{\text{neto}} = (h_1 - h_2) - w_{\text{bomba}}",
            "supuestos": "1ra Ley en ciclo cerrado (régimen estacionario)."
        }, "position": {"x": 780, "y": 290}},
        {"data": {
            "id": "eta", "label": f"Eficiencia (η)\n{eficiencia*100:.2f} %", "type": "KPI",
            "expr": r"\eta = \frac{w_{\text{neto}}}{q_{\text{in}}}",
            "supuestos": "2da Ley: 0 < η < η_Carnot < 1."
        }, "position": {"x": 1020, "y": 150}},
        {"data": {
            "id": "mvap", "label": f"Flujo Vapor (ṁ)\n{m_vapor.magnitude:.2f} kg/s", "type": "KPI",
            "expr": r"\dot{m} = \frac{\dot{W}_{\text{net}}}{w_{\text{neto}}}",
            "supuestos": "Conservación de masa en el ciclo cerrado (ṁ = cte)."
        }, "position": {"x": 1020, "y": 320}},

        # Aristas (sin cambios)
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

    # 2. Alertas del Linter (tipo: success, warning, error)
    linter = []
    if 0 <= x2_val <= 1:
        if x2_val < 0.85:
            linter.append(("warning", f"⚠️ **Calidad x2 = {x2_val:.3f}**: Humedad >15%. Riesgo de erosión."))
        else:
            linter.append(("success", f"✅ **Calidad válida:** x2 = {x2_val:.3f}."))
    else:
        linter.append(("error", f"❌ **Error Físico:** x2 = {x2_val} fuera de [0, 1]."))

    if 0 < eficiencia < 1:
        linter.append(("success", f"✅ **Eficiencia lógica:** {eficiencia*100:.1f}% cumple 2da Ley."))
    else:
        linter.append(("error", "❌ **Error:** η fuera de (0%, 100%)."))

    if 0.001 <= bwr <= 0.05:
        linter.append(("success", f"✅ **BWR normal:** {bwr*100:.2f}% (típico 0.5%–2%)."))
    else:
        linter.append(("error", f"❌ **Unidades:** BWR = {bwr*100:.2f}%. Revisa presiones."))

    # 3. Tarjetas de resultados
    resultados = [
        {"label": "Trabajo Bomba (w_bomba)", "value": f"{w_bomba.magnitude:.2f} kJ/kg"},
        {"label": "Entrada de Calor (q_in)", "value": f"{q_in.magnitude:.2f} kJ/kg", "ref": "↑ Ref: 3191.42 kJ/kg"},
        {"label": "Eficiencia Térmica (η)", "value": f"{eficiencia * 100:.2f} %", "ref": "↑ Ref: 42.3%"},
        {"label": "Flujo Másico Vapor (ṁ)", "value": f"{m_vapor.magnitude:.2f} kg/s", "ref": "↑ Ref: 14.82 kg/s"},
    ]

    return {"elements": elements, "linter": linter, "resultados": resultados}
