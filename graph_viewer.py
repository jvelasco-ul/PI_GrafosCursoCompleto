import streamlit.components.v1 as components
import json

def render_grafo(elements: list, height: int = 405):
    elements_json = json.dumps(elements)
    cytoscape_html = f"""
    <!DOCTYPE html>
    <html>
    <head>
    <script src="https://unpkg.com/cytoscape@3.29.2/dist/cytoscape.min.js"></script>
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
    components.html(cytoscape_html, height=height)
