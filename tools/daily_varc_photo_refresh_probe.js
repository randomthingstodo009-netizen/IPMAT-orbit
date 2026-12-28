// Guard the legacy refresh endpoint's handoff into the internet-photo-only worker.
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
assert(adapter.includes('Internet photo refresh handoff started') && adapter.includes('completed: 0, failed: 0'), 'Existing photo-only job must safely restart on its pinned full manifest');
assert(adapter.includes('all.slice(0, BATCH)') && adapter.includes('remaining: all.slice(BATCH)'), 'Handoff must replay every word, not only old pending items');
assert(adapter.includes('orbit_verify_site_publisher') && adapter.includes('x-orbit-worker-key'), 'Public and internal calls must retain server-side authentication');
assert(worker.includes('https://commons.wikimedia.org/w/api.php') && worker.includes('https://api.openverse.org/v1/images/') && worker.includes('async function photo('), 'Search Commons and Openverse for internet-hosted photos');
assert(worker.includes("throw Error('no-matching-reusable-internet-photo')") && !worker.includes('generatedPhoto'), 'Never substitute generated art when no safe internet photo matches');
assert(worker.includes('kind:') && worker.includes('present.has(w.term_key)'), 'Do not duplicate already-cataloged term photos during resume');
console.log('Daily VARC image handoff probe — 8 checks passed (824 words, internet photos only).');
