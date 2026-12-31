import streamlit.components.v1 as components
import json

def render_grafo(elements: list, height: int = 405):
    elements_json = json.dumps(elements)
    cytoscape_html = f"""
    <!DOCTYPE html>
    <html>
    <head>
    <script src="https://unpkg.com/cytoscape@3.29.2/dist/cytoscape.min.js"></script>
    <!-- KaTeX: Visor matemático rápido y gratuito -->
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css">
    <script src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"></script>
    <style>
        body {{ margin: 0; padding: 0; background: transparent; font-family: 'Roboto', sans-serif; overflow: hidden; }}
        #cy {{
            width: 100%; height: {height - 15}px;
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

        /* Panel flotante al hacer clic en un nodo */
        #node-info {{
            display: none;
            position: absolute;
            top: 12px;
            left: 14px;
            width: 300px;
            max-width: 48%;
            background: rgba(15, 23, 42, 0.95);
            border: 1px solid rgba(255, 102, 0, 0.75);
            border-left: 4px solid #ff6600;
            border-radius: 10px;
            padding: 12px 14px;
            color: #e2e8f0;
            font-size: 12px;
            z-index: 100;
            box-shadow: 0 8px 24px rgba(0, 0, 0, 0.55);
            backdrop-filter: blur(6px);
        }}
        #node-info .ni-header {{
            display: flex; justify-content: space-between; align-items: center; margin-bottom: 6px;
        }}
        #node-info .ni-badge {{
            background: #ff6600; color: #fff; font-size: 10px; font-weight: 700;
            padding: 2px 7px; border-radius: 4px; text-transform: uppercase; letter-spacing: 0.5px;
        }}
        #node-info .ni-close {{
            background: transparent; border: none; color: #94a3b8; font-size: 14px; cursor: pointer; font-weight: bold;
        }}
        #node-info .ni-close:hover {{ color: #fff; }}
        #node-info .ni-title {{
            font-weight: 700; color: #ffffff; font-size: 13px; margin-bottom: 8px; white-space: pre-line;
        }}
        #node-info .ni-expr {{
            background: rgba(30, 41, 59, 0.95);
            border: 1px solid rgba(56, 189, 248, 0.35);
            border-radius: 6px;
            padding: 8px 10px;
            color: #38bdf8;
            font-size: 13.5px;
            margin-bottom: 8px;
            overflow-x: auto;
            text-align: center;
        }}
        #node-info .ni-label {{
            color: #ff9933; font-weight: 700; font-size: 11px; margin-top: 4px;
        }}
        #node-info .ni-text {{
            color: #cbd5e1; font-size: 11px; line-height: 1.35;
        }}
    </style>
    </head>
    <body>
    <div class="controls">
        <button class="btn" onclick="cy.zoom(cy.zoom()*1.25)">+</button>
        <button class="btn" onclick="cy.zoom(cy.zoom()*0.8)">-</button>
        <button class="btn" onclick="cy.fit(cy.elements(), 35)">Encajar Todo (0)</button>
    </div>

    <div id="node-info">
        <div class="ni-header">
            <span class="ni-badge" id="ni-type">Nodo</span>
            <button class="ni-close" onclick="cerrarInfo()">✕</button>
        </div>
        <div class="ni-title" id="ni-title"></div>
        <div id="ni-expr-box" class="ni-expr" style="display:none;"></div>
        <div id="ni-sup-box" style="display:none;">
            <div class="ni-label">Supuestos requeridos:</div>
            <div class="ni-text" id="ni-sup"></div>
        </div>
        <div id="ni-fuente-box" style="display:none;">
            <div class="ni-label">Fuente / Referencia:</div>
            <div class="ni-text" id="ni-fuente"></div>
        </div>
    </div>

    <div id="cy"></div>
    <div class="hint">🖱️ Clic en un nodo: ver ecuación y supuestos | Arrastrar: mover | Doble clic en fondo: centrar</div>

    <script>
        function cerrarInfo() {{
            document.getElementById('node-info').style.display = 'none';
        }}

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

        // Mostrar detalles + renderizar fórmula con KaTeX al hacer clic en un nodo
        cy.on('tap', 'node', function(evt) {{
            var d = evt.target.data();
            document.getElementById('ni-type').innerText = d.type || 'Nodo';
            document.getElementById('ni-title').innerText = d.label || '';

            var exprBox = document.getElementById('ni-expr-box');
            if (d.expr) {{
                exprBox.style.display = 'block';
                try {{
                    katex.render(d.expr, exprBox, {{ displayMode: true, throwOnError: false }});
                }} catch (e) {{
                    exprBox.innerText = d.expr;
                }}
            }} else {{
                exprBox.style.display = 'none';
            }}

            var supBox = document.getElementById('ni-sup-box');
            if (d.supuestos) {{
                document.getElementById('ni-sup').innerText = d.supuestos;
                supBox.style.display = 'block';
            }} else {{
                supBox.style.display = 'none';
            }}

            var fuenteBox = document.getElementById('ni-fuente-box');
            if (d.fuente) {{
                document.getElementById('ni-fuente').innerText = d.fuente;
                fuenteBox.style.display = 'block';
            }} else {{
                fuenteBox.style.display = 'none';
            }}

            document.getElementById('node-info').style.display = 'block';
        }});

        cy.on('tap', function(evt) {{
            if (evt.target === cy) cerrarInfo();
        }});

        cy.fit(cy.elements(), 35);
        cy.on('dblclick', function(evt) {{
            if (evt.target === cy) cy.fit(cy.elements(), 35);
        }});
    </script>
    </body>
    </html>
    """
    components.html(cytoscape_html, height=height)
