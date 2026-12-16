from fractions import Fraction as F
from math import isqrt
import json
from pathlib import Path
p=json.loads(Path(__file__).with_name('speed-distance-set-02.json').read_text());paper=p['paper'];bank=p['bank'];ids=[i for s in paper['sections'] for i in s['questionIds']]
assert paper['id']=='b2-arith-tsd-exam-02' and len(ids)==len(set(ids))==len(bank)==paper['questionCount']==25
assert [(s['qtype'],s['count']) for s in paper['sections']]==[('mcq',20),('sa',5)]
assert sum(s['durationMin'] for s in paper['sections'])==paper['durationMin']==42
checks=[
((F(90,30+15)*30)*(F(1,15)-F(1,30)),2),
(((F(120+200,16)-10)*30-120),180),
(F(720)*F(3,15),144),
((30+20*F(45-30,20-15))/F(45-30,20-15),30),
(F(120,40+20)*60,120),
(F(360)/(F(2,3)*5+F(1,3)*8)*F(2,3)*5,200),
(F(20)*F(240-120,28-20)-120,180),
(30-10+2-2*10,2),
(F(250+100+150,20-15),100),
(F(200,5-3)*5,500),
(F(40)*F(20,60)/(40+20)*60,F(40,3)),
(90+F(1,4)/(F(1,60)-F(1,80)),150),
(F(240+180,20),21),
(F(120)/(1+F(1,2)),80),
((F(700,5000)-F(500,4000))*3600,54),
(F(60,20)+F(60,50),F(21,5)),
(F(100+2*30-40,15-12),40),
(F(120-30)/(F(3)-1-F(1,4)),F(360,7)),
(F(60)/(6-F(1,2)),F(120,11)),
(F(120,6-4)+30+F(4*30,6-4),150),
((2+F(300-40-60,50)+F(1,2))*60,390),
(F(isqrt(40**2+30**2),2),25),
(5000-F(50*3)*F(1,5)*100,2000),
(8+F(36,48)+F(29,4)+F(36,36),17),
(F(2200)/(2*F(22,7)*F(35,100)),1000)]
for i,(a,b) in enumerate(checks,1):assert a==b,(i,a,b)
key=['2 hours','180 m','144 m','30','120 km','200 m','10 seconds','2 km downstream','100 seconds','500 m','13 1/3','150 km','21','80 km/h','54','20 km/h','40','360/7 km/h','120/11','150','390','25','2000','17','1000']
for i,qid in enumerate(ids):
 q=bank[qid];assert q['id']==qid and q['prompt'].strip() and q['explanation'].strip()
 if i<20:
  assert q['qtype']=='mcq' and len(q['options'])==len(set(q['options']))==4 and 0<=q['answer']<4
  answer=q['options'][q['answer']]
 else:assert q['qtype']=='sa';answer=q['answerText']
 assert answer==key[i],(i+1,answer,key[i])
print('25 time-speed-distance 02 answers, exact calculations and structure passed')
