#!/usr/bin/env node
// Export the already checked-in CAT 2025 partial extracts as explicitly
// unscored B2 reading resources. No answer keys are written to these packs.
const fs = require('fs');
const path = require('path');
const vm = require('vm');
const root = path.resolve(__dirname, '..');
const outDir = path.resolve(process.argv[2] || path.join(root, 'b2-staging'));
const window = {};
const context = vm.createContext({window});
for (const file of ['src/mock-data.js', 'src/cat-pyq-data.js']) {
  vm.runInContext(fs.readFileSync(path.join(root, file), 'utf8'), context, {filename:file});
}
const data = window.ORBIT_MOCK_DATA;
if (!data) throw new Error('CAT mock data did not load');
const figureFiles = {
  'cat2025-tariff-radar': 'src/assets/cat-2025-slot1-dilr-tariff-radar.png',
  'cat2025-tariffs': 'src/assets/cat-2025-slot1-dilr-tariffs.png',
  'cat2025-research': 'src/assets/cat-2025-slot2-dilr-research.png',
  'cat2025-puzzle-progress': 'src/assets/cat-2025-slot3-dilr-puzzle-progress.png',
};
const slotNotes = {
  1: 'Slot 1 also has a documented mismatch between the local export and a 2IIM mixture-question version. This pack keeps only the local-export version; no key is assigned.',
  2: 'Slot 2 source text contains OCR damage and incomplete exhibit/text fidelity; missing material is not reconstructed.',
  3: 'Slot 3 source text contains OCR damage and incomplete exhibit/text fidelity; missing material is not reconstructed.',
};
fs.mkdirSync(outDir, {recursive:true});
const summary = [];
for (let slot = 1; slot <= 3; slot++) {
  const paper = data.papers.find(p => p.id === `cat-pyq-2025-slot-${slot}`);
  if (!paper) throw new Error(`Missing CAT 2025 Slot ${slot} source extract`);
  const ids = paper.sections.flatMap(section => section.questionIds);
  const usedFigures = new Map();
  const questions = ids.map((id, index) => {
    const q = data.bank[id];
    if (!q || q.void !== true) throw new Error(`${id} is missing or unexpectedly scored`);
    const exhibitIds = [];
    const refs = Array.isArray(q.figures) ? q.figures : q.figures ? [q.figures] : [];
    for (const ref of refs) {
      const assetId = ref?.spec?.asset;
      const source = figureFiles[assetId];
      if (!source) throw new Error(`${id} references unknown figure ${assetId}`);
      if (!usedFigures.has(assetId)) {
        const bytes = fs.readFileSync(path.join(root, source));
        usedFigures.set(assetId, {
          id:assetId,
          src:`data:image/png;base64,${bytes.toString('base64')}`,
          alt:assetId === 'cat2025-tariff-radar' ? 'CAT 2025 Slot 1: import tariff percentage radar chart.'
            : assetId === 'cat2025-tariffs' ? 'CAT 2025 Slot 1: import tariff amounts bar chart.'
              : assetId === 'cat2025-research' ? 'CAT 2025 Slot 2: research chart exhibit.'
                : 'CAT 2025 Slot 3: puzzle progress chart exhibit.',
          caption:'Source exhibit retained as an image; the surrounding extract remains partial and unscored.',
        });
      }
      exhibitIds.push(assetId);
    }
    const passage = q.passage ? `${q.passage}\n\n` : '';
    const question = `${passage}${q.prompt}`;
    if (question.length > 12000) throw new Error(`${id} exceeds the resource reader text bound`);
    return {
      id:`cat-2025-slot-${slot}-${String(index + 1).padStart(2, '0')}`,
      question,
      ...(Array.isArray(q.options) ? {options:q.options.slice()} : {}),
      explanation:'No answer key is included; this source-extract item is unscored.',
      ...(exhibitIds.length ? {figures:[...new Set(exhibitIds)]} : {}),
    };
  });
  const figureCount = usedFigures.size;
  const missing = paper.notes.find(note => /Missing question numbers/i.test(note)) || '';
  const body = [
    `CAT 2025 Slot ${slot} · secondary-source text extract · ${questions.length} available question records.`,
    'This is an incomplete source extract, not a complete paper and not an official IIM response sheet. The accessible source/export is OCR- and layout-damaged in places. No answer key is included; all items are unscored.',
    'Do not infer missing question text, answer choices, exhibits, or keys. Figures shown here are only those preserved in the supplied extract.',
    missing,
    slotNotes[slot],
  ].filter(Boolean).join('\n\n');
  const pack = {version:1, body, questions, figures:[...usedFigures.values()]};
  const filename = `cat-2025-slot-${slot}-partial-unscored.json`;
  const target = path.join(outDir, filename);
  fs.writeFileSync(target, JSON.stringify(pack));
  const bytes = fs.statSync(target).size;
  if (bytes > 3 * 1024 * 1024) throw new Error(`${filename} exceeds the B2 publisher's 3 MiB limit`);
  summary.push({slot, questions:questions.length, figures:figureCount, bytes, maxQuestionText:Math.max(...questions.map(q=>q.question.length)), filename:target});
}
console.log(JSON.stringify(summary, null, 2));
