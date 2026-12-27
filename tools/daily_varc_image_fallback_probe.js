// Safeguards for the explicitly labeled AI-scene fallback on Daily VARC.
const fs = require('node:fs');
const worker = fs.readFileSync('supabase/functions/daily-varc-image-worker/index.ts', 'utf8');
const cards = fs.readFileSync('src/daily-varc.js', 'utf8');
const catalog = fs.readFileSync('src/daily-varc-images.js', 'utf8');
const assert = (ok, message) => { if (!ok) throw new Error(message); };
const generated = worker.slice(worker.indexOf('async function generatedPhoto'), worker.indexOf('\nasync function b2Credentials'));
assert(worker.includes("if (!photo) photo = await generatedPhoto(word, openRouterKey, geminiKey)"), 'Generate only after curated/licensed-photo paths miss');
assert(generated.includes('photorealistic editorial scene') && generated.includes('topic-specific'), 'Generated prompt must call for realistic, literal, topic-specific imagery');
assert(generated.includes('google/gemini-3.1-flash-lite-image') && !generated.includes('gemini-2.5-flash-image'), 'OpenRouter must use the supported current image model');
assert(generated.includes("imageType: 'ai-generated-scene'") && generated.includes("sourceId: 'ai-generated:' + word.term_key"), 'Generated catalog metadata must be explicitly typed and uniquely identifiable');
assert(generated.includes("throw Error('image-generation-failed'"), 'Provider errors must fail rather than silently substitute vector artwork');
assert(generated.includes("failures.push('openrouter:'") && generated.includes("failures.push('gemini:'") && generated.includes('failures.join(\'|\')'), 'Record each provider failure separately for auth diagnostics');
assert(!generated.includes('drawCardPng') && !generated.includes('orbit-illustration:'), 'Do not count illustrations as fallback coverage');
assert(worker.includes('image_type: photo.imageType'), 'Persist the image type in catalog metadata');
assert(catalog.includes("generated: m.image_type === 'ai-generated-scene'"), 'Client must recognize generated entries');
assert(cards.includes("el('strong', 'dv-generated-label', 'AI-generated scene')"), 'Rendered caption must visibly identify generated scenes');
assert(cards.includes("photo.generated ? 'AI-generated scene for ' : ''"), 'Generated scenes must be identified accessibly in alt text');
console.log('Daily VARC generated-image fallback probe — 8 checks passed.');
