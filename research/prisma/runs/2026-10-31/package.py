from pathlib import Path
import json,csv,re,collections,datetime,hashlib,html,gzip,xml.etree.ElementTree as ET
p=Path(__file__).parent;rows=json.loads((p/'screened-final.json').read_text());by={r['record_id']:r for r in rows};ids=json.loads((p/'priority-new-final-ids.json').read_text());ids=[('R0539' if i=='R0115' else i) for i in ids]
known={x['alias']:x for x in json.loads((p/'known-enriched.json').read_text())};enrich=json.loads((p/'citation-enrichment.json').read_text())
for r in rows:
 rid=r['record_id']
 if rid=='R0539':r.update(assistant_decision='RETAIN_CORE_CANDIDATE',criterion='',reason='Resumo integral verificado: avalia LLM-as-a-Judge em sínteses reais multi-documento EHR contra PDSQI-9 e avaliação humana. Falso negativo da triagem lexical corrigido.',audit_level='assistant_boundary_abstract_checked',audit_correction='PROPOSE_EXCLUDE E4 -> RETAIN_CORE_CANDIDATE')
 if rid=='R0002':r.update(assistant_decision='RETAIN_UNCERTAIN',criterion='',reason='Resumo verificado: RAG temporal em 58 trajetórias de doentes, com avaliação de planos. Confirmar se avalia a revisão de registos C1 ou apenas recomendação terapêutica.',audit_level='assistant_boundary_abstract_checked')
 if rid=='R0001':r.update(assistant_decision='RETAIN_CORE_CANDIDATE',criterion='',reason='Resumo verificado: deteção de eventos adversos em episódios individuais com triggers e LLM, referência por farmacêuticos; candidato de segurança sobre EHR.',audit_level='assistant_boundary_abstract_checked')
 if rid=='R0004':r.update(assistant_decision='RETAIN_CORE_CANDIDATE',criterion='',reason='Resumo verificado: extrai medicação atual e mudanças propostas, com avaliação. Relacionar com o preprint GLLaucoMed já existente.',audit_level='assistant_boundary_abstract_checked')
 if rid=='R0115':r.update(assistant_decision='RETAIN_UNCERTAIN',criterion='',reason='Descreve reconciliação semi-automática e ontologia, mas o resumo diz que a avaliação clínica ainda não ocorreu; confirmar avaliação técnica C2 no relatório.',audit_level='assistant_abstract_checked')
 if 'P09' in r['aliases']:r['url']=known['P09']['accessed_url']
 if 'P48' in r['aliases'] and r.get('doi'):r['url']='https://doi.org/'+r['doi']
 r['worklist']='priority_150' if r['aliases'] or rid in ids else ('retained_overflow' if r['assistant_decision'].startswith('RETAIN') else 'exclusion_audit')
 m=enrich.get(rid,{})
 if m.get('accepted_for_metadata'):
  if m.get('source_url'):r['url']=m['source_url']
  if not r.get('authors') or 'Official publication page' in m.get('source',''):r['authors']=m['authors'];r['authors_provenance']=m.get('source','Crossref exact DOI and title checked')
  if not r.get('year'):r['year']=m['year'];r['year_provenance']='Crossref exact DOI and title checked'
 for alias in r['aliases']:
  ar=known[alias].get('lookup_arxiv',{})
  if ar.get('authors') and not r.get('authors'):r['authors']=ar['authors'];r['authors_provenance']='arXiv targeted identifier lookup'
 if not r.get('year'):
  note=r.get('note_excerpt','');m=re.search(r'\((20\d{2}|19\d{2})\)\.\s*\*',note)
  if m:r['year']=m[1];r['year_provenance']='existing_source_linked_note'
 if not r.get('authors') and r.get('note_excerpt'):
  m=re.search(r'(?i)Identifier and full reference:\s*(?:P\d+|S\d+)\.\s*(.*?)\s*\((?:19|20)\d{2}\)',r['note_excerpt'])
  if m:r['authors']=[m[1].strip()];r['authors_provenance']='source-linked note; author group retained as literal (not parsed into separate people)'
 t=r['title'].lower()
 if re.search(r'medication|drug|allerg|anaphyla|prescrib|deprescrib',t):theme='Medicação e alergias'
 elif re.search(r'temporal|longitudinal|timeline|patient journe|time-aware',t):theme='Temporalidade e longitudinalidade'
 elif re.search(r'fhir|sql|sparql|knowledge graph|tabular|structured quer|semantic pars',t):theme='Consulta estruturada e semântica'
 elif re.search(r'synthe|portugu|generating.*note|note synthesis',t):theme='Dados sintéticos e língua'
 elif re.search(r'question|\bqa\b|retriev|rag|ground',t):theme='QA e recuperação de evidência'
 elif re.search(r'summar|fact|evaluat|ares|raste|context|abstain|middle',t):theme='Síntese e avaliação'
 else:theme='Métodos e enquadramento'
 r['theme']=theme;r['human_decision']='';r['human_exclusion_reason']='';r['human_notes']='';r['fulltext_human_status']='';r['personal_reading_prior']='Indicada pelo estudante em 17/10/2026; versão e alcance não especificados' if any(re.fullmatch(r'P\d{2}|S0[12]',a) for a in r['aliases']) else ''
 r['is_preprint']=bool('arxiv' in r['sources'] or any('preprint' in t.lower() for t in r.get('types',[])) or re.search(r'10\.(?:48550/arxiv|1101|64898)/?',r.get('doi','')))
 # Link list is per report, preserving version uncertainty.
 r['doi_verification']='source identifier retained'
 if any(a in ['P15','P58'] for a in r['aliases']):
  r['doi_candidate']=r.get('doi_candidate') or r.get('doi','');r['doi']='';r['doi_verification']='candidate returned HTTP 404 at doi.org and Crossref on 2026-10-31; use ACL URL'
 r['metadata_issues']='; '.join(x for x,yes in [('doi_candidate_unresolved',bool(r.get('doi_candidate'))),('missing_year',not r.get('year')),('missing_authors',not r.get('authors')),('missing_abstract',not r.get('abstract')),('preprint_or_indexed_preprint_version',r['is_preprint'])] if yes)
(p/'screened-final.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
role={'RETAIN_CORE_CANDIDATE':'Candidato ao núcleo','RETAIN_UNCERTAIN':'Elegibilidade incerta','BACKGROUND_PRESERVED':'Enquadramento preservado','PROPOSE_EXCLUDE':'Exclusão proposta'}
def alias_sort(r):
 a=r['aliases'][0] if r['aliases'] else ''
 return (0,int(a[1:])) if re.fullmatch('P[0-9]+',a) else ((1,a) if a.startswith('S0') else (2,a))
queue=sorted([r for r in rows if r['aliases']],key=alias_sort)+sorted([r for r in rows if r['record_id'] in ids],key=lambda r:(r['theme'],-r['priority_score'],r['record_id']))
assert len(queue)==150 and len(set(r['record_id'] for r in queue))==150
for i,r in enumerate(queue,1):r['review_order']=i
ret=sorted([r for r in rows if r['worklist']=='retained_overflow'],key=lambda r:(bool(r['related_reports']),r['theme'],-r['priority_score']))
ex=[r for r in rows if r['assistant_decision']=='PROPOSE_EXCLUDE'];background=[r for r in rows if r['assistant_decision']=='BACKGROUND_PRESERVED'];retained=[r for r in rows if r['assistant_decision'].startswith('RETAIN')]
fields=['record_id','review_order','aliases','year','title','authors','theme','assistant_decision','criterion','reason','audit_level','sources','doi','doi_candidate','doi_verification','pmid','url','types','is_preprint','related_reports','metadata_issues','human_decision','human_exclusion_reason','human_notes','fulltext_human_status','personal_reading_prior','abstract']
def writecsv(name,data,cols=fields):
 with (p/name).open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=cols,extrasaction='ignore');w.writeheader()
  for r in data:w.writerow({k:' | '.join(str(a) for a in r.get(k,[])) if isinstance(r.get(k),list) else r.get(k,'') for k in cols})
writecsv('revisao-150.csv',queue);writecsv('outros-retidos.csv',ret);writecsv('exclusoes-propostas.csv',ex);writecsv('registo-completo.csv',rows)
writecsv('dedup-crosswalk.csv',json.loads((p/'dedup-crosswalk.json').read_text()),['record_id','raw_index','source','source_id','alias','doi','pmid'])
links=json.loads((p/'report-version-links.json').read_text())
if not any({l['record_a'],l['record_b']}=={'R0004','R0053'} for l in links):
 links.append({'record_a':'R0004','record_b':'R0053','relationship':'possible_version_supported_by_abstract','evidence':'GLLaucoMed: same 1,250 subjects, medication fields, clinician split and five models; final/preprint title variant.','study_identity':'verify final versus preprint before synthesis'})
 for a,b in [('R0004','R0053'),('R0053','R0004')]:
  if b not in by[a]['related_reports']:by[a]['related_reports'].append(b)
(p/'report-version-links.json').write_text(json.dumps(links,ensure_ascii=False,indent=2)+'\n')
writecsv('versoes-relacionadas.csv',links,['record_a','record_b','relationship','evidence','study_identity'])
coverage=[];queries={x['alias']:x for x in json.loads((p/'known-lookup-queries.json').read_text())};look=json.loads((p/'known-lookup-records.json').read_text()); normdoi=lambda d:re.sub(r'^https?://(?:dx\.)?doi.org/','',(d or '').lower()).strip()
for r in queue:
 for a in r['aliases']:
  k=known[a];d=normdoi(k.get('preferred_report_doi') or k.get('verified_doi') or k.get('doi_candidate'));pm=k.get('core_pmid','');thematic=[s for s in r['sources'] if s!='repository'];matched=[x for x in look if (d and normdoi(x.get('doi'))==d) or (pm and (x.get('pmid') or (x.get('id') if x.get('source')=='MED' else ''))==pm)]
  ar=k.get('lookup_arxiv',{})
  coverage.append({'alias':a,'record_id':r['record_id'],'title':r['title'],'doi':r.get('doi',''),'thematic_sources':' | '.join(thematic),'thematic_hit':bool(thematic),'directed_query':queries[a]['query'],'directed_query_executed':True,'directed_metadata_recovered':bool(matched or ar),'citation_metadata_recovered':bool(enrich.get(r['record_id'],{}).get('accepted_for_metadata')),'current_primary_metadata_verified':bool(matched or ar or enrich.get(r['record_id'],{}).get('accepted_for_metadata')),'recovery_route':'thematic search' if thematic else ('targeted identifier lookup' if matched or ar else 'preserved source-linked repository reference; no indexed lookup match'),'in_priority_150':True,'note_path':k.get('note_path',''),'human_eligibility':''})
writecsv('cobertura-referencias-existentes.csv',coverage,list(coverage[0]))
sampleids=list(dict.fromkeys(json.loads((p/'exclusion-audit-sample-ids.json').read_text())+json.loads((p/'boundary-audit-ids.json').read_text())))
samplerows=[{**by[i],'final_decision':by[i]['assistant_decision']} for i in sampleids]
writecsv('auditoria-fronteiras.csv',samplerows,['record_id','title','assistant_decision','criterion','reason','audit_level','audit_correction','evidence_excerpt'])
# RIS/BibTeX: do not invent missing authors/dates. The complete source metadata is preserved separately.
def ris(rs):
 out=[]
 for r in rs:
  lines=['TY  - '+('UNPB' if r['is_preprint'] else ('CONF' if any(z in r.get('doi','') for z in ['10.18653/','10.52202/']) or any(z in r['url'] for z in ['proceedings.','papers.nips']) else 'JOUR')),'ID  - '+r['record_id'],'TI  - '+r['title']]
  for au in r.get('authors',[]):lines.append('AU  - '+au)
  if r.get('year'):lines.append('PY  - '+str(r['year']))
  if r.get('doi'):lines.append('DO  - '+r['doi'])
  if r.get('venue'):lines.append('T2  - '+r['venue'])
  lines+=['UR  - '+r['url'],'N1  - '+role[r['assistant_decision']]+'. '+r['reason'],'KW  - '+r['theme']]
  if r['aliases']:lines.append('N1  - Repository aliases: '+', '.join(r['aliases']))
  if r.get('abstract'):lines.append('AB  - '+' '.join(r['abstract'].split()))
  out.append('\n'.join(lines+['ER  - ','']))
 return '\n'.join(out)
(p/'referencias-150.ris').write_text(ris(queue))
def tex(s):
 for a,b in [('\\','\\textbackslash{}'),('{','\\{'),('}','\\}'),('&','\\&'),('%','\\%'),('_','\\_'),('#','\\#')]:s=s.replace(a,b)
 return s
bib=[]
for r in queue:
 vals={'title':r['title'],'year':str(r.get('year','')),'doi':r.get('doi',''),'url':r['url'],'note':role[r['assistant_decision']]+'; report identity '+r['record_id']}
 if r.get('authors'):vals['author']=' and '.join(r['authors'])
 if r.get('venue'):vals['journal']=r['venue']
 bib.append('@misc{'+r['record_id']+',\n'+',\n'.join('  '+k+' = {'+tex(v)+'}' for k,v in vals.items() if v)+'\n}')
(p/'referencias-150.bib').write_text('\n\n'.join(bib)+'\n')
counts={'search_date':'2026-10-31','completed_sources':{'PubMed':225,'EuropePMC':1389,'arXiv':159},'database_entries':1773,'repository_entries':84,'identified_entries_total':1857,'duplicate_entries_removed':146,'unique_reports_screened':1711,'assistant_exclusion_proposals':len(ex),'assistant_exclusion_reasons':dict(collections.Counter(r['criterion'] for r in ex)),'background_only_preserved':len(background),'retained_for_eligibility':len(retained),'priority_worklist':150,'priority_existing_references':84,'priority_original_PS_references':66,'priority_new_references':66,'priority_retained':sum(r['assistant_decision'].startswith('RETAIN') for r in queue),'priority_background':sum(r['assistant_decision']=='BACKGROUND_PRESERVED' for r in queue),'priority_proposed_exclusions_preserved':sum(r['assistant_decision']=='PROPOSE_EXCLUDE' for r in queue),'retained_outside_priority':len(ret),'known_thematic_hits':sum(c['thematic_hit'] for c in coverage),'known_directed_metadata_matches':sum(c['directed_metadata_recovered'] for c in coverage),'known_preserved_without_index_match':sum(not c['directed_metadata_recovered'] and not c['thematic_hit'] for c in coverage),'known_current_primary_metadata_verified':sum(c['current_primary_metadata_verified'] for c in coverage),'known_directed_queries_executed':84,'version_relationships':len(links),'human_screening_decisions_recorded':0,'fulltext_sought_this_run':None,'fulltext_not_retrieved_this_run':None,'fulltext_eligibility_exclusions':None,'final_included_studies':None,'OpenAlex_pilot':{'query_results_reported':18370,'partial_records_downloaded':200,'status':'incomplete; cursor pagination returned HTTP 401; broad default search was not adopted as a completed source; separate pilot evidence, excluded from the three-source review counts'},'status':'Identification and assisted title/abstract screening completed. Human eligibility and final study inclusion not performed.'}
assert counts['identified_entries_total']-counts['duplicate_entries_removed']==counts['unique_reports_screened']
assert len(ex)+len(background)+len(retained)==len(rows)
assert counts['priority_retained']+counts['retained_outside_priority']==counts['retained_for_eligibility']
(p/'counts.json').write_text(json.dumps(counts,ensure_ascii=False,indent=2)+'\n');(p/'revisao-150.json').write_text(json.dumps(queue,ensure_ascii=False,indent=2)+'\n')
(p/'workbook-data.json').write_text(json.dumps({'counts':counts,'priority':[{k:r.get(k) for k in ['record_id','aliases','year','title','theme','assistant_decision','reason','sources','doi','url','related_reports','types','is_preprint','personal_reading_prior']} for r in queue],'overflow':[{k:r.get(k) for k in ['record_id','aliases','year','title','theme','assistant_decision','reason','sources','doi','url','related_reports','types','is_preprint','personal_reading_prior']} for r in ret],'exclusions':[{k:r.get(k) for k in ['record_id','aliases','year','title','theme','assistant_decision','reason','sources','doi','url','related_reports','types','is_preprint','personal_reading_prior']} for r in ex if r['worklist']!='priority_150'],'roles':role},ensure_ascii=False)+'\n')
print(json.dumps(counts,ensure_ascii=False,indent=2));print('priority metadata gaps',[(r['record_id'],r['aliases'],r.get('year',''),not bool(r.get('authors'))) for r in queue if not r.get('year') or not r.get('authors')])

writecsv('revisao-150.csv',queue);writecsv('outros-retidos.csv',ret);writecsv('registo-completo.csv',rows)
(p/'screened-final.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
