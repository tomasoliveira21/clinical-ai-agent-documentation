// Local microphone capture in complete12-second containers; no cloud speech service.
(()=>{
const $=id=>document.getElementById(id),esc=v=>String(v??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
let config=null,view=null,recording=false,stream=null,recorder=null,timer=null,startedAt=0,queue=Promise.resolve(),pending=0,working=false,dirty=false,factsDirty=false,preview=null,approval=null;
const say=s=>$('audio-status').textContent=s;
const betaWorkspace=document.body.classList.contains('beta-workspace');
const writtenDialogue=$('written-dialogue');
let acceptedDialogue='', writtenSelection=[0,0];

function writtenPrefix(line){
 const match=/^[ \t]*(m[ée]dico|utente|m|u)(?:[ \t]*:[ \t]*|[ \t]+|$)/i.exec(line);
 if(!match)return null;
 return {original:match[0],label:match[1].toLowerCase().startsWith('m')?'Médico: ':'Utente: '};
}

function normalizeWrittenDialogue(value, caret){
 const lines=value.split('\n');
 let offset=0, nextCaret=caret;
 for(let i=0;i<lines.length;i++){
  const line=lines[i];
  if(line.trim()){
   const prefix=writtenPrefix(line);
   if(!prefix)return null;
   lines[i]=prefix.label+line.slice(prefix.original.length);
   if(caret>offset){
    nextCaret+=prefix.label.length-Math.min(caret-offset,prefix.original.length);
   }
  }
  offset+=line.length+1;
 }
 const text=lines.join('\n');
 return text.length<=writtenDialogue.maxLength?{text, caret:nextCaret}:null;
}

function writtenCanSubmit(){
 const turns=writtenDialogue.value.split('\n').filter(line=>line.trim());
 return turns.length>0&&turns.every(line=>/^(Médico|Utente): \S/.test(line));
}

function acceptWrittenInput(){
 const draft=normalizeWrittenDialogue(writtenDialogue.value,writtenDialogue.selectionStart);
 const feedback=$('written-feedback');
 if(draft){
  if(draft.text!==writtenDialogue.value){
   writtenDialogue.value=draft.text;
   writtenDialogue.setSelectionRange(draft.caret,draft.caret);
  }
  acceptedDialogue=draft.text;
  writtenSelection=[writtenDialogue.selectionStart,writtenDialogue.selectionEnd];
  feedback.textContent='';
 }else{
  writtenDialogue.value=acceptedDialogue;
  writtenDialogue.setSelectionRange(...writtenSelection);
  feedback.textContent='Começa cada fala com M para Médico ou U para Utente e respeita o limite de caracteres.';
 }
 controls();
}
function checkSession(response){
 if(response.status===401&&betaWorkspace)location.replace('/');
 return response;
}
function invalidate(){preview=null;approval=null;$('audio-review').hidden=true;$('audio-download').disabled=true;$('audio-confirm').checked=false;}
function controls(){
 $('audio-start').disabled=recording||working||!config?.ready;
 $('audio-stop').disabled=!recording;
 if(betaWorkspace)$('audio-workspace').dataset.recording=String(recording);
 const patientSelect=$('beta-patient-select');
 if(patientSelect)patientSelect.disabled=recording||working||pending>0;
 const processing=recording||working||pending>0;
 for(const id of ['audio-new','audio-example','audio-save','audio-analyze','audio-finish','audio-apply-facts','audio-add-fact'])$(id).disabled=processing||!config?.filter_ready;
 $('audio-file').disabled=processing||!config?.ready;
 $('written-consultation').hidden=!config?.written_consultation;
 $('written-dialogue').disabled=processing;
 $('written-submit').disabled=processing||!config?.filter_ready||!writtenCanSubmit();
 $('audio-example').hidden=workspacePatient!=='V01';
 $('audio-save').disabled||= !dirty;
 $('audio-apply-facts').disabled||=!factsDirty&&!view?.analysis?.clinical_filter?.rejected?.length;
 $('audio-analyze').disabled||= !view?.segments?.length;
 $('audio-finish').disabled||= !view?.analysis||dirty||factsDirty;
 $('audio-graph').hidden=!config?.tracking_rdf;
 $('audio-graph').disabled=processing||!view?.analysis||dirty||factsDirty;
 $('audio-approve').disabled=working||recording||pending>0||!preview||!$('audio-confirm').checked;
 $('audio-download').disabled=working||recording||pending>0||!approval||!$('audio-confirm').checked;
 document.querySelectorAll('#audio-segments textarea,#audio-segments select,#audio-segments button,#audio-facts input,#audio-facts select,#audio-facts button').forEach(e=>e.disabled=recording||working||pending>0);
}
async function post(path,data){const response=await fetch('/api/audio/'+path,{method:'POST',headers:{...patientHeaders,'Content-Type':'application/json'},body:JSON.stringify(data??{})});const result=await checkSession(response).json();if(!response.ok)throw Error(result.error||'Não foi possível completar o pedido.');return result;}
async function run(task){if(working)return;working=true;controls();try{await task()}catch(e){say(e.message)}finally{working=false;controls()}}
const roleOptions=s=>[['por identificar','Por confirmar'],['médico','Médico'],['doente','Utente']]
  .map(([value,label])=>`<option value="${value}"${s===value?' selected':''}>${label}</option>`).join('');
function factHTML(f,i){return `<article class="audio-fact" data-index="${i}"><strong>${esc(f.segment_id)} · ${esc(f.speaker)}</strong><label>Segmento de origem<select data-field="segment_id">${view.segments.map(s=>`<option value="${s.id}"${s.id===f.segment_id?' selected':''}>${esc(s.id)} · ${esc(s.speaker)}</option>`).join('')}</select></label><label>Citação exata de suporte<input data-field="quote" value="${esc(f.quote)}"></label><label>Secção do relatório<select data-field="section">${[['motivo','Motivo'],['sintomas','Sintomas'],['antecedentes','Antecedentes'],['medicacao','Medicação'],['alergias','Alergias'],['avaliacao','Avaliação do médico'],['plano','Plano do médico'],['seguimento','Acompanhamento'],['outro_clinico','Outra informação clínica']].map(([k,v])=>`<option value="${k}"${f.section===k?' selected':''}>${v}</option>`).join('')}</select></label><label>Texto clínico para revisão<input data-field="clinical_text" value="${esc(f.clinical_text)}"></label><label>Conceito SNOMED CT<select data-field="concept_id"><option value="">Sem código neste subconjunto</option>${config.terminology.concepts.map(c=>`<option value="${c.code}"${f.concept_id===c.code?' selected':''}>${esc(c.label_pt)} · ${c.code}</option>`).join('')}</select></label><label>Contexto<select data-field="assertion">${[['present','Presente'],['absent','Negado'],['uncertain','Incerto'],['past','Passado'],['future','Hipotético/futuro'],['family','Familiar']].map(([k,v])=>`<option value="${k}"${k===f.assertion?' selected':''}>${v}</option>`).join('')}</select></label><label>Medicamento citado<input data-field="medication" value="${esc(f.medication)}"></label><label>Estado do medicamento<select data-field="medication_state"><option value="">Não se aplica</option>${[['current','Toma relatada como atual'],['not_current','Já não toma'],['unknown','Por confirmar'],['proposed','Proposto pelo médico'],['withdrawn','Proposta retirada pelo médico'],['prescribed','Prescrição registada pelo médico']].map(([k,v])=>`<option value="${k}"${f.medication_state===k?' selected':''}>${v}</option>`).join('')}</select></label><label>Substância citada<input data-field="allergen" value="${esc(f.allergen)}"></label><label>Estado da alergia<select data-field="allergy_state"><option value="">Não se aplica</option>${[['reported','Referida'],['refuted','Negada para esta substância'],['unknown','Por esclarecer']].map(([k,v])=>`<option value="${k}"${f.allergy_state===k?' selected':''}>${v}</option>`).join('')}</select></label><button type="button" data-remove="${i}">Retirar esta extração</button></article>`;}
function speakerLabel(segment){
 if(segment.speaker==='médico')return 'Médico';
 if(segment.speaker==='doente')return 'Utente';
 return segment.voice_id?'Interveniente por confirmar · '+segment.voice_id:'Interveniente por confirmar';
}
function render(v){view=v;dirty=false;factsDirty=false;
 $('audio-segments').innerHTML=v.segments.length?v.segments.map(s=>`<div class="audio-segment" data-id="${esc(s.id)}"><strong>${esc(s.id)} · ${esc(speakerLabel(s))}</strong><details class="audio-speaker-review"><summary>Rever interveniente</summary><label>Interveniente<select aria-label="Interveniente ${esc(s.id)}">${roleOptions(s.speaker)}</select></label></details><textarea aria-label="Transcrição ${esc(s.id)}" rows="2">${esc(s.text)}</textarea><button type="button" data-split="${esc(s.id)}">Separar duas falas no cursor</button><details><summary>Transcrição original do segmento</summary><p>${esc(s.original_text)}</p></details></div>`).join(''):'<p>A transcrição aparecerá aqui. Pode corrigir palavras e indicar quem falou.</p>';
 $('audio-revisions-list').innerHTML=v.segments.map(s=>`<p><strong>${esc(s.id)} · revisão ${s.revision}</strong><br>Original: ${esc(s.original_text)}<br>Atual (${esc(s.speaker)}): ${esc(s.text)}${(s.previous_revisions||[]).map(r=>`<br>Revisão anterior (${esc(r.speaker)}): ${esc(r.text)}`).join('')}</p>`).join('')||'<p>Sem transcrição nesta sessão.</p>';
 const a=v.analysis;
 $('audio-filter').hidden=!a;
 if(a){
  $('audio-inference').textContent=`Análise local: ${(a.model_metadata.inference_ms/1000).toFixed(1)}s · ${a.clinical_filter.clinical.length} elementos clínicos · ${a.clinical_filter.irrelevant.length} trechos informais identificados.`;
  $('audio-facts').innerHTML=a.clinical_filter.clinical.map(factHTML).join('')||'<p>O modelo não extraiu informação clínica. Reveja a transcrição e acrescente o que falta antes de concluir.</p>';
  $('audio-ignored').innerHTML=a.clinical_filter.irrelevant.map(x=>`<p><strong>${esc(x.segment_id)}</strong>: ${esc(x.quote)}</p>`).join('')||'<p>Nenhum trecho foi marcado como informal.</p>';
  const unrecognized=[...a.tracking.medication,...a.tracking.allergies].filter(r=>r.name_unrecognized).map(r=>r.name);
  $('audio-warnings').textContent=[...(a.clinical_filter.rejected||[]),...(unrecognized.length?['Nome não reconhecido, possível erro de transcrição: '+unrecognized.join(', ')]:[]),...(a.pending_roles.length?['Reveja os intervenientes por confirmar nos segmentos clínicos: '+a.pending_roles.join(', ')]:[])].join(' · ');
  $('audio-tracking').innerHTML=renderTracking(a)+`<details><summary>Alterações nesta consulta</summary>${renderChanges(a.transitions)}</details>`;
 }
 if(betaWorkspace)window.dispatchEvent(new CustomEvent('clinical:audio-state',{detail:v}));
 controls();
}
window.addEventListener('clinical:patient-change',event=>{
 if(recording||working||pending>0){
  event.preventDefault();
  return;
 }
 if((dirty||factsDirty||$('written-dialogue').value.trim())&&!window.confirm('Há alterações por guardar nesta consulta. Mudar de utente?'))event.preventDefault();
});
async function reset(){invalidate();render(await post('reset',{}));say('Nova consulta sintética pronta. Grave, carregue áudio ou escreva a conversa.');}
function segmentEdits(){return [...document.querySelectorAll('#audio-segments .audio-segment')].map(e=>({id:e.dataset.id,speaker:e.querySelector('select').value,text:e.querySelector('textarea').value}));}
async function save(){if(dirty){render(await post('edit',{segments:segmentEdits()}));invalidate()}}
async function analyze(){await save();say('O modelo local está a separar a informação clínica e a preparar os conceitos. Uma consulta longa pode demorar vários minutos…');invalidate();render(await post('analyze',{}));say('Análise concluída. Reveja os intervenientes, as extrações e as negações.');}
async function sendBlob(blob){
 if(!blob.size)return;if(blob.size>config.max_audio_bytes)throw Error(`O ficheiro excede ${Math.round(config.max_audio_bytes/1024/1024)} MB.`);
 const result=await fetch('/api/audio/chunk',{method:'POST',headers:{...patientHeaders,'Content-Type':blob.type||'application/octet-stream','X-Chunk-Id':crypto.randomUUID()},body:blob});const data=await checkSession(result).json();if(!result.ok)throw Error(data.error||'Não foi possível transcrever.');render(data);invalidate();
 if(data.segments.length){say('Transcrição recebida. A filtrar localmente; uma consulta longa pode demorar vários minutos…');render(await post('analyze',{}));}
}
function enqueue(blob){pending++;controls();say(`A transcrever e analisar localmente · ${pending} bloco(s) em fila…`);
 let failed=false;queue=queue.then(()=>sendBlob(blob)).catch(e=>{failed=true;say(e.message)}).finally(()=>{pending--;controls();if(!pending&&!failed)say(recording?'A ouvir. A transcrição é atualizada por blocos.':'Áudio processado. Confirme quem falou e reveja as extrações.');});
}
function recordBlock(){
 const type=['audio/webm;codecs=opus','audio/mp4','audio/webm'].find(t=>MediaRecorder.isTypeSupported(t));const chunks=[];
 recorder=new MediaRecorder(stream,type?{mimeType:type}:{});recorder.ondataavailable=e=>{if(e.data.size)chunks.push(e.data)};
 recorder.onstop=()=>{enqueue(new Blob(chunks,{type:recorder.mimeType}));if(recording)recordBlock();else{stream.getTracks().forEach(t=>t.stop());stream=null;controls();}};
 recorder.start();timer=setTimeout(()=>{if(recording&&Date.now()-startedAt>=config.max_audio_seconds*1000){recording=false;say(`Limite de ${config.max_audio_seconds/60} minutos atingido. A processar os blocos gravados.`);}if(recorder.state==='recording')recorder.stop()},config.recording_block_seconds*1000);
}
$('audio-start').onclick=()=>run(async()=>{
 if(!navigator.mediaDevices?.getUserMedia||!window.MediaRecorder)throw Error('Este navegador não suporta gravação. Pode carregar um ficheiro de áudio.');
 if(dirty)await save();if(!view)await reset();invalidate();stream=await navigator.mediaDevices.getUserMedia({audio:{echoCancellation:true,noiseSuppression:true}});recording=true;startedAt=Date.now();recordBlock();say('A gravar neste computador. Clique em Parar quando terminar.');
});
$('audio-stop').onclick=()=>{recording=false;clearTimeout(timer);if(recorder?.state==='recording')recorder.stop();controls();say('Captação terminada. A processar os blocos em fila…')};
$('audio-new').onclick=()=>run(reset);
$('audio-file').onchange=()=>run(async()=>{const f=$('audio-file').files[0];if(!f)return;if(!view)await reset();await save();say('A transcrever o ficheiro localmente. Uma consulta longa pode demorar alguns minutos…');await sendBlob(f);say('Transcrição e análise recebidas. Reveja os intervenientes e o texto.');$('audio-file').value=''});
$('audio-example').onclick=()=>run(async()=>{await reset();const x=await(await fetch('/api/audio/example')).json();render(await post('text',{segments:x.segments}));await analyze()});
writtenDialogue.addEventListener('beforeinput',event=>{
 if(event.isComposing)return;
 const {value,selectionStart,selectionEnd}=writtenDialogue;
 if(value===acceptedDialogue)writtenSelection=[selectionStart,selectionEnd];
 if(event.inputType!=='deleteContentBackward'||selectionStart!==selectionEnd)return;
 const start=selectionStart===0?0:value.lastIndexOf('\n',selectionStart-1)+1;
 const end=value.indexOf('\n',selectionStart);
 const line=value.slice(start,end===-1?value.length:end);
 const prefix=writtenPrefix(line);
 if(selectionStart===start&&start>0&&prefix){
  event.preventDefault();
 }else if(prefix&&line===prefix.label&&selectionStart===start+line.length){
  event.preventDefault();
  writtenDialogue.setRangeText('',start,selectionStart,'start');
  acceptWrittenInput();
 }
});
writtenDialogue.addEventListener('input',event=>{if(!event.isComposing)acceptWrittenInput();});
writtenDialogue.addEventListener('compositionend',acceptWrittenInput);
$('written-form').onsubmit=event=>{
 event.preventDefault();
 if(!writtenCanSubmit())return;
 run(async()=>{
  const text=writtenDialogue.value.trim();
  if(view?.segments.length){
   say('Clique em «Nova consulta» para iniciar outra conversa e enviar este texto.');
   return;
  }
  if(!view)await reset();
  render(await post('written',{text}));
  writtenDialogue.value='';
  acceptWrittenInput();
  $('written-consultation').open=false;
  await analyze();
 });
};
$('audio-save').onclick=()=>run(save);$('audio-analyze').onclick=()=>run(analyze);
$('audio-segments').addEventListener('click',e=>{const b=e.target.closest('[data-split]');if(!b)return;const textarea=b.closest('.audio-segment').querySelector('textarea'),position=textarea.selectionStart,id=b.dataset.split;run(async()=>{await save();render(await post('split',{segment_id:id,position}));invalidate();say('Falas separadas. Identifique quem falou em cada uma e volte a analisar.');});});
$('audio-segments').addEventListener('input',()=>{dirty=true;invalidate();controls()});$('audio-segments').addEventListener('change',()=>{dirty=true;invalidate();controls()});
$('audio-facts').addEventListener('input',()=>{factsDirty=true;invalidate();controls()});
$('audio-facts').addEventListener('click',event=>{const b=event.target.closest('[data-remove]');if(b){b.closest('.audio-fact').remove();factsDirty=true;invalidate();controls()}});
$('audio-add-fact').onclick=()=>{if(!view?.analysis)return;const s=view.segments[0],f={segment_id:s.id,quote:s.text,speaker:s.speaker,section:'outro_clinico',clinical_text:s.text,concept_id:null,assertion:'uncertain',medication:null,medication_state:null},i=view.analysis.clinical_filter.clinical.push(f)-1;$('audio-facts').insertAdjacentHTML('beforeend',factHTML(f,i));factsDirty=true;invalidate();controls();say('Selecione o segmento, copie uma citação exata e indique o contexto antes de guardar.');};
$('audio-apply-facts').onclick=()=>run(async()=>{
 const clinical=[...document.querySelectorAll('#audio-facts .audio-fact')].map(e=>{const f={...view.analysis.clinical_filter.clinical[Number(e.dataset.index)]};e.querySelectorAll('[data-field]').forEach(x=>f[x.dataset.field]=x.value||null);return f});
 render(await post('revise',{clinical}));invalidate();say('Correções guardadas. Pode preparar o relatório desta versão.');
});
$('audio-graph').onclick=()=>run(async()=>{
 const response=await fetch('/api/audio/graph',{method:'POST',headers:{...patientHeaders,'Content-Type':'application/json'},body:'{}'});
 if(!checkSession(response).ok)throw Error((await response.json()).error);
 const url=URL.createObjectURL(await response.blob());
 const link=document.createElement('a');
 link.href=url;
 link.download='estado-consulta.ttl';
 link.click();
 setTimeout(()=>URL.revokeObjectURL(url),1000);
});
$('audio-finish').onclick=()=>run(async()=>{
 await save();preview=await post('finish',{});approval=null;$('audio-confirm').checked=false;
 $('audio-report').innerHTML=preview.sections.map(s=>`<dt>${esc(s.title)}</dt><dd>${esc(s.text).replace(/\n/g,'<br>')}</dd>`).join('');$('audio-review').hidden=false;say('Reveja o relatório clínico e os conceitos antes de aprovar.');$('audio-review').scrollIntoView({block:'start'});
});
$('audio-confirm').onchange=controls;
$('audio-comment').oninput=()=>{approval=null;$('audio-confirm').checked=false;controls()};
$('audio-approve').onclick=()=>run(async()=>{approval=await post('approve',{review_token:preview.review_token,note:$('audio-comment').value,confirmed:$('audio-confirm').checked});if(approval.historical_context){
 window.dispatchEvent(new CustomEvent('clinical:history-state',{detail:approval.historical_context}));
 say('Consulta revista guardada no histórico do utente.');
 }else say('Versão aprovada em simulação. Pode descarregar o relatório.');});
$('audio-download').onclick=()=>run(async()=>{const r=await fetch('/api/audio/export',{method:'POST',headers:{...patientHeaders,'Content-Type':'application/json'},body:JSON.stringify({approval_id:approval.approval_id})});if(!checkSession(r).ok)throw Error((await r.json()).error);const url=URL.createObjectURL(await r.blob()),a=document.createElement('a');a.href=url;a.download='consulta-audio-fhir-r4.json';a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);say('Documento HL7 FHIR R4 descarregado.');});
document.addEventListener('click',e=>{const link=e.target.closest('.rail a,.mobile-nav a');if(!link||$('audio-workspace').hidden)return;const targets={'#workspace':'audio-workspace','#support':'audio-sources','#audit-card':'audio-revisions','#about':'audio-help'},id=targets[link.hash];if(!id)return;e.preventDefault();e.stopImmediatePropagation();const target=$(id);if(target.tagName==='DETAILS')target.open=true;target.scrollIntoView({block:'start'});document.querySelectorAll('.rail-link').forEach(a=>a.classList.toggle('active',a.hash===link.hash));},true);
$('mode-audio').onclick=()=>{$('audio-workspace').hidden=false;$('replay-mode').hidden=true;$('mode-audio').setAttribute('aria-pressed','true');$('mode-replay').setAttribute('aria-pressed','false')};
$('mode-replay').onclick=()=>{if(recording)$('audio-stop').click();$('audio-workspace').hidden=true;$('replay-mode').hidden=false;if(typeof lastState!=='undefined'&&!lastState&&window.startReplay)window.startReplay();$('mode-audio').setAttribute('aria-pressed','false');$('mode-replay').setAttribute('aria-pressed','true')};
(async()=>{
 try{
  const [response,saved]=await Promise.all([fetch('/api/audio/config'),workspaceReady]);
  config=await checkSession(response).json();
  if(!response.ok)return;
  $('audio-models').textContent=config.ready
    ? config.transcriber+' + '+config.filter+(config.rag_hybrid_ready?' · RAG híbrido local':' · pesquisa por menções')
    : config.detail;
  if(saved?.audio){
   render(saved.audio);
   say('Consulta retomada. As falas e a análise disponíveis foram recuperadas.');
  }
  controls();
 }catch(e){say('Não foi possível verificar os modelos locais. Reinicie com setup-local.sh.')}
})();
})();
