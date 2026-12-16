from fractions import Fraction as F
import json
from pathlib import Path
p=json.loads(Path(__file__).with_name('speed-distance-set-01.json').read_text());paper=p['paper'];bank=p['bank'];ids=[i for s in paper['sections'] for i in s['questionIds']]
assert paper['id']=='b2-arith-tsd-exam-01' and len(ids)==len(set(ids))==len(bank)==paper['questionCount']==25
assert [(s['qtype'],s['count']) for s in paper['sections']]==[('mcq',20),('sa',5)]
assert sum(s['durationMin'] for s in paper['sections'])==paper['durationMin']==42
checks=[
(F(54)*F(5,18)*(F(12,10)*30-12),360),
(40*(1+F(180-40,40+30)),120),
(F(48,10+2)+F(48,10-2),10),
(F(18)*F(9)*F(5,18)/(18-15)*F(18,5),54),
(F(6-1)/(F(1,30)+F(1,45)),90),
(F(1,2)+F(12,18-12)*F(1,2)+F(18,18),F(5,2)),
(sum(1 for t in range(40,300,40)),7),
((1-F(10,12))/(F(10,8)-1),F(2,3)),
((F(8+12,2)-2*F(8*12,8+12))*10,4),
(1/(F(1,3*50)+F(2,3*75)),F(450,7)),
(F(240)/(F(120,120)+F(120,80)+F(1,2)),80),
(F(90,12)-F(90,15),F(3,2)),
((F(1,2)/(F(1,40)-F(1,60)))/60+F(1,4),F(5,4)),
(F(6)*F(2,3),4),
(F(300+15*10)/(20-15)*20,1800),
(F(36)/(F(36,24)+F(20,60)),F(216,11)),
(4*F(15,2)/F(3,4),40),
(F(13,12)/(F(1,30)+F(1,45)+F(1,60)),15),
(2*(1+F(10+2,14-2)),4),
(F(60)/((F(60,24)-F(60,120))/2),60),
(400*(1-F(9,10)**2),76),
(500,500),
(F(41,10)/(F(3,5*30)+F(2,5*45)+F(1,60)),90),
(3*(F(9,9)+F(9,18)+F(20,60))*60,330),
(F(1,2)/(F(1,60)-F(1,80)),120)]
for i,(a,b) in enumerate(checks,1):assert a==b,(i,a,b)
key=['360 m','120 km','10 km/h','54 km/h','90 km','11:30','7','2:3','0.4 km/h','450/7 km/h','80 km/h','1.5','9:15','4 m/s','1,800 m','216/11 km/h','40 km/h','15 km','4 km','60 seconds','76','500','90','330','120']
for i,qid in enumerate(ids):
 q=bank[qid];assert q['id']==qid and q['prompt'].strip() and q['explanation'].strip()
 if i<20:
  assert q['qtype']=='mcq' and len(q['options'])==len(set(q['options']))==4 and 0<=q['answer']<4
  answer=q['options'][q['answer']]
 else:assert q['qtype']=='sa';answer=q['answerText']
 assert answer==key[i],(i+1,answer,key[i])
print('25 time-speed-distance answers, exact calculations and structure passed')
