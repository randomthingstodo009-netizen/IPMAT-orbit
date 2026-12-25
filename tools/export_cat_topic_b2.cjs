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
  'cat2025-tariffs': ['src/assets/cat-2025-slot1-dilr-tariffs.png', 'CAT 2025 Slot 1 tariffs exhibit'],
  'cat2025-tariff-radar': ['src/assets/cat-2025-slot1-dilr-tariff-radar.png', 'CAT 2025 Slot 1 tariff radar exhibit'],
  'cat2025-research': ['src/assets/cat-2025-slot2-dilr-research.png', 'CAT 2025 Slot 2 research exhibit'],
  'cat2025-puzzle-progress': ['src/assets/cat-2025-slot3-dilr-puzzle-progress.png', 'CAT 2025 Slot 3 puzzle progress exhibit'],
};
const IMAGE_ALTS = {
  'cat2021-sales': 'CAT 2021 Slot 1: 2020 sales bars with 2019 sales markers across product subcategories.',
  'cat2023-houses': 'CAT 2023 Slot 1: twelve-house layout, blocks, columns, rows and roads.',
  'cat2024-candlesticks': 'CAT 2024 Slot 1: candlestick chart of daily prices for shares A to G.',
  'cat2024-stars': 'CAT 2024 Slot 1: numbers of stars received by bloggers A and B from six surfers.',
  'cat2024-countries': 'CAT 2024 Slot 1: country counts by region and visitor combination.',
  'cat2025-tariffs': 'CAT 2025 Slot 1: tariff data exhibit for the DILR set.',
  'cat2025-tariff-radar': 'CAT 2025 Slot 1: tariff radar chart for the DILR set.',
  'cat2025-research': 'CAT 2025 Slot 2: research data exhibit for the DILR set.',
  'cat2025-puzzle-progress': 'CAT 2025 Slot 3: puzzle progress exhibit for the DILR set.',
};
const sha = bytes => crypto.createHash('sha256').update(bytes).digest('hex');
const jsonBytes = value => Buffer.from(JSON.stringify(value));
function readModuleData() {
  const dom = new JSDOM('', {runScripts:'outside-only'});
  for (const file of ['src/mock-data.js','src/cat-pyq-data.js','src/cat-pyq-partial-2018.js','src/cat-pyq-partial-2019.js','src/cat-pyq-archive.js'])
    dom.window.eval(fs.readFileSync(path.join(ROOT,file),'utf8'));
  const data = dom.window.ORBIT_MOCK_DATA;
  data.catPyqFigures = dom.window.ORBIT_CAT_PYQ_FIGURES || {};
  return data;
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

function registerImage(data, sourceId, imageAssets) {
  const mapped = IMAGE_SOURCES[sourceId];
  let bytes, ext, title, alt;
  if (mapped) {
    const [relative, mappedTitle] = mapped;
    bytes = fs.readFileSync(path.join(ROOT,relative));
    ext = path.extname(relative).slice(1);
    title = mappedTitle;
    alt = IMAGE_ALTS[sourceId];
  } else {
    const figure = data.catPyqFigures?.[sourceId];
    const match = /^data:image\/(png|jpe?g);base64,([A-Za-z0-9+/=]+)$/.exec(figure?.src || '');
    if (!match) throw Error(`unsupported CAT image asset ${sourceId}`);
    ext = match[1] === 'jpeg' ? 'jpg' : match[1];
    bytes = Buffer.from(match[2],'base64');
    title = `CAT source figure ${sourceId}`;
    alt = figure.alt || title;
  }
  const asset = `site-assets/sha256-${sha(bytes)}.${ext}`;
  imageAssets.set(asset,{asset,bytes,ext,title});
  return {asset,alt,title};
}

function exportPack(data, set, imageAssets, stage) {
  const sectionId = set.section;
  const subject = sectionId === 'varc' ? 'VARC' : ['lrdi','data'].includes(sectionId) ? 'LRDI' : 'QA';
  const section = set.sections[0];
  const ids = section.questionIds;
  // Preserve immutable earlier catalog IDs; the complete archive release uses a new namespace.
  const paperId = `b2-cat-v2-${sha(Buffer.from(set.id)).slice(0,20)}`;
  const qMap = Object.fromEntries(ids.map(id => [id, `b2-cat-v2-q-${sha(Buffer.from(set.id+'\0'+id)).slice(0,28)}`]));
  const questionIds = ids.map(id => qMap[id]);
  const paper = {
    id:paperId, kind:'previous-topic', sourceSetId:set.id, institute:'cat', archiveVersion:2, previousSection:sectionId,
    subject, exam:'CAT previous year', title:`${set.subtopicGroup} · CAT`,
    subtitle:`CAT topic practice · ${ids.length} source questions`, note:set.note || '',
    durationMin:set.durationMin, questionCount:ids.length, unscoredCount:set.unscoredCount || 0,
    sourceByQuestion:Object.fromEntries(ids.map(id=>[qMap[id],set.sourceByQuestion[id]])),
    sections:[{key:'main',short:subject,label:set.subtopicGroup,qtype:'mixed',count:ids.length,
      durationMin:set.durationMin,questionIds}],
  };
  const bank = Object.create(null);
  for (const originalId of ids) {
    const q = data.bank[originalId], id = qMap[originalId];
    if (!q || !q.prompt || !q.explanation || !set.sourceByQuestion[originalId])
      throw Error(`${originalId}: missing or provenance-free record`);
    const out = {id,qtype:q.qtype,prompt:q.prompt,explanation:q.explanation,topic:q.topic || set.subtopicGroup,
      passage:q.passage || '',shortcut:q.shortcut || '',trap:q.trap || ''};
    if (q.void) out.void=true;
    if (q.qtype === 'mcq') {
      const validAnswer = Number.isInteger(q.answer) || (Array.isArray(q.answer) && q.answer.length >= 2 &&
        new Set(q.answer).size === q.answer.length && q.answer.every(i => Number.isInteger(i) && i >= 0 && i < q.options.length));
      if (!Array.isArray(q.options) || q.options.length < 2 || q.options.length > 8 || (q.void ? (q.answer != null) : (!validAnswer || (Number.isInteger(q.answer) && (q.answer < 0 || q.answer >= q.options.length))))) throw Error(`${originalId}: invalid MCQ`);
      out.options=q.options.slice(); if (!q.void) out.answer=Array.isArray(q.answer) ? q.answer.slice() : q.answer;
      if (!q.options.every((option,i)=>typeof option==='string' && option.length<=3000 && (option.trim() || q.optionImages?.[i]?.length))) throw Error(`${originalId}: MCQ option has neither text nor image`);
    } else if (q.qtype === 'sa' || q.qtype === 'pj') {
      if (!q.void && (typeof q.answerText !== 'string' || !q.answerText.trim())) throw Error(`${originalId}: invalid typed answer`);
      if (!q.void) out.answerText=q.answerText;
    } else throw Error(`${originalId}: unsupported qtype ${q.qtype}`);
    if (q.optionImages != null) {
      if (!Array.isArray(q.optionImages) || q.optionImages.length !== q.options?.length) throw Error(`${originalId}: malformed option images`);
      out.optionImages = q.optionImages.map(images => {
        if (!Array.isArray(images) || images.length > 4) throw Error(`${originalId}: malformed option image list`);
        return images.map(sourceId => registerImage(data,sourceId,imageAssets).asset);
      });
    }
    if (q.figures) {
      const figures = Array.isArray(q.figures) ? q.figures : [q.figures];
      out.figureSpecs = figures.map(f => {
        if (f.kind === 'data-table') return tableFigure(f,originalId);
        if (f.kind === 'cat-pyq-embedded-image') {
          const sourceId=f.spec?.asset;
          const image=registerImage(data,sourceId,imageAssets);
          return {kind:'b2-image',asset:image.asset,alt:image.alt,caption:image.title};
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
    description:`CAT topic set · ${ids.length} questions; ${set.unscoredCount || 0} remain unscored pending key reconciliation. Secondary-source transcription; not official IIM response sheets.`,metadata:paper,file,bytes:bytes.length};
}
function build(stage) {
  const data=readModuleData();
  const sets=Object.values(data.topicMocks.shelves).flatMap(section=>section.cat || []);
  const allIds=sets.flatMap(set=>set.sections.flatMap(section=>section.questionIds));
  const uniqueIds=new Set(allIds);
  const voidInclusions=allIds.filter(id=>data.bank[id]?.void).length;
  const uniqueVoidQuestions=new Set(allIds.filter(id=>data.bank[id]?.void)).size;
  if (sets.length!==239 || allIds.length!==1629 || uniqueIds.size!==1619 || voidInclusions!==1344 || uniqueVoidQuestions!==1343)
    throw Error(`Expected all held CAT topic records (239 sets / 1,629 placements / 1,619 unique questions / 1,343 distinct unscored / 1,344 unscored placements); got ${sets.length}/${allIds.length}/${uniqueIds.size}/${uniqueVoidQuestions}/${voidInclusions}`);
  const imageAssets=new Map();
  const rows=sets.map(set=>exportPack(data,set,imageAssets,stage));
  for (const img of imageAssets.values()) {
    const file=path.join(stage,'images',path.basename(img.asset));
    fs.mkdirSync(path.dirname(file),{recursive:true}); fs.writeFileSync(file,img.bytes);
    rows.push({kind:'resource',asset:img.asset,title:img.title,
      description:'CAT source figure required by a published native topic set.',metadata:null,file,bytes:img.bytes.length});
  }
  const manifest=path.join(stage,'publish-manifest.json');
  fs.mkdirSync(stage,{recursive:true}); fs.writeFileSync(manifest,JSON.stringify(rows,null,2));
  return {manifest, mocks:sets.length, questions:allIds.length, uniqueQuestions:uniqueIds.size, distinctUnscoredQuestions:uniqueVoidQuestions, unscoredPlacements:voidInclusions, figures:imageAssets.size,
    files:rows.length, bytes:rows.reduce((n,r)=>n+r.bytes,0), rows:rows.map(({asset,kind,title,file,bytes})=>({asset,kind,title,file,bytes}))};
}
if (require.main===module) {
  const stage=path.resolve(process.argv[2] || path.join(ROOT,'b2-staging','cat-topic-wise'));
  try {console.log(JSON.stringify(build(stage),null,2));} catch(e) {console.error(e.message);process.exitCode=1;}
}
module.exports={build};
