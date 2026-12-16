from fractions import Fraction as F
import json
from pathlib import Path
p=json.loads(Path(__file__).with_name('interest-set-02.json').read_text());paper=p['paper'];bank=p['bank'];ids=[i for s in paper['sections'] for i in s['questionIds']]
assert paper['id']=='b2-arith-interest-exam-02' and len(ids)==len(set(ids))==len(bank)==paper['questionCount']==25
assert [(s['qtype'],s['count']) for s in paper['sections']]==[('mcq',20),('sa',5)]
assert sum(s['durationMin'] for s in paper['sections'])==paper['durationMin']==42
checks=[
(F(121,100)/F(130,100),F(121,130)),
(10000+(2000-10000*F(8,100))/F(12,100),20000),
((F(12100)/F(11,10)+12100)/F(11,10),21000),
(F(2016)/(F(11,10)**2-1)/F(8,10)/12,1000),
(10000*(F(11,10)*F(12,10)-(1+F(1,10)+F(2,10))),200),
((12000-10800-200)/(F(10800)/F(108,100))*100,10),
(10000*((1+F(2,10)*F(9,10))**2-1),3924),
((15000*F(8,100)+10000*F(12,100))*F(95,100),2280),
(F(160)/(F(24,100)/3*F(1,10)*2),10000),
((1-F(9,10)**2*F(12,10))*100,F(14,5)),
(F(4800)*100/(12000*4),10),
((F(11,10)**2-1)*100,21),
(F(860)/(F(12,10)*F(98,100)-(1+F(18,100)*F(1,2))),10000),
((3600-30000*F(8,100))/10000*100,12),
(F(1100,11000)*100,10),
((1-F(11,10)**2/(F(11,10)*F(12,10)))*100,F(25,3)),
((2200-20000*F(8,100))/(F(12,100)-F(8,100)),15000),
(F(12)/(12-10),6),
(10000*(F(11,10)**2-F(12,10)*F(95,100)),700),
((10000*F(11,10)-100)*F(11,10)-100,11890),
(F(1,2)/(F(1,2)/4),4),
((F(2100)/F(2,10)+500)/F(11,10),10000),
(F(14520)/((1+4*F(5,100))*F(11,10)**2),10000),
(F(13200)/F(11,10)/F(3,10),40000),
(F(1400)/(F(3,5)*F(5,100)+F(2,5)*F(1,10)),20000)]
for i,(a,b) in enumerate(checks,1):assert a==b,(i,a,b)
key=['121:130','₹20,000','₹21,000','₹1,000','₹200','10%','₹3,924','₹2,280','₹10,000','2.8% loss','10','21%','₹10,000','12%','10%','It falls by 8 1/3%','₹15,000','6','₹700','₹11,890','4','10000','10000','40000','20000']
for i,qid in enumerate(ids):
 q=bank[qid];assert q['id']==qid and q['prompt'].strip() and q['explanation'].strip()
 if i<20:
  assert q['qtype']=='mcq' and len(q['options'])==len(set(q['options']))==4 and 0<=q['answer']<4
  answer=q['options'][q['answer']]
 else:assert q['qtype']=='sa';answer=q['answerText']
 assert answer==key[i],(i+1,answer,key[i])
print('25 Interest 02 answers, exact calculations and structure passed')
