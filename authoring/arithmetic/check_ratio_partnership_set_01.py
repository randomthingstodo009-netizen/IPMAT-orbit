from fractions import Fraction as F
from math import lcm
import json
from pathlib import Path
p=json.loads(Path(__file__).with_name('ratio-partnership-set-01.json').read_text());paper=p['paper'];bank=p['bank'];ids=[i for s in paper['sections'] for i in s['questionIds']]
assert paper['id']=='b2-arith-ratio-exam-01' and len(ids)==len(set(ids))==len(bank)==paper['questionCount']==25
assert [(s['qtype'],s['count']) for s in paper['sections']]==[('mcq',20),('sa',5)]
assert sum(s['durationMin'] for s in paper['sections'])==paper['durationMin']==42
checks=[
(F(1240,31)*10-40,360),
(F(24000)*F(45000*8,30000*12+45000*8),12000),
(F(40,5-3)*(5+3),160),
(F(200,5-3)*(7+3)+100,1100),
(F(260,13)*(5*F(12,10)+8*F(9,10)),264),
((20*F(3,5)+40*F(1,4))/(20*F(2,5)+40*F(3,4)),F(11,19)),
(F(21000)*F(50000*6,40000*12+60000*8+50000*6),5000),
(F(3500,35)*(15-8),700),
(F(10+5,5-4)*9,135),
(F(14000)*F(4*18*5,4*18*5+6*12*2),10000),
(F(5)*F(12,10)*F(9,10)/(6*F(12,10)),F(3,4)),
(F(50000)*F(1,5)+F(50000)*F(4,5)*F(2,5),26000),
((F(160,16)*(3*3-5*2)/(3-5))*7,35),
(F(7)*F(4,5)/(5*F(3,5)),F(28,15)),
(F(10)/(F(5)-F(5,2))*F(10,3),F(40,3)),
(F(30)/(5-4)*4+15,135),
((F(50,100)*60-F(30,100)*70)/(F(50,100)-F(20,100)),30),
(F(5*(12-7)+6*(12-7),5*7-6*5)*7,77),
((F(3,2)+1)/(F(3,2)-1),5),
(2*(30*F(12,10)+18*F(125,100)),117),
(F(220,35-24)*30,600),
(F(54000)*F(36000*8+18000*4,24000*12+36000*8+18000*4),30000),
(F(40*(2+3),2*7-3*3)*10,400),
(F(90,5-2)*(2+3+5)*F(8,10),240),
(F(720,lcm(3,4,5))*(3+4+5),144)]
for i,(a,b) in enumerate(checks,1):assert a==b,(i,a,b)
key=['₹360','₹12,000','₹160','1,100 g','₹264','11:19','₹5,000','₹700','135','₹10,000','3:4','₹26,000','₹35','28:15','40/3','135','1:1','77','5:1','117','600','30000','400','240','144']
for i,qid in enumerate(ids):
 q=bank[qid];assert q['id']==qid and q['prompt'].strip() and q['explanation'].strip()
 if i<20:
  assert q['qtype']=='mcq' and len(q['options'])==len(set(q['options']))==4 and 0<=q['answer']<4
  answer=q['options'][q['answer']]
 else:assert q['qtype']=='sa';answer=q['answerText']
 assert answer==key[i],(i+1,answer,key[i])
print('25 ratio-and-partnership answers, exact calculations and structure passed')
