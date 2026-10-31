from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import json
p=Path(__file__).parent;c=json.loads((p/'counts.json').read_text())
im=Image.new('RGB',(1600,1270),'#F5F7FB');d=ImageDraw.Draw(im)
font='/System/Library/Fonts/Supplemental/Arial.ttf';bold='/System/Library/Fonts/Supplemental/Arial Bold.ttf'
f=lambda n,b=False:ImageFont.truetype(bold if b else font,n)
d.text((55,38),'PRISMA: identification and assisted screening',font=f(36,True),fill='#172B4D')
d.text((55,90),'31 October 2026 · Progress snapshot · Eligibility decisions remain provisional',font=f(23),fill='#526378')
def box(x,y,w,h,lines,fill='#FFFFFF',outline='#CBD5E1'):
 d.rounded_rectangle((x,y,x+w,y+h),radius=17,fill=fill,outline=outline,width=2)
 heights=[34 if i==0 else 30 for i in range(len(lines))];top=y+(h-sum(heights))/2
 for i,line in enumerate(lines):
  ft=f(25 if i==0 else 22,i==0);bb=d.textbbox((0,0),line,font=ft);tw=bb[2]-bb[0]
  assert tw<w-32,(line,tw,w)
  d.text((x+(w-tw)/2,top),line,font=ft,fill='#243247');top+=heights[i]
def arrow(points):
 d.line(points,fill='#7788A2',width=3);x,y=points[-1];px,py=points[-2]
 if y>py:d.polygon([(x,y),(x-7,y-13),(x+7,y-13)],fill='#7788A2')
 elif x>px:d.polygon([(x,y),(x-13,y-7),(x-13,y+7)],fill='#7788A2')
box(50,150,940,110,['Complete thematic searches: 1,773','PubMed 225 · Europe PMC 1,389 · arXiv 159'])
box(1030,150,520,110,['Repository candidates: 84','All 66 P/S references preserved'])
arrow([(520,260),(520,285),(800,285),(800,305)])
arrow([(1290,260),(1290,285),(800,285),(800,305)])
box(425,305,750,90,['Identified source entries: 1,857'])
arrow([(1175,350),(1250,350)])
box(1250,305,300,90,['Duplicates: 146','Entries removed'])
arrow([(800,395),(800,445)])
box(425,445,750,100,['Distinct reports screened: 1,711','Automated rules + assistant checks'])
arrow([(800,545),(800,580),(285,580),(285,620)])
arrow([(800,545),(800,620)])
arrow([(800,545),(800,580),(1295,580),(1295,620)])
box(50,620,470,140,[f"Proposed exclusions: {c['assistant_exclusion_proposals']:,}",'E1: 6 · E3: 197 · E4: 1,158','Human confirmation pending'],'#FFF0ED')
box(565,620,470,140,['Background preserved: 28','Existing references','Outside the technical core'],'#FFF7DC')
box(1080,620,470,140,[f"Retained candidates: {c['retained_for_eligibility']}",'Core candidates + uncertain','Full-text eligibility to confirm'],'#EAF2FF')
arrow([(1315,760),(1315,820)])
box(850,820,700,140,['Human full-text eligibility: not yet performed','Reports sought/not retrieved: not established','Final included studies: undetermined'],'#EAF2FF')
box(50,820,750,270,['Priority human worklist: 150','84 existing references + 66 new references','117 retained + 28 background + 5 older references',f"Other retained reports: {c['retained_outside_priority']}",'Capacity is prioritisation, not an exclusion reason'],'#FFFFFF')
d.text((55,1135),'Counts refer to records/reports, not independent studies. Version relationships are tracked separately.',font=f(22),fill='#526378')
d.text((55,1171),'OpenAlex incomplete pilot: 18,370 reported hits; 200 downloaded. Not part of the completed-source counts.',font=f(22),fill='#526378')
d.text((55,1207),'The priority worklist overlaps with the screening groups above and must not be added to them.',font=f(22),fill='#526378')
im.save(p/'fluxo-prisma.png')
print('Diagram exported')
