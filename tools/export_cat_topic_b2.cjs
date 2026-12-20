#!/usr/bin/env node
/* Export the scoreable CAT topic shelves into the exact B2 mock-payload format.
 * Output stays in an ignored staging directory; never commit generated assets.
 */
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');
const { JSDOM } = require('jsdom');

const ROOT = path.resolve(__dirname, '..');
const IMAGE_SOURCES = {
  'cat2021-sales': ['src/assets/cat-2021-slot1-dilr-sales.png', 'CAT 2021 Slot 1 sales exhibit'],
  'cat2023-houses': ['src/assets/cat-2023-slot1-dilr-houses.jpg', 'CAT 2023 Slot 1 houses exhibit'],
  'cat2024-candlesticks': ['src/assets/cat-2024-slot1-dilr-candlesticks.png', 'CAT 2024 Slot 1 candlestick exhibit'],
  'cat2024-stars': ['src/assets/cat-2024-slot1-dilr-stars.png', 'CAT 2024 Slot 1 stars exhibit'],
  'cat2024-countries': ['src/assets/cat-2024-slot1-dilr-countries.png', 'CAT 2024 Slot 1 countries exhibit'],
};
const IMAGE_ALTS = {
  'cat2021-sales': 'CAT 2021 Slot 1: 2020 sales bars with 2019 sales markers across product subcategories.',
  'cat2023-houses': 'CAT 2023 Slot 1: twelve-house layout, blocks, columns, rows and roads.',
  'cat2024-candlesticks': 'CAT 2024 Slot 1: candlestick chart of daily prices for shares A to G.',
  'cat2024-stars': 'CAT 2024 Slot 1: numbers of stars received by bloggers A and B from six surfers.',
  'cat2024-countries': 'CAT 2024 Slot 1: country counts by region and visitor combination.',
};
const sha = bytes => crypto.createHash('sha256').update(bytes).digest('hex');
const jsonBytes = value => Buffer.from(JSON.stringify(value));
function readModuleData() {
  const dom = new JSDOM('', {runScripts:'outside-only'});
  for (const file of ['src/mock-data.js','src/cat-pyq-data.js','src/cat-pyq-partial-2018.js','src/cat-pyq-partial-2019.js'])
    dom.window.eval(fs.readFileSync(path.join(ROOT,file),'utf8'));
  return dom.window.ORBIT_MOCK_DATA;
}
function tableFigure(figure, qid) {
  const s = figure.spec || {};
  if (!Array.isArray(s.columns) || s.columns.length < 2 || s.columns.length > 20 ||
      !s.columns.every(v => typeof v === 'string' && v.length <= 200) ||
      !Array.isArray(s.rows) || !s.rows.length || s.rows.length > 50 ||
      !s.rows.every(row => Array.isArray(row) && row.length === s.columns.length && row.every(v => typeof v === 'string' && v.length <= 500)) ||
      (s.caption != null && (typeof s.caption !== 'string' || s.caption.length > 500)) ||
      (s.alt != null && (typeof s.alt !== 'string' || s.alt.length > 500))) throw Error(`${qid}: malformed CAT table exhibit`);
  return {kind:'data-table',caption:figure.caption || s.caption || '',spec:{
    columns:s.columns.slice(), rows:s.rows.map(row=>row.slice()), caption:s.caption || '', alt:s.alt || ''
  }};
}
function exportPack(data, set, imageAssets, stage) {
  const sectionId = set.section;
  const subject = sectionId === 'varc' ? 'VARC' : ['lrdi','data'].includes(sectionId) ? 'LRDI' : 'QA';
  const section = set.sections[0];
  const ids = section.questionIds;
  const paperId = `b2-cat-${sha(Buffer.from(set.id)).slice(0,20)}`;
  const qMap = Object.fromEntries(ids.map(id => [id, `b2-cat-q-${sha(Buffer.from(set.id+'\0'+id)).slice(0,28)}`]));
  const questionIds = ids.map(id => qMap[id]);
  const paper = {
    id:paperId, kind:'previous-topic', sourceSetId:set.id, institute:'cat', previousSection:sectionId,
    subject, exam:'CAT previous year', title:`${set.subtopicGroup} · CAT`,
    subtitle:`CAT topic practice · ${ids.length} scoreable questions`, note:set.note || '',
    durationMin:set.durationMin, questionCount:ids.length,
    sourceByQuestion:Object.fromEntries(ids.map(id=>[qMap[id],set.sourceByQuestion[id]])),
    sections:[{key:'main',short:subject,label:set.subtopicGroup,qtype:'mixed',count:ids.length,
      durationMin:set.durationMin,questionIds}],
  };
  const bank = Object.create(null);
  for (const originalId of ids) {
    const q = data.bank[originalId], id = qMap[originalId];
    if (!q || q.void || !q.prompt || !q.explanation || !set.sourceByQuestion[originalId])
      throw Error(`${originalId}: missing, void or provenance-free record`);
    const out = {id,qtype:q.qtype,prompt:q.prompt,explanation:q.explanation,topic:q.topic || set.subtopicGroup,
      passage:q.passage || '',shortcut:q.shortcut || '',trap:q.trap || ''};
    if (q.qtype === 'mcq') {
      if (!Array.isArray(q.options) || !Number.isInteger(q.answer)) throw Error(`${originalId}: invalid MCQ`);
      out.options=q.options.slice(); out.answer=q.answer;
    } else if (q.qtype === 'sa' || q.qtype === 'pj') {
      if (typeof q.answerText !== 'string' || !q.answerText.trim()) throw Error(`${originalId}: invalid typed answer`);
      out.answerText=q.answerText;
    } else throw Error(`${originalId}: unsupported qtype ${q.qtype}`);
    if (q.figures) {
      const figures = Array.isArray(q.figures) ? q.figures : [q.figures];
      out.figureSpecs = figures.map(f => {
        if (f.kind === 'data-table') return tableFigure(f,originalId);
        if (f.kind === 'cat-pyq-embedded-image' && IMAGE_SOURCES[f.spec?.asset]) {
          const [relative] = IMAGE_SOURCES[f.spec.asset];
          const bytes = fs.readFileSync(path.join(ROOT,relative));
          const ext = path.extname(relative).slice(1);
          const asset = `site-assets/sha256-${sha(bytes)}.${ext}`;
          imageAssets.set(asset,{asset,bytes,ext,relative,title:IMAGE_SOURCES[f.spec.asset][1]});
          return {kind:'b2-image',asset,alt:IMAGE_ALTS[f.spec.asset],caption:IMAGE_SOURCES[f.spec.asset][1]};
        }
        throw Error(`${originalId}: unsupported CAT figure ${f.kind}`);
      });
    }
    bank[id]=out;
  }
  const bytes=jsonBytes({version:1,paper,bank});
  if (bytes.length > 3*1024*1024) throw Error(`${paper.id}: exceeds site-publisher limit`);
  const asset=`site-assets/sha256-${sha(bytes)}.json`;
  const file=path.join(stage,'mocks',path.basename(asset));
  fs.mkdirSync(path.dirname(file),{recursive:true}); fs.writeFileSync(file,bytes);
  return {kind:'mock',asset,title:`CAT · ${set.subtopicGroup}`.slice(0,120),
    description:`Scoreable CAT topic set · ${ids.length} questions. Secondary-source transcription; not official IIM response sheets.`,metadata:paper,file,bytes:bytes.length};
}
function build(stage) {
  const data=readModuleData();
  const sets=Object.values(data.topicMocks.shelves).flatMap(section=>section.cat || []);
  const allIds=sets.flatMap(set=>set.sections.flatMap(section=>section.questionIds));
  if (sets.length!==55 || allIds.length!==315 || new Set(allIds).size!==315) throw Error(`Expected 55 CAT sets / 315 unique questions; got ${sets.length}/${allIds.length}`);
  const imageAssets=new Map();
  const rows=sets.map(set=>exportPack(data,set,imageAssets,stage));
  for (const img of imageAssets.values()) {
    const file=path.join(stage,'images',path.basename(img.relative));
    fs.mkdirSync(path.dirname(file),{recursive:true}); fs.writeFileSync(file,img.bytes);
    rows.push({kind:'resource',asset:img.asset,title:img.title,
      description:'CAT source figure required by a published scoreable topic mock.',metadata:null,file,bytes:img.bytes.length});
  }
  const manifest=path.join(stage,'publish-manifest.json');
  fs.mkdirSync(stage,{recursive:true}); fs.writeFileSync(manifest,JSON.stringify(rows,null,2));
  return {manifest, mocks:sets.length, questions:allIds.length, figures:imageAssets.size,
    files:rows.length, bytes:rows.reduce((n,r)=>n+r.bytes,0), rows:rows.map(({asset,kind,title,file,bytes})=>({asset,kind,title,file,bytes}))};
}
if (require.main===module) {
  const stage=path.resolve(process.argv[2] || path.join(ROOT,'b2-staging','cat-topic-wise'));
  try {console.log(JSON.stringify(build(stage),null,2));} catch(e) {console.error(e.message);process.exitCode=1;}
}
module.exports={build};
