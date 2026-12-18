"""Exact arithmetic checks for six draft keys; no quality certification."""
from fractions import Fraction as F
from pathlib import Path
import json
q=json.loads(Path(__file__).with_name('sequences-candidates.json').read_text())['items']
# Check the GP by Vieta and exhibit a valid triple.
gp=[F(3),F(6),F(12)]
assert gp[0]*gp[2]==gp[1]**2 and sum(gp)==21 and sum(i*i for i in gp)==189
choices=[(17-4*d,d) for d in range(1,5) if all((17+4*d)%j for j in range(2,int((17+4*d)**.5)+1))]
assert choices==[(5,3)]
values=[sum((n*(3*n+2)-(n-1)*(3*(n-1)+2))%11==0 for n in range(1,101)),
 str(sum(1/i for i in gp)),
 sum(5+(n-1)*3 for n in range(1,11)),
 str(sum((F(1,n*(n+2)) for n in range(1,21)),F())),
 str(8*F(6)*F(1,2)**3),
 sum(abs(n*(n-10)-(n-1)*(n-11)) for n in range(1,11))]
assert len(q)==len(values)
for item,want in zip(q,values):
 got=item['options'][item['answer']] if item['qtype']=='mcq' else item['answerText']
 assert got==str(want),(item['id'],got,want)
print('Six sequence draft keys checked; quality and novelty review remain necessary.')
