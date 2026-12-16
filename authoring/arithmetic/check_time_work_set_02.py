"""Exact independent calculations and structure checks for Time & Work 02."""
import json
from fractions import Fraction as F
from pathlib import Path
p=json.loads(Path(__file__).with_name('time-work-set-02.json').read_text());paper=p['paper'];bank=p['bank']
ids=sum((s['questionIds'] for s in paper['sections']),[])
assert len(ids)==len(set(ids))==len(bank)==25 and set(ids)==set(bank)
assert [s['count'] for s in paper['sections']]==[20,5]
assert all(bank[x]['qtype']=='mcq' for x in ids[:20]) and all(bank[x]['qtype']=='sa' for x in ids[20:])
# Values derived independently from rates, conservation, and discrete schedules.
expected=[(430+15*2+20*4)/45,F(2)+F(600-6*20*2,5*20),F(3)+F(600-10*8*3,6*10),F(30000*8,12+10+8),12,F(5)+F(1-(F(2,6)+2*(F(1,6)-F(1,12))-F(1,12)),F(1,6)),10,F(18,7),F(1-F(4,5)*4*(F(1,10)+F(1,15)),F(1,10)),F(2)+F(600-80,80),F(3,9),8,26,F(480,15*4*F(5,4)),F(2)+F(180-2*36,12),F(2)+F(1-2*(F(1,3)-F(1,4)),F(1,6)),12,F(8)+F(600-400,30),F(1-F(5,20)-F(15,30),F(1,12)),11, F(10)+F(700-100-10*20,40),F(3600*4,5*120),40,F(6)+F(12000-5*200*6,3*200),F(2)+F(F(9,10)*2*(12+8)*3-2*18*2,18)]
expected[0]=F(430+15*2+20*4,45)
def number(s):
 s=s.replace('₹','').replace(',','').replace(' hours','').replace(' days','')
 return F(s)
for i,(qid,want) in enumerate(zip(ids,expected),1):
 q=bank[qid];assert q['id']==qid and q['prompt'] and q['explanation']
 if i<=20:
  assert len(q['options'])==4 and len(set(q['options']))==4 and 0<=q['answer']<4
  assert sum(number(o)==want for o in q['options'])==1
  got=number(q['options'][q['answer']])
 else:got=number(q['answerText'])
 assert got==want,(i,got,want)
print('Time & Work 02: 25 answers and structure verified')
