from fractions import Fraction as F
import json
from pathlib import Path
p=json.loads(Path(__file__).with_name('averages-mixtures-set-01.json').read_text());paper=p['paper'];bank=p['bank'];ids=[i for s in paper['sections'] for i in s['questionIds']]
assert paper['id']=='b2-arith-ama-exam-01' and len(ids)==len(set(ids))==len(bank)==paper['questionCount']==25
assert [(s['qtype'],s['count']) for s in paper['sections']]==[('mcq',20),('sa',5)]
assert sum(s['durationMin'] for s in paper['sections'])==paper['durationMin']==42
checks=[
(F(30*64+10*72-(80-60),40),F(131,2)),
(F(60)*(F(35,100)-F(30,100))/(F(50,100)-F(35,100)),20),
(F(100)*(64-55)/(70-55),60),
(F(12*30-10-70+42+50,12),31),
((40*F(30,100)-10*F(30,100)+10*(60*F(10,100)+10*F(30,100))/70)/40*100,F(180,7)),
(F(6*18-2*12+3*20,7),F(144,7)),
(6*29-5*(30+3)-3,6),
(F(30*20000-5*24000+5*30000,30),21000),
(F(50*70-20*58,30),78),
((40*F(75,100)+20*F(40,100))*F(4,5),F(152,5)),
((80-74)*F(100,80-65),40),
(F(2,5)*50+F(3,5)*70*F(11,10),F(331,5)),
(8*20-(7*21-(22-12)),23),
(F(20*100+20*160,40),130),
((100*F(30,100)*F(80,100)*F(75,100)+40*F(60,100))/140*100,30),
(F(7*62+90,8),F(131,2)),
((2+3)*F(9,10)*500-(2*300+3*500),150),
(40*F(3,4)*F(40,50),24),
(F(50)*(75-72)/(90-75),10),
(F(40*64-4*80,36),F(560,9)),
(sum(i*i for i in range(22,27)),2890),
((F(40,100)*60-80*F(25,100)*F(60,80))/(1-F(40,100)),15),
(15*32+70-16*33,22),
((60000+F(3,5)*60000*F(12,10))/3,34400),
(F(28,100)*20/(F(20,100)+F(50,100)-2*F(28,100)),40)]
for i,(a,b) in enumerate(checks,1):assert a==b,(i,a,b)
key=['65.5','20','60','31','180/7%','144/7','6','₹21,000','78','30.4','40%','₹66.20','23','₹130','30%','65.5','₹150','24','10','62 2/9','2890','15','22','34400','40']
for i,qid in enumerate(ids):
 q=bank[qid];assert q['id']==qid and q['prompt'].strip() and q['explanation'].strip()
 if i<20:
  assert q['qtype']=='mcq' and len(q['options'])==len(set(q['options']))==4 and 0<=q['answer']<4
  answer=q['options'][q['answer']]
 else:assert q['qtype']=='sa';answer=q['answerText']
 assert answer==key[i],(i+1,answer,key[i])
print('25 averages-and-mixtures answers, exact calculations and structure passed')
