"""Independent rational calculations and structural checks for Profit & Loss 01."""
import json
from pathlib import Path
from fractions import Fraction as F
p=json.loads(Path(__file__).with_name('profit-loss-set-01.json').read_text()); paper=p['paper']; bank=p['bank']
ids=[i for s in paper['sections'] for i in s['questionIds']]
assert paper['id']=='b2-arith-profit-loss-exam-01' and paper['questionCount']==len(ids)==len(set(ids))==len(bank)==25
assert [(s['qtype'],s['count']) for s in paper['sections']]==[('mcq',20),('sa',5)]
assert sum(s['durationMin'] for s in paper['sections'])==paper['durationMin']==42
checks=[
((60*F(13,10)+50*F(9,10)-120)/120*100,F(5,2)),
((1-F(108,144))*100,25),
(((F(1,F(6,5))+F(1,F(4,5)))-2)/(F(1,F(6,5))+F(1,F(4,5)))*100,4),
((F(9,10)*F(15,12)-1)*100,F(25,2)),
((F(9,10)-F(8,10))/F(8,10)*100,F(25,2)),
(2000*F(3,2)*(F(9,10)*F(95,100)-F(8,10)),165),
((50-F(8,10)*60)/50*100,4),
((8-5)/(8*F(3,4)-5*F(4,5)),F(3,2)),
(1100*F(3,2)*F(9,10)*F(95,100)-1100,F(1243,4)),
((F(4,10)*25-4)/F(6,10),10),
((1-F(8,10)*F(5,4)*F(9,10))*100,10),
(F(160)/(F(1,10)+F(5,100)*F(12,10)),1000),
((100+F(1,10)*2000)/(F(2,10)+F(1,10)),1000),
((F(144,125)-1)*100,F(76,5)),
(F(165)/(F(9,10)*F(95,100)-F(8,10)),3000),
(F(2400)*F(5,4)/35,F(600,7)),
((22*F(11,10)-20)/20*100,21),
((1-F(120)/(175*F(9,10)))*100,F(500,21)),
((F(1320)*F(10,11)-960)/960*100,25),
((2*30+45)/F(3)*F(6,5)/F(9,10),F(140,3)),
(F(240)/(48*F(5,4)+24*F(9,10)-80),150),
((F(200*50)*F(108,100)-120*70)/(200-20-120),40),
(F(1020)/(50*F(2,10)+70*F(1,10)),60),
((126-F(9,10)*100)/(F(9,10)*100)*100,40),
(F(240)/(F(12,10)-F(9,10)),800)]
for n,(a,b) in enumerate(checks,1):assert a==b,(n,a,b)
key=['2.5%','25%','4%','12.5%','12.5%','₹165','4% loss','50%','₹310.75','10%','10% loss','₹1,000','₹1,000','15.2%','₹3,000','₹600/7','21%','23','25%','₹46 2/3','150','40','60','40','800']
for i,qid in enumerate(ids):
 q=bank[qid];assert q['id']==qid and q['prompt'].strip() and q['explanation'].strip()
 if i<20:
  assert q['qtype']=='mcq' and len(q['options'])==len(set(q['options']))==4 and 0<=q['answer']<4
  answer=q['options'][q['answer']]
 else:
  assert q['qtype']=='sa';answer=q['answerText']
 assert answer==key[i],(i+1,answer,key[i])
print('25 Profit & Loss answers, exact calculations and structure passed')
