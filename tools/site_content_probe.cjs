// Local security and read-path checks. B2 and Supabase are mocked.
const fs = require('fs');
const vm = require('vm');
const assert = require('assert');
const crypto = require('crypto');
const bytes = Buffer.from('{"hello":"orbit"}');
const digest = crypto.createHash('sha256').update(bytes).digest('hex');
const name = `site-assets/sha256-${digest}.json`;
let entry, requests, env, wrongBytes;
const source = fs.readFileSync('supabase/functions/site-content/index.ts', 'utf8');
async function mockFetch(url) {
  requests++;
  if (url.endsWith('orbit_site_content_permit')) return Response.json(true);
  if (url.endsWith('orbit_site_content_credentials')) return Response.json({orbit_site_b2_bucket_id:'site', orbit_site_b2_key_id:'id', orbit_site_b2_application_key:'secret'});
  if (url.endsWith('b2_authorize_account')) return Response.json({accountId:'acct', authorizationToken:'token', apiInfo:{storageApi:{apiUrl:'https://b2', downloadUrl:'https://download', bucketId:'site'}}});
  if (url.endsWith('b2_list_buckets')) return Response.json({buckets:[{bucketId:'site', bucketType:'allPrivate'}]});
  if (url.endsWith('b2_list_file_names')) return Response.json({files:[{fileName:name, action:'upload', fileId:'file', contentLength:bytes.length}]});
  if (url.startsWith('https://download/')) return new Response(wrongBytes ? Buffer.alloc(bytes.length) : bytes);
  throw Error('unexpected request');
}
const context = { Deno:{env:{get:k=>env[k]},serve:fn=>entry=fn}, Response, Request, URL, Uint8Array,
  crypto:crypto.webcrypto, btoa, fetch:mockFetch, console };
vm.runInNewContext(source, context);
function req(asset) { return new Request('https://example.test/?asset=' + encodeURIComponent(asset)); }
(async () => {
  env = {SUPABASE_URL:'https://test.supabase.co', SUPABASE_SERVICE_ROLE_KEY:'service', B2_BUCKET_ID:'student'};
  requests=0; assert.equal((await entry(req('../student/file'))).status,400); assert.equal(requests,0);
  env.B2_BUCKET_ID='site'; assert.equal((await entry(req(name))).status,503); assert.equal(requests,2);
  env.B2_BUCKET_ID='student'; let ok=await entry(req(name)); assert.equal(ok.status,200); assert.equal(await ok.text(),bytes.toString());
  assert.equal(ok.headers.get('x-content-type-options'),'nosniff');
  assert.equal(ok.headers.get('content-type'),'application/json; charset=utf-8');
  wrongBytes=true; assert.equal((await entry(req(name))).status,502);
  assert.equal((await entry(new Request('https://example.test/',{method:'POST'}))).status,405);
  console.log('site-content proxy checks passed');
})().catch(e => { console.error(e); process.exitCode=1; });
