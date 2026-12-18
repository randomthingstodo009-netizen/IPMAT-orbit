"""Build a provisional paper for quality and loader tests; never publishes."""
import json, re, random
from pathlib import Path
HERE=Path(__file__).resolve().parent
plan=json.loads((HERE/'quadratics-provisional-01-plan.json').read_text())
assert plan['status']=='provisional-do-not-publish'
source={}
for file in HERE.glob('*candidates.json'):
 for q in json.loads(file.read_text())['items']:
  assert q['id'] not in source; source[q['id']]=q
ids=plan['mcq']+plan['sa']
assert len(plan['mcq'])==20 and len(plan['sa'])==5 and len(set(ids))==25
paper_id='b2-alg-quadratics-exam-01'
qid=[f'{paper_id}-q{n:02}' for n in range(1,26)]
bank={}
targets=[0,1,2,3]*5
random.Random(73291).shuffle(targets)
for old,new in zip(ids,qid):
 q=source[old];typ=q.get('qtype','sa' if 'answerText' in q else 'mcq')
 assert typ==('mcq' if len(bank)<20 else 'sa') and not q.get('reviewStatus')
 item={'id':new,'qtype':typ,'topic':'Algebra — Quadratics & Polynomials','prompt':q['prompt'],'explanation':q['explanation']}
 if typ=='mcq':
  assert len(q['options'])==4 and len(set(q['options']))==4 and 0<=q['answer']<4
  # Rotate, without changing distractors, to balance the four answer positions.
  target=targets[len(bank)]
  shift=(q['answer']-target) % 4
  options=q['options'][shift:]+q['options'][:shift]
  assert options[target]==q['options'][q['answer']]
  item.update(options=options,answer=target)
 else: item['answerText']=q['answerText']
 assert re.fullmatch(r'b2-[a-z0-9-]+',new) and q['prompt'].strip() and q['explanation'].strip()
 bank[new]=item
paper={'id':paper_id,'kind':'practice','subject':'QA','area':'Algebra',
 'subtopic':'Quadratics & Polynomials','exam':'IIM Indore level practice',
 'title':'Quadratics & Polynomials | Indore Practice 01',
 'subtitle':'25 original questions · 20 MCQs + 5 short answer · 45 minutes',
 'note':'Original practice, not an official paper. One shared 45-minute timer. MCQ: +4, −1; short answer: +4, no negative marking.',
 'durationMin':45,'questionCount':25,'sections':[
  {'key':'mcq','short':'MCQ','label':'Quadratics and polynomials: multiple choice','qtype':'mcq','count':20,'durationMin':30,'questionIds':qid[:20]},
  {'key':'sa','short':'SA','label':'Quadratics and polynomials: short answer','qtype':'sa','count':5,'durationMin':15,'questionIds':qid[20:]}]}
asset={'version':1,'paper':paper,'bank':bank}
output=HERE/'quadratics01-provisional.json'
output.write_text(json.dumps(asset,ensure_ascii=False,indent=2)+'\n')
(HERE/'quadratics01-provisional-map.json').write_text(json.dumps(dict(zip(qid,ids)),indent=2)+'\n')
print(f'{output}: 20 MCQ + 5 SA assembled for local review only; NOT PUBLISHED.')
