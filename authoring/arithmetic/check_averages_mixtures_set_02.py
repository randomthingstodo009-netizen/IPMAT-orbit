"""Independent exact-arithmetic and schema checks for AMA 02."""
import json
from fractions import Fraction as F
from pathlib import Path
p=json.loads(Path(__file__).with_name('averages-mixtures-set-02.json').read_text());paper=p['paper'];bank=p['bank']
ids=sum((s['questionIds'] for s in paper['sections']),[])
assert len(ids)==len(set(ids))==len(bank)==25 and set(ids)==set(bank)
assert [s['count'] for s in paper['sections']]==[20,5]
assert all(bank[x]['qtype']=='mcq' for x in ids[:20]) and all(bank[x]['qtype']=='sa' for x in ids[20:])
# Calculations from the question data, separate from the answer keys.
values=[9*24-7*25-32,F(30*68-25*70,5),F((20*48+30*60)*6,5*45),F(40*3*2,4*3),F(27**2+35**2,2),F(30-10-20*F(1,5),30)*100,F(1020-20*42,3)+8,F((20*F(3,4)*F(4,5)+16)*100,80),F(6*(36-30),30-29)*F(7,12),15+((12*23-12*25)+36),F(8*(320-245),245-200),F(12*20-18,11),F(12+8,2)*8,30,12*25000-(4*18000+8*21000)+4*(25000-18000)*F(1,10)*F(1,2),10,5*14+5*20-9*17,F(16*F(3,4)*F(4,5)),(6*72-5*68)-F((5*68-3*70)+40,2),F(55-40,F(7,10)-F(1,2)),F(24+30-7-13,2),45-F(9,F(1,4)),F(9-4,F(1,4)),F(F(584,1000)*50-24,F(52,100)),(F(100-14-20-26,5)*2)*(F(100-14-20-26,5)*3)]
def number(s):return F(s.replace('₹','').replace(',','').replace(' hours','').replace(' litres','').replace(' days','').replace(' kg','').replace(' km/h','').replace('%','').replace(':','/'))
for i,(qid,want) in enumerate(zip(ids,values),1):
 q=bank[qid];assert q['id']==qid and q['prompt'] and q['explanation']
 if i<=20:
  assert len(q['options'])==4 and len(set(q['options']))==4 and 0<=q['answer']<4
  assert sum(number(o)==want for o in q['options'])==1,(i,want,q['options'])
  got=number(q['options'][q['answer']])
 else:got=number(q['answerText'])
 assert got==want,(i,got,want)
print('AMA 02: 25 answers and structure verified')
