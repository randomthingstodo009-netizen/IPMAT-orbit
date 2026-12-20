#!/usr/bin/env node
/* Export the 21 original Modern Maths topic sets as immutable B2 practice assets.
 * Output is staged outside Git; publication is a separate trusted-operator step.
 */
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');
const { JSDOM } = require('jsdom');
const ROOT = path.resolve(__dirname, '..');
const sha = bytes => crypto.createHash('sha256').update(bytes).digest('hex');
const jsonBytes = value => Buffer.from(JSON.stringify(value));

const SET_IDS = /^(?:topic-qa-mm-(?:perm|prob|stat|mat|fun)(?:-0[23])?|topic-qa-mm-(?:sets-full|di-full)-0[123])$/;
const SLUGS = [
  ['topic-qa-mm-perm', 'pnc'], ['topic-qa-mm-prob', 'prob'],
  ['topic-qa-mm-sets-full', 'sets'], ['topic-qa-mm-stat', 'statistics'],
  ['topic-qa-mm-mat', 'matrices'], ['topic-qa-mm-di-full', 'di'],
  ['topic-qa-mm-fun', 'functions'],
];
function dataFromSource() {
  const dom = new JSDOM('', {runScripts:'outside-only'});
  dom.window.eval(fs.readFileSync(path.join(ROOT, 'src/mock-data.js'), 'utf8'));
  return dom.window.ORBIT_MOCK_DATA;
}
function topicSlug(id) {
  const match = SLUGS.find(([prefix]) => id === prefix || id.startsWith(prefix + '-'));
  if (!match) throw Error(`Unexpected Modern Maths paper ID: ${id}`);
  return match[1];
}
function qId(paperId, originalId) {
  const key = crypto.createHash('sha256').update(paperId + '\0' + originalId).digest('hex').slice(0, 28);
  return `b2-mm-q-${key}`;
}
function pack(set, bank, stage) {
  const ids = set.sections?.[0]?.questionIds;
  if (!Array.isArray(ids) || ids.length !== 25 || set.questionCount !== 25) throw Error(`${set.id}: expected 25 questions`);
  const counts = {mcq:0,sa:0};
  ids.forEach(id => { const q=bank[id]; if (!q) throw Error(`${set.id}: missing ${id}`); if (!counts[q.qtype] && counts[q.qtype] !== 0) throw Error(`${id}: unsupported ${q.qtype}`); counts[q.qtype]++; });
  if (counts.mcq !== 20 || counts.sa !== 5) throw Error(`${set.id}: expected 20 MCQ + 5 SA, found ${counts.mcq}+${counts.sa}`);
  const version = Number((set.title.match(/Mock\s+(\d+)/i) || [])[1]);
  if (!Number.isInteger(version) || version < 1 || version > 3) throw Error(`${set.id}: missing set number`);
  const slug = topicSlug(set.id);
  const paperId = `b2-mm-${slug}-${String(version).padStart(2,'0')}`;
  const map = Object.fromEntries(ids.map(id => [id, qId(paperId, id)]));
  const questionIds = ids.map(id => map[id]);
  const title = set.title;
  const note = set.note || `Original Orbit Modern Maths practice, not a previous-year paper. Calibrated to the checked-in IPMAT Indore PYQ analysis and scored CAT QA records; CAT 2025 partial/unscored extracts are not treated as scored evidence.`;
  const paper = {
    id:paperId, kind:'practice', subject:'QA', area:'Modern Maths', subtopic:set.subtopicGroup || '',
    exam:'Original Orbit Practice', title, subtitle:'25-question topic paper · 20 MCQ + 5 typed answers', note,
    durationMin:set.durationMin, questionCount:25,
    sections:[{key:'main',short:'QA',label:title,qtype:'mixed',count:25,durationMin:set.durationMin,questionIds}],
  };
  const outBank = Object.create(null);
  for (const originalId of ids) {
    const q=bank[originalId], id=map[originalId];
    if (!q.prompt || !q.explanation) throw Error(`${originalId}: missing prompt or explanation`);
    const out={id,qtype:q.qtype,prompt:q.prompt,explanation:q.explanation,topic:q.topic || 'Modern Maths',
      passage:q.passage || '',shortcut:q.shortcut || '',trap:q.trap || ''};
    if (q.qtype==='mcq') {
      if (!Array.isArray(q.options) || q.options.length!==4 || !Number.isInteger(q.answer) || q.answer<0 || q.answer>3) throw Error(`${originalId}: malformed MCQ`);
      out.options=q.options.slice(); out.answer=q.answer;
    } else if (q.qtype==='sa') {
      if (typeof q.answerText!=='string' || !q.answerText.trim()) throw Error(`${originalId}: malformed typed answer`);
      out.answerText=q.answerText;
    } else throw Error(`${originalId}: unsupported qtype ${q.qtype}`);
    if (q.figures) {
      const figures=Array.isArray(q.figures)?q.figures:[q.figures];
      out.figureSpecs=figures.map(f=>{
        if (f.kind!=='data-table' || !f.spec) throw Error(`${originalId}: unsupported figure ${f.kind}`);
        return {kind:'data-table',caption:f.caption || f.spec.caption || '',spec:{
          columns:f.spec.columns.slice(),rows:f.spec.rows.map(row=>row.slice()),caption:f.spec.caption || '',alt:f.spec.alt || ''
        }};
      });
    }
    outBank[id]=out;
  }
  const bytes=jsonBytes({version:1,paper,bank:outBank});
  if (bytes.length>3*1024*1024) throw Error(`${paperId}: exceeds deployed B2 publisher's 3 MiB limit`);
  const asset=`site-assets/sha256-${sha(bytes)}.json`;
  const file=path.join(stage,'mocks',path.basename(asset));
  fs.mkdirSync(path.dirname(file),{recursive:true}); fs.writeFileSync(file,bytes);
  return {kind:'mock',asset,title,description:`Original Modern Maths topic paper · ${slug} · 25 questions, 40 minutes.`,metadata:paper,file,bytes:bytes.length,
    questionCounts:counts};
}
function build(stage) {
  const data=dataFromSource();
  const group=data.practice.find(p=>p.stream==='QA')?.groups?.find(g=>g.group==='Modern Maths');
  if (!group) throw Error('Modern Maths practice group is missing');
  const sets=group.items.filter(s=>SET_IDS.test(s.id));
  if (sets.length!==21) throw Error(`Expected 21 Modern Maths full sets, found ${sets.length}`);
  const allQuestions=sets.flatMap(s=>s.sections.flatMap(sec=>sec.questionIds));
  if (allQuestions.length!==525 || new Set(allQuestions).size!==525) throw Error('Expected 525 unique full-set questions');
  const rows=sets.map(s=>pack(s,data.bank,stage));
  const paperIds=rows.map(r=>r.metadata.id);
  if (new Set(paperIds).size!==21) throw Error('Duplicate exported B2 paper IDs');
  for (const row of rows) delete row.questionCounts;
  fs.mkdirSync(stage,{recursive:true});
  const manifest=path.join(stage,'publish-manifest.json');
  fs.writeFileSync(manifest,JSON.stringify(rows,null,2));
  return {manifest,sets:rows.length,questions:allQuestions.length,bytes:rows.reduce((n,r)=>n+r.bytes,0),rows:rows.map(({asset,title,file,bytes})=>({asset,title,file,bytes}))};
}
if (require.main===module) {
  const stage=path.resolve(process.argv[2] || path.join('/tmp','mm-topic-b2'));
  try { console.log(JSON.stringify(build(stage),null,2)); }
  catch (e) { console.error(e.message); process.exitCode=1; }
}
module.exports={build};
