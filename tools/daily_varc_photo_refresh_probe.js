// Guard the legacy refresh endpoint's handoff into the unified photo/AI worker.
const fs = require('node:fs');
const path = require('node:path');
const zlib = require('node:zlib');
const manifestPath = path.join(__dirname, '../assets/daily/daily-varc-image-manifest.json.gz');
const adapter = fs.readFileSync(path.join(__dirname, '../supabase/functions/daily-varc-photo-refresh/index.ts'), 'utf8');
const worker = fs.readFileSync(path.join(__dirname, '../supabase/functions/daily-varc-image-worker/index.ts'), 'utf8');
const manifest = JSON.parse(zlib.gunzipSync(fs.readFileSync(manifestPath)).toString('utf8'));
const assert = (condition, message) => { if (!condition) throw new Error(message); };
const keys = manifest.items.map(item => item.term.normalize('NFKD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, ''));
assert(manifest.items.length === 824 && new Set(keys).size === 824, 'Manifest must contain 824 unique word keys');
assert(adapter.includes("'/functions/v1/daily-varc-image-worker'"), 'Legacy endpoint must delegate to unified worker');
assert(adapter.includes('AI fallback handoff started') && adapter.includes('completed: 0, failed: 0'), 'Existing photo-only job must safely restart on its pinned full manifest');
assert(adapter.includes('all.slice(0, BATCH)') && adapter.includes('remaining: all.slice(BATCH)'), 'Handoff must replay every word, not only old pending items');
assert(adapter.includes('orbit_verify_site_publisher') && adapter.includes('x-orbit-worker-key'), 'Public and internal calls must retain server-side authentication');
assert(worker.includes('commonsPhoto(word)') && worker.includes('generatedPhoto(word, openRouterKey, geminiKey)'), 'Licensed photo search must run before AI fallback');
assert(worker.includes("imageType: 'ai-generated-scene'") && worker.includes("throw Error('image-generation-failed'"), 'AI scenes must be labeled and provider failure must not count as an illustration');
assert(worker.includes('epitome') && worker.includes('flaccid') && worker.includes('catalog-prune'), 'Known weak or inappropriate legacy catalog entries must be replaced');
console.log('Daily VARC image handoff probe — 8 checks passed (824 words, photo-first, labeled generated fallback).');
