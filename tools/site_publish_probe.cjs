const fs=require('fs'),vm=require('vm'),assert=require('assert'),crypto=require('crypto');
let handler, count=0, auth=true, sameBucket=false, uploaded=false;
const data=Buffer.from('{"question":"example"}');
async function fetchMock(url,init={}) {
  count++;
  if(url.endsWith('orbit_verify_site_publisher')) return Response.json(auth);
  if(url.endsWith('orbit_site_content_credentials')) return Response.json({orbit_site_b2_bucket_id:sameBucket?'student':'site',orbit_site_b2_key_id:'id',orbit_site_b2_application_key:'secret'});
  if(url.endsWith('b2_authorize_account')) return Response.json({accountId:'acct',authorizationToken:'token',apiInfo:{storageApi:{apiUrl:'https://b2',bucketId:'site'}}});
  if(url.endsWith('b2_list_buckets')) return Response.json({buckets:[{bucketId:'site',bucketType:'allPrivate'}]});
  if(url.endsWith('b2_get_upload_url')) return Response.json({uploadUrl:'https://upload',authorizationToken:'up'});
  if(url==='https://upload') { uploaded=true; return Response.json({bucketId:'site',fileName:decodeURIComponent(init.headers['X-Bz-File-Name'])}); }
  throw Error('unexpected request');
}
const context={Deno:{env:{get:k=>({SUPABASE_URL:'https://example.supabase.co',SUPABASE_SERVICE_ROLE_KEY:'service',B2_BUCKET_ID:'student'}[k])},serve:f=>handler=f},Response,Request,TextDecoder,TextEncoder,Uint8Array,crypto:crypto.webcrypto,fetch:fetchMock,btoa,atob,console};
vm.runInNewContext(fs.readFileSync('supabase/functions/site-publish/index.ts','utf8'),context);
const req=(type,bytes=data)=>new Request('https://example.test/',{method:'POST',headers:{'Content-Type':'application/json','x-orbit-site-publisher-token':'token'},body:JSON.stringify({type,base64:bytes.toString('base64')})});
(async()=>{
  auth=false; assert.equal((await handler(req('json'))).status,401); assert.equal(count,1); auth=true;
  assert.equal((await handler(req('js'))).status,400); assert.equal((await handler(req('pdf'))).status,400); assert.equal((await handler(req('json',Buffer.from('{bad')))).status,400);
  sameBucket=true; assert.equal((await handler(req('json'))).status,503); assert.equal(uploaded,false); sameBucket=false;
  const response=await handler(req('json')); assert.equal(response.status,200); const j=await response.json();
  assert.equal(j.asset,`site-assets/sha256-${crypto.createHash('sha256').update(data).digest('hex')}.json`); assert.equal(uploaded,true);
  console.log('site-publish security and upload checks passed');
})().catch(e=>{console.error(e);process.exitCode=1});
