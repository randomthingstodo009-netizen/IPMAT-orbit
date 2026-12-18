"""Independent exact checks for draft keys, not a novelty or difficulty gate."""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import json
q=json.loads(Path(__file__).with_name('quadratics-candidates.json').read_text())['items']
ks={F(r*r+2,r-1) for r in [2,3]}
# For x outside [3,4], (x−3)(x−4) is a product n(n+1)
# between n² and (n+1)² for a positive integer n, so only endpoints can work.
squares=[x for x in range(-100,101) if (z:=x*x-7*x+12)>=0 and isqrt(z)**2==z]
assert squares==[3,4]
# Convexity reduces the all-real interval condition to endpoint tests.
good_k=[k for k in range(-10,16) if (1-2*k+k+6)<0 and (9-6*k+k+6)<0]
# roots r and 3r require 3r²−2r−8 = 0; factor as (r−2)(3r+4).
r=F(2); p=2*r
roots=[2,3,5]; a=sum(roots[i]*roots[j] for i in range(3) for j in range(i+1,3));b=-roots[0]*roots[1]*roots[2]
wants=[str(sum(ks)),str(len(squares)),str(len(good_k)),str(p),str(a+b),'3x − 1']
assert len(q)==len(wants)
for row,want in zip(q,wants):
 if row['qtype']=='mcq':
  assert len(row['options'])==len(set(row['options']))==4
  got=row['options'][row['answer']]
 else: got=row['answerText']
 assert got==want,(row['id'],got,want)
print('Six quadratic candidate keys checked; qualitative and novelty review still required.')
