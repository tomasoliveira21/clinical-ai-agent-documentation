from pathlib import Path
from html import escape
import subprocess
import json
import xml.etree.ElementTree as ET

out = Path(__file__).parent
counts = json.loads((out.parent / 'runs/2026-10-17/flow-counts.json').read_text())
audit = json.loads((out.parent / 'audits/2026-10-17/audit-summary.json').read_text())
assert counts['q1_identified'] == counts['proposed_exclusions'] + counts['retained_or_uncertain']
assert counts['retained_or_uncertain'] == counts['confirmed_fulltexts_retrieved'] + counts['fulltext_not_confirmed_via_attempted_routes']
assert counts['proposed_exclusions'] == sum(counts['proposed_exclusions_by_code'].values())
svg = ['''<svg xmlns="http://www.w3.org/2000/svg" width="1240" height="1450" viewBox="0 0 1240 1450">
<defs><marker id="arrow" markerWidth="9" markerHeight="9" refX="8" refY="4.5" orient="auto"><path d="M0,0 L9,4.5 L0,9" fill="#171717"/></marker></defs>
<rect width="1240" height="1450" fill="white"/>
<style>text{font-family:Arial,sans-serif;fill:#171717;font-size:23px}.title{font-size:28px;font-weight:bold}.phase{font-size:24px;font-weight:bold}.small{font-size:21px}.bold{font-weight:bold}.foot{font-size:19px;fill:#454545}.edge{fill:none;stroke:#171717;stroke-width:1.8;marker-end:url(#arrow)}</style>
<text x="130" y="62" class="title">PRISMA 2020 flow diagram · current review status</text>
<text x="130" y="99" class="small">Direct PubMed search · recorded counts from 17 October 2026</text>''']

# Layout follows the reference: central vertical pathway and side exclusions.
left, lw, right, rw = 130, 490, 750, 450
boxes = []
edges = []

def box(key,x,y,w,h,lines,pending=False):
    stroke='#6d6d6d' if pending else '#171717'
    dash=' stroke-dasharray="7 5"' if pending else ''
    svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="white" stroke="{stroke}" stroke-width="1.8"{dash}/>')
    for i,(label,cls) in enumerate(lines):
        svg.append(f'<text x="{x+20}" y="{y+36+i*32}" class="{cls}">{escape(label)}</text>')
    boxes.append((key,x,y,w,h,lines,pending))

def phase(label,y,h):
    svg.append(f'<rect x="45" y="{y}" width="55" height="{h}" fill="#a9cce8" stroke="#171717" stroke-width="1.8"/>')
    svg.append(f'<text transform="translate(80 {y+h/2}) rotate(-90)" text-anchor="middle" class="phase">{label}</text>')

def arrow(x1,y1,x2,y2,pending=False):
    dash=' stroke-dasharray="7 5"' if pending else ''
    svg.append(f'<path class="edge" d="M{x1} {y1} L{x2} {y2}"{dash}/>')
    edges.append((x1,y1,x2,y2,pending))

phase('Identification',150,185)
box('identified',left,150,lw,185,[('Records identified from:',''),('PubMed · query Q1',''),(f"(n = {counts['q1_identified']:,})",'bold')])
box('removed',right,150,rw,185,[('Duplicate records removed',''),(f"(n = {counts['duplicate_records_removed']:,} in this run)",'bold'),('Publication versions not','small'),('removed automatically','small')])
arrow(left+lw,242,right-8,242)
arrow(left+lw/2,335,left+lw/2,420)

phase('Screening',420,610)
box('screened',left,420,lw,140,[('Records screened automatically',''),(f"(n = {counts['q1_identified']:,})",'bold'),('Titles / abstracts','small')])
box('proposed',right,420,rw,190,[('Proposed record exclusions',''),(f"(n = {counts['proposed_exclusions']:,})",'bold'),(f"E3 · non-primary publication: {counts['proposed_exclusions_by_code']['E3']:,}",'small'),(f"E4 · outside target task: {counts['proposed_exclusions_by_code']['E4']:,}",'small'),('Subject to validation','small')])
arrow(left+lw,490,right-8,490)
arrow(left+lw/2,560,left+lw/2,680)

box('retrieval',left,680,lw,140,[('Reports sought for retrieval',''),('Retained / uncertain records',''),(f"(n = {counts['retained_or_uncertain']:,})",'bold')])
box('unconfirmed',right,680,rw,140,[('Full text not confirmed','small'),('through attempted access routes','small'),(f"(n = {counts['fulltext_not_confirmed_via_attempted_routes']:,})",'bold')])
arrow(left+lw,750,right-8,750)
arrow(left+lw/2,820,left+lw/2,890)

box('recovered',left,890,lw,140,[('Full texts retrieved',''),(f"(n = {counts['confirmed_fulltexts_retrieved']:,})",'bold'),('Eligibility assessment pending','small')])
box('full_exclusions',right,890,rw,140,[('Reports excluded after',''),('full-text assessment',''),('To be determined','bold')],True)
arrow(left+lw,960,right-8,960,True)
arrow(left+lw/2,1030,left+lw/2,1140,True)

phase('Included',1140,150)
box('included',left,1140,lw,150,[('Studies and reports included',''),('in the review',''),('To be determined','bold')],True)

svg.append('<text x="130" y="1340" class="foot">Proposed exclusions, not final decisions. Retrieval does not establish critical appraisal.</text>')
svg.append(f'<text x="130" y="1370" class="foot">Audit: {audit["proposals_with_diagnostic_risk_flags"]} proposals flagged for reassessment; independent studies not yet counted.</text>')
svg.append('<text x="130" y="1400" class="foot">Exploratory Q0 results and supplementary candidates are not added to this flow.</text>')
svg.append('</svg>')
(out/'direct-flow-2026-10-17.svg').write_text('\n'.join(svg))
subprocess.run(['rsvg-convert',str(out/'direct-flow-2026-10-17.svg'),'-o',str(out/'direct-flow-2026-10-17.png')],check=True)

# Editable shapes and connectors in diagrams.net, alongside the vector figure.
mx=ET.Element('mxfile',host='app.diagrams.net')
d=ET.SubElement(mx,'diagram',name='PRISMA',id='prisma')
m=ET.SubElement(d,'mxGraphModel',dx='1240',dy='1450',grid='1',gridSize='10',page='1',pageWidth='1240',pageHeight='1450')
r=ET.SubElement(m,'root')
ET.SubElement(r,'mxCell',id='0');ET.SubElement(r,'mxCell',id='1',parent='0')
def cell(key,value,x,y,w,h,style):
 c=ET.SubElement(r,'mxCell',id=key,value=value,style=style,vertex='1',parent='1')
 ET.SubElement(c,'mxGeometry',x=str(x),y=str(y),width=str(w),height=str(h),attrib={'as':'geometry'})
cell('title','PRISMA 2020 flow diagram · current review status',130,25,1000,60,'text;html=1;fontSize=28;fontStyle=1;align=left;')
cell('sub','Direct PubMed search · recorded counts from 17 October 2026',130,75,1000,40,'text;html=1;fontSize=21;align=left;')
for key,x,y,w,h,lines,pending in boxes:
 value='<br>'.join('<b>'+escape(t)+'</b>' if cls=='bold' else escape(t) for t,cls in lines)
 style='rounded=0;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor=#171717;strokeWidth=1.8;align=left;verticalAlign=top;spacing=20;fontFamily=Arial;fontSize=23;'
 if pending:style+='dashed=1;'
 cell(key,value,x,y,w,h,style)
for i,(label,y,h) in enumerate([('Identification',150,185),('Screening',420,610),('Included',1140,150)]):
 cell('phase'+str(i),label,45,y,55,h,'rounded=0;html=1;fillColor=#a9cce8;strokeColor=#171717;horizontal=0;fontFamily=Arial;fontSize=24;fontStyle=1;')
connections = [('identified', 'removed'), ('identified', 'screened'),
               ('screened', 'proposed'), ('screened', 'retrieval'),
               ('retrieval', 'unconfirmed'), ('retrieval', 'recovered'),
               ('recovered', 'full_exclusions'), ('recovered', 'included')]
for i,(x1,y1,x2,y2,pending) in enumerate(edges):
 c=ET.SubElement(r,'mxCell',id='edge'+str(i),style='edgeStyle=none;endArrow=block;endFill=1;strokeColor=#171717;strokeWidth=1.8;'+('exitX=1;exitY=0.5;entryX=0;entryY=0.5;' if y1==y2 else 'exitX=0.5;exitY=1;entryX=0.5;entryY=0;')+('dashed=1;' if pending else ''),edge='1',parent='1',source=connections[i][0],target=connections[i][1])
 g=ET.SubElement(c,'mxGeometry',relative='1',attrib={'as':'geometry'})
 ET.SubElement(g,'mxPoint',x=str(x1),y=str(y1),attrib={'as':'sourcePoint'})
 ET.SubElement(g,'mxPoint',x=str(x2),y=str(y2),attrib={'as':'targetPoint'})
for i,(y,t) in enumerate([(1320,'Proposed exclusions, not final decisions. Retrieval does not establish critical appraisal.'),(1350,f'Audit: {audit["proposals_with_diagnostic_risk_flags"]} proposals flagged for reassessment; independent studies not yet counted.'),(1380,'Exploratory Q0 results and supplementary candidates are not added to this flow.')]):
 cell('foot'+str(i),t,130,y,1080,40,'text;html=1;align=left;fontFamily=Arial;fontSize=19;')
ET.ElementTree(mx).write(out/'direct-flow-2026-10-17.drawio',encoding='utf-8',xml_declaration=True)
print('Created PNG, SVG and draw.io diagram.')

# The Mermaid fallback uses exactly the same box text and workflow connections.
mermaid = ['flowchart TB']
for key, x, y, w, h, lines, pending in boxes:
    label = '<br/>'.join(t for t, _ in lines).replace('"', '&quot;')
    mermaid.append(f'    {key}["{label}"]')
for (source, target), (_, _, _, _, pending) in zip(connections, edges):
    link = '-.->' if pending else '-->'
    mermaid.append(f'    {source} {link} {target}')
mermaid.extend([
    '    classDef box fill:#ffffff,stroke:#171717,color:#171717;',
    '    classDef pending fill:#ffffff,stroke:#6d6d6d,stroke-dasharray:7 5,color:#171717;',
    '    class identified,removed,screened,proposed,retrieval,unconfirmed,recovered box;',
    '    class full_exclusions,included pending;',
    '%% Proposed exclusions are not final decisions; retrieval does not establish appraisal.',
    '%% Exploratory Q0 and supplementary routes are not added to the PubMed flow.',
    '%% Adapted from PRISMA 2020, PRISMA Executive, CC BY 4.0.',
])
(out / 'direct-flow-2026-10-17.mmd').write_text('\n'.join(mermaid) + '\n')
