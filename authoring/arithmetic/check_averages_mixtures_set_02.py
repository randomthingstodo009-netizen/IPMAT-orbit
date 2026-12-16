"""Independent numerical checks of draft AMA 02; difficulty and duplication need review."""
import json
from fractions import Fraction as F
from pathlib import Path
p=json.loads(Path(__file__).with_name('averages-mixtures-set-02.json').read_text());paper=p['paper'];bank=p['bank']
ids=sum((s['questionIds'] for s in paper['sections']),[])
assert len(ids)==len(set(ids))==len(bank)==25 and set(ids)==set(bank)
assert [s['count'] for s in paper['sections']]==[20,5]
assert all(bank[x]['qtype']=='mcq' for x in ids[:20]) and all(bank[x]['qtype']=='sa' for x in ids[20:])
expected=[8*15-7*13,F(30*70-12*75,18),F((20*48+30*60)*5,4*50),F(30*5,2)-45,F(27**2+35**2,2),F(20-F(40,100)*20,F(40,100)-F(30,100)),F(20*42+3*56,23),F(20*3,4*80)*100,F(7,5),F(6*18+30-12,6),F(75,45),F(12*20-4*15-5*22,3),F(12,2)*8,F(2,F(1,40)+F(1,60)),F(4*18000+8*21000,12),F(24-18,F(3,5)),5*14+5*20-9*17,F(28,12),6*72-5*68,F(10,F(7,10)-F(1,2)),F(24+30-7-13,2),50-F(10,F(1,4)),F(9-4,F(1,4)),F(30-24,F(3,5)),33**2+47**2]
def number(s):
 s=s.replace('₹','').replace(',','').replace(' hours','').replace(' litres','').replace(' days','').replace(' km/h','').replace('%','').replace(':','/')
 return F(s)
for i,(qid,want) in enumerate(zip(ids,expected),1):
 q=bank[qid];assert q['id']==qid and q['prompt'] and q['explanation']
 if i<=20:
  assert len(q['options'])==4 and len(set(q['options']))==4 and 0<=q['answer']<4
  assert sum(number(o)==want for o in q['options'])==1,(i,want,q['options'])
  got=number(q['options'][q['answer']])
 else:got=number(q['answerText'])
 assert got==want,(i,got,want)
print('AMA 02 draft: 25 answers and structure verified; quality review still required')
