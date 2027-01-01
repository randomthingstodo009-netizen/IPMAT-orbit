const fs=require('fs'),vm=require('vm'),cp=require('child_process'),assert=require('assert');
cp.execFileSync('./node_modules/.bin/esbuild',['supabase/functions/onedrive-content/index.ts','--format=iife','--target=es2022','--outfile=/tmp/onedrive-probe-bundle.js']);
const config={SUPABASE_URL:'https://project.supabase.co',SUPABASE_SERVICE_ROLE_KEY:'service',SUPABASE_ANON_KEY:'anon',MICROSOFT_CLIENT_ID:'client-id',MICROSOFT_CLIENT_SECRET:'client-secret',MICROSOFT_REDIRECT_URI:'https://project.supabase.co/functions/v1/onedrive-content',ONEDRIVE_DRIVE_ID:'Drive-1',ONEDRIVE_ROOT_FOLDER_ID:'Root-1',ONEDRIVE_TOKEN_ENCRYPTION_KEY:Buffer.alloc(32).toString('base64'),ONEDRIVE_ADMIN_ADDITIONAL_EMAILS:'admin@example.com'};
let handler, oauthRow=null, privateState={}, tokenMode='success';
const logs=[];
const fetchMock=async (input,init={})=>{
 const url=new URL(String(input));
 if(url.pathname==='/auth/v1/user') return Response.json({id:'user-1',email:'admin@example.com',email_confirmed_at:'2026-01-01'});
 if(url.pathname==='/rest/v1/orbit_onedrive_oauth_states') {
   if(init.method==='POST'){oauthRow=JSON.parse(init.body);return new Response(null,{status:201});}
   if(init.method==='DELETE'){oauthRow=null;return new Response(null,{status:204});}
   return Response.json(oauthRow?[oauthRow]:[]);
 }
 if(url.pathname==='/rest/v1/orbit_onedrive_private_state') {
   const key=url.searchParams.get('state_key')?.replace(/^eq\./,'');
   if(init.method==='POST'){const row=JSON.parse(init.body);privateState[row.state_key]=row.state_value;return new Response(null,{status:201});}
   return Response.json(privateState[key]?[{state_value:privateState[key]}]:[]);
 }
 if(url.hostname==='login.microsoftonline.com') {
   if(tokenMode==='invalid_client')return Response.json({error:'invalid_client',error_description:'AADSTS7000215: invalid client secret. Trace ID: 0123456789abcdef0123456789abcdef, Correlation ID: abcdef0123456789abcdef0123456789, Timestamp: 2026-12-18T12:00:00Z'}, {status:401});
   return Response.json({access_token:'ACCESS_SECRET',refresh_token:'REFRESH_SECRET',expires_in:3600});
 }
 if(url.hostname==='graph.microsoft.com'&&url.pathname==='/v1.0/me/drive')return Response.json({id:'Drive-1',driveType:'personal'});
 if(url.hostname==='graph.microsoft.com'&&url.pathname.includes('/items/Root-1'))return Response.json({id:'Root-1',folder:{}});
 throw new Error('Unexpected fetch '+url.href);
};
const context={Deno:{env:{get:k=>config[k]},serve:f=>handler=f},fetch:fetchMock,Request,Response,Headers,URL,URLSearchParams,TextEncoder,TextDecoder,Uint8Array,ArrayBuffer,Date,Math,JSON,console:{error:(x)=>logs.push(x)},crypto:require('crypto').webcrypto,btoa:s=>Buffer.from(s,'binary').toString('base64'),atob:s=>Buffer.from(s,'base64').toString('binary')};
vm.runInNewContext(fs.readFileSync('/tmp/onedrive-probe-bundle.js','utf8'),context);
(async()=>{
 let r=await handler(new Request('https://project.supabase.co/functions/v1/onedrive-content?action=sync'));
 assert.equal(r.status,405);assert.equal(r.headers.get('allow'),'POST');
 r=await handler(new Request('https://project.supabase.co/functions/v1/onedrive-content?action=connect',{method:'POST',headers:{Authorization:'Bearer test'}}));
 assert.equal(r.status,200);let auth=await r.json();assert(auth.authorizeUrl);
 let state=new URL(auth.authorizeUrl).searchParams.get('state');assert(state&&oauthRow);
 r=await handler(new Request('https://wrong.example/functions/v1/onedrive-content?code=ignored&state='+state));
 assert.equal(r.status,400);assert(oauthRow,'mismatched callback URI must not consume pending OAuth state');
 tokenMode='invalid_client';
 r=await handler(new Request(config.MICROSOFT_REDIRECT_URI+'?code=one-time-code&state='+state));let error=await r.json();
 assert.equal(error.reason,'microsoft_client_configuration');assert.equal(error.aadsts_code,'AADSTS7000215');assert(oauthRow,'pending OAuth state survives invalid_client');assert(!JSON.stringify(error).includes('one-time-code'));
 tokenMode='success';
 r=await handler(new Request(config.MICROSOFT_REDIRECT_URI+'?code=one-time-code&state='+state));let success=await r.json();
 assert.equal(success.connected,true);assert.equal(oauthRow,null);assert(privateState.graph_refresh_token);assert(!JSON.stringify(privateState).includes('REFRESH_SECRET'));
 console.log('PASS GET sync method gate; additive-admin OAuth start/PKCE; invalid_client AADSTS safe diagnostics and state retained; successful token/drive/root flow; tokens encrypted at rest.');
})().catch(e=>{console.error(e);process.exit(1)});
