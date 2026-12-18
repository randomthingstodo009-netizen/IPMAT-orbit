"""Finite and exact screens for the newer candidates, not a full review."""
from fractions import Fraction as F
from pathlib import Path
import json, math
q={x['id']:x for x in json.loads(Path(__file__).with_name('further-candidates.json').read_text())['items']}
def pick(k):
 a=q[k];return a['options'][a['answer']]
a=1; hits=[]
for n in range(1,31):
 if a%5==0:hits.append(n)
 a=2*a+3
assert hits==list(range(2,31,4)) and pick('further-seq-01')=='8'
a,d=2,4
assert a>0 and d>0 and a+(a+4*d)==20 and (a+d)*(a+3*d)==84
assert sum(a+i*d for i in range(10))==200 and pick('further-seq-02')=='200'
u=(5+math.sqrt(7))/2;v=(5-math.sqrt(7))/2
assert abs(u*u+v*v-16)<1e-10 and u>0 and v>0
xs=[u*u-4,v*v-4]
assert all(abs(math.sqrt(x+4)+math.sqrt(12-x)-5)<1e-10 for x in xs)
assert abs(sum(xs)-8)<1e-10 and pick('further-surds-01')=='8'
f=lambda x:x*x-4*x+5
hits=[x for x in range(-30,31) if f(x)+f(6-x)<=22 and f(x)%5==0]
assert hits==[0,4,5] and pick('further-functions-01')=='3'
print('Four further draft keys checked; qualitative and semantic review required.')
