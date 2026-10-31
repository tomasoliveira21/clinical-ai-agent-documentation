from pathlib import Path
import json,re,collections,unicodedata,html
p=Path(__file__).parent;rows=json.loads((p/'screened.json').read_text());by={r['record_id']:r for r in rows}
ids=json.loads((p/'priority-new-ids.json').read_text())
rep={'R1498':'R0146','R0218':'R0164','R0996':'R0200','R0422':'R0910','R0138':'R0115'}
ids=[rep.get(i,i) for i in ids];assert len(ids)==len(set(ids))==66
(p/'priority-new-final-ids.json').write_text(json.dumps(ids,indent=2)+'\n')
corrections={
'R0146':('RETAIN_CORE_CANDIDATE','Módulo de reconciliação de alergias com cinco mecanismos, sugestões ligadas às fontes e avaliação. Recuperado do falso negativo E5 da regra lexical.'),
'R0200':('RETAIN_UNCERTAIN','Reconciliação de alergias entre quatro zonas EHR; verificar no texto integral se há avaliação computacional C2, além da análise de prevalência.'),
'R0115':('RETAIN_CORE_CANDIDATE','Reconciliação semi-automática de medicação com visualização e CDSS ABiMed; comparador não-LLM elegível. Falso negativo lexical corrigido.'),
'R0164':('RETAIN_CORE_CANDIDATE','Avalia atribuição de intervalos temporais usando texto e tabelas. Comparador direto de complementaridade e precisão cronológica.'),
'R0910':('RETAIN_CORE_CANDIDATE','Avalia extração de timelines de terapêutica sistémica de notas EHR em dois conjuntos; medicação e temporalidade em C1.'),
'R0098':('RETAIN_CORE_CANDIDATE','SAFE-AI deteta erros de medicação em notas com regras/ontologia e avaliação; relacionar com INV004-SAFE, não excluir por falta do termo exato.'),
'R0127':('RETAIN_UNCERTAIN','Extração de timelines de relatos de caso PubMed, com avaliação temporal. Confirmar fronteira entre corpus de histórias de doentes e literatura clínica C1.'),
'R0884':('RETAIN_UNCERTAIN','Extrai medições de creatinina com data de notas longitudinais; confirmar se avaliação temporal vai além de extração isolada.'),
'R1292':('RETAIN_UNCERTAIN','Anotação de estado de habitação que muda no tempo; verificar se existe avaliação de raciocínio temporal ou apenas rotulagem isolada.'),
'R0367':('RETAIN_UNCERTAIN','Extrai eventos adversos com datas, gravidade e intervenções em notas CAR-T; confirmar avaliação de timelines/segurança C1.'),
'R0568':('RETAIN_UNCERTAIN','Versão sobre eventos adversos CAR-T com datas; relacionar com R0367 antes de síntese e verificar avaliação temporal C1.'),
'R1617':('RETAIN_UNCERTAIN','Principal endpoint é previsão de cancro, mas gera sínteses e racional ligado a evidência; confirmar se C1/C2 têm avaliação própria.'),
'R0080':('PROPOSE_EXCLUDE','Estudo de adoção UTAUT entre profissionais, sem tarefa de consulta de registos; aplicar E4 antes de E5.'),
'R0096':('PROPOSE_EXCLUDE','Diagnóstico/previsão de Alzheimer com MRI e dados clínicos, sem tarefa C1; aplicar E4 antes de E5.'),
'R0171':('PROPOSE_EXCLUDE','Sistema de formação e reporte de complicações por residentes, sem método de consulta elegível; aplicar E4 antes de E5.'),
'R1299':('PROPOSE_EXCLUDE','Associação observacional entre uso de portal e adesão, sem tarefa computacional C1; aplicar E4 antes de E5.'),
}
for r in rows:
 rid=r['record_id'];r['audit_correction']=''
 if rid in corrections:
  d,why=corrections[rid];r['audit_correction']=r['assistant_decision']+' '+r['criterion']+' -> '+d;r.update(assistant_decision=d,criterion='E4' if d=='PROPOSE_EXCLUDE' else '',reason=why,audit_level='assistant_boundary_abstract_checked')
 # New priorities whose abstracts were inspected and satisfy/border C1-C2. Preserve uncertainty decisions.
 if rid in ids and not r['assistant_decision'].startswith('RETAIN'):r.update(assistant_decision='RETAIN_CORE_CANDIDATE',criterion='',reason='Título/resumo verificado pelo assistente e mantido para avaliação integral C1–C6.',audit_level='assistant_abstract_checked')
 r['worklist']='priority_150' if r['aliases'] or rid in ids else ('retained_overflow' if r['assistant_decision'].startswith('RETAIN') else 'exclusion_audit')
 # Fill only an explicitly stated bibliographic year from the existing source-linked note.
 if not r.get('year'):
  m=re.search(r'(?im)^- (?:\*\*)?Year(?:/publication| and publication| and venue)(?:\*\*)?:[^\n]*?((?:19|20)\d{2})',r.get('note_excerpt',''))
  if m:r['year']=m[1];r['year_provenance']='existing_source_linked_note'
 r['title']=re.sub('<[^>]+>','',html.unescape(html.unescape(r['title'])))
# Report versions: retain distinct identifiers/reports, link relationships, never call them independent studies.
def norm(s):return re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower())
links=[]
for i,r in enumerate(rows):
 for s in rows[i+1:]:
  rt,st=norm(r['title']),norm(s['title']);typ='';evidence=''
  if len(rt)>25 and rt==st:
   typ='possible_version_same_title';evidence='Exact normalized title; distinct identifiers; author/version check needed.'
  elif r.get('journal_doi') and r['journal_doi']==s.get('doi'):
   typ='preprint_links_journal_doi';evidence='arXiv metadata journal DOI; distinct report versions.'
  elif s.get('journal_doi') and s['journal_doi']==r.get('doi'):
   typ='preprint_links_journal_doi';evidence='arXiv metadata journal DOI; distinct report versions.'
  if typ:links.append({'record_a':r['record_id'],'record_b':s['record_id'],'relationship':typ,'evidence':evidence,'study_identity':'not independently adjudicated'})
# Explicit relationships supported by inspected abstracts and pre-existing notes; title variants are not exact duplicates.
for a,b,ev in [('R0258','R0102','Temporal summarization: matching task, datasets and temporal synthesis; confirm complete authors/version.'),('R1516','R0168','RxWhyQA title variant; same named dataset and counts in abstracts.'),('R1224','R1280','Clinical text summarization preprint/final title variant; existing P42 note.'),('R0098','R0020','SAFE-AI alternate title; same named method/medication-chart task.'),('R1563','R1692','HELIOT author version versus final; P47 note records differing experiments.'),('R0568','R0367','CAR-T adverse events: matching dataset size, products, model and evaluation in abstracts.')]:
 if not any({x['record_a'],x['record_b']}=={a,b} for x in links):links.append({'record_a':a,'record_b':b,'relationship':'possible_version_supported_by_abstract','evidence':ev,'study_identity':'confirm final report and shared cohort before synthesis'})
for r in rows:r['related_reports']=sorted(set(x['record_b'] if x['record_a']==r['record_id'] else x['record_a'] for x in links if r['record_id'] in [x['record_a'],x['record_b']]))
(p/'screened-final.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n');(p/'report-version-links.json').write_text(json.dumps(links,ensure_ascii=False,indent=2)+'\n')
print('decisions',collections.Counter(r['assistant_decision'] for r in rows));print('worklists',collections.Counter(r['worklist'] for r in rows));print('version links',len(links))
