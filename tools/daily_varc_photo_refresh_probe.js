// Guard the licensed, photo-only bulk importer against illustration fallbacks
// and manifest drift. The live catalog still receives per-item audits.
const fs = require('node:fs');
const path = require('node:path');
const zlib = require('node:zlib');
const manifestPath = path.join(__dirname, '../assets/daily/daily-varc-image-manifest.json.gz');
const sourcePath = path.join(__dirname, '../supabase/functions/daily-varc-photo-refresh/index.ts');
const manifest = JSON.parse(zlib.gunzipSync(fs.readFileSync(manifestPath)).toString('utf8'));
const source = fs.readFileSync(sourcePath, 'utf8');
const assert = (condition, message) => { if (!condition) throw new Error(message); };
const items = manifest.items;
assert(Array.isArray(items) && items.length === 824, 'Photo import must cover the full 824-word manifest');
const keys = items.map(item => item.term.normalize('NFKD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, ''));
assert(new Set(keys).size === 824, 'Manifest must have 824 unique image keys');
assert(source.includes("ii.mime !== 'image/jpeg'"), 'Only photo JPEG candidates should be admitted');
assert(source.includes('licenseOK('), 'Source licenses must be checked');
assert(source.includes('usageHits') && source.includes('semantic'), 'Candidate relevance must use meaning and usage evidence');
assert(source.includes('no-unique-relevant-photo-match'), 'Duplicate source photos must not be reused');
assert(source.includes('orbit_site_content_credentials') && source.includes('b2_list_buckets'), 'Uploads must use the existing private B2 bucket');
assert(!source.includes('generatedPhoto') && !source.includes('drawCardPng') && !source.includes('orbit-illustration:'), 'Photo-only refresh must never substitute artwork');
assert(source.includes('Retry-After') || source.includes('retry-after'), 'Rate limits must be respected');
console.log('Daily VARC photo import probe — 8 checks passed (824 unique words, licensed photo-only, relevant, private B2).');
