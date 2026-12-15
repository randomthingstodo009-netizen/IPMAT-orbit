const {JSDOM}=require('jsdom'), fs=require('fs'), assert=require('assert');
const source=fs.readFileSync('src/site-resources.js','utf8');
const hash='a'.repeat(64), asset=`site-assets/sha256-${hash}.json`;
async function scenario(rows,fail=false) {
  const d=new JSDOM('<section id="site-resources" hidden><div id="site-resources-list"></div></section>',{runScripts:'outside-only',url:'https://orbit.test/'});
  const w=d.window;w.ORBIT_CONFIG={supabaseUrl:'https://project.supabase.co',supabaseKey:'public'};
  w.fetch=async url=>{ if(fail) throw Error('offline'); if(url.includes('orbit_site_catalog'))return {ok:true,json:async()=>rows};
    return {ok:true,json:async()=>({body:'B2 resource example',questions:[{question:'What is 2 + 2?',options:['3','4'],explanation:'Four'}]})}; };
  w.eval(source); await new Promise(resolve=>setTimeout(resolve,0)); return d;
}
(async()=>{
  let d=await scenario([]);assert.equal(d.window.document.querySelector('section').hidden,true);d.window.close();
  d=await scenario([],true);assert.equal(d.window.document.querySelector('section').hidden,true);d.window.close();
  d=await scenario([{asset,title:'<img src=x onerror=alert(1)>',description:'Example'}]);
  const doc=d.window.document;assert.equal(doc.querySelector('section').hidden,false);assert.equal(doc.querySelector('h3').textContent,'<img src=x onerror=alert(1)>');assert.equal(doc.querySelector('img'),null);
  doc.querySelector('button').click();await new Promise(resolve=>setTimeout(resolve,0));assert.match(doc.body.textContent,/B2 resource example/);assert.match(doc.body.textContent,/What is 2 \+ 2/);d.window.close();
  d=await scenario([{asset:'../private.pdf',title:'bad'}]);assert.equal(d.window.document.querySelector('section').hidden,true);d.window.close();
  console.log('site resources display, safety and offline checks passed');
})().catch(e=>{console.error(e);process.exitCode=1});
