const fs = require('node:fs'), vm = require('node:vm'), assert = require('node:assert/strict'), crypto = require('node:crypto');
const src = f => fs.readFileSync(f, 'utf8');
const context = {window:{ORBIT_CONFIG:{supabaseUrl:'https://test.supabase.co',supabaseKey:'public'},crypto:crypto.webcrypto},
  TextDecoder, Uint8Array, AbortController, setTimeout, clearTimeout, console, fetch: async () => { throw Error("not mocked"); }};
vm.createContext(context);
vm.runInContext(src('src/daily-qa-data.js'), context);
vm.runInContext(src('src/daily-varc-data.js'), context);
vm.runInContext(src('src/b2-learning.js'), context);
const b2=context.window.ORBIT_B2_LEARNING;
const originalQa=JSON.stringify(context.window.ORBIT_DAILY_QA.days[0]);
const originalVarc=JSON.stringify(context.window.ORBIT_DAILY.lessons[0]);
const qa=JSON.parse(originalQa), varc=JSON.parse(originalVarc); qa.day=61;varc.day=61;
const day={version:1,day:61,qa,varc};
const lesson={version:1,lesson:{id:'b2-test',subject:'QA',title:'Example',body:'Safe <b>text</b>'}};
const files = new Map();
function put(o) {const b=Buffer.from(JSON.stringify(o)); const name='site-assets/sha256-'+crypto.createHash('sha256').update(b).digest('hex')+'.json';files.set(name,b);return name;}
const dayName=put(day), lessonName=put(lesson);
let dailyRows=[{asset:dayName,metadata:{day:61}}], lessonRows=[{asset:lessonName,metadata:{id:'b2-test',subject:'QA',title:'Example'}}], failAsset=false;
context.fetch=async url=>{
  if (url.includes('kind=eq.daily')) return Response.json(dailyRows);
  if (url.includes('kind=eq.lesson')) return Response.json(lessonRows);
  const name=new URL(url).searchParams.get('asset');
  if (failAsset) throw Error('offline');
  return new Response(files.get(name));
};
(async()=>{
  assert.equal(b2.enabled,true);
  const entries=await b2.lessons('QA');assert.equal(entries.length,1); assert.equal((await b2.lessons('VARC')).length,0);
  assert.equal((await b2.lesson(entries[0])).body,'Safe <b>text</b>');
  await b2.prepareDaily();
  assert.equal(context.window.ORBIT_DAILY_QA.days.length,61);assert.equal(context.window.ORBIT_DAILY.lessons.length,61);
  assert.equal(JSON.stringify(context.window.ORBIT_DAILY_QA.days[0]),originalQa);assert.equal(JSON.stringify(context.window.ORBIT_DAILY.lessons[0]),originalVarc);
  await b2.prepareDaily();assert.equal(context.window.ORBIT_DAILY_QA.days.length,61,'no duplicates');
  const bad=structuredClone(day);bad.day=62;bad.qa.day=62;bad.varc.day=62;bad.qa.questions[0].answer=100;
  dailyRows.push({asset:put(bad),metadata:{day:62}});
  await assert.rejects(b2.prepareDaily());assert.equal(context.window.ORBIT_DAILY_QA.days.length,61);assert.equal(context.window.ORBIT_DAILY.lessons.length,61);
  const badLesson=structuredClone(lesson);badLesson.lesson.title='changed';files.set(lessonName,Buffer.from(JSON.stringify(badLesson)));
  await assert.rejects(b2.lesson(entries[0]),/integrity/);
  failAsset=true; await assert.rejects(b2.prepareDaily());assert.equal(context.window.ORBIT_DAILY_QA.days.length,61);
  console.log('B2 Learn and Daily: integrity, validation, fallback, identity and shared numbering passed.');
})().catch(e=>{console.error(e);process.exitCode=1});
