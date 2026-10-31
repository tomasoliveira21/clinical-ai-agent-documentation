import fs from 'node:fs/promises';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {Workbook, SpreadsheetFile} from '@oai/artifact-tool';

const dir=path.dirname(fileURLToPath(import.meta.url));
const data=JSON.parse(await fs.readFile(path.join(dir,'workbook-data.json'),'utf8'));
const wb=Workbook.create();
const specs=[['Rever 150',data.priority,'Revisão prioritária','ReviewPriority'],['Outros retidos',data.overflow,'Outros candidatos retidos','RetainedOther'],['Exclusões propostas',data.exclusions,'Propostas de exclusão para auditoria','ExclusionProposals']];
const headers=['ID','Código repo','Ano','Título','Tema','Proposta assistente','Decisão estudante','Motivo exclusão','Notas estudante','Justificação assistente','Fontes','DOI','Ligação à fonte','Relatórios relacionados','Tipo publicação','Preprint','Leitura comunicada','Texto integral'];
const widths=[12,24,9,82,31,28,24,21,55,105,33,55,100,35,40,13,66,26];
const letters='ABCDEFGHIJKLMNOPQR'.split('');
for(const [name,records,title,tableName] of specs){
 const s=wb.worksheets.add(name);s.showGridLines=false;
 s.getRange('A2').values=[[title]];s.getRange('A2').format.font={name:'Arial',size:15,bold:true,color:'#172B4D'};
 s.getRange('A4').values=[['Referências']];s.getRange('B4').formulas=[[`=COUNTA(A8:A${records.length+7})`]];
 s.getRange('D4').values=[['Do repositório']];s.getRange('E4').formulas=[[`=COUNTA(B8:B${records.length+7})`]];
 s.getRange('G4').values=[['Decisões dadas']];s.getRange('H4').formulas=[[`=COUNTA(G8:G${records.length+7})`]];
 s.getRange('J4').values=[['Data da pesquisa: 31/10/2026. Elegibilidade final por confirmar.']];
 s.getRange('A5').values=[['Preencher as colunas G–I e R. A proposta do assistente não é uma decisão do estudante.']];
 s.getRange('A5').format.font={name:'Arial',size:10,italic:true,color:'#526378'};
 s.getRange('A7:R7').values=[headers];
 const values=records.map(r=>[r.record_id,r.aliases.join(', ')||null,r.year?Number(r.year):null,r.title,r.theme,data.roles[r.assistant_decision],null,null,null,r.reason,r.sources.join(', '),r.doi||null,r.url,r.related_reports.join(', ')||null,r.types.join(', ')||null,r.is_preprint?'Sim':'Não',r.personal_reading_prior||null,null]);
 s.getRange(`A8:R${records.length+7}`).values=values;
 s.getRange(`A4:R${records.length+7}`).format.font={name:'Arial',size:10,color:'#243247'};
 s.getRange(`A7:R${records.length+7}`).format.wrapText=true;
 s.getRange(`A7:R${records.length+7}`).format.verticalAlignment='top';
 for(let j=0;j<widths.length;j++)s.getRange(`${letters[j]}4:${letters[j]}${records.length+7}`).format.columnWidth=widths[j];
 s.getRange('A7:R7').format={fill:'#253D63',font:{name:'Arial',size:10,bold:true,color:'#FFFFFF'},rowHeight:33,wrapText:true,horizontalAlignment:'center',verticalAlignment:'center'};
 s.getRange(`C8:C${records.length+7}`).setNumberFormat('0');
 s.getRange(`G8:I${records.length+7}`).format.fill='#FFF5D7';s.getRange(`R8:R${records.length+7}`).format.fill='#FFF5D7';
 s.getRange(`G8:G${records.length+7}`).dataValidation={rule:{type:'list',values:['Incluir','Excluir','Contexto','Incerto']}};
 s.getRange(`H8:H${records.length+7}`).dataValidation={rule:{type:'list',values:['E1','E2','E3','E4','E5','E6']}};
 s.getRange(`R8:R${records.length+7}`).dataValidation={rule:{type:'list',values:['Por obter','Obtido','Não recuperado','Avaliado']}};
 s.getRange(`G8:G${records.length+7}`).conditionalFormats.add('containsText',{text:'Excluir',format:{fill:'#FCE4E5',font:{color:'#9E2330'}}});
 s.getRange(`G8:G${records.length+7}`).conditionalFormats.add('containsText',{text:'Incluir',format:{fill:'#E4F2E8',font:{color:'#23613A'}}});
 for(let i=0;i<values.length;i++){
  const nLines=Math.max(...values[i].map((v,j)=>Math.ceil(String(v??'').length/(widths[j]*1.15))));
  s.getRange(`A${i+8}:R${i+8}`).format.rowHeight=Math.max(48,nLines*13+13);
 }
 s.tables.add(`A7:R${records.length+7}`,true,tableName);
 s.freezePanes.freezeRows(7);s.freezePanes.freezeColumns(2);
}
const main=wb.worksheets.getItem('Rever 150');
main.tabColor='#253D63';
// Verify the only input-dependent metric, then restore the user's blank fields.
main.getRange('G8').values=[['Contexto']];wb.recalculate();
if(main.getRange('H4').values[0][0]!==1)throw new Error('Human decision counter did not update');
main.getRange('G8').values=[[null]];wb.recalculate();
if(main.getRange('H4').values[0][0]!==0)throw new Error('Human decision counter did not reset');
if(main.getRange('B4').values[0][0]!==150||main.getRange('E4').values[0][0]!==84)throw new Error('Main counts mismatch');
console.log((await wb.inspect({kind:'table',range:"'Rever 150'!A4:J4",include:'values,formulas',tableMaxRows:1,tableMaxCols:10,maxChars:1600})).ndjson);
console.log((await wb.inspect({kind:'match',searchTerm:'#REF!|#DIV/0!|#VALUE!|#NAME\\?|#N/A|#NUM!|#NULL!',options:{useRegex:true,maxResults:10},summary:'Formula errors',maxChars:1000})).ndjson);
for(const [name] of specs){
 const img=await wb.render({sheetName:name,range:'A1:I11',scale:1.5,format:'png'});
 await fs.writeFile(path.join(dir,`preview-${name==='Rever 150'?'priority':name==='Outros retidos'?'overflow':'exclusions'}.png`),new Uint8Array(await img.arrayBuffer()));
}
const outDir=path.join(dir,'outputs','prisma-2026-10-31');await fs.mkdir(outDir,{recursive:true});
await (await SpreadsheetFile.exportXlsx(wb)).save(path.join(outDir,'revisao-literatura-150.xlsx'));
console.log('Workbook exported and checked: 150 priorities, 84 existing references, blank student decisions.');
