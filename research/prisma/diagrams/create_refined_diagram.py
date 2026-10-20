"""Render the amended candidate inventory, without inventing screening outcomes."""
from pathlib import Path
from html import escape
import json
import subprocess
import xml.etree.ElementTree as ET

out = Path(__file__).resolve().parent
counts = json.loads((out.parent / 'query-development/2026-10-20/coverage-summary.json').read_text())
pubmed = counts['pubmed_records']
previous = counts['existing_supplementary_candidate_entries']
identified = counts['entries_before_exact_identity_merging']
duplicates = counts['supplementary_entries_matched_to_query_records']
remaining = counts['candidate_records_after_exact_identity_merging']
assert pubmed + previous == identified
assert identified - duplicates == remaining

W,H = 1240,1450
name = 'refined-flow-2026-10-20'
boxes=[]
edges=[]
phases=[('Identification',150,205),('Screening',420,610),('Included',1140,150)]
title='PRISMA 2020 flow diagram · refined search'
subtitle='Combined candidate inventory · 20 October 2026'
footer=[f'{identified} source entries - {duplicates} exact identity overlaps = {remaining} bibliographic candidates.',
        'Dashed boxes show stages not yet completed; final included studies remain undetermined.',
        'The earlier broad search is preserved separately. Publication versions still require linking.']
svg=[f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="title desc">
<title id="title">{escape(title)}</title>
<desc id="desc">{identified} entries from PubMed and the previous literature register; {duplicates} exact overlaps merged; {remaining} records awaiting screening. Retrieval, eligibility and inclusion counts are pending.</desc>
<defs><marker id="arrow" markerWidth="9" markerHeight="9" refX="8" refY="4.5" orient="auto"><path d="M0,0 L9,4.5 L0,9" fill="#171717"/></marker></defs>
<rect width="{W}" height="{H}" fill="white"/>
<style>text{{font-family:Arial,sans-serif;fill:#171717;font-size:23px}}.title{{font-size:28px;font-weight:bold}}.phase{{font-size:24px;font-weight:bold}}.small{{font-size:21px}}.bold{{font-weight:bold}}.foot{{font-size:19px;fill:#454545}}.edge{{fill:none;stroke:#171717;stroke-width:1.8;marker-end:url(#arrow)}}</style>
<text x="130" y="62" class="title">{escape(title)}</text>
<text x="130" y="99" class="small">{escape(subtitle)}</text>''']

def box(key,x,y,w,h,lines,pending=False):
    dash=' stroke-dasharray="7 5"' if pending else ''
    svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="white" stroke="{"#6d6d6d" if pending else "#171717"}" stroke-width="1.8"{dash}/>')
    for i,(text,cls) in enumerate(lines):
        svg.append(f'<text x="{x+20}" y="{y+36+i*32}" class="{cls}">{escape(text)}</text>')
    boxes.append((key,x,y,w,h,lines,pending))

def arrow(source,target,x1,y1,x2,y2,pending=False):
    dash=' stroke-dasharray="7 5"' if pending else ''
    svg.append(f'<path class="edge" d="M{x1} {y1} L{x2} {y2}"{dash}/>')
    edges.append((source,target,x1,y1,x2,y2,pending))

for label,y,h in phases:
    svg.append(f'<rect x="45" y="{y}" width="55" height="{h}" fill="#a9cce8" stroke="#171717" stroke-width="1.8"/>')
    svg.append(f'<text transform="translate(80 {y+h/2}) rotate(-90)" text-anchor="middle" class="phase">{label}</text>')

left,lw,right,rw=130,490,750,450
box('identified',left,150,lw,205,[('Records identified from:',''),(f'PubMed · focused query (n = {pubmed})','small'),(f'Previous literature register (n = {previous})','small'),(f'Total source entries (n = {identified})','bold')])
box('duplicates',right,150,rw,205,[('Duplicate entries removed',''),(f'(n = {duplicates})','bold'),('Exact DOI / PMID overlaps','small'),('between the two routes','small')])
arrow('identified','duplicates',620,252,742,252)
arrow('identified','screening',375,355,375,420)

box('screening',left,420,lw,140,[('Records awaiting screening',''),(f'(n = {remaining})','bold'),('Title / abstract decisions pending','small')])
box('excluded',right,420,rw,140,[('Records excluded',''),('To be determined','bold')],True)
arrow('screening','excluded',620,490,742,490,True)
arrow('screening','retrieval',375,560,375,680,True)

box('retrieval',left,680,lw,140,[('Reports sought for retrieval',''),('To be determined','bold')],True)
box('not_retrieved',right,680,rw,140,[('Reports not retrieved',''),('To be determined','bold')],True)
arrow('retrieval','not_retrieved',620,750,742,750,True)
arrow('retrieval','eligibility',375,820,375,890,True)

box('eligibility',left,890,lw,140,[('Reports assessed for eligibility',''),('To be determined','bold')],True)
box('fulltext_excluded',right,890,rw,140,[('Reports excluded after',''),('full-text assessment, with reasons','small'),('To be determined','bold')],True)
arrow('eligibility','fulltext_excluded',620,960,742,960,True)
arrow('eligibility','included',375,1030,375,1140,True)

box('included',left,1140,lw,150,[('Studies and reports included',''),('in the review',''),('To be determined','bold')],True)
for y,text in zip((1340,1370,1400),footer):
    svg.append(f'<text x="130" y="{y}" class="foot">{escape(text)}</text>')
svg.append('</svg>')
(out/(name+'.svg')).write_text('\n'.join(svg))
subprocess.run(['rsvg-convert',str(out/(name+'.svg')),'-o',str(out/(name+'.png'))],check=True)

mx=ET.Element('mxfile',host='app.diagrams.net')
d=ET.SubElement(mx,'diagram',name='Refined PRISMA',id='prisma-refined')
m=ET.SubElement(d,'mxGraphModel',grid='1',gridSize='10',page='1',pageWidth=str(W),pageHeight=str(H))
r=ET.SubElement(m,'root')
ET.SubElement(r,'mxCell',id='0');ET.SubElement(r,'mxCell',id='1',parent='0')
def cell(key,value,x,y,w,h,style):
    c=ET.SubElement(r,'mxCell',id=key,value=value,style=style,vertex='1',parent='1')
    ET.SubElement(c,'mxGeometry',x=str(x),y=str(y),width=str(w),height=str(h),attrib={'as':'geometry'})
cell('title',title,130,25,1000,60,'text;html=1;fontSize=28;fontStyle=1;align=left;')
cell('subtitle',subtitle,130,75,1000,40,'text;html=1;fontSize=21;align=left;')
for key,x,y,w,h,lines,pending in boxes:
    value='<br>'.join('<b>'+escape(t)+'</b>' if cls=='bold' else escape(t) for t,cls in lines)
    style='rounded=0;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor=#171717;strokeWidth=1.8;align=left;verticalAlign=top;spacing=20;fontFamily=Arial;fontSize=23;'
    if pending:style+='dashed=1;'
    cell(key,value,x,y,w,h,style)
for i,(label,y,h) in enumerate(phases):
    cell('phase'+str(i),label,45,y,55,h,'rounded=0;html=1;fillColor=#a9cce8;strokeColor=#171717;horizontal=0;fontFamily=Arial;fontSize=24;fontStyle=1;')
for i,(source,target,x1,y1,x2,y2,pending) in enumerate(edges):
    terminal='exitX=1;exitY=0.5;entryX=0;entryY=0.5;' if y1==y2 else 'exitX=0.5;exitY=1;entryX=0.5;entryY=0;'
    c=ET.SubElement(r,'mxCell',id='edge'+str(i),style='edgeStyle=none;endArrow=block;endFill=1;strokeColor=#171717;strokeWidth=1.8;'+terminal+('dashed=1;' if pending else ''),edge='1',parent='1',source=source,target=target)
    ET.SubElement(c,'mxGeometry',relative='1',attrib={'as':'geometry'})
for i,(y,text) in enumerate(zip((1320,1350,1380),footer)):
    cell('footer'+str(i),text,130,y,1080,40,'text;html=1;align=left;fontFamily=Arial;fontSize=19;')
ET.indent(mx)
ET.ElementTree(mx).write(out/(name+'.drawio'),encoding='utf-8',xml_declaration=True)
mermaid=['flowchart TB']
for key,x,y,w,h,lines,pending in boxes:
    label='<br/>'.join(t for t,_ in lines)
    mermaid.append(f'    {key}["{label}"]')
for source,target,*_,pending in edges:
    mermaid.append(f'    {source} {"-.->" if pending else "-->"} {target}')
mermaid.extend(['    classDef complete fill:#ffffff,stroke:#171717,color:#171717;',
                '    classDef pending fill:#ffffff,stroke:#6d6d6d,stroke-dasharray:7 5,color:#171717;',
                '    class identified,duplicates,screening complete;',
                '    class excluded,retrieval,not_retrieved,eligibility,fulltext_excluded,included pending;',
                '%% Awaiting screening does not establish completed screening or final eligibility.',
                '%% Earlier broad search preserved separately; no historical counts transferred.',
                '%% Adapted from PRISMA 2020, PRISMA Executive, CC BY 4.0.'])
(out/(name+'.mmd')).write_text('\n'.join(mermaid)+'\n')
print(f'Created refined flow: {identified} entries - {duplicates} overlaps = {remaining} candidates.')
