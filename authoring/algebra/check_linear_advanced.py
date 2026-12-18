"""Independent, exact checks for advanced linear candidates (not a difficulty gate)."""
from fractions import Fraction as F
from math import ceil
import json
from pathlib import Path
q=json.loads(Path(__file__).with_name('linear-advanced-candidates.json').read_text())['items']
lo=F(50)+F(10,3)*F(150,11); hi=F(50)+F(10,3)*F(75,4)
rates=(F(1,12)+F(1,15)+F(1,20))/2
u=(F(5,12)+F(1,12))/3; v=F(5,12)-u
values=[
 sum(lo<=i<=hi for i in range(50,151)),
 sum(4*ceil(n/3)==5*ceil(n/4) for n in range(1,25)),
 sum(any(x+y==k+4 and 2*x+5*y==3*k+22 and x<y
     for x in range(1,40) for y in range(1,40)) for k in range(1,31)),
 len({c for a in range(1,31) for b in range(1,31) for c in range(1,31)
      if 2*a+3*b+4*c==105 and 5*a+4*b+3*c==105}),
 str(1/u**2+1/v**2),
 sum(abs(a-5)<6 for a in range(-5,16)),
 str((1-F(2,15))/rates)+' days',
 2**(4+2),
 24,
 sum(k for k in range(-10,11) if (k-1)**2==4),
]
assert len(q)==len(values)==10
for item,want in zip(q,values):
 assert len(item['options'])==len(set(item['options']))==4
 assert item['options'][item['answer']]==str(want),(item['id'],item['options'][item['answer']],want)
# Check the finite linear-programming extreme points independently.
assert max(3*x+2*y for x,y in [(0,0),(7,0),(4,6),(0,10)])==24
print('Ten new linear candidate keys checked; explanation, difficulty and novelty reviews remain necessary.')
