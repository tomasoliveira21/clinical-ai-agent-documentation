"""Create the presentation SVG and PNG; requires rsvg-convert for the PNG.

Run from any directory: python3 /path/to/create_architecture_diagram.py
The Mermaid file expresses the same logical proposal; its automatic layout differs.
"""

from html import escape
from pathlib import Path
import shutil
import subprocess

OUT = Path(__file__).resolve().parent
parts = ['''<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="650" viewBox="0 0 1920 650" role="img" aria-labelledby="title desc">
<title id="title">Two physician-support modules</title>
<desc id="desc">An optional module provides a pre-consultation summary and questions. During the consultation, one agent extracts the conversation while another retrieves patient history. Their outputs are combined over time, checked against rules and presented with evidence for physician review before HL7 export. Physician corrections trigger another check.</desc>
<defs><marker id="arrow" markerWidth="9" markerHeight="9" refX="8" refY="4.5" orient="auto"><path d="M0 0 L9 4.5 L0 9" fill="none" stroke="#66788c" stroke-width="1.4"/></marker></defs>
<rect width="1920" height="650" fill="#ffffff"/>
<style>text{font-family:Arial,Helvetica,sans-serif;fill:#243b50}.label{font-size:22px;font-weight:700}.body{font-size:18px;fill:#4b6072}.section{font-size:22px;font-weight:700;fill:#526b82}.arrow{fill:none;stroke:#66788c;stroke-width:2;marker-end:url(#arrow)}.loop{fill:none;stroke:#8b79ad;stroke-width:2;stroke-dasharray:7 6;marker-end:url(#arrow)}</style>
<rect x="20" y="18" width="1880" height="197" rx="22" fill="#f6f9fd" stroke="#dbe5ee"/>
<rect x="20" y="240" width="1880" height="390" rx="22" fill="#fbfcfd" stroke="#dbe5ee"/>
<text x="45" y="54" class="section">Before the consultation · optional</text>
<text x="45" y="277" class="section">During the consultation · primary module</text>
''']

PALETTE = {
    'blue': ('#e1efff', '#7b9ec1'),
    'green': ('#e3f3e9', '#8bb49b'),
    'yellow': ('#fff1c8', '#c4ad64'),
    'purple': ('#eee9fa', '#a496c1'),
}


def box(x, y, w, h, title, body=(), color='green'):
    fill, stroke = PALETTE[color]
    parts.append(f'<rect x="{x}" y="{y+3}" width="{w}" height="{h}" rx="18" fill="#23374a" opacity=".035"/>')
    parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>')
    lines = list(title) + list(body)
    offsets = [28] * len(title) + [25] * len(body)
    total = sum(offsets) - 6
    baseline = y + (h - total) / 2 + 20
    for i, line in enumerate(lines):
        cls = 'label' if i < len(title) else 'body'
        if i == len(title):
            baseline += 7
        parts.append(f'<text x="{x+w/2}" y="{baseline}" class="{cls}" text-anchor="middle">{escape(line)}</text>')
        baseline += offsets[i]


def arrow(path, loop=False):
    parts.append(f'<path d="{path}" class="{"loop" if loop else "arrow"}"/>')


box(46, 78, 235, 108, ['Physician request'], ['Summary or question'], 'blue')
box(334, 78, 287, 108, ['Retrieve history'], ['Notes, events and dates'])
box(674, 78, 305, 108, ['Summary and questions'], ['Sources and uncertainty'], 'yellow')
arrow('M289 132 H323')
arrow('M629 132 H663')
parts.append('<text x="1030" y="119" class="body">Shared services: RAG, temporal state and rules.</text>')
parts.append('<text x="1030" y="149" class="body">This module is optional; the consultation can start without it.</text>')

# The two agent boxes form the explicit parallel branch.
box(45, 374, 184, 128, ['Consultation'], ['Conversation', 'and questions'], 'blue')
box(274, 318, 244, 104, ['Consultation agent'], ['Extract clinical information'])
box(274, 452, 244, 104, ['History agent'], ['RAG + structured data'])
box(566, 374, 208, 128, ['Merge evidence'], ['Interpret over time'])
box(819, 374, 200, 128, ['Check rules'], ['Medication / allergies', 'Portuguese sources'])
box(1064, 374, 226, 128, ['Show the physician'], ['Sources and uncertainty', 'Progressive updates'], 'yellow')
box(1335, 374, 220, 128, ['Physician review'], ['Correct and decide'], 'blue')
box(1600, 374, 270, 128, ['Export HL7'], ['Approved final version', 'Format to be agreed'], 'purple')
arrow('M237 438 H250 V370 H263')
arrow('M250 438 V504 H263')
parts.append('<path d="M526 370 H543 V504 H526" fill="none" stroke="#66788c" stroke-width="2"/>')
arrow('M543 438 H555')
for left, right in [(774,819),(1019,1064),(1290,1335),(1555,1600)]:
    arrow(f'M{left+8} 438 H{right-11}')
parts.append('<text x="396" y="441" class="body" text-anchor="middle">in parallel</text>')
arrow('M1445 512 V596 H670 V512', loop=True)
parts.append('<rect x="884" y="576" width="358" height="28" fill="#fbfcfd"/>')
parts.append('<text x="1063" y="596" class="body" text-anchor="middle">Corrections or a new plan → recheck</text>')
parts.append('</svg>')
svg = OUT / 'two-module-agent.svg'
svg.write_text('\n'.join(parts) + '\n', encoding='utf-8')
renderer = shutil.which('rsvg-convert')
if not renderer:
    raise SystemExit('SVG created. Install rsvg-convert to render the PNG.')
subprocess.run([renderer, '-o', str(OUT / 'two-module-agent.png'), str(svg)], check=True)
print('Created two-module-agent.svg and two-module-agent.png')
