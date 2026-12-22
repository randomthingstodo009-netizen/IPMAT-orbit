/* Interactive renderer for the single authored Percentages pilot chapter. */
(() => {
  'use strict';
  const chapter = window.ORBIT_PERCENTAGE_CHAPTER;
  if (!chapter || !Array.isArray(chapter.lessons) || chapter.lessons.length !== 8) return;
  const BASE_KEY = 'orbit.learning.percentages.v1';
  const masterclasses = window.ORBIT_PERCENTAGE_LECTURES || [];
  const questions = {
    intro: [
      {level:'Beginner',prompt:'Find 15% of 240.',answer:36,solution:['15% = 15/100 = 0.15.','0.15 × 240 = 36.','So 15% of 240 is 36.']},
      {level:'Intermediate',prompt:'A club has 80 members; 28 attend a meeting. What percentage attended?',answer:35,solution:['Part = 28; whole = 80.','28/80 = 7/20 = 0.35.','0.35 × 100% = 35%.']},
      {level:'Advanced',prompt:'A value is 18% of 350. Find the value.',answer:63,solution:['18% = 0.18.','0.18 × 350 = 63.','Check: 10% is 35 and 8% is 28; total 63.']}
    ],
    conversions: [
      {level:'Beginner',prompt:'Convert 7/20 to a percentage.',answer:35,solution:['7/20 = 0.35.','Multiply by 100%: 0.35 × 100% = 35%.']},
      {level:'Intermediate',prompt:'Write 0.625 as a simplified fraction and a percentage. Enter the percentage number.',answer:62.5,solution:['0.625 = 625/1000.','Divide numerator and denominator by 125: 5/8.','0.625 × 100% = 62.5%.']},
      {level:'Advanced',prompt:'Convert 11/16 to a percentage.',answer:68.75,solution:['1/16 = 6.25%.','11 × 6.25% = 68.75%.','Therefore 11/16 = 68.75%.']}
    ],
    'increase-decrease': [
      {level:'Beginner',prompt:'Increase ₹600 by 12%. Enter the new amount.',answer:672,solution:['12% of 600 = 72.','Add the increase: 600 + 72 = 672.','The new amount is ₹672.']},
      {level:'Intermediate',prompt:'A price falls from ₹2,000 to ₹1,700. Find the percentage decrease.',answer:15,solution:['Decrease = 2,000 − 1,700 = 300.','Compare with the original: 300/2,000 × 100%.','= 15% decrease.']},
      {level:'Advanced',prompt:'A quantity becomes 1.32 times its original value. What is the percentage increase?',answer:32,solution:['1.32 times the original means 132% of the original.','Increase = 132% − 100%.','So the increase is 32%.']}
    ],
    successive: [
      {level:'Beginner',prompt:'A ₹500 item rises by 10%, then falls by 10%. Enter the final price.',answer:495,solution:['After the rise: 500 × 1.10 = 550.','The fall is 10% of 550 = 55.','550 − 55 = ₹495.']},
      {level:'Intermediate',prompt:'A value rises 25% and then falls 20%. What is the net percentage change?',answer:0,solution:['Rise factor = 1.25; fall factor = 0.80.','Combined factor = 1.25 × 0.80 = 1.00.','The final value equals the start: net change 0%.']},
      {level:'Advanced',prompt:'An investment falls 20%, then rises 25%. What is its net percentage change?',answer:0,solution:['Fall factor = 0.80; rise factor = 1.25.','Combined factor = 0.80 × 1.25 = 1.00.','The final value is unchanged: 0% net change.']}
    ],
    comparison: [
      {level:'Beginner',prompt:'By what percentage is 540 greater than 450?',answer:20,solution:['Difference = 540 − 450 = 90.','The comparison base is 450.','90/450 × 100% = 20%.']},
      {level:'Intermediate',prompt:'A is 50% more than B. By what percentage is B less than A?',answer:33.333, tolerance:0.02,solution:['Set B = 100, so A = 150.','Difference = 50; now compare with A.','50/150 × 100% = 33 1/3%.']},
      {level:'Advanced',prompt:'A rate moves from 24% to 30%. What is its relative percentage increase? (Not percentage points.)',answer:25,solution:['Change = 30 − 24 = 6 percentage points.','Relative increase = 6/24 × 100%.','= 25%.']}
    ],
    growth: [
      {level:'Beginner',prompt:'A town of 12,000 grows 5% for one year. Enter the new population.',answer:12600,solution:['Growth factor = 1.05.','12,000 × 1.05 = 12,600.']},
      {level:'Intermediate',prompt:'A population of 10,000 grows 10% each year for two years. Enter the final population.',answer:12100,solution:['Year 1: 10,000 × 1.10 = 11,000.','Year 2: 11,000 × 1.10 = 12,100.','Equivalently, 10,000 × 1.1² = 12,100.']},
      {level:'Advanced',prompt:'A population becomes 1.69 times its initial size in two years at a constant rate. Find the annual growth rate.',answer:30,solution:['Let the yearly multiplier be m. Then m² = 1.69.','m = √1.69 = 1.3.','A multiplier of 1.3 means 30% annual growth.']}
    ],
    reverse: [
      {level:'Beginner',prompt:'After a 25% discount, a lamp costs ₹900. Find its original price.',answer:1200,solution:['The discount leaves 75% = 0.75 of the original.','Original = 900 ÷ 0.75.','= ₹1,200. Check: 25% of 1,200 is 300; 1,200 − 300 = 900.']},
      {level:'Intermediate',prompt:'After a 20% increase, a value is 1,440. Find its original value.',answer:1200,solution:['After the rise, final = 120% of original = 1.2 × original.','Original = 1,440 ÷ 1.2.','= 1,200.']},
      {level:'Advanced',prompt:'After two years of 10% annual growth, a population is 14,520. Find its starting population.',answer:12000,solution:['Two-year multiplier = 1.1² = 1.21.','Starting population = 14,520 ÷ 1.21.','= 12,000. Check: 12,000 × 1.21 = 14,520.']}
    ],
    'profit-loss': [
      {level:'Beginner',prompt:'An item bought for ₹800 is sold for ₹920. Find the profit percentage.',answer:15,solution:['Profit = 920 − 800 = ₹120.','Profit percentage uses cost price: 120/800 × 100%.','= 15%.']},
      {level:'Intermediate',prompt:'An item marked ₹1,500 has a 12% discount. Enter its selling price.',answer:1320,solution:['Discount = 12% of 1,500 = ₹180.','Selling price = 1,500 − 180.','= ₹1,320.']},
      {level:'Advanced',prompt:'Cost is ₹800. The item is marked 50% above cost and then discounted 20%. Find the profit percentage.',answer:20,solution:['Marked price = 800 × 1.50 = ₹1,200.','Selling price = 1,200 × 0.80 = ₹960.','Profit = 960 − 800 = ₹160.','Profit percentage = 160/800 × 100% = 20%.']}
    ]
  };
  const text = (tag, cls, value) => { const n=document.createElement(tag); if(cls)n.className=cls; if(value!==undefined)n.textContent=value; return n; };
  const button = (label, cls) => { const b=text('button',cls,label); b.type='button'; return b; };
  function storageKey(){
    try{const session=window.ORBIT_AUTH?.snapshot?.().session;const id=session?.user?.id;return id?BASE_KEY+'.user.'+id:BASE_KEY+'.guest'}catch{return BASE_KEY+'.guest'}
  }
  function load(key){try{const x=JSON.parse(localStorage.getItem(key)||'{}');return x&&typeof x==='object'?x:{}}catch{return {}}}
  let activeKey=storageKey(),state=load(activeKey);
  if(!Array.isArray(state.completed))state.completed=[];
  if(!Array.isArray(state.bookmarks))state.bookmarks=[];
  if(!Array.isArray(state.lectureCompleted))state.lectureCompleted=[];
  if(!state.lecturePositions||typeof state.lecturePositions!=='object')state.lecturePositions={};
  function persist(){try{localStorage.setItem(activeKey,JSON.stringify(state));return true}catch{return false}}
  function chapterProgress(){return Math.round(state.completed.length/chapter.lessons.length*100)}
  function showDialog(){
    activeKey=storageKey();state=load(activeKey);
    if(!Array.isArray(state.completed))state.completed=[];
    if(!Array.isArray(state.bookmarks))state.bookmarks=[];
    if(!Array.isArray(state.lectureCompleted))state.lectureCompleted=[];
    if(!state.lecturePositions||typeof state.lecturePositions!=='object')state.lecturePositions={};
    // A finished lesson is also recorded in Orbit's existing account attempts.
    // Reconcile those real saved attempts after sign-in/device restore.
    try{const attempts=window.ORBIT_AUTH?.snapshot?.().attempts||[];const fromAttempts=attempts.filter(a=>a&&typeof a.refId==='string'&&a.refId.startsWith('percentages-')).map(a=>a.refId.slice('percentages-'.length));state.completed=[...new Set([...state.completed,...fromAttempts])].filter(id=>chapter.lessons.some(x=>x.id===id));persist()}catch{}
    const dialog=document.querySelector('#content-dialog'),body=document.querySelector('#content-dialog-body');
    if(!dialog||!body)return;
    document.querySelector('#content-dialog-eyebrow').textContent='IPMAT ORBIT · QUANTITATIVE ABILITY';
    document.querySelector('#content-dialog-title').textContent='Percentages';
    document.querySelector('#content-dialog-subtitle').textContent='Pilot chapter · 8 lessons · Start from the meaning of percent, then build to IPMAT-level applications.';
    body.replaceChildren();
    renderShelf(body);
    if(typeof dialog.showModal==='function'&&!dialog.open)dialog.showModal();else dialog.setAttribute('open','');
    dialog.scrollTop=0;
  }
  function renderProgress(target){
    const wrap=text('div','pc-progress');
    const line=text('div','pc-progress-line');line.append(text('span','','Chapter progress'),text('strong','',state.completed.length+' / 8 lessons'));
    const track=text('div','pc-progress-track');track.setAttribute('role','progressbar');track.setAttribute('aria-label','Chapter progress');track.setAttribute('aria-valuemin','0');track.setAttribute('aria-valuemax','8');track.setAttribute('aria-valuenow',String(state.completed.length));
    const fill=text('span','');fill.style.width=chapterProgress()+'%';track.append(fill);wrap.append(line,track);target.append(wrap);
  }
  function plainSpeech(value){return String(value||'').replace(/₹/g,' rupees ').replace(/%/g,' percent').replace(/×/g,' times ').replace(/÷/g,' divided by ').replace(/→/g,' to ').replace(/²/g,' squared ').replace(/√/g,' square root of ').replace(/\s+/g,' ').trim()}
  function compileLecture(lecture){
    const parts=[],topicStarts={};let speechChars=0,pauseSeconds=0;
    const add=(kind,title,copy,lessonId,frame)=>{const p={kind,title,text:plainSpeech(copy),lessonId,frame};parts.push(p);if(kind==='talk')speechChars+=p.text.length;if(kind==='pause')pauseSeconds+=p.seconds||0;return p};
    const lessonIds=lecture.lessons||[];
    for(const id of lessonIds){
      const lesson=chapter.lessons.find(x=>x.id===id);if(!lesson)continue;
      topicStarts[id]=parts.length;let frameIndex=0;
      const frame=()=>lesson.film[frameIndex++%lesson.film.length];
      add('talk',lesson.title,lesson.narration,id,frame());
      lesson.explain.forEach(x=>add('talk',x.heading,x.body,id,frame()));
      add('talk','The rules, in plain language',lesson.rules.join('. '),id,frame());
      lesson.examples.forEach(ex=>{
        add('talk',ex.level+' worked example: '+ex.title,ex.prompt,id,frame());
        add('pause','Your turn before the reveal','Try this worked example yourself before listening to the solution.',id,frame(),);
        parts[parts.length-1].seconds=45;pauseSeconds+=45;
        add('talk','Step-by-step solution',ex.steps.join(' '),id,frame());
        add('talk','A second route and a shortcut','Another way: '+ex.alternate+' Shortcut: '+ex.shortcut,id,frame());
      });
      lesson.traps.forEach(x=>add('talk','Watch for this trap',x,id,frame()));
      (questions[id]||[]).forEach(q=>{
        add('talk',q.level+' checkpoint',q.prompt+' Pause here. Write your answer before continuing.',id,frame());
        const pause=add('pause','Solve-along checkpoint',q.prompt,id,frame());pause.seconds=150;pauseSeconds+=150;
        add('talk','Checkpoint solution',q.solution.join(' '),id,frame());
      });
    }
    for(const id of lecture.recapLessons||[]){
      const lesson=chapter.lessons.find(x=>x.id===id);if(!lesson)continue;
      const first=lesson.film[0];add('talk','Chapter recap: '+lesson.title,lesson.narration+' The key rules are: '+lesson.rules.join('. '),id,first);
    }
    (lecture.mixed||[]).forEach((q,i)=>{
      add('talk','Mixed IPMAT challenge '+(i+1),q.prompt+' Make a quick plan and identify the base before you calculate.',null,{title:'Your turn',line:q.prompt,ratio:'PAUSE · SOLVE BEFORE REVEAL',visual:'equation'});
      const pause=add('pause','Mixed challenge pause',q.prompt,null,{title:'Work it out',line:q.prompt,ratio:'YOUR TURN',visual:'equation'});pause.seconds=150;pauseSeconds+=150;
      add('talk','Mixed challenge solution',q.solution.join(' '),null,{title:'Solution',line:'Check the base, multiplier, and final percentage.',ratio:'STEP BY STEP',visual:'equation'});
    });
    add('talk','Masterclass recap',lecture.closing,null,{title:'You did it',line:'Take the habits into your next practice set.',ratio:'BASE · MULTIPLIER · CHECK',visual:'equation'});
    const estimatedMinutes=Math.ceil(speechChars/820+pauseSeconds/60+lessonIds.length*0.7);
    return {parts,topicStarts,estimatedMinutes,speechChars,pauseSeconds};
  }
  function renderLectureLibrary(body){
    const section=text('section','pc-masterclasses');section.append(text('div','pc-masterclass-heading', 'THREE FULL-CHAPTER VIDEO LECTURES'));
    section.append(text('p','pc-masterclass-copy','Each masterclass teaches several topics in order, includes the worked examples and practice solutions, and pauses so you can solve along. Estimated time includes those optional think-time pauses.'));
    masterclasses.forEach((lecture,i)=>{
      const compiled=compileLecture(lecture),card=text('article','pc-masterclass-card');
      card.append(text('span','pc-masterclass-number',(state.lectureCompleted.includes(lecture.id)?'✓ COMPLETE · ':'')+'MASTERCLASS '+String(i+1).padStart(2,'0')));
      card.append(text('h3','',lecture.title),text('p','',lecture.subtitle));
      const meta=text('div','pc-masterclass-meta');meta.append(text('span','',compiled.estimatedMinutes+'–'+(compiled.estimatedMinutes+12)+' min guided lecture'),text('span','',lecture.lessons.length+' topic'+(lecture.lessons.length===1?'':'s')));card.append(meta);
      const start=button('Watch full lecture →','solid-button');start.addEventListener('click',()=>renderLongLecture(body,lecture,compiled));card.append(start);section.append(card);
    });
    body.append(section);
  }
  function renderLongLecture(body,lecture,compiled){
    const parts=compiled.parts,lessonNames=lecture.lessons.map(id=>chapter.lessons.find(x=>x.id===id)?.title||id);
    body.replaceChildren();const top=text('div','pc-lesson-top');const back=button('← Lecture menu','secondary-button');back.addEventListener('click',()=>{stopAll();body.replaceChildren();renderShelf(body)});top.append(back);body.append(top);
    body.append(text('span','pc-masterclass-number','FULL VIDEO MASTERCLASS · '+lecture.lessons.length+' CORE TOPICS'),text('h3','pc-lesson-title',lecture.title),text('p','pc-subtitle',lecture.subtitle));
    const voicePicker=text('section','pc-voice-picker');const voiceLabel=text('label','','Lecture voice · available from your browser/device');const voiceSelect=document.createElement('select');voiceSelect.className='pc-voice-select';voiceSelect.setAttribute('aria-label','Choose the English speech voice');const voiceTry=button('▶ Try voice','secondary-button');const voiceHelp=text('small','pc-voice-help','Choose an English voice and try it before starting. This never creates or downloads a voice.');voiceLabel.append(voiceSelect);voicePicker.append(voiceLabel,voiceTry,voiceHelp);body.append(voicePicker);
    const screen=text('div','pc-video-screen pc-long-screen');screen.setAttribute('aria-live','polite');const screenTop=text('div','pc-video-screen-top');screenTop.append(text('span','pc-video-brand','ORBIT / MASTERCLASS'),text('span','pc-video-indicator','● LIVE TEACHING'));screen.append(screenTop);
    const topic=text('p','pc-long-topic','');screen.append(topic);const visual=text('div','pc-long-visual');screen.append(visual);const equation=text('div','pc-video-equation pc-long-equation','');screen.append(equation);const caption=text('p','pc-video-caption pc-long-caption','');const captionPanel=text('div','pc-live-caption-panel');captionPanel.append(caption);const tally=text('span','pc-video-scene-count','');screen.append(tally);
    const progressWrap=text('div','pc-long-progress-wrap');const progress=document.createElement('progress');progress.className='pc-long-progress';progress.max=parts.length;progress.value=0;progress.setAttribute('aria-label','Lecture progress');const progressLabel=text('span','pc-long-progress-label','Ready · '+compiled.estimatedMinutes+'–'+(compiled.estimatedMinutes+12)+' min, including solve-along pauses');progressWrap.append(progress,progressLabel);
    const topics=text('div','pc-long-topics');lessonNames.forEach((name,i)=>{const id=lecture.lessons[i],b=button(name,'pc-long-topic-btn');b.addEventListener('click',()=>{const stop=compiled.topicStarts[id]||0;stopAll();cursor=stop;paint();status.textContent='Jumped to '+name+'. Press Play to continue.'});topics.append(b)});
    const controls=text('div','pc-video-controls pc-long-controls');const prev=button('‹ Previous','secondary-button'),play=button('▶ Start masterclass','solid-button'),skip10=button('Forward 10s ›','secondary-button'),fullscreenBtn=button('⛶ Fullscreen','secondary-button'),next=button('Next ›','secondary-button');controls.append(prev,play,skip10,fullscreenBtn,next);
    const promptBox=text('section','pc-long-prompt');promptBox.hidden=true;
    const videoFrame=text('section','pc-long-video-frame');videoFrame.append(screen,captionPanel,progressWrap,topics,controls,promptBox);body.append(videoFrame);
    const status=text('p','pc-video-status pc-long-status','Choose and try an English voice from your browser before starting. The selected voice stays the same throughout the class, and the visual examples animate with the narration.');body.append(status);
    const transcript=document.createElement('details');transcript.className='pc-video-transcript pc-long-transcript';transcript.append(text('summary','','Read full lecture transcript'));const transcriptBody=text('div','pc-long-transcript-body');parts.forEach(p=>{const item=text('section','');item.append(text('strong','',p.title),text('p','',p.text+(p.kind==='pause'?' Take up to two and a half minutes to solve; continue when ready.':'')));transcriptBody.append(item)});transcript.append(transcriptBody);body.append(transcript);
    const synth=window.speechSynthesis,Utterance=window.SpeechSynthesisUtterance,VOICE_KEY='orbit.percentages.speechVoice.v1';let selectedSpeechVoice=null,voiceLocked=false;let cursor=Math.max(0,Math.min(parts.length-1,Number(state.lecturePositions[lecture.id])||0)),timer=null,secondsLeft=0,timerPaused=false,isRunning=false,token=0;
    let captionWords=[],captionRanges=[],activeSource='',activeOffset=0,activeStartOffset=0,activeStartedAt=0,activeUtterance=null,activeDone=null,activeSpeechToken=0,currentTimerText=null,captionTicker=null,speechPaused=false,visualCells=[],visualBarFill=null,visualTarget=0;
    function setCaption(value){caption.textContent=String(value||'')}
    function fillCaption(position){
      const words=[...activeSource.matchAll(/\S+/g)];if(!words.length)return;let current=words.findIndex(m=>m.index+m[0].length>position);if(current<0)current=words.length-1;
      const first=Math.max(0,current-5),last=Math.min(words.length,current+11);caption.replaceChildren();captionWords=[];captionRanges=[];
      for(let i=first;i<last;i++){const m=words[i];if(i>first)caption.append(document.createTextNode(' '));const span=text('span','pc-caption-word '+(i<current?'spoken':i===current?'current':''),m[0]);caption.append(span);captionWords.push(span);captionRanges.push([m.index,m.index+m[0].length])}
    }
    function syncFullscreen(){fullscreenBtn.textContent=document.fullscreenElement===videoFrame||videoFrame.classList.contains('is-fullscreen-fallback')?'⛶ Exit full screen':'⛶ Fullscreen'}
    document.addEventListener('fullscreenchange',syncFullscreen);
    function stopAll(){document.removeEventListener('fullscreenchange',syncFullscreen);token++;if(timer){clearInterval(timer);timer=null}if(captionTicker){clearInterval(captionTicker);captionTicker=null}activeUtterance=null;try{synth?.cancel()}catch{}isRunning=false;visual.classList.remove('is-speaking')}
    function drawLongVisual(frame){
      visual.replaceChildren();visual.classList.remove('is-changing','is-speaking');void visual.offsetWidth;visual.classList.add('is-changing');visualCells=[];visualBarFill=null;visualTarget=0;
      if(frame?.visual==='grid'){const grid=text('div','pc-video-grid pc-long-grid');grid.setAttribute('aria-hidden','true');visualTarget=Math.max(0,Math.min(100,Math.round(Number(frame.value)||0)));for(let i=0;i<100;i++){const cell=text('span','');grid.append(cell);visualCells.push(cell)}visual.append(grid)}
      else if(frame?.visual==='bar'){const bar=text('div','pc-video-bar pc-long-bar');visualBarFill=text('span','pc-video-bar-fill');visualTarget=Math.max(0,Math.min(100,Number(frame.value)||0));visualBarFill.style.width='0%';bar.append(visualBarFill);visual.append(bar)}
      else if(frame?.visual==='fraction'){const f=text('div','pc-video-fraction');f.append(text('span','','PART'),text('i',''),text('span','','WHOLE'));visual.append(f)}
      else visual.append(text('span','pc-long-orbit-mark','%'));
    }
    function setVisualProgress(value){const amount=Math.max(0,Math.min(1,Number(value)||0));if(visualCells.length){const filled=Math.round(visualTarget*amount);visualCells.forEach((cell,i)=>cell.classList.toggle('is-filled',i<filled))}if(visualBarFill)visualBarFill.style.width=(visualTarget*amount)+'%'}
    function availableEnglishVoices(){return (synth?.getVoices?.()||[]).filter(v=>/^en(?:-|$)/i.test(v.lang||''))}
    function chooseSpeechVoice(){
      const voices=availableEnglishVoices();let saved='';try{saved=localStorage.getItem(VOICE_KEY)||''}catch{}
      if(saved){const match=voices.find(v=>v.voiceURI===saved);if(match)return match}
      return voices.slice().sort((a,b)=>{
        const score=v=>(!v.localService?4:0)+(/^en-IN/i.test(v.lang)?3:0)+(/natural|neural|online|premium/i.test(v.name)?4:0);
        return score(b)-score(a)
      })[0]||null
    }
    function populateVoicePicker(){
      const voices=availableEnglishVoices(),saved=(()=>{try{return localStorage.getItem(VOICE_KEY)||''}catch{return ''}})();
      voiceSelect.replaceChildren();const auto=text('option','','Automatic · recommended English voice');auto.value='';voiceSelect.append(auto);
      voices.forEach(v=>{const opt=text('option','',v.name+' · '+v.lang+(v.localService?' · device':' · online'));opt.value=v.voiceURI;voiceSelect.append(opt)});
      voiceSelect.value=saved||'';selectedSpeechVoice=voices.find(v=>v.voiceURI===saved)||chooseSpeechVoice();
      voiceSelect.disabled=voiceLocked||!voices.length;voiceTry.disabled=voiceLocked||!Utterance||!synth;
      if(!voices.length)voiceHelp.textContent='No English speech voices were listed by this browser. The browser default will be used.';
    }
    voiceSelect.addEventListener('change',()=>{
      const chosen=availableEnglishVoices().find(v=>v.voiceURI===voiceSelect.value)||null;
      try{if(chosen)localStorage.setItem(VOICE_KEY,chosen.voiceURI);else localStorage.removeItem(VOICE_KEY)}catch{}
      selectedSpeechVoice=chosen||chooseSpeechVoice();
      status.textContent=selectedSpeechVoice?'Selected device voice: '+selectedSpeechVoice.name+'. Press Try voice to hear it.':'Using the browser’s default voice.'
    });
    voiceTry.addEventListener('click',()=>{
      if(!synth||!Utterance){status.textContent='Speech preview is unavailable in this browser.';return}
      const test=new Utterance('Welcome to percentages. Twenty percent of four hundred and fifty is ninety.');test.lang=selectedSpeechVoice?.lang||'en-IN';test.rate=1;test.pitch=1;test.volume=1;if(selectedSpeechVoice)test.voice=selectedSpeechVoice;
      test.onend=()=>{status.textContent='Voice preview complete. Choose another voice or start the masterclass.'};
      try{synth.cancel();synth.speak(test);status.textContent='Trying '+(selectedSpeechVoice?.name||'the browser’s default English voice')+'.'}catch{status.textContent='This voice preview could not start.'}
    });
    if(synth?.addEventListener)synth.addEventListener('voiceschanged',()=>{if(!voiceLocked)populateVoicePicker()});
    populateVoicePicker();
    function paint(){
const p=parts[cursor];if(!p){topic.textContent='MASTERCLASS COMPLETE';equation.textContent='You built the whole topic—from first principles to IPMAT-level applications.';setCaption('Masterclass complete · well done!');tally.textContent='COMPLETE';progress.value=parts.length;progressLabel.textContent='Complete · '+compiled.estimatedMinutes+'–'+(compiled.estimatedMinutes+12)+' min guided lecture';if(!state.lectureCompleted.includes(lecture.id))state.lectureCompleted.push(lecture.id);delete state.lecturePositions[lecture.id];persist();return}
      const lesson=p.lessonId&&chapter.lessons.find(x=>x.id===p.lessonId);topic.textContent=lesson?lesson.title.toUpperCase():lecture.title.toUpperCase();drawLongVisual(p.frame);setVisualProgress(0);equation.classList.remove('is-changing');void equation.offsetWidth;equation.classList.add('is-changing');equation.textContent=p.frame?.ratio||p.title.toUpperCase();setCaption(p.kind==='pause'?'Pause and solve before the reveal.':p.title);tally.textContent='SECTION '+(cursor+1)+' / '+parts.length;progress.value=cursor;progressLabel.textContent='Section '+(cursor+1)+' of '+parts.length+' · about '+compiled.estimatedMinutes+' min plus solve-along time';
      promptBox.replaceChildren();promptBox.hidden=p.kind!=='pause';if(p.kind==='pause'){promptBox.append(text('span','pc-level','THINK IT THROUGH'),text('p','pc-question-prompt',p.text),text('strong','pc-long-timer','02:30'));const continueBtn=button('Continue to the explanation','solid-button');continueBtn.addEventListener('click',()=>finishPause());promptBox.append(continueBtn)}
      state.lecturePositions[lecture.id]=cursor;persist();
    }
    function finishPause(){if(timer){clearInterval(timer);timer=null}cursor++;paint();run()}
    function startPause(){const p=parts[cursor];secondsLeft=p.seconds||150;timerPaused=false;paint();currentTimerText=promptBox.querySelector('.pc-long-timer');const continueBtn=promptBox.querySelector('button');const update=()=>{if(currentTimerText)currentTimerText.textContent=Math.floor(secondsLeft/60)+':'+String(secondsLeft%60).padStart(2,'0')};update();timer=setInterval(()=>{if(timerPaused)return;secondsLeft--;update();if(secondsLeft<=0){clearInterval(timer);timer=null;cursor++;paint();run()}},1000);if(continueBtn)continueBtn.focus({preventScroll:true});}
    function speakText(textValue,done,runToken,startOffset=0){
      if(!synth||!Utterance){status.textContent='Speech synthesis is unavailable here. Use the transcript to follow the lesson sections.';isRunning=false;return}
      const source=plainSpeech(textValue),offset=Math.max(0,Math.min(source.length,startOffset));activeSource=source;activeOffset=offset;activeStartOffset=offset;activeDone=done;activeSpeechToken=runToken;fillCaption(offset);
      if(!voiceLocked){selectedSpeechVoice=selectedSpeechVoice||chooseSpeechVoice();voiceLocked=true;voiceSelect.disabled=true;voiceTry.disabled=true}
      const u=new Utterance(source.slice(offset));activeUtterance=u;u.lang=selectedSpeechVoice?.lang||'en-IN';u.rate=1;u.pitch=1;u.volume=1;if(selectedSpeechVoice)u.voice=selectedSpeechVoice;
      u.onstart=()=>{activeStartedAt=Date.now();fillCaption(offset);visual.classList.add('is-speaking');setVisualProgress(offset/Math.max(1,source.length));if(captionTicker)clearInterval(captionTicker);captionTicker=setInterval(()=>{if(activeUtterance===u&&!speechPaused){const estimated=Math.min(source.length,offset+Math.floor((Date.now()-activeStartedAt)*.014));const position=Math.max(activeOffset,estimated);fillCaption(position);setVisualProgress(position/Math.max(1,source.length))}},180)};
      u.onboundary=e=>{activeOffset=Math.min(source.length,offset+(Number(e.charIndex)||0));fillCaption(activeOffset);setVisualProgress(activeOffset/Math.max(1,source.length))};
      u.onend=()=>{if(activeUtterance!==u||runToken!==token)return;if(captionTicker){clearInterval(captionTicker);captionTicker=null}visual.classList.remove('is-speaking');activeOffset=source.length;fillCaption(source.length);setVisualProgress(1);activeUtterance=null;done()};
      u.onerror=()=>{if(activeUtterance===u&&runToken===token){if(captionTicker){clearInterval(captionTicker);captionTicker=null}visual.classList.remove('is-speaking');activeUtterance=null;isRunning=false;play.textContent='▶ Retry narration';status.textContent='Your device could not play this voice segment. Try Play again or use the transcript.'}};
      try{synth.speak(u)}catch{activeUtterance=null;if(runToken===token){isRunning=false;status.textContent='Speech could not start. Use the transcript or try Play again.'}}
    }
    function run(){if(cursor>=parts.length){isRunning=false;play.textContent='✓ Lecture complete';status.textContent='Masterclass complete. Replay it or return to the Percentages lecture menu.';paint();return}isRunning=true;const p=parts[cursor];paint();if(p.kind==='pause'){play.textContent='Ⅱ Pause think time';startPause();return}play.textContent='Ⅱ Pause masterclass';status.textContent='Narrating · '+p.title;const runToken=token;speakText(p.text,()=>{if(runToken===token){cursor++;run()}},runToken)}
    function start(){if(!synth||!Utterance){status.textContent='This browser does not provide speech synthesis. Read the transcript, or use the short narrated previews in each lesson.';return}token++;speechPaused=false;run()}
    function go(delta){if(timer){clearInterval(timer);timer=null}if(captionTicker){clearInterval(captionTicker);captionTicker=null}activeUtterance=null;token++;speechPaused=false;try{synth?.cancel()}catch{}visual.classList.remove('is-speaking');cursor=Math.max(0,Math.min(parts.length-1,cursor+delta));isRunning=false;paint();status.textContent='Section selected. Press Play to continue.';play.textContent='▶ Resume masterclass'}
    function skipTenSeconds(){
      if(timer){secondsLeft=Math.max(0,secondsLeft-10);if(currentTimerText)currentTimerText.textContent=Math.floor(secondsLeft/60)+':'+String(secondsLeft%60).padStart(2,'0');if(secondsLeft===0)finishPause();return}
      if(!isRunning&&!activeUtterance){status.textContent='Start the masterclass before seeking forward.';return}
      if(activeUtterance){const old=activeUtterance;old.onend=null;old.onerror=null;const done=activeDone,runToken=activeSpeechToken,source=activeSource;const elapsed=speechPaused?0:Math.max(0,(Date.now()-activeStartedAt)/1000);const projected=Math.min(source.length,activeStartOffset+Math.round(elapsed*14));const target=Math.min(source.length,Math.max(activeOffset,projected)+140);const words=[...source.matchAll(/\S+/g)];const next=words.find(m=>m.index>=target);const nextOffset=next?next.index:source.length;if(captionTicker){clearInterval(captionTicker);captionTicker=null}visual.classList.remove('is-speaking');activeUtterance=null;try{synth?.cancel()}catch{}if(nextOffset>=source.length){fillCaption(source.length);done?.()}else{speechPaused=false;speakText(source,done,runToken,nextOffset)}return}
    }
    async function toggleFullscreen(){try{if(document.fullscreenElement){await document.exitFullscreen();return}if(videoFrame.requestFullscreen){await videoFrame.requestFullscreen();return}}catch{}videoFrame.classList.toggle('is-fullscreen-fallback');syncFullscreen()}
    skip10.addEventListener('click',skipTenSeconds);fullscreenBtn.addEventListener('click',toggleFullscreen);
    play.addEventListener('click',()=>{if(timer){timerPaused=!timerPaused;play.textContent=timerPaused?'▶ Resume think time':'Ⅱ Pause think time';return}if(synth?.paused){synth.resume();speechPaused=false;activeStartOffset=activeOffset;activeStartedAt=Date.now();visual.classList.add('is-speaking');play.textContent='Ⅱ Pause masterclass';return}if(isRunning){try{synth?.pause()}catch{};speechPaused=true;isRunning=false;visual.classList.remove('is-speaking');play.textContent='▶ Resume masterclass';status.textContent='Paused.';return}start()});
    prev.addEventListener('click',()=>go(-1));next.addEventListener('click',()=>go(1));
    paint();
  }
  function renderShelf(body){
    renderProgress(body);
    const intro=text('p','pc-shelf-intro','Three narrated, full-chapter masterclasses now take you from foundations through exam applications. The eight focused lessons remain below for quick review and practice.');body.append(intro);
    renderLectureLibrary(body);
    chapter.lessons.forEach((lesson,i)=>{
      const row=text('article','pc-lesson-row');const open=button('','pc-lesson-open');
      const mark=state.completed.includes(lesson.id)?'✓ ':'';open.append(text('span','pc-number',String(i+1).padStart(2,'0')));
      const copy=text('span','pc-lesson-copy');copy.append(text('strong','',mark+lesson.title),text('small','',lesson.minutes+' min · Beginner to advanced'));open.append(copy);
      open.addEventListener('click',()=>renderLesson(body,lesson.id));
      const save=button(state.bookmarks.includes(lesson.id)?'★':'☆','pc-bookmark');save.setAttribute('aria-label',(state.bookmarks.includes(lesson.id)?'Remove bookmark for ':'Bookmark ')+lesson.title);save.setAttribute('aria-pressed',String(state.bookmarks.includes(lesson.id)));
      save.addEventListener('click',()=>{state.bookmarks=state.bookmarks.includes(lesson.id)?state.bookmarks.filter(x=>x!==lesson.id):[...state.bookmarks,lesson.id];persist();save.textContent=state.bookmarks.includes(lesson.id)?'★':'☆';save.setAttribute('aria-pressed',String(state.bookmarks.includes(lesson.id)));save.setAttribute('aria-label',(state.bookmarks.includes(lesson.id)?'Remove bookmark for ':'Bookmark ')+lesson.title)});
      row.append(open,save);body.append(row);
    });
    const bookmarked=chapter.lessons.filter(x=>state.bookmarks.includes(x.id));
    if(bookmarked.length){const b=text('section','pc-bookmarked');b.append(text('h3','','Bookmarked lessons'));bookmarked.forEach(x=>{const go=button(x.title,'secondary-button');go.addEventListener('click',()=>renderLesson(body,x.id));b.append(go)});body.append(b)}
  }
  function renderVideo(body,lesson,index){
    const frames=Array.isArray(lesson.film)?lesson.film:[],audioMap=window.ORBIT_PERCENTAGE_AUDIO||{};
    const player=text('section','pc-video');player.setAttribute('aria-label','Animated video lesson');
    const heading=text('div','pc-video-heading');heading.append(text('span','pc-video-kicker','QUICK VIDEO PREVIEW · '+String(index+1).padStart(2,'0')+' / 08'),text('span','pc-video-quality','IPMAT ORBIT · VOICE + VISUALS'));player.append(heading);
    const screen=text('div','pc-video-screen');screen.setAttribute('aria-live','polite');
    const screenTop=text('div','pc-video-screen-top');screenTop.append(text('span','pc-video-brand','ORBIT / LEARN'),text('span','pc-video-indicator','● TEACHING'));screen.append(screenTop);
    const animation=text('div','pc-video-animation');screen.append(animation);
    const sceneTitle=text('h4','pc-video-scene-title','');screen.append(sceneTitle);
    const caption=text('p','pc-video-caption','');screen.append(caption);
    const count=text('span','pc-video-scene-count','');screen.append(count);player.append(screen);
    const nav=text('div','pc-video-scenes');let sceneIndex=0;
    const sceneButtons=frames.map((frame,i)=>{const b=button(String(i+1),'pc-scene-dot');b.setAttribute('aria-label','Play scene '+(i+1)+': '+frame.title);b.addEventListener('click',()=>goScene(i,true));nav.append(b);return b});player.append(nav);
    const controls=text('div','pc-video-controls');const back=button('‹ Scene','secondary-button'),play=button('▶ Play lesson','solid-button'),forward=button('Scene ›','secondary-button');controls.append(back,play,forward);player.append(controls);
    const audio=document.createElement('audio');audio.className='pc-video-audio';audio.controls=true;audio.preload='metadata';audio.setAttribute('aria-label','Narration and video lesson audio');if(audioMap[lesson.id])audio.src=audioMap[lesson.id];player.append(audio);
    const timeline=document.createElement('input');timeline.type='range';timeline.className='pc-video-timeline';timeline.min='0';timeline.max='100';timeline.value='0';timeline.setAttribute('aria-label','Video lesson progress');player.append(timeline);
    const state=text('p','pc-video-status',audioMap[lesson.id]?'Press play to start the narrated lesson. Scenes follow the voiceover; use the scene buttons to explore at your own pace.':'Voiceover audio is not available in this build. Read the on-screen lesson below.');player.append(state);
    const transcript=document.createElement('details');transcript.className='pc-video-transcript';transcript.append(text('summary','','Read the voiceover transcript'),text('p','',lesson.narration||''));player.append(transcript);
    function drawVisual(frame){
      animation.replaceChildren();animation.classList.remove('is-changing');void animation.offsetWidth;animation.classList.add('is-changing');
      if(frame.visual==='grid'){
        const grid=text('div','pc-video-grid');grid.setAttribute('aria-hidden','true');const filled=Math.max(0,Math.min(100,Math.round(Number(frame.value)||0)));
        for(let n=0;n<100;n++){const cell=text('span',n<filled?'is-filled':'');grid.append(cell)}animation.append(grid);
      }else if(frame.visual==='bar'){
        const bar=text('div','pc-video-bar');const fill=text('span','pc-video-bar-fill');fill.style.width=Math.max(0,Math.min(100,Number(frame.value)||0))+'%';bar.append(fill);animation.append(bar);
        animation.append(text('span','pc-video-value',(Number(frame.value)||0)+'%'));
      }else if(frame.visual==='fraction'){
        const f=text('div','pc-video-fraction');f.append(text('span','','PART'),text('i',''),text('span','','WHOLE'));animation.append(f);
      }else{
        animation.append(text('div','pc-video-equation',frame.ratio||''));
      }
      animation.append(text('p','pc-video-ratio',frame.ratio||''));
    }
    function paint(){
      if(!frames.length)return;const frame=frames[sceneIndex];drawVisual(frame);sceneTitle.textContent=frame.title;caption.textContent=frame.line;count.textContent='SCENE '+(sceneIndex+1)+' OF '+frames.length;
      sceneButtons.forEach((b,i)=>{b.classList.toggle('is-active',i===sceneIndex);b.setAttribute('aria-current',i===sceneIndex?'step':'false')});
      const duration=Number.isFinite(audio.duration)&&audio.duration>0?audio.duration:frames.length*12;
      timeline.value=String(Math.round((audio.currentTime/duration)*100));
    }
    function goScene(n,seek){sceneIndex=Math.max(0,Math.min(frames.length-1,n));if(seek&&Number.isFinite(audio.duration)&&audio.duration>0)audio.currentTime=audio.duration*sceneIndex/frames.length;paint()}
    back.addEventListener('click',()=>goScene(sceneIndex-1,true));forward.addEventListener('click',()=>goScene(sceneIndex+1,true));
    play.addEventListener('click',()=>{if(audio.paused){if(!audio.src){state.textContent='The voiceover is unavailable; use the scene controls and transcript.';return}audio.play().catch(()=>{state.textContent='Audio could not start here. Try your browser’s audio controls.'})}else audio.pause()});
    audio.addEventListener('play',()=>{play.textContent='Ⅱ Pause lesson';state.textContent='Playing narrated lesson · scenes advance with the voiceover.'});
    audio.addEventListener('pause',()=>{play.textContent='▶ Play lesson';if(!audio.ended)state.textContent='Paused · choose a scene or resume the narration.'});
    audio.addEventListener('ended',()=>{play.textContent='↺ Replay lesson';state.textContent='Lesson video complete. Replay it or continue to the worked examples below.'});
    audio.addEventListener('timeupdate',()=>{if(Number.isFinite(audio.duration)&&audio.duration>0){const next=Math.min(frames.length-1,Math.floor(audio.currentTime/audio.duration*frames.length));if(next!==sceneIndex){sceneIndex=next;paint()}else timeline.value=String(Math.round(audio.currentTime/audio.duration*100))}});
    audio.addEventListener('loadedmetadata',paint);
    timeline.addEventListener('input',()=>{if(Number.isFinite(audio.duration)&&audio.duration>0){audio.currentTime=audio.duration*Number(timeline.value)/100;const next=Math.min(frames.length-1,Math.floor(Number(timeline.value)/100*frames.length));if(next!==sceneIndex){sceneIndex=next;paint()}}});
    body.append(player);paint();return player;
  }
  function renderLesson(body,id){
    const index=chapter.lessons.findIndex(x=>x.id===id),lesson=chapter.lessons[index];if(!lesson)return;
    body.replaceChildren();renderProgress(body);
    const top=text('div','pc-lesson-top');const back=button('← All lessons','secondary-button');back.addEventListener('click',()=>{body.replaceChildren();renderShelf(body)});
    const bookmark=button(state.bookmarks.includes(id)?'★ Bookmarked':'☆ Bookmark','secondary-button');bookmark.setAttribute('aria-pressed',String(state.bookmarks.includes(id)));
    bookmark.addEventListener('click',()=>{state.bookmarks=state.bookmarks.includes(id)?state.bookmarks.filter(x=>x!==id):[...state.bookmarks,id];persist();bookmark.textContent=state.bookmarks.includes(id)?'★ Bookmarked':'☆ Bookmark';bookmark.setAttribute('aria-pressed',String(state.bookmarks.includes(id)))});
    top.append(back,bookmark);body.append(top);
    body.append(text('h3','pc-lesson-title',lesson.title),text('p','pc-subtitle',lesson.subtitle));
    renderVideo(body,lesson,index);
    const goals=text('section','pc-goals');goals.append(text('h4','','By the end, you can'));const gl=text('ul','');lesson.goals.forEach(x=>gl.append(text('li','',x)));goals.append(gl);body.append(goals);
    const rules=text('section','pc-rules');rules.append(text('h4','','Rules and formulas'));lesson.rules.forEach(x=>rules.append(text('code','pc-rule',x)));body.append(rules);
    const explain=text('section','pc-section');explain.append(text('h4','','Why the method works'));lesson.explain.forEach((x,i)=>{const d=document.createElement('details');d.className='pc-explain';const s=text('summary','',x.heading);const p=text('p','',x.body);d.append(s,p);explain.append(d)});body.append(explain);
    const examples=text('section','pc-section');examples.append(text('h4','','Worked examples · tap to explore'));
    lesson.examples.forEach(ex=>{
      const card=text('article','pc-example');card.append(text('span','pc-level',ex.level),text('h5','',ex.title),text('p','pc-prompt',ex.prompt));
      const steps=text('ol','pc-steps');steps.hidden=true;const stepNodes=ex.steps.map(s=>text('li','',s));stepNodes.forEach(n=>steps.append(n));
      const action=button('Walk through the solution','secondary-button');let revealed=0;action.addEventListener('click',()=>{if(revealed>=stepNodes.length){steps.hidden=!steps.hidden;action.textContent=steps.hidden?'Show worked steps':'Hide worked steps';return}steps.hidden=false;stepNodes[revealed].classList.add('is-revealed');revealed++;action.textContent=revealed<stepNodes.length?'Show next step ('+revealed+'/'+stepNodes.length+')':'Hide worked steps';if(revealed===stepNodes.length){const alt=text('p','pc-alternate','Another way: '+ex.alternate);const short=text('p','pc-shortcut','Shortcut: '+ex.shortcut);if(!card.querySelector('.pc-alternate'))card.append(alt,short)}});
      const details=document.createElement('details');details.className='pc-details';details.append(text('summary','','Common trap to avoid'),text('p','',lesson.traps[Math.min(lesson.examples.indexOf(ex),lesson.traps.length-1)]));card.append(action,steps,details);examples.append(card);
    });body.append(examples);
    const traps=text('aside','pc-traps');traps.append(text('h4','','Common traps'));lesson.traps.forEach(x=>traps.append(text('p','',x)));body.append(traps);
    renderPractice(body,lesson,index);
    const nav=text('div','pc-nav');const prev=button(index?'← '+chapter.lessons[index-1].title:'Chapter overview','secondary-button');prev.disabled=false;prev.addEventListener('click',()=>index?renderLesson(body,chapter.lessons[index-1].id):(body.replaceChildren(),renderShelf(body)));
    const next=button(index<7?'Next: '+chapter.lessons[index+1].title:'Finish chapter','solid-button');next.disabled=!state.completed.includes(id);next.addEventListener('click',()=>index<7?renderLesson(body,chapter.lessons[index+1].id):(body.replaceChildren(),renderShelf(body)));nav.append(prev,next);body.append(nav);
  }
  function renderPractice(body,lesson,index){
    const set=questions[lesson.id],section=text('section','pc-practice');section.append(text('h4','','Your turn · 3 questions'));
    const status=text('p','pc-practice-status','Answer all three questions to complete this lesson. Numeric answers are accepted; omit symbols and enter the number.');section.append(status);
    let current=0,finishedRecorded=false;const results=[null,null,null],responses=[null,null,null];let startedAt=Date.now();
    const area=text('article','pc-question');section.append(area);const controls=text('div','pc-question-controls');section.append(controls);body.append(section);
    function draw(){area.replaceChildren();controls.replaceChildren();const q=set[current];area.append(text('span','pc-level',q.level+' practice'),text('p','pc-question-prompt',q.prompt));const input=document.createElement('input');input.className='pc-answer';input.type='text';input.inputMode='decimal';input.autocomplete='off';input.setAttribute('aria-label','Your numeric answer');input.placeholder='Your answer';area.append(input);
      const check=button(results[current]===null?'Check answer':'Checked','solid-button');check.addEventListener('click',()=>{
        if(results[current]!==null){status.textContent='This question has already been checked. Continue to see the solution or revisit it.';return}
        const accounts=window.ORBIT_ACCOUNTS;
        if(!accounts||typeof accounts.allowAttempt!=='function'||!accounts.allowAttempt('practice','percentages-'+lesson.id,lesson.title)){return}
        const raw=input.value.trim().replace(/[₹,%\s,]/g,'');if(!raw){input.focus();status.textContent='Enter an answer first.';return}
        const value=Number(raw);if(!Number.isFinite(value)){input.focus();status.textContent='Enter a numeric answer.';return}
        const tol=q.tolerance||0.005;responses[current]=value;results[current]=Math.abs(value-q.answer)<=tol;input.disabled=true;input.classList.add(results[current]?'is-correct':'is-incorrect');
        feedback.textContent=results[current]?'Correct — well done.':'Not quite. Check the worked solution, then continue.';feedback.className='pc-feedback '+(results[current]?'correct':'incorrect');solution.hidden=false;check.textContent=results[current]?'Checked ✓':'Checked';
      });
      const feedback=text('p','pc-feedback','');area.append(check,feedback);
      const reveal=button('Show solution','secondary-button');const solution=text('div','pc-solution','');solution.hidden=true;const list=text('ol','');q.solution.forEach(s=>list.append(text('li','',s)));solution.append(list);reveal.addEventListener('click',()=>{solution.hidden=!solution.hidden;reveal.textContent=solution.hidden?'Show solution':'Hide solution'});area.append(reveal,solution);
      if(results[current]!==null){input.value=String(responses[current]);input.disabled=true;input.classList.add(results[current]?'is-correct':'is-incorrect');feedback.textContent=results[current]?'Correct — well done.':'Not quite. Check the worked solution, then continue.';feedback.className='pc-feedback '+(results[current]?'correct':'incorrect');solution.hidden=false;reveal.textContent='Hide solution';check.disabled=true;}
      const prev=button('Previous question','secondary-button');prev.disabled=current===0;prev.addEventListener('click',()=>{current--;draw()});
      const next=button(current===2?'Finish lesson':'Next question →','solid-button');next.addEventListener('click',()=>{
        if(finishedRecorded){renderLesson(body,lesson.id);return}
        if(results[current]===null){status.textContent='Check your answer before moving on.';return}
        if(current<2){current++;draw();return}
        finishedRecorded=true;
        const correct=results.filter(Boolean).length;
        if(!state.completed.includes(lesson.id)){state.completed.push(lesson.id);persist();}
        const progressFill=body.querySelector('.pc-progress-track span'),progressTrack=body.querySelector('.pc-progress-track');
        if(progressFill)progressFill.style.width=chapterProgress()+'%';
        if(progressTrack)progressTrack.setAttribute('aria-valuenow',String(state.completed.length));
        const lessonCount=body.querySelector('.pc-progress-line strong');if(lessonCount)lessonCount.textContent=state.completed.length+' / 8 lessons';
        const chapterNext=body.querySelector('.pc-nav .solid-button');if(chapterNext)chapterNext.disabled=false;
        status.textContent='Lesson complete · '+correct+' of 3 correct. Your actual result has been saved.';
        next.textContent='Return to lesson';next.disabled=false;
        const acc=window.ORBIT_ACCOUNTS;if(acc&&typeof acc.recordAttempt==='function')acc.recordAttempt({kind:'practice',refId:'percentages-'+lesson.id,title:lesson.title+' · Percentages',area:'QA',correct,total:3,score:correct,maxScore:3,accuracy:Math.round(correct/3*100),seconds:Math.max(0,Math.round((Date.now()-startedAt)/1000))});
      });
      controls.append(prev,next);
    }
    draw();
  }
  document.addEventListener('DOMContentLoaded',()=>{
    const trigger=document.querySelector('#percentage-chapter-open');if(!trigger)return;
    trigger.addEventListener('click',event=>{event.preventDefault();event.stopImmediatePropagation();showDialog()},true);
  });
})();
