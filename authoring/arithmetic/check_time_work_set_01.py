from fractions import Fraction as F
import json
from pathlib import Path
p=json.loads(Path(__file__).with_name('time-work-set-01.json').read_text());paper=p['paper'];bank=p['bank'];ids=[i for s in paper['sections'] for i in s['questionIds']]
assert paper['id']=='b2-arith-work-exam-01' and len(ids)==len(set(ids))==len(bank)==paper['questionCount']==25
assert [(s['qtype'],s['count']) for s in paper['sections']]==[('mcq',20),('sa',5)]
assert sum(s['durationMin'] for s in paper['sections'])==paper['durationMin']==42
checks=[
(5+(1-F(5,20))/(F(1,12)-F(1,20)),F(55,2)),
(1/((F(1,6)+F(1,8)+F(1,12))/2-F(1,6)),48),
(2+(1-2*(F(1,6)-F(1,12)))/F(1,6),7),
(9+(1-4*(F(1,8)+F(1,12))-F(1,8))/F(1,12),F(19,2)),
((F(3,5)/(F(2,5)/(4*3+6*2)))/5,F(36,5)),
(5+F(12*15-12*5,8)-15,5),
(F(18000)*F(3*6,3*6+2*9),9000),
(1/(F(1,10)-(1-F(4,10))/9),30),
(6+(1-F(1,2)-6*(F(1,8)-F(1,12)))/F(1,8),8),
(1-(4*F(1,24)+4*F(1,12)),F(1,2)),
((1-4*F(3,5)*F(1,8))/F(1,8),F(28,5)),
(6+F(600-10*5*6,15*5),10),
(10+F(600-10*(30+20-10),20-10),30),
(F(15*8)*F(2,3)/4-15,5),
(1/(F(2,9)),F(9,2)),
(1/((1-8*(F(1,15)+F(1,20)))/4),60),
((1-2*(F(1,5)+F(1,10)-F(1,20)))/(F(1,10)-F(1,20)),10),
(F(3,5)/6-F(2,5)/8,F(1,20)),
(15*60+7*10,970),
((F(36)-F(33))/2,F(3,2)),
(24000*(1-3*(F(1,12)+F(1,18))),14000),
(F(3)/(F(1,8)/F(1,12)-1),6),
(6+F(6,10)/(F(1,6)-F(1,10)),15),
((1-3*F(1,30)-3*(F(1,15)+F(1,30)))*100,60),
(1200+15*3*F(1200,10*6)+11*2*F(1200,10*6),2540)]
for i,(a,b) in enumerate(checks,1):assert a==b,(i,a,b)
key=['27.5 days','48','7 hours','Day 10, half','7.2','5','₹9,000','30 days','8 hours','1/2','5.6','10','30','5','4.5','60','10 hours','1/20','16 h 10 min','1.5','14000','6','15','60','2540']
for i,qid in enumerate(ids):
 q=bank[qid];assert q['id']==qid and q['prompt'].strip() and q['explanation'].strip()
 if i<20:
  assert q['qtype']=='mcq' and len(q['options'])==len(set(q['options']))==4 and 0<=q['answer']<4
  answer=q['options'][q['answer']]
 else:assert q['qtype']=='sa';answer=q['answerText']
 assert answer==key[i],(i+1,answer,key[i])
print('25 time-and-work answers, exact calculations and structure passed')
