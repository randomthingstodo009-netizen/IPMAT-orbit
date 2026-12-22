#!/usr/bin/env node
/* Export every held IIM Indore Topic Wise set to immutable B2 assets.
 * Stage outside Git; publication remains a separate trusted-operator action.
 */
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');
const { JSDOM } = require('jsdom');

const ROOT = path.resolve(__dirname, '..');
const sha = bytes => crypto.createHash('sha256').update(bytes).digest('hex');
const jsonBytes = value => Buffer.from(JSON.stringify(value));
const safe = (v, max, required = false) => typeof v === 'string' && v.length <= max && (!required || !!v.trim()) && !/[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]/.test(v);
function readData() {
  const dom = new JSDOM('', {runScripts:'outside-only'});
  dom.window.eval(fs.readFileSync(path.join(ROOT, 'src/mock-data.js'), 'utf8'));
  return dom.window.ORBIT_MOCK_DATA;
}
function b2id(setId, originalId) {
  return `b2-indore-q-${sha(Buffer.from(setId + '\0' + originalId)).slice(0,28)}`;
}
function tableFigure(f, qid) {
  const s = f.spec || {};
  if (f.kind !== 'data-table' || !Array.isArray(s.columns) || s.columns.length < 2 || s.columns.length > 20 ||
      !s.columns.every(v => safe(v,200)) || !Array.isArray(s.rows) || !s.rows.length || s.rows.length > 50 ||
      !s.rows.every(row => Array.isArray(row) && row.length === s.columns.length && row.every(v => safe(v,500) || (typeof v === 'number' && Number.isFinite(v)))) ||
      !safe(s.caption || '',1000) || !safe(s.alt || '',500) || !safe(f.caption || '',1000))
    throw Error(`${qid}: unsupported or malformed Indore exhibit (${f.kind})`);
  return {kind:'data-table', caption:f.caption || s.caption || '', spec:{
    columns:s.columns.slice(), rows:s.rows.map(row=>row.map(v=>String(v))), caption:s.caption || '', alt:s.alt || ''
  }};
}
function pack(data, set, stage) {
  const localIds = set.sections?.flatMap(s => s.questionIds) || [];
  if (!localIds.length || localIds.length !== set.questionCount || localIds.length > 200)
    throw Error(`${set.id}: invalid topic question inventory`);
  if (!set.topicMock || set.topicMock.institute !== 'indore' || !set.sourceByQuestion ||
      localIds.some(id => !set.sourceByQuestion[id])) throw Error(`${set.id}: missing Indore source provenance`);
  const questionIds = localIds.map(id => b2id(set.id, id));
  if (new Set(questionIds).size !== questionIds.length) throw Error(`${set.id}: duplicate IDs in topic set`);
  const section = set.section;
  const subject = set.subject;
  if (!['arithmetic','algebra','geometry','numbers','modern','varc','lrdi','data'].includes(section) ||
      !({arithmetic:'QA',algebra:'QA',geometry:'QA',numbers:'QA',modern:'QA',varc:'VARC',lrdi:'LRDI',data:'QA'}[section] === subject))
    throw Error(`${set.id}: invalid topic section/subject`);
  const paperId = `b2-indore-${sha(Buffer.from(set.id)).slice(0,24)}`;
  const title = `${set.subtopicGroup} · IIM Indore`;
  const note = `${set.note || 'Real previous-year questions only.'} Topic Wise coverage follows the held Indore paper records in Orbit; Mock 10–12 practice banks are not represented as previous-year papers.`;
  const paper = {
    id:paperId, kind:'previous-topic', sourceSetId:set.id, institute:'indore', previousSection:section,
    subject, subtopic:set.subtopicGroup, exam:'IPMAT Indore previous year', title,
    subtitle:`${set.subtopicGroup} · ${localIds.length} held-paper questions`, note,
    durationMin:set.durationMin, questionCount:localIds.length,
    sourceByQuestion:Object.fromEntries(localIds.map((id,i)=>[questionIds[i],set.sourceByQuestion[id]])),
    sections:[{key:'main',short:subject,label:set.subtopicGroup,qtype:'mixed',count:localIds.length,
      durationMin:set.durationMin,questionIds}],
  };
  const bank = Object.create(null);
  for (let i=0; i<localIds.length; i++) {
    const originalId=localIds[i], id=questionIds[i], q=data.bank[originalId];
    if (!q || !safe(q.prompt,10000,true) || !safe(q.explanation,20000,true) || q.void)
      throw Error(`${originalId}: missing, incomplete or unscored Indore question`);
    if (!['mcq','sa','pj'].includes(q.qtype)) throw Error(`${originalId}: unsupported type ${q.qtype}`);
    const out={id,qtype:q.qtype,prompt:q.prompt,explanation:q.explanation,topic:q.topic || set.subtopicGroup,
      passage:q.passage || '',shortcut:q.shortcut || '',trap:q.trap || ''};
    if (q.qtype==='mcq') {
      if (!Array.isArray(q.options) || q.options.length<2 || q.options.length>8 ||
          !q.options.every(x=>safe(x,3000,true)) || !Number.isInteger(q.answer) || q.answer<0 || q.answer>=q.options.length)
        throw Error(`${originalId}: malformed MCQ`);
      out.options=q.options.slice(); out.answer=q.answer;
    } else {
      if (!safe(q.answerText,160,true) || (q.qtype==='pj' && !/^(?:[A-Za-z]+|[0-9]+)$/.test(q.answerText)))
        throw Error(`${originalId}: malformed typed answer`);
      out.answerText=q.answerText;
    }
    if (q.figures != null) {
      const figures=Array.isArray(q.figures)?q.figures:[q.figures];
      if (!figures.length || figures.length>4) throw Error(`${originalId}: invalid figure count`);
      out.figureSpecs=figures.map(f=>tableFigure(f,originalId));
    }
    bank[id]=out;
  }
  const bytes=jsonBytes({version:1,paper,bank});
  if (bytes.length>3*1024*1024) throw Error(`${paperId}: exceeds deployed site-publisher 3 MiB limit`);
  const asset=`site-assets/sha256-${sha(bytes)}.json`;
  const file=path.join(stage,'mocks',path.basename(asset));
  fs.mkdirSync(path.dirname(file),{recursive:true}); fs.writeFileSync(file,bytes);
  return {kind:'mock',asset,title:`Indore · ${set.subtopicGroup}`.slice(0,120),
    description:`Held IPMAT Indore previous-year topic set · ${localIds.length} questions.`,metadata:paper,file,bytes:bytes.length,
    originalSetId:set.id, originalQuestionIds:localIds};
}
function build(stage) {
  const data=readData();
  const sets=Object.values(data.topicMocks.shelves).flatMap(shelf=>shelf.indore || []);
  const placements=sets.flatMap(set=>set.sections.flatMap(s=>s.questionIds));
  const unique=[...new Set(placements)];
  if (sets.length!==47 || placements.length!==682 || unique.length!==670)
    throw Error(`Expected 47 Indore sets / 682 placements / 670 unique held-paper questions; got ${sets.length}/${placements.length}/${unique.length}`);
  const rows=sets.map(set=>pack(data,set,stage));
  const kinds={}; let figures=0;
  for (const row of rows) {
    const bytes=fs.readFileSync(row.file), payload=JSON.parse(bytes.toString('utf8'));
    for (const id of row.metadata.sections.flatMap(s=>s.questionIds)) {
      const q=payload.bank[id]; kinds[q.qtype]=(kinds[q.qtype]||0)+1;
      figures+=(q.figureSpecs || []).length;
    }
    delete row.originalQuestionIds;
  }
  const manifest=path.join(stage,'publish-manifest.json');
  fs.mkdirSync(stage,{recursive:true}); fs.writeFileSync(manifest,JSON.stringify(rows,null,2));
  return {manifest,sets:rows.length,questionPlacements:placements.length,uniqueHeldPaperQuestions:unique.length,
    duplicatedCrossTopicPlacements:placements.length-unique.length,figures,questionTypes:kinds,
    bytes:rows.reduce((n,r)=>n+r.bytes,0),rows:rows.map(({asset,title,file,bytes,originalSetId})=>({asset,title,file,bytes,originalSetId}))};
}
if (require.main===module) {
  const stage=path.resolve(process.argv[2] || path.join('/tmp','indore-topic-wise-b2'));
  try {console.log(JSON.stringify(build(stage),null,2));} catch(e) {console.error(e.message);process.exitCode=1;}
}
module.exports={build};
