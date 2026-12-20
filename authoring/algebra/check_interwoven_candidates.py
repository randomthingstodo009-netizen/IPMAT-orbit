"""Exact and finite error screens; not a difficulty or novelty assessment."""
import json, math
from fractions import Fraction as F
from pathlib import Path
q={x['id']:x for x in json.loads(Path(__file__).with_name('interwoven-candidates.json').read_text())['items']}
def selected(i):
 a=q[i]; return a['options'][a['answer']] if a['qtype']=='mcq' else a['answerText']
valid=[]
for k in range(-50,101):
 x,y,z=F(k-2,2),F(22-k,2),F(k+2,2)
 if min(x,y,z)>0 and x+y>z and y+z>x and z+x>y:valid.append(k)
assert valid==list(range(8,18)) and selected('weave-linear-01')=='10'
# First two equations imply the third exactly when k=7,t=60.
for z in range(-4,5):
 y=12-3*z;x=2*z
 assert x+y+z==12 and 2*x+3*y+5*z==36
 assert 4*x+5*y+7*z==60
assert selected('weave-linear-02')=='67'
x,y,z=2,4,64
assert y==x**2 and z==y**3==32*x and str(x+y+z)==selected('weave-logs-01')
a,b=1,2; hits=[]
for n in range(1,101):
 if a%3==0:hits.append(n)
 a,b=b,a+b
assert len(hits)==25 and selected('weave-seq-01')=='25'
def f(x):return math.floor(x)
def g(x):return 2*x-3
ks=[k for k in range(1,41) if f(g(F(k,4)))==g(f(F(k,4)))]
assert len(ks)==20 and selected('weave-func-01')=='20'
assert 3+3+3*3==15 and 3+3==6
for x in [F(1,100),F(1),F(3),F(10),F(1499,100)]:
 y=(15-x)/(1+x)
 assert y>0 and x+y+x*y==15 and 6<=x+y<15
assert selected('weave-ineq-01')=='It has minimum 6 but no maximum'
print('Six interwoven draft keys checked; further qualitative and novelty review required.')
