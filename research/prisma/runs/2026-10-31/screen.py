from pathlib import Path
import json,re,collections
p=Path(__file__).parent;rs=json.loads((p/'records.json').read_text())
def has(pattern,text):return bool(re.search(pattern,text,re.I))
def screen(r):
 t=r['title'];a=r.get('abstract','');s=t+' '+a;ty=' '.join(r.get('types',[])); score=0; reason=''; code=''; decision='RETAIN_UNCERTAIN'; route=''
 record=has(r'electronic (?:health|medical) record|\bEHRs?\b|\bEMRs?\b|clinical (?:notes?|records?|documents?)|patient (?:records?|histor|chart)|discharge summar|medical records?|hospital course|patient-specific|patient trajector|medical charts?|clinical histor|patient charts?',s)
 qa=has(r'question.answer|text.to.sql|natural language quer|tabular reasoning|structured quer|clinical information retrieval|query.bot|chart review',s)
 temporal=has(r'longitudinal|temporal reason|medication timeline|clinical timeline|discontinu|reconcil|contradict|discrepanc|chronolog|time.aware',s)
 safety=has(r'medication safety|drug.drug interaction|adverse drug|allergy|allergies|deprescrib|medication review|prescription (?:review|error)|adverse drug reaction|adverse drug event|current (?:topical|oral|active) medication|medication (?:change|status)',s)
 synth=has(r'summariz|summaris|synthesis|hospital course|handoff|hand.off|preconsult|patient synopsis|patient synopses',t)
 method=has(r'language model|\bLLMs?\b|retrieval|natural language processing|rule.based|ontolog|text.to.sql|question.answer|benchmark|agent',s)
 if qa:score+=4
 if temporal:score+=4
 if safety:score+=3
 if record:score+=3
 if synth:score+=2
 if method:score+=1
 if has(r'question.answer|text.to.sql|reconcil|temporal reason|longitudinal|medication safety|drug.drug interaction|clinical timeline|patient journe',t):score+=6
 if has(r'ground|evidence|provenance|factual|abstain|consisten',s):score+=1
 year=str(r.get('year',''))
 if year.isdigit() and not 2018<=int(year)<=2026:code='E1';reason='Ano de publicação fora de 2018–2026; preservado como contexto quando já existente.'
 elif any(z.lower() in ['review','systematic review','scoping review','review-article','editorial','comment','letter','published erratum','book'] for z in r.get('types',[])) and not has(r'Comparative Study|Validation Study',ty):
  code='E3';reason='Tipo de publicação indicado nos metadados: '+ty+'.'
 if not code and has(r'systematic (?:literature )?review|scoping review|bibliometric|literature review|a comprehensive review|a narrative review',t):code='E3';reason='Título identifica revisão/mapeamento secundário; útil apenas como enquadramento.'
 if not code:
  if len(a.strip())<100:reason='Resumo ausente/curto: não permite exclusão segura; verificar relatório.'
  elif not record:
   code='E4';reason='Título/resumo não estabelecem uma tarefa elegível sobre registos individuais de doentes; confirmar proposta de exclusão.'
  elif not (qa or temporal or safety or synth):
   code='E4';reason='Registos clínicos presentes, mas sem QA/consulta, síntese, reconciliação, temporalidade ou segurança de medicação elegíveis no título/resumo.'
  elif not method:
   decision='RETAIN_UNCERTAIN';reason='Tarefa clínica compatível, mas método/avaliação computacional não claramente descritos no resumo; verificar C2 no relatório.'
  else:
   decision='RETAIN_CORE_CANDIDATE';reason='Tarefa sobre registos de doentes compatível com C1 e método/benchmark compatível com C2; C3–C6 por confirmar no texto integral.'
 if code:decision='PROPOSE_EXCLUDE'
 if r['aliases']:route='KNOWN_REFERENCE_PRESERVED'
 return {**r,'assistant_decision':decision,'criterion':code,'reason':reason,'priority_score':score,'record_context':record,'qa':qa,'temporal':temporal,'medication_safety':safety,'synthesis_title':synth,'human_decision':'','human_exclusion_reason':'','human_notes':'','assessor':'automated conservative title/abstract rules; assistant audit separate','stage':'title_abstract','evidence_excerpt':a[:1000] or t,'preservation_route':route}
rows=[screen(r) for r in rs]
(p/'screened-initial.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
print(collections.Counter(r['assistant_decision'] for r in rows));print('new retained',sum(not r['aliases'] and r['assistant_decision']!='PROPOSE_EXCLUDE' for r in rows))
new=sorted((r for r in rows if not r['aliases'] and r['assistant_decision']!='PROPOSE_EXCLUDE'),key=lambda r:-r['priority_score'])
(p/'audit-retained.txt').write_text('\n'.join(f"{r['record_id']} | {r['priority_score']} | {r['assistant_decision']} | {r['title']}\n{r['abstract'][:1800]}\n" for r in new))
(p/'audit-excluded-titles.txt').write_text('\n'.join(f"{r['record_id']} | {r['criterion']} | {r['priority_score']} | {r['title']}" for r in rows if r['assistant_decision']=='PROPOSE_EXCLUDE'))
