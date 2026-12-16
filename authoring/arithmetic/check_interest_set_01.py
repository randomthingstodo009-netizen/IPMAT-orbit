from fractions import Fraction as F
import json
from pathlib import Path
p=json.loads(Path(__file__).with_name('interest-set-01.json').read_text());paper=p['paper']; bank=p['bank'];ids=[i for s in paper['sections'] for i in s['questionIds']]
assert paper['id']=='b2-arith-interest-exam-01' and len(ids)==len(set(ids))==len(bank)==paper['questionCount']==25
assert [(s['qtype'],s['count']) for s in paper['sections']]==[('mcq',20),('sa',5)]
assert sum(s['durationMin'] for s in paper['sections'])==paper['durationMin']==42
checks=[
(10000*F(11,10)-F(9900)/F(11,10),2000),
(F(300)/(2*F(12,100)-(F(11,10)**2-1)),10000),
(4000*F(6,100)*2+8000*F(8,100)*2+12000*F(10,100)*2-80,4080),
(F(15600)/F(12,10)-10000*F(11,10),2000),
((F(21,10)-2)*100,10),
(20000*(F(11,10)**2-F(12,10)),200),
((1550*100-7500*4)/F(12500),10),
(20000*(1+3*F(8,100))-3*200,24200),
(F(11,10)**2/F(11,10)**2,1),
((12000-(4400-12000*F(1,10)))*F(11,10),9680),
(160000*(F(21,20)**4-1),34481),
(F(1100)/(F(1210,1100)*F(1,10)),10000),
((13000-10000-10000*F(8,10)*F(1,10))/10000*100,22),
(F(13,10)*25000/(F(12,10)+F(13,10)),13000),
(10000*(F(11,10)**2+F(11,10)+1-3),3100),
((1-F(11,10)**2*F(8,10))*100,F(16,5)),
((F(11,10)**3-1)*100/3,F(331,30)),
((16-13)/F(13*6-16*3)*100,10),
(F(3030)/(F(1,3)*F(9,100)*2+F(2,3)*F(18,100)*2+F(1,3)*F(9,100)*F(1,10)),10000),
((F(2400,2000)-1)/2*100,10),
(F(3600)/(F(12,10)**2-1-F(2,10)),15000),
(20000*(F(11,10)**3-(1+3*F(1,10))),620),
((800/F(1,10)+800+2000)*F(1,10),1080),
(2000*(F(105,100)**2+F(105,100)+1-3),305),
(40000*((1+F(1,10)*F(3,4))**2-1),6225)]
for i,(a,b) in enumerate(checks,1):assert a==b,(i,a,b)
key=['₹2,000','₹10,000','₹4,080','₹2,000','10%','₹200','10','₹24,200','It stays unchanged','₹9,680','₹34,481','₹10,000','22%','₹13,000','₹3,100','3.2% decrease','331/30%','10%','₹10,000','10%','15000','620','1080','305','6225']
for i,qid in enumerate(ids):
 q=bank[qid];assert q['id']==qid and q['prompt'].strip() and q['explanation'].strip()
 if i<20:
  assert q['qtype']=='mcq' and len(q['options'])==len(set(q['options']))==4 and 0<=q['answer']<4
  answer=q['options'][q['answer']]
 else:assert q['qtype']=='sa';answer=q['answerText']
 assert answer==key[i],(i+1,answer,key[i])
print('25 Interest 01 answers, exact calculations and structure passed')
