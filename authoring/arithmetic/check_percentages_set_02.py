"""Answer-key, shape and independent exact-arithmetic checks for set 02."""
import json
from fractions import Fraction as F
from pathlib import Path
pack=json.loads(Path(__file__).with_name('percentages-set-02.json').read_text());paper=pack['paper'];bank=pack['bank']
ids=[i for sec in paper['sections'] for i in sec['questionIds']]
assert paper['questionCount']==25 and len(ids)==len(set(ids))==len(bank)==25
assert [(s['qtype'],s['count']) for s in paper['sections']]==[('mcq',20),('sa',5)]
assert sum(s['durationMin'] for s in paper['sections'])==paper['durationMin']==42
vals={
1:(F(15)*(1-F(40,100))/(F(55,100)-F(40,100)),60),
2:((1-(F(60,100)*F(120,100)*F(80,100)+F(40,100)*F(90,100)*F(110,100)))*100,F(28,10)),
3:(int((1-F(135,162))*100),16),
4:((1-F(80,100)*(F(75,100)*F(150,100)*F(90,100)+F(25,100)*F(90,100)))*100,1),
5:((F(125,100)/F(90,100)-1)*100,F(350,9)),
6:(F(15,25)*100,60),
7:(F(15)/(F(75,100)*F(120,100)),F(50,3)),
8:((1+F(10,100))*(1+F(20,100)),F(132,100)),
9:((F(60,1)/(F(50*54-20*60,30))-1)*100,20),
10:(F(2,3)*42000,28000),
11:((F(130,100)*F(20,100)/F(25,100)-1)*100,4),
12:((1+F(125,100)*F(9,10)+F(9,10))*F(500)/(F(125,100)*F(9,10)-1),12100),
13:(60+65-2*45,35),
14:(F(30,100)*F(4,5)**2,F(192,1000)),
15:(F(1056)/(F(80,100)*F(110,100)),1200),
16:((1-F(105,125))*100,16),
17:((F(3*120+2*90,5*100)-1)*100,8),
18:(F(80,100)*F(90,100)*F(40,100)*100,F(144,5)),
19:((F(6,5)-1)*100,20),
20:((F(1,1)/F(90,100)-1)*100,F(100,9)),
21:((F(40,100)*220-78)/(F(40,100)-F(30,100)),100),
22:((F(125,100)-F(105,100))/(F(105,100)-F(80,100))*100,80),
23:((1-F(120,125))*100,4),
24:(80-F(30,100)*80/F(40,100),20),
25:(F(4500)/(F(15,100)*F(2,5)+F(5,100)*F(3,5)),50000)}
for n,(actual,expected) in vals.items():assert actual==expected,(n,actual,expected)
key=['60 litres','It falls by 2.8%','16','1% loss','350/9%','60%','16 2/3 days','10','20%','₹28,000','4% increase','₹12,100','35%','10','₹1,200','16% decrease','8% increase','28.8%','20%','100/9%','100','80','4','20','50000']
for n,qid in enumerate(ids):
 q=bank[qid]; assert q['id']==qid and q['prompt'].strip() and q['explanation'].strip()
 if n<20:
  assert q['qtype']=='mcq' and len(q['options'])==len(set(q['options']))==4 and 0<=q['answer']<4
  a=q['options'][q['answer']]
 else:
  assert q['qtype']=='sa';a=q['answerText']
 assert a==key[n],(n+1,a,key[n])
print('25 keys and exact arithmetic checks passed (20 MCQ, 5 SA)')
