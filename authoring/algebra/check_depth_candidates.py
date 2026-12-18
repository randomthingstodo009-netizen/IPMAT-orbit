"""Independent finite enumeration and algebraic samples for depth drafts.

These checks are useful error screens, not an exam-standard or novelty certificate.
"""
import json, math
from fractions import Fraction as F
from pathlib import Path
q = {item['id']: item for item in json.loads(Path(__file__).with_name('depth-candidates.json').read_text())['items']}

def selected(i):
 item=q[i]
 return item['options'][item['answer']] if item['qtype']=='mcq' else item['answerText']

# For the modulus/quadratic equation, outside roots exist for k>0. Its inner
# discriminant is positive iff k<4-2*sqrt(3), for k in (0,1].
assert sum((4-F(1,m))**2 > 12 for m in range(1,21)) == 19
assert selected('depth-quad-01')=='19'
counts = {k:sum((x-k)**2 < k+2 for x in range(k-20,k+21)) for k in range(-20,21)}
assert [k for k,n in counts.items() if n==5]==list(range(3,8))
assert selected('depth-quad-02')=='5'
pairs=[(r,s) for r in range(-6,7) for s in range(r+1,7) if r*s==-6 and len({-1,1,r,s})==4]
assert pairs==[(-3,2),(-2,3)] and selected('depth-poly-03')=='2'
a=1; multiples=[]
for n in range(1,101):
 if a%7==0: multiples.append(n)
 a+=n
assert multiples==list(range(4,101,7)) and len(multiples)==14
assert selected('depth-seq-01')=='14'
progressions=[(a,d) for a in range(1,51) for d in range(1,51) if a+8*d<=50 and sum(a+i*d for i in range(9))%13==0]
assert len(progressions)==11 and selected('depth-seq-02')=='11'
# Equality example: a=4+4sqrt(3)/3; b=c=(12-a)/2.
a=4+4*math.sqrt(3)/3;b=(12-a)/2
assert b>0 and abs(2*a*b+b*b-44)<1e-10
assert selected('depth-ineq-01')=='4 + 4√3/3'
def count(k):
 return sum(abs(x-1)+abs(x-5)<=k and (x-1)*(x-5)>=0 for x in range(-100,101))
assert [k for k in range(1,101) if count(k)==4]==[6,7]
assert selected('depth-ineq-02')=='13'
r1=(5-math.sqrt(5))/2;r2=(5+math.sqrt(5))/2
for x in (.01,.5,.99,1.01,1.2,1.5,2,3,3.7,4,10):
 actual=math.log(x*x-4*x+5,x)>1
 expected=1<x<r1 or x>r2
 assert actual==expected,(x,actual,expected)
assert selected('depth-logs-01').startswith('(1, (5 − √5)/2)')
print('Eight depth-draft keys checked; qualitative and semantic-duplication review remains.')
