"""Independent exact-arithmetic answers and structure for Profit & Loss 02."""
from fractions import Fraction as F
import json
from pathlib import Path
p=json.loads(Path(__file__).with_name('profit-loss-set-02.json').read_text());paper=p['paper'];bank=p['bank']
ids=[i for section in paper['sections'] for i in section['questionIds']]
assert paper['id']=='b2-arith-profit-loss-exam-02' and len(ids)==len(set(ids))==len(bank)==paper['questionCount']==25
assert [(s['qtype'],s['count']) for s in paper['sections']]==[('mcq',20),('sa',5)]
assert sum(s['durationMin'] for s in paper['sections'])==paper['durationMin']==42
checks=[
 (F(6,5)/(F(3,2)-F(6,5)),4),
 ((18+10)*F(5,7),20),
 ((2*180*F(9,10)-300)/300*100,8),
 ((250*80+1000)*F(6,5)/120,210),
 (((60*F(11,10)/55)-1)/(60*F(11,10)/55)*100,F(50,3)),
 (F(45)/(F(125,100)*F(9,10)-F(105,100)),600),
 (100*72*F(6,5)/(80*F(9,10)),120),
 (2000-F(192)/F(8,100)*F(82,100),32),
 ((1-F(14,10)*F(9,10)/F(16,10))*100,F(85,4)),
 ((20000+2500)*F(6,5)/F(9,10),30000),
 ((6000+3000)/F(70-40),300),
 (((F(1800)/(F(1800)/(2*F(9,10))*F(6,5)))-1)*100,50),
 ((95*150-100*100)/F(100*100)*100,F(85,2)),
 (F(10200)/(40+60*F(3,4)),120),
 ((F(125,100)*F(80,100)/F(90,100)-1)*100,F(100,9)),
 (F(11520)/F(8,10)/F(12,10)-10000,2000),
 (F(9000)/(10*9)*F(5,4),125),
 ((F(10,12)-F(8,10))/F(10,12)*100,4),
 (100*(100-50)-150*(80-50),500),
 ((60-F(66)/F(6,5))/(F(66)/F(6,5)-40),F(1,3)),
 ((3200-40*(150-120))/F(120-100),100),
 ((1200+800)/F(1,10),20000),
 ((1200+240)/(F(8,10)*F(9,10)),2000),
 ((80*100+1000-80*50)/F(150-50),50),
 ((120000-80000-12000)*F(15000*8,25000*12+15000*8),8000)]
for i,(a,b) in enumerate(checks,1):assert a==b,(i,a,b)
key=['4','20','8%','210','16 2/3%','₹600','₹120','₹32 loss','21.25%','₹30,000','300','50%','42.5%','₹120','100/9%','₹2,000','₹125','4%','The first is ₹500 higher','1:3','100','20000','2000','50','8000']
for i,qid in enumerate(ids):
 q=bank[qid];assert q['id']==qid and q['prompt'].strip() and q['explanation'].strip()
 if i<20:
  assert q['qtype']=='mcq' and len(q['options'])==len(set(q['options']))==4 and 0<=q['answer']<4
  answer=q['options'][q['answer']]
 else:assert q['qtype']=='sa';answer=q['answerText']
 assert answer==key[i],(i+1,answer,key[i])
print('25 Profit & Loss 02 answers, exact calculations and structure passed')
