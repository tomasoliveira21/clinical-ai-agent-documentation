#!/usr/bin/env python3
"""Render a compact view of the saved RDF. No timestamps in the figure."""
from html import escape
from pathlib import Path
import shutil
import subprocess
from rdflib import Graph, Namespace, RDF

ROOT = Path(__file__).resolve().parent
EX = Namespace("urn:thesis:feasibility:")
graph = Graph().parse(ROOT / "pilot.ttl", format="turtle")
svg = ['''<svg xmlns="http://www.w3.org/2000/svg" width="1640" height="1100" viewBox="0 0 1640 1100">
<defs><marker id="arrow" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8" fill="#7795a6"/></marker></defs>
<rect width="1640" height="1100" fill="#f5f8fb"/>
<style>text{font-family:Arial,sans-serif;fill:#17364c;font-size:19px}.title{font-size:34px;font-weight:bold}.h{font-size:23px;font-weight:bold}.small{font-size:17px}.label{font-size:15px;fill:#526f82}.edge{fill:none;stroke:#7795a6;stroke-width:2;marker-end:url(#arrow)}</style>
<text x="40" y="54" class="title">Grafo RDF · piloto de consultas temporais</text>
<text x="40" y="89">4 doentes fictícios · 9 factos criados para o piloto · 87 triplos RDF</text>
<text x="40" y="119" class="small">Vista resumida: campos literais dentro dos nós; ligações ao doente e à fonte de cada facto.</text>''']


def text(x, y, value, cls=""):
    svg.append(f'<text x="{x}" y="{y}" class="{cls}">{escape(str(value))}</text>')


def rect(x, y, w, h, fill, stroke="#cad8e2", radius=10):
    svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{fill}" stroke="{stroke}"/>')


panels = [("SYN-E", 40, 150, "Suspensão registada tarde / reinício"),
          ("SYN-K", 840, 150, "Outro doente: controlo de isolamento"),
          ("SYN-B", 40, 590, "Suspensão e reinício"),
          ("SYN-C", 840, 590, "Afirmações contraditórias")]
for patient, x, y, subtitle in panels:
    rect(x, y, 760, 410, "#ffffff")
    text(x + 20, y + 31, subtitle, "h")
    cx = x + 380
    rect(cx - 110, y + 48, 220, 54, "#dceef9", "#82b5d1")
    text(cx - 87, y + 82, f"Doente {patient}", "h")
    events = sorted(graph.subjects(EX.patient, EX[patient]),
                    key=lambda e: str(graph.value(e, EX.identifier)))
    offsets = {1: [265], 2: [142, 390], 3: [18, 266, 514]}[len(events)]
    for event, dx in zip(events, offsets):
        left, top, width = x + dx, y + 162, 228
        center = left + width / 2
        svg.append(f'<path class="edge" d="M{center},{top} C{center},{y+125} {cx},{y+135} {cx},{y+102}"/>')
        text(center - 23, top - 13, "patient", "label")
        state = str(graph.value(event, EX.state))
        rect(left, top, width, 154, "#eaf6f0" if state == "active" else "#fff1df", "#adc2cc")
        identifier = graph.value(event, EX.identifier)
        text(left + 14, top + 29, identifier, "h")
        text(left + 14, top + 57, graph.value(event, EX.ingredient))
        text(left + 14, top + 83, f"state: {state}", "small")
        text(left + 14, top + 112, f"Efetivo: {str(graph.value(event, EX.effectiveAt))[:10]}", "small")
        text(left + 14, top + 139, f"Disponível: {str(graph.value(event, EX.availableAt))[:10]}", "small")
        source = str(graph.value(event, EX.source)).split(":")[-1]
        svg.append(f'<path class="edge" d="M{center},{top+154} V{y+354}"/>')
        text(center + 9, y + 344, "source", "label")
        rect(left + 22, y + 354, 184, 38, "#edf0f4", "#a9b9c5", 6)
        text(left + 41, y + 380, source, "small")

text(40, 1040, "Cada nó de facto: MedicationAssertion · assertionType = documented-use-state.", "small")
text(40, 1068, "Datas a 00:00 UTC. Estado documentado, não confirmação de toma. Fontes e identificadores locais fictícios.", "small")
svg.append("</svg>")
(ROOT / "graph.svg").write_text("\n".join(svg))
renderer = shutil.which("rsvg-convert")
if renderer:
    subprocess.run([renderer, str(ROOT / "graph.svg"), "-o", str(ROOT / "graph.png")], check=True)
    print("Rendered graph.svg and graph.png from pilot.ttl")
else:
    print("Rendered graph.svg; install rsvg-convert to also export PNG.")
