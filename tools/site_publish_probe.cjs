const fs=require('fs'),vm=require('vm'),assert=require('assert'),crypto=require('crypto');
let handler, count=0, auth=true, sameBucket=false, uploaded=false, migrationMode=false;
const data=Buffer.from('{"question":"example"}'), migrationData=Buffer.from([255,216,255,217]);
const migrationHash=crypto.createHash('sha256').update(migrationData).digest('hex');
const fallbackAsset=`site-assets/supabase-sha256-${migrationHash}-posterity.jpg`;
async function fetchMock(url,init={}) {
  url=String(url); count++;
  if(url.endsWith('orbit_verify_site_publisher')) return Response.json(auth);
  if(url.endsWith('orbit_site_content_credentials')) return Response.json({orbit_site_b2_bucket_id:sameBucket?'student':'site',orbit_site_b2_key_id:'id',orbit_site_b2_application_key:'secret'});
  if(migrationMode && init.method!=='PATCH' && String(url).includes('/rest/v1/orbit_site_catalog?')) return Response.json([{asset:fallbackAsset,metadata:{term_key:'posterity',image_type:'licensed-photo'}}]);
  if(migrationMode && String(url).includes('/storage/v1/object/orbit-site-assets/')) return new Response(migrationData,{headers:{'Content-Type':'image/jpeg'}});
  if(migrationMode && String(url).includes('/rest/v1/orbit_site_catalog?kind=eq.daily-image&asset=eq.')) return Response.json([{asset:'site-assets/migrated.jpg'}]);
  if(migrationMode && String(url).includes('/functions/v1/site-content?asset=')) return new Response(migrationData,{headers:{'Content-Type':'image/jpeg'}});
  if(url.endsWith('b2_authorize_account')) return Response.json({accountId:'acct',authorizationToken:'token',apiInfo:{storageApi:{apiUrl:'https://b2',bucketId:'site'}}});
  if(url.endsWith('b2_list_buckets')) return Response.json({buckets:[{bucketId:'site',bucketType:'allPrivate'}]});
  if(url.endsWith('b2_get_upload_url')) return Response.json({uploadUrl:'https://upload',authorizationToken:'up'});
  if(url==='https://upload') { uploaded=true; return Response.json({bucketId:'site',fileName:decodeURIComponent(init.headers['X-Bz-File-Name'])}); }
  throw Error('unexpected request');
}
const context={Deno:{env:{get:k=>({SUPABASE_URL:'https://example.supabase.co',SUPABASE_SERVICE_ROLE_KEY:'service',B2_BUCKET_ID:'student'}[k])},serve:f=>handler=f},Response,Request,TextDecoder,TextEncoder,Uint8Array,URL,URLSearchParams,AbortSignal,crypto:crypto.webcrypto,fetch:fetchMock,btoa,atob,console};
vm.runInNewContext(fs.readFileSync('supabase/functions/site-publish/index.ts','utf8'),context);
const req=(type,bytes=data)=>new Request('https://example.test/',{method:'POST',headers:{'Content-Type':'application/json','x-orbit-site-publisher-token':'token'},body:JSON.stringify({type,base64:bytes.toString('base64')})});
(async()=>{
  auth=false; assert.equal((await handler(req('json'))).status,401); assert.equal(count,1); auth=true;
  assert.equal((await handler(req('js'))).status,400); assert.equal((await handler(req('pdf'))).status,400); assert.equal((await handler(req('json',Buffer.from('{bad')))).status,400);
  sameBucket=true; assert.equal((await handler(req('json'))).status,503); assert.equal(uploaded,false); sameBucket=false;
  const response=await handler(req('json')); assert.equal(response.status,200); const j=await response.json();
  assert.equal(j.asset,`site-assets/sha256-${crypto.createHash('sha256').update(data).digest('hex')}.json`); assert.equal(uploaded,true);
  migrationMode=true; uploaded=false;
  const migration=await handler(new Request('https://example.test/',{method:'POST',headers:{'Content-Type':'application/json','x-orbit-site-publisher-token':'token'},body:JSON.stringify({migrate_daily_images:true,limit:1})}));
  const migrated=await migration.json(); assert.equal(migration.status,200); assert.equal(migrated.migrated,1); assert.equal(migrated.pending,0); assert.equal(uploaded,true);
  console.log('site-publish security, upload, and B2 image migration checks passed');
})().catch(e=>{console.error(e);process.exitCode=1});
