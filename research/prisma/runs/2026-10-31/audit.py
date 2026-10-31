from pathlib import Path
import json,re,collections
p=Path(__file__).parent
rows=json.loads((p/'screened-initial.json').read_text())
ids=json.loads((p/'priority-new-ids.json').read_text())
replace={'R0156':'R0574','R0258':'R0547','R1516':'R1267','R1627':'R0996','R0565':'R0182','R0880':'R0422'}
ids=[replace.get(i,i) for i in ids];assert len(set(ids))==66
(p/'priority-new-ids.json').write_text(json.dumps(ids,indent=2)+'\n')
# Explicit title/abstract inspections performed during this run. Not student decisions.
manual={
 'R0156':('PROPOSE_EXCLUDE','E4','Resumo avalia perguntas sobre fármacos/doses e propõe integração futura no EHR; não demonstra consulta de história individual. Útil como contexto de segurança.'),
 'R1627':('PROPOSE_EXCLUDE','E3','Resumo descreve análise de corpus de sistemas e entrevistas; referência de enquadramento, sem avaliação de método/benchmark para consulta de registos.'),
 'R0565':('PROPOSE_EXCLUDE','E4','Resumo descreve extração/classificação de quatro campos ACP; sem avaliação de QA, síntese longitudinal ou reconciliação.'),
 'R0880':('PROPOSE_EXCLUDE','E4','Resumo avalia geração de notas de consulta e taxonomia de erros; não estabelece revisão longitudinal de registos. Guardar como avaliação de contexto.'),
 'R1498':('RETAIN_UNCERTAIN','','Dataset anotado de QA de registos; verificar no texto se a avaliação do benchmark satisfaz C2.'),
 'R0218':('RETAIN_UNCERTAIN','','QA/Cypher sobre EHR para estatísticas de investigação; verificar transferibilidade e limite C1 de consulta individual/coorte.'),
 'R0504':('RETAIN_UNCERTAIN','','Síntese temporal com regras e proveniência avaliada em questionários longitudinais; confirmar elegibilidade do corpus de registos C1.'),
 'R0996':('RETAIN_UNCERTAIN','','Deteção de anafilaxia em narrativas PT-BR; verificar ligação a verificação/reconciliação de alergias para C1. Não confundir PT-BR com PT-PT.'),
}
background={'P01','P05','P06','P07','P09','P10','P11','P12','P13','P14','P23','P24','P25','P27','P31','P32','P33','P34','P35','P37','P38','P39','P40','P41','P45','S01','S02','INV003-HPO'}
for r in rows:
 ident=r['record_id'];t=r['title'].lower();known=bool(r['aliases']);r['audit_level']='automatic_rules'
 if not known and ident not in ids and r['assistant_decision']!='PROPOSE_EXCLUDE':
  direct=bool(re.search(r'question.answer|text.to.sql|sql generation|\bqa\b|summari[sz]|summary|summaries|handoff|hand.off|reconcil|drug discontinu|medication event|drug change|clinical timeline|patient journe|active medication|medication safety|medication review',t))
  pat='';why=''
  if re.search(r'\breview\b|\btaxonomy\b|\boverview\b|introduction to|current landscape|opportunities, risks|design and rationale|protocol for|methodological considerations|reply to|^re:',t) and not direct:
   pat='E3';why='Título identifica revisão, visão geral, comentário ou protocolo; proposta a confirmar pelo resumo/texto.'
  elif not direct and re.search(r'predict|forecast|phenotyp|encoders?|embedding|representation|disease identification|diagnos|screening|early detect|early identification|risk identification|risk adjustment|cohort|trial eligib|clinical trial|trial emulation|disease progression|recognition|complication|decline|treatment patterns|use disorder|semantic auditing|authorization|surveillance|adverse drug events?',t):
   pat='E4';why='Foco do título em previsão, fenotipagem, deteção, gestão de coortes/ensaios ou outra tarefa fora de C1; auditar resumo para eventual tarefa secundária elegível.'
  elif not direct and re.search(r'extract|annotation|annotat|named entity|entity recognition|concept|normaliz|classif|structuring|section identification|quality measures|physical activity|treatment pathway|biomarker|ascertain|smoking histor|structured data|documentation quality|standardization',t):
   pat='E4';why='Foco do título em extração/classificação/normalização isolada; sem tarefa C1 demonstrada. Estado de medicação, reconciliação e timelines são exceções preservadas.'
  elif not direct and re.search(r'synthe|generat.*(?:note|record)|note.*generat|simulated patient|medical education|documentation automation|data generation|data integration|membership inference|patient embedding|source biomedical|language model benchmarks|technical report|visual|biosensing|smartwatch|image|multimodal.*integrat|large.*clinical language model|language model.*unlock|biomamba|clinical nlp|voice ehr|screen interactions|information needs and opinions|ehr burden|adoption|coaching|movement on x',t):
   pat='E4';why='Título centra-se em geração de dados/notas, modelos gerais, educação, integração, sensores ou implementação, sem consulta elegível de registos estabelecida.'
  if pat:
   r.update(assistant_decision='PROPOSE_EXCLUDE',criterion=pat,reason=why,audit_level='assistant_title_boundary_check')
 if known:
  r['audit_level']='existing_note_and_metadata_check'
  if r['assistant_decision']=='PROPOSE_EXCLUDE' and r['criterion']=='E1':pass
  elif any(a in background for a in r['aliases']):
   r.update(assistant_decision='BACKGROUND_PRESERVED',criterion='E4',reason='Preservada do repositório para enquadramento (método geral, geração/validação de dados, extração isolada, literatura QA, farmacologia ou avaliação). Não conta automaticamente como estudo C1 incluído.')
  else:r.update(assistant_decision='RETAIN_CORE_CANDIDATE',criterion='',reason='Comparador/candidato já documentado no repositório; manter para avaliação integral C1–C6. Não implica inclusão final.')
 if ident in ids:
  assert not known
  r['audit_level']='assistant_abstract_checked'
  r.update(assistant_decision='RETAIN_CORE_CANDIDATE',criterion='',reason='Título e resumo verificados pelo assistente: método ou benchmark com tarefa de consulta/síntese/estado da medicação/segurança sobre registos clínicos; avaliar C3–C6 e validade no texto integral.')
 if ident in manual:
  d,c,why=manual[ident];r.update(assistant_decision=d,criterion=c,reason=why,audit_level='assistant_abstract_checked')
 # Capacity ordering must NEVER change the eligibility decision.
 r['worklist']='priority_150' if known or ident in ids else ('retained_overflow' if r['assistant_decision'].startswith('RETAIN') else 'exclusion_audit')
 r['human_decision']='';r['human_exclusion_reason']='';r['human_notes']=''
(p/'screened.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
print('decisions',collections.Counter(r['assistant_decision'] for r in rows))
print('worklist',collections.Counter(r['worklist'] for r in rows))
print('priority',collections.Counter(r['assistant_decision'] for r in rows if r['worklist']=='priority_150'))
