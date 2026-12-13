#!/usr/bin/env node
/* Merges replacement sentence arrays into the spec files under --new, then the
   normal applier is re-run. Sentences are replaced whole, in reading order, so
   the printed scramble and the key are recomputed from them. */
'use strict';
const fs = require('fs');
const path = require('path');
const specDir = process.argv[2];
const patch = JSON.parse(fs.readFileSync(process.argv[3], 'utf8'));
const files = fs.readdirSync(specDir).filter((f) => f.endsWith('.json'));
let hit = 0;
for (const f of files) {
  const p = path.join(specDir, f);
  const d = JSON.parse(fs.readFileSync(p, 'utf8'));
  let changed = false;
  for (const [id, sents] of Object.entries(patch)) {
    if (!d[id]) continue;
    if (sents.length !== d[id].s.length) {
      console.error(id + ': patch has ' + sents.length + ' sentences, item has ' + d[id].s.length);
      process.exit(1);
    }
    d[id].s = sents;
    changed = true;
    hit++;
  }
  if (changed) fs.writeFileSync(p, JSON.stringify(d, null, 1));
}
console.log('patched ' + hit + ' items of ' + Object.keys(patch).length);
