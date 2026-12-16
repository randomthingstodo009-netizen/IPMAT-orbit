"""Independent exact numerical checks and structure validation."""
import json
from fractions import Fraction as F
from pathlib import Path
p=json.loads(Path(__file__).with_name('ratio-partnership-set-02.json').read_text());paper=p['paper'];bank=p['bank']
ids=sum((s['questionIds'] for s in paper['sections']),[])
assert len(ids)==len(set(ids))==len(bank)==25 and set(ids)==set(bank)
assert [s['count'] for s in paper['sections']]==[20,5]
assert all(bank[x]['qtype']=='mcq' for x in ids[:20]) and all(bank[x]['qtype']=='sa' for x in ids[20:])
# Separate rate, capital-time, inverse-proportion and conservation calculations.
values=[F(45000,10)+F(45000*9,10)*F(4,9),6*40-20,0,F(7*8+4,2*8+4),F(720,36)*5*2,F(9000,9)*31,F(3500,7)*10,F(60000*4+40000*8,1)*F(3,4)/12,F(6,2)*10+8,F(4*500*F(5,2)*500,10000)*F(1,10),F(54,42),F(80,2)*6,F(2,22),F(8100,6),6*(20+10),F(100,10)*12,5*6,5*(2*F(6000,3)),4*15,F(8*600-500,7*600+500),12-F(30000*12*2,3*40000),20*(20),F(28000*480,480+360),F(18000*5,9),9*9]
def number(s):return F(s.replace('₹','').replace(',','').replace(' hours','').replace(' days','').replace(' kg','').replace('%','').replace(' increase','').replace(' decrease','').replace(':','/'))
for i,(qid,want) in enumerate(zip(ids,values),1):
 q=bank[qid];assert q['id']==qid and q['prompt'] and q['explanation']
 if i<=20:
  assert len(q['options'])==4 and len(set(q['options']))==4 and 0<=q['answer']<4
  assert sum(number(o)==want for o in q['options'])==1,(i,want,q['options'])
  got=number(q['options'][q['answer']])
 else:got=number(q['answerText'])
 assert got==want,(i,got,want)
print('Ratio & partnership 02: 25 answers and structure verified')
