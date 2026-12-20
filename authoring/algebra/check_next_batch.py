"""Independent error screens for additional drafts; no quality certification."""
import json,math
from fractions import Fraction as F
from pathlib import Path
q={x['id']:x for x in json.loads(Path(__file__).with_name('next-batch-candidates.json').read_text())['items']}
def ans(i):
 x=q[i];return x['options'][x['answer']]
a,d=4,3;terms=[a+i*d for i in range(20)]
assert sum(terms[::2])==310 and sum(terms[1::2])-sum(terms[::2])==30 and sum(terms)==650
assert terms[-1]==61 and ans('next-seq-01')=='61'
count=[]
for k in range(-5,11):
 disc=k*k-4*(k-3)
 if disc>=0:
  roots=sorted(((k-math.sqrt(disc))/2,(k+math.sqrt(disc))/2))
  if 0<roots[0]<1 and roots[1]>2:count.append(k)
assert count==list(range(4,11)) and ans('next-quad-01')=='7'
pairs=[(x,y) for x in range(1,10) for y in range(1,10) if x*x+x*y+y*y==91]
assert max(x+y for x,y in pairs)==11 and ans('next-ineq-01')=='11'
r=F(2,3);a=5
assert F(a,1)/(1-r)==15 and F(a*a,1)/(1-r*r)==45
assert sum(a*r**i>=1 for i in range(50))==4 and ans('next-seq-02')=='4'
from fractions import Fraction
vals=[n for n in range(-10,11) if n!=-3 and (lambda x:x.denominator==1 and x>=0 and math.isqrt(x.numerator)**2==x.numerator)(Fraction(n*n+5*n+12,n+3))]
assert vals==[-1,0] and ans('next-func-01')=='2'
progressions=[(15-d,15,15+d) for d in range(1,15) if (15-d)*15*(15+d)%81==0]
assert progressions==[(12,15,18),(9,15,21),(3,15,27)] and ans('next-seq-03')=='3'
print('Six further candidates mathematically screened; no novelty or difficulty certification.')
