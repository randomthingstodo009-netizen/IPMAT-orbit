#!/usr/bin/env node
/*
 * Convert the public 2IIM-derived CAT question archive into Orbit's native
 * previous-year mock bank. The source JSON and source images are supplied as
 * CLI arguments (they are not silently fetched at build time).
 *
 * This importer is intentionally strict about paper counts, stems, options,
 * and figures. Questions without a usable answer key remain visible but void.
 */
'use strict';
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');
const {JSDOM} = require('jsdom');

const ROOT = path.resolve(__dirname, '..');
const TARGETS = [
  [2018,1,34,32,34,180], [2018,2,34,32,34,180],
  [2019,1,34,32,34,180], [2019,2,34,32,34,180],
  [2020,1,26,24,26,120], [2020,2,26,24,26,120], [2020,3,26,24,26,120],
  [2021,1,24,20,22,120], [2021,2,24,20,22,120], [2021,3,24,20,22,120],
  [2022,1,24,20,22,120], [2022,2,24,20,22,120], [2022,3,24,20,22,120],
  [2023,1,24,20,22,120], [2023,2,24,20,22,120], [2023,3,24,20,22,120],
  [2024,1,24,22,22,120], [2024,2,24,22,22,120], [2024,3,24,22,22,120],
  [2025,1,24,22,22,120], [2025,2,24,22,22,120], [2025,3,24,22,22,120],
  [2026,1,24,22,22,120], [2026,2,24,22,22,120], [2026,3,24,22,22,120],
];
const SECTION_ORDER = ['VARC','DILR','QA'];
const SECTION_LABEL = {
  VARC:'Verbal Ability & Reading Comprehension',
  DILR:'Data Interpretation & Logical Reasoning',
  QA:'Quantitative Aptitude',
};
const SOURCE_URL = 'https://online.2iim.com/CAT-question-paper/';
const DATASET_URL = 'https://github.com/just-cause-3/feature/tree/main/data';
const clean = s => String(s || '').replace(/\u00a0/g,' ').replace(/[\t\r\f]+/g,' ').replace(/\s*\n\s*/g,' ').replace(/ {2,}/g,' ').trim();
const sha = b => crypto.createHash('sha256').update(b).digest('hex');
const escape = s => JSON.stringify(s);

function readText(html, doc) {
  if (!html) return '';
  const holder = doc.createElement('div');
  holder.innerHTML = String(html);
  holder.querySelectorAll('script,style,iframe,object,embed,svg,canvas').forEach(x=>x.remove());
  return clean(holder.textContent || '');
}
function answerText(raw) {
  let s = clean(raw).replace(/^(?:correct\s+answer|answer|ans)\s*[:\-]?\s*/i,'').trim();
  s = s.replace(/\s+(?:marks?|ways?|rupees?|rs\.?|days?|km|cm|m)$/i,'').trim();
  if (/^(?:video(?:\s+solution)?|solution|explanation|--|n\/a)$/i.test(s)) return '';
  return s;
}
function locateImage(src, year, slot, section, imageRoot) {
  const basename = path.basename(String(src).split('?')[0]);
  const sourceSection = section==='QA'?'Quant':section;
  const prefix = `${year}_S${slot}_${sourceSection}_`;
  const exact = path.join(imageRoot, basename);
  if (fs.existsSync(exact)) return exact;
  const candidates = fs.readdirSync(imageRoot).filter(name => name.startsWith(prefix) && name.endsWith(`_${basename}`));
  if (candidates.length === 1) return path.join(imageRoot,candidates[0]);
  const suffix = fs.readdirSync(imageRoot).filter(name => name.endsWith(`_${basename}`));
  if (suffix.length === 1) return path.join(imageRoot,suffix[0]);
  throw new Error(`Missing or ambiguous exhibit for CAT ${year} Slot ${slot} ${section}: ${basename}`);
}
function figureRefs(html, q, figureMap, imageRoot, doc) {
  const holder = doc.createElement('div'); holder.innerHTML = String(html || '');
  const refs=[];
  for (const img of holder.querySelectorAll('img')) {
    const src=img.getAttribute('data-remote-src') || img.getAttribute('src');
    const resolved=src && /^https:\/\//i.test(src)?src:(img.getAttribute('src')||'');
    if (!src || !/^https:\/\//i.test(src)) continue;
    const local=locateImage(src,q.year,q.slot,q.section,imageRoot);
    const bytes=fs.readFileSync(local);
    const ext=path.extname(local).toLowerCase();
    const mime=ext==='.png'?'image/png':ext==='.jpg'||ext==='.jpeg'?'image/jpeg':'';
    if (!mime) throw new Error(`Unsupported exhibit type: ${local}`);
    const id=`cat-archive-${q.year}-s${q.slot}-${sha(Buffer.from(src)).slice(0,16)}`;
    const alt=clean(img.getAttribute('alt')) || `CAT ${q.year} Slot ${q.slot} ${q.section} paper exhibit.`;
    if (!figureMap[id]) {
      figureMap[id]={src:`data:${mime};base64,${bytes.toString('base64')}`,alt};
    }
    refs.push({kind:'cat-pyq-embedded-image',spec:{asset:id},caption:alt});
  }
  return refs.filter((x,i,a)=>a.findIndex(y=>y.spec.asset===x.spec.asset)===i);
}
function makeQuestion(q, id, doc, figureMap, imageRoot, missingKeys, provisionalKeys) {
  const prompt=readText(q.questionHtml,doc) || clean(q.questionText);
  const passage=readText(q.passageHtml,doc);
  if (!prompt) throw new Error(`${q.id}: question text missing`);
  const figures=[...figureRefs(q.passageHtml,q,figureMap,imageRoot,doc),...figureRefs(q.questionHtml,q,figureMap,imageRoot,doc)];
  const out={id,section:q.section,topic:`CAT ${q.year} Slot ${q.slot} ${q.section}`,difficulty:'CAT previous-year question',
    prompt,explanation:'',passage,shortcut:'',trap:''};
  if (figures.length) out.figures=figures;
  const explanation=readText(q.explanationHtml,doc);
  out.explanation=explanation || 'The source export does not include a written explanation for this item.';
  if (q.type==='MCQ') {
    const choices=Array.isArray(q.choices)?q.choices:[];
    if (choices.length<2) throw new Error(`${q.id}: fewer than two source choices`);
    out.qtype='mcq';
    const optionImages=choices.map(choice=>figureRefs(choice.html,q,figureMap,imageRoot,doc).map(f=>f.spec.asset));
    if (choices.some((c,i)=>!clean(c?.text)&&!optionImages[i].length)) throw new Error(`${q.id}: option has neither text nor a bundled image`);
    out.options=choices.map((c,i)=>clean(c.text)|| (optionImages[i].length?'':`Option ${String.fromCharCode(65+i)}`));
    if(optionImages.some(list=>list.length)) out.optionImages=optionImages;
    let answer=-1;
    if (q.correctLetter) answer=choices.findIndex(c=>String(c.key).trim().toUpperCase()===String(q.correctLetter).trim().toUpperCase());
    if (answer<0) {
      out.void=true; out.explanation='Question text and choices are retained; no reliable answer key was present in the imported source. This item is excluded from scoring.';
      missingKeys.push(q.id);
    } else {
      out.sourceAnswer=answer;
      out.void=true;
      out.explanation='A candidate answer is present in the secondary transcription, but it has not yet been reconciled against an independent key. The question remains visible and is excluded from scoring until verified.';
      provisionalKeys.push(q.id);
    }
  } else if (q.type==='TITA') {
    out.qtype='sa';
    const answer=answerText(q.answerRaw);
    if (!answer) {
      out.void=true; out.explanation='Question text is retained; no reliable typed answer was present in the imported source. This item is excluded from scoring.';
      missingKeys.push(q.id);
    } else {
      out.sourceAnswerText=answer;
      out.void=true;
      out.explanation='A candidate typed answer is present in the secondary transcription, but it has not yet been reconciled against an independent key. The question remains visible and is excluded from scoring until verified.';
      provisionalKeys.push(q.id);
    }
  } else throw new Error(`${q.id}: unsupported question type ${q.type}`);
  return out;
}
function build(sourcePath,imageRoot) {
  const source=JSON.parse(fs.readFileSync(sourcePath,'utf8'));
  if (!Array.isArray(source)) throw new Error('Expected the CAT JSON archive to be an array.');
  const dom=new JSDOM(''); const doc=dom.window.document;
  const papers=[],bank=Object.create(null),figureMap=Object.create(null),report=[];
  for (const [year,slot,varcCount,dilrCount,qaCount,durationMin] of TARGETS) {
    const items=source.filter(q=>q.year===year&&q.slot===slot);
    const expected=varcCount+dilrCount+qaCount;
    if (items.length!==expected) throw new Error(`CAT ${year} Slot ${slot}: expected ${expected} records, got ${items.length}`);
    const sectionIds={VARC:[],DILR:[],QA:[]};
    const missingKeys=[];
    const provisionalKeys=[];
    for (const section of SECTION_ORDER) {
      const sectionItems=items.filter(q=>q.section===section).sort((a,b)=>a.qNo-b.qNo);
      const want=section==='VARC'?varcCount:section==='DILR'?dilrCount:qaCount;
      if (sectionItems.length!==want || sectionItems.some((q,i)=>q.qNo!==i+1))
        throw new Error(`CAT ${year} Slot ${slot} ${section}: numbering/count mismatch`);
      for (const q of sectionItems) {
        const id=`cat-archive-${year}-s${slot}-${section.toLowerCase()}-${String(q.qNo).padStart(2,'0')}`;
        if (bank[id]) throw new Error(`Duplicate archive ID ${id}`);
        bank[id]=makeQuestion(q,id,doc,figureMap,imageRoot,missingKeys,provisionalKeys);
        sectionIds[section].push(id);
      }
    }
    const legacy=year<2020;
    const sections=SECTION_ORDER.map(section=>({
      key:section.toLowerCase(),short:section,label:SECTION_LABEL[section],qtype:'mixed',
      count:sectionIds[section].length,durationMin:legacy?60:40,typedNoPenalty:true,questionIds:sectionIds[section],
    }));
    const paperId=`cat-pyq-${year}-slot-${slot}`;
    papers.push({id:paperId,kind:'full',patternKey:'cat',exam:'CAT previous year',
      title:`CAT ${year} Slot ${slot} — Imported question set (key audit pending)`,
      subtitle:`${expected} source question records · ${durationMin} minutes · answer-key reconciliation pending; not scoreable yet.`,
      difficulty:'CAT previous-year question source transcription',durationMin,questionCount:expected,sections,
      keyAuditStatus:'pending-independent-reconciliation',
      notes:[
        'Full question count, sections, types and bundled exhibits are transcribed from 2IIM secondary source pages. This is not an IIM-issued candidate response sheet.',
        'No imported answer is used for scoring until it is checked against an independent answer key and question mapping.',
        `${provisionalKeys.length} source answer candidates are preserved for audit; ${missingKeys.length} source records have no usable answer candidate. All are excluded from scoring pending verification.`,
      ],sourceIds:year===2026?SECTION_ORDER.map(section=>`cat-2iim-2026-s${slot}-${section.toLowerCase()}`):['cat-2iim-cat-archive']});
    report.push({year,slot,questions:expected,scored:0,provisionalKeys:provisionalKeys.length,missingKeys:missingKeys.length,unscored:expected,figures:new Set(Object.values(bank).flatMap(q=>(q.figures||[]).map(f=>f.spec.asset))).size});
  }
  const catLegacy={key:'cat-legacy',label:'CAT legacy format (2018–2019)',durationMin:180,correct:3,negative:1,negativeSA:0,locked:true,
    sections:[
      {key:'varc',short:'VARC',label:SECTION_LABEL.VARC,qtype:'mixed',count:34,durationMin:60,typedNoPenalty:true},
      {key:'dilr',short:'DILR',label:SECTION_LABEL.DILR,qtype:'mixed',count:32,durationMin:60,typedNoPenalty:true},
      {key:'qa',short:'QA',label:SECTION_LABEL.QA,qtype:'mixed',count:34,durationMin:60,typedNoPenalty:true},
    ]};
  const replacementIds=new Set([
    ...TARGETS.map(([y,s])=>`cat-pyq-${y}-slot-${s}`),
    ...[2018,2019].flatMap(year=>[1,2].map(slot=>`cat-pyq-${year}-slot-${slot}-qa-tita-extract`)),
  ]);
  const cat2026Sources=[];
  for(let slot=1;slot<=3;slot++) for(const [section,slug] of [['varc','VARC'],['dilr','DILR'],['qa','Quant']]) cat2026Sources.push({
    id:`cat-2iim-2026-s${slot}-${section}`,
    label:`2IIM CAT 2026 Slot ${slot} ${section.toUpperCase()} · secondary transcription, not an official response sheet`,
    url:`https://online.2iim.com/CAT-question-paper/CAT-2026-Question-Paper-Slot-${slot}-${slug}/`
  });
  const module=`/* Generated by tools/import_cat_slot_archive.cjs. Secondary-source CAT question transcriptions. */\n(function(){\n  const data=window.ORBIT_MOCK_DATA; if(!data) throw new Error('CAT archive requires mock data first');\n  data.sources.push({id:'cat-2iim-cat-archive',label:'2IIM CAT question-paper archive · secondary transcription; not official response sheets',url:${escape(SOURCE_URL)}},...${JSON.stringify(cat2026Sources)});\n  data.patterns['cat-legacy']=${JSON.stringify(catLegacy)};\n  const preservedPaperIds=['cat-pyq-2021-slot-1','cat-pyq-2023-slot-1','cat-pyq-2024-slot-1'];\n  const replacedPaperIds=${JSON.stringify([...replacementIds])};\n  data.papers=data.papers.filter(p=>preservedPaperIds.includes(p.id)||!replacedPaperIds.includes(p.id));\n  const existing2020=data.papers.find(p=>p.id==='cat-pyq-2020');\n  if(existing2020){existing2020.id='cat-pyq-2020-slot-1';existing2020.title='CAT 2020 Slot 1 — Previous-Year Paper';existing2020.subtitle='76 questions · content-matched answer cross-check and worked explanations; 2 disputed items remain unscored.';}\n  data.papers.push(...${JSON.stringify(papers)}.filter(p=>!preservedPaperIds.includes(p.id)&&p.id!=='cat-pyq-2020-slot-1'));\n  Object.assign(data.bank,${JSON.stringify(bank)});\n  window.ORBIT_CAT_PYQ_FIGURES=Object.assign(window.ORBIT_CAT_PYQ_FIGURES||{},${JSON.stringify(figureMap)});\n})();\n`;
  const out=path.join(ROOT,'src','cat-pyq-archive.js'); fs.writeFileSync(out,module);
  dom.window.close();
  return {output:out,papers:report,totalQuestions:report.reduce((a,r)=>a+r.questions,0),scoredQuestions:report.reduce((a,r)=>a+r.scored,0),unscoredQuestions:report.reduce((a,r)=>a+r.unscored,0),uniqueFigures:Object.keys(figureMap).length,generatedBytes:Buffer.byteLength(module),sourceUrl:SOURCE_URL,datasetUrl:DATASET_URL};
}
if (require.main===module) {
  const source=path.resolve(process.argv[2]||''); const images=path.resolve(process.argv[3]||'');
  if (!source || !images || !fs.existsSync(source) || !fs.existsSync(images)) {
    console.error('Usage: node tools/import_cat_slot_archive.cjs <cat_pyqs.json> <images-directory>'); process.exit(2);
  }
  try { console.log(JSON.stringify(build(source,images),null,2)); }
  catch(e){ console.error(e.stack||e.message); process.exit(1); }
}
module.exports={build,TARGETS};
