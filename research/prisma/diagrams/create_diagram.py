from pathlib import Path
from xml.etree import ElementTree as ET
from html import escape

OUT = Path(__file__).parent
import json
c = json.loads((OUT.parent / "runs/2026-10-17/flow-counts.json").read_text())
W, H = 1120, 1400
nodes = []
arrows = []


def box(key, x, y, w, h, lines, fill="#ffffff", size=19, bold=False, rounded=False, vertical=False, align="left"):
    nodes.append(dict(key=key, x=x, y=y, w=w, h=h, lines=lines, fill=fill, size=size,
                      bold=bold, rounded=rounded, vertical=vertical, align=align))


def edge(key, source, target, points):
    arrows.append(dict(key=key, source=source, target=target, points=points))


box("header", 110, 85, 960, 50, ["Identificação de estudos através de bases de dados e registos"],
    fill="#f6c640", size=20, bold=True, rounded=True, align="center")
box("phase-id", 35, 160, 44, 225, ["Identificação"], fill="#a8c7e4", size=20, bold=True, rounded=True, vertical=True)
box("phase-screen", 35, 445, 44, 620, ["Seleção"], fill="#a8c7e4", size=20, bold=True, rounded=True, vertical=True)
box("phase-included", 35, 1125, 44, 130, ["Inclusão"], fill="#a8c7e4", size=20, bold=True, rounded=True, vertical=True)
box("identified", 110, 160, 445, 225, [
    "Registos identificados em:", "Bases de dados (n = pendente)", "Registos de estudos (n = pendente)",
    "", "Conjunto formal por consolidar"])
box("removed", 600, 160, 470, 225, [
    "Registos removidos antes da seleção:", "Duplicados (n = pendente)",
    "Marcados como inelegíveis por", "ferramentas automáticas (n = pendente)",
    "Removidos por outros motivos", "(n = pendente)"])
box("screened", 110, 445, 445, 98, ["Registos sujeitos a triagem", "de título/resumo (n = pendente)"])
box("excluded-records", 600, 445, 470, 98, ["Registos excluídos", "(n = pendente)"])
box("sought", 110, 610, 445, 98, ["Publicações procuradas", "para recuperação (n = pendente)"])
box("not-retrieved", 600, 610, 470, 98, ["Publicações não recuperadas", "(n = pendente)"])
box("assessed", 110, 775, 445, 98, ["Publicações avaliadas em texto", "completo para elegibilidade", "(n = pendente)"])
box("excluded-reports", 600, 775, 470, 290, [
    "Publicações excluídas por motivo:", "E1 — Fora do período (n = pendente)",
    "E2 — Idioma não elegível (n = pendente)", "E3 — Tipo não elegível (n = pendente)",
    "E4 — Sem tarefa sobre registos de", "doentes elegível (n = pendente)",
    "E5 — Sem método/benchmark elegível", "(n = pendente)",
    "E6 — Informação insuficiente", "para avaliação (n = pendente)"], size=18)
box("included", 110, 1125, 445, 130, [
    "Estudos incluídos na revisão", "(n = pendente)",
    "Publicações dos estudos incluídos", "(n = pendente)"])

edge("id-removed", "identified", "removed", [(555, 272.5), (600, 272.5)])
edge("id-screen", "identified", "screened", [(332.5, 385), (332.5, 445)])
edge("screen-excluded", "screened", "excluded-records", [(555, 494), (600, 494)])
edge("screen-sought", "screened", "sought", [(332.5, 543), (332.5, 610)])
edge("sought-missing", "sought", "not-retrieved", [(555, 659), (600, 659)])
edge("sought-assessed", "sought", "assessed", [(332.5, 708), (332.5, 775)])
edge("assessed-excluded", "assessed", "excluded-reports", [(555, 824), (600, 824)])
edge("assessed-included", "assessed", "included", [(332.5, 873), (332.5, 1125)])


changes = {
 "identified": ["Registos identificados no PubMed Q1", f"(n = {c['q1_identified']})", "Metadados exportados integralmente", "Outras bases/registos: não executados"],
 "removed": ["Remoções por PMID/DOI exato (n = 0)", "49 grupos de títulos iguais preservados", "Relação entre versões por confirmar", "", "Sem remoção automática antes da triagem"],
 "screened": ["Registos com proposta automática", f"de triagem (n = {c['q1_identified']})"],
 "excluded-records": [f"Propostas automáticas de exclusão (n = {c['proposed_exclusions']})", "E3: 215 · E4: 817", "Por validar; não são exclusões finais"],
 "sought": ["Publicações com tentativa de recuperação", f"(n = {c['retained_or_uncertain']})"],
 "not-retrieved": ["Texto completo não confirmado", f"nas rotas tentadas (n = {c['fulltext_not_confirmed_via_attempted_routes']})", "Acesso ou inspeção ainda pendentes"],
 "assessed": [f"Textos completos recuperados (n = {c['confirmed_fulltexts_retrieved']})", "Avaliação integral de elegibilidade", "ainda por concluir"],
 "excluded-reports": ["Exclusões finais em texto completo:", "Contagens ainda por estabelecer", "", "E1 — Fora do período", "E2 — Idioma não elegível", "E3 — Tipo não elegível", "E4 — Sem tarefa elegível", "E5 — Sem método/benchmark elegível", "E6 — Informação insuficiente", "", "Propostas dirigidas disponíveis no CSV"],
 "included": ["Estudos e publicações incluídos", "na revisão final: por estabelecer", "", "Sem contagem de leituras pessoais"]
}
for node in nodes:
 if node["key"] in changes: node["lines"] = changes[node["key"]]
 if node["key"] in ["excluded-records", "assessed", "not-retrieved"]: node["size"] = 17
 if node["key"] == "excluded-reports": node["size"] = 17

mx = ET.Element("mxfile", host="app.diagrams.net", version="24.7.17")
diagram = ET.SubElement(mx, "diagram", id="prisma-current-state", name="PRISMA — estado atual")
model = ET.SubElement(diagram, "mxGraphModel", dx="1120", dy="1400", grid="1", gridSize="10", guides="1",
                      tooltips="1", connect="1", arrows="1", fold="1", page="1", pageScale="1",
                      pageWidth=str(W), pageHeight=str(H), math="0", shadow="0")
root = ET.SubElement(model, "root")
ET.SubElement(root, "mxCell", id="0")
ET.SubElement(root, "mxCell", id="1", parent="0")


def text_cell(key, x, y, w, h, lines, size, color="#333333", bold=False, align="left"):
    style = f"text;html=1;strokeColor=none;fillColor=none;align={align};verticalAlign=middle;whiteSpace=wrap;rounded=0;fontFamily=Arial;fontSize={size};fontColor={color};fontStyle={int(bold)};"
    cell = ET.SubElement(root, "mxCell", id=key, value="<br>".join(map(escape, lines)), style=style, vertex="1", parent="1")
    ET.SubElement(cell, "mxGeometry", x=str(x), y=str(y), width=str(w), height=str(h), **{"as": "geometry"})


text_cell("title", 35, 16, 1040, 32, ["PRISMA — fluxo operacional assistido"], 25, bold=True)
text_cell("subtitle", 35, 49, 1040, 25, ["17 de outubro de 2026 · Propostas automáticas e confirmação humana separadas"], 17, color="#666666")
for n in nodes:
    style = (f"rounded={int(n['rounded'])};arcSize=12;whiteSpace=wrap;html=1;fillColor={n['fill']};"
             f"strokeColor=#111111;strokeWidth=1.6;fontColor=#111111;fontFamily=Arial;fontSize={n['size']};"
             f"fontStyle={int(n['bold'])};align={n['align']};verticalAlign=middle;spacing=16;shadow=0;")
    if n["vertical"]:
        style += "horizontal=0;"
    cell = ET.SubElement(root, "mxCell", id=n["key"], value="<br>".join(map(escape, n["lines"])), style=style, vertex="1", parent="1")
    ET.SubElement(cell, "mxGeometry", x=str(n["x"]), y=str(n["y"]), width=str(n["w"]), height=str(n["h"]), **{"as": "geometry"})
for a in arrows:
    horizontal = a["points"][0][1] == a["points"][1][1]
    terminal = "exitX=1;exitY=0.5;entryX=0;entryY=0.5;" if horizontal else "exitX=0.5;exitY=1;entryX=0.5;entryY=0;"
    style = "edgeStyle=none;rounded=0;html=1;endArrow=block;endFill=1;strokeColor=#111111;strokeWidth=1.3;" + terminal
    cell = ET.SubElement(root, "mxCell", id=a["key"], edge="1", parent="1", source=a["source"], target=a["target"], style=style)
    ET.SubElement(cell, "mxGeometry", relative="1", **{"as": "geometry"})
footer = [
 ("pilot", 1280, "Q0 exploratória: 14 955 correspondências; não é triagem nem se soma a Q1.", 18, "#333333"),
 ("sample", 1307, "Rota suplementar: 71 candidatos; 59 textos recuperados; há sobreposições com PubMed.", 18, "#333333"),
 ("legend", 1334, "Contagens de operações assistidas. Recuperação não significa leitura ou inclusão final.", 17, "#333333"),
 ("source", 1370, "Adaptado de PRISMA 2020 · PRISMA Executive · prisma-statement.org/prisma-2020-flow-diagram · CC BY 4.0", 13, "#666666"),
]
for key, y, txt, size, color in footer:
    text_cell(key, 35, y - 15, 1040, 28, [txt], size, color=color)
ET.indent(mx)
ET.ElementTree(mx).write(OUT / "direct-flow-2026-10-17.drawio", encoding="utf-8", xml_declaration=True)

svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="title desc">',
       '<title id="title">PRISMA 2020 — estado atual da revisão</title>',
       '<desc id="desc">Fluxo com identificação, seleção e inclusão. Contagens de operações assistidas; exclusões e inclusões finais por estabelecer. A pesquisa exploratória e a rota suplementar estão em notas separadas.</desc>',
       '<rect width="100%" height="100%" fill="white"/>',
       '<defs><marker id="arrow" markerWidth="10" markerHeight="8" refX="9" refY="4" orient="auto"><path d="M0,0 L9,4 L0,8 Z" fill="#111111"/></marker></defs>']


def svg_text(x, y, lines, size=19, bold=False, align="left", color="#111111"):
    anchor = "middle" if align == "center" else "start"
    weight = "700" if bold else "400"
    result = [f'<text x="{x}" y="{y}" font-family="Arial, Helvetica, sans-serif" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" fill="{color}">']
    for i, line in enumerate(lines):
        result.append(f'<tspan x="{x}" dy="{0 if i == 0 else size * 1.32}">{escape(line) if line else "&#160;"}</tspan>')
    result.append('</text>')
    return "".join(result)


svg.append(svg_text(35, 39, ["PRISMA — fluxo operacional assistido"], size=25, bold=True, color="#333333"))
svg.append(svg_text(35, 66, ["17 de outubro de 2026 · Propostas automáticas e confirmação humana separadas"], size=17, color="#666666"))
for n in nodes:
    svg.append(f'<rect x="{n["x"]}" y="{n["y"]}" width="{n["w"]}" height="{n["h"]}" rx="{8 if n["rounded"] else 0}" fill="{n["fill"]}" stroke="#111111" stroke-width="1.6"/>')
    if n["vertical"]:
        x, y = n["x"] + n["w"] / 2, n["y"] + n["h"] / 2
        svg.append(f'<g transform="translate({x},{y}) rotate(-90)">' + svg_text(0, 7, n["lines"], size=n["size"], bold=True, align="center") + '</g>')
    else:
        lineheight = n["size"] * 1.32
        y = n["y"] + n["h"] / 2 - (len(n["lines"]) - 1) * lineheight / 2 + n["size"] * 0.34
        x = n["x"] + n["w"] / 2 if n["align"] == "center" else n["x"] + 17
        svg.append(svg_text(x, y, n["lines"], size=n["size"], bold=n["bold"], align=n["align"]))
for a in arrows:
    points = " ".join(f'{x},{y}' for x, y in a["points"])
    svg.append(f'<polyline points="{points}" fill="none" stroke="#111111" stroke-width="1.3" marker-end="url(#arrow)"/>')
for key, y, txt, size, color in footer:
    svg.append(svg_text(35, y, [txt], size=size, color=color))
svg.append('</svg>')
(OUT / "direct-flow-2026-10-17.svg").write_text("\n".join(svg))

(OUT / "direct-flow-2026-10-17.mmd").write_text(f'''flowchart TB
    H["Identificação por pesquisa direta · passe assistido de 17/10/2026"]
    subgraph ID["Identificação"]
      A["PubMed Q1: {c['q1_identified']} registos<br/>Metadados completos exportados"]
      R["Remoções por PMID/DOI exato: 0<br/>49 grupos de títulos iguais preservados<br/>Versões por relacionar"]
      A --> R
    end
    subgraph SC["Seleção assistida em curso"]
      B["Registos com proposta automática de triagem<br/>n = {c['q1_identified']}"]
      X["Propostas automáticas de exclusão<br/>n = {c['proposed_exclusions']} · E3: 215 / E4: 817<br/>Por validar; não são exclusões finais"]
      C["Publicações com tentativa de recuperação<br/>n = {c['retained_or_uncertain']}"]
      N["Texto completo não confirmado nas rotas tentadas<br/>n = {c['fulltext_not_confirmed_via_attempted_routes']}<br/>Acesso/inspeção pendentes"]
      D["Textos completos recuperados<br/>n = {c['confirmed_fulltexts_retrieved']}<br/>Avaliação integral de elegibilidade por concluir"]
      E["Exclusões finais em texto completo<br/>Contagens E1–E6 ainda por estabelecer"]
      B --> X
      B --> C
      C --> N
      C --> D
      D -.-> E
    end
    subgraph IN["Inclusão final por estabelecer"]
      I["Estudos/publicações incluídos: por estabelecer<br/>Sem contagem de leitura pessoal inferida"]
    end
    H ~~~ A
    A --> B
    D -.-> I
    classDef heading fill:#f6c640,stroke:#111111,color:#111111,font-weight:bold;
    classDef box fill:#ffffff,stroke:#111111,color:#111111;
    class H heading;
    class A,R,B,X,C,N,D,E,I box;
    style ID fill:#f0f6fb,stroke:#a8c7e4,color:#111111
    style SC fill:#f0f6fb,stroke:#a8c7e4,color:#111111
    style IN fill:#f0f6fb,stroke:#a8c7e4,color:#111111
%% Q0 14955: exploração separada, não exclusões após leitura.
%% Rota suplementar: 71 candidatos e 59 textos; não somar aos core devido a sobreposição.
%% Fluxo operacional assistido, não PRISMA final validado.
%% Adaptado de PRISMA 2020, PRISMA Executive, CC BY 4.0.
''')
print("Generated updated editable diagram")
