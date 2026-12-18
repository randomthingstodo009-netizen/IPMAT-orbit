"""Independent sanity checks for unpublished drafts; not a novelty proof."""
import json,math
from fractions import Fraction as F
from pathlib import Path
q={x['id']:x for x in json.loads(Path(__file__).with_name('function-wave-candidates.json').read_text())['items']}
def ans(i):
 x=q[i];return x.get('answerText',x['options'][x['answer']] if 'options'in x else None)
f=lambda x:abs(x*x-4)
for x in (2,-2,math.sqrt(4+2*math.sqrt(2)),-math.sqrt(4+2*math.sqrt(2)),math.sqrt(4-2*math.sqrt(2)),-math.sqrt(4-2*math.sqrt(2))):assert abs(f(f(x))-4)<1e-10
assert ans('function-wave-01')=='6'
f=lambda x:abs(abs(x)-1)
roots=[]
for x in range(-20,21):
 y=x
 for _ in range(5):y=f(y)
 if y==0:roots.append(x)
assert roots==[-5,-3,-1,1,3,5] and sum(x*x for x in roots)==70 and ans('function-wave-02')=='70'
assert sum(k*k+3 for k in range(6))==73 and ans('function-wave-03')=='73'
assert [k for k in range(-12,13) if (k//6)+(F(6-k,6).__floor__())==1]==[-12,-6,0,6,12] and ans('function-wave-04')=='5'
assert sum(1 for x in range(-1,5) for y in range(-1,5) if x!=y and x*x-2*x==y*y-2*y)==4 and ans('function-wave-05')=='4'
f=lambda x:x*x+2*x
assert all(f(x+y)==f(x)+f(y)+2*x*y for x in range(-5,6) for y in range(-5,6)) and f(3)+f(-2)==15 and ans('function-wave-06')=='15'
assert F(1,2)+2==F(5,2) and F(3)+F(1,3)==F(10,3) and ans('function-wave-07')=='[2, 10/3]'
for x in (F(-5),F(3)):
 val=F(2*x-3,x+2)
 assert val==(F(13,3) if x<0 else F(3,5))
assert ans('function-wave-08').startswith('(−∞, 3/5]')
x=(math.sqrt(5)-1)/2
ff=lambda x:1/(1+abs(x))
assert abs(ff(ff(x))-x)<1e-12 and ans('function-wave-09')=='(√5 − 1)/2'
t=(3+math.sqrt(5))/2;x=-t/(t-1)
assert abs((x*x+1)/(x*x+2*x+2)-t)<1e-12 and ans('function-wave-10')=='(3 + √5)/2'
import itertools
valid=[a for a in itertools.product(range(5),repeat=5) if len(set(a))==2 and all(a[a[x]]==a[x] for x in range(5))]
assert len(valid)==80 and ans('function-wave-11')=='80'
assert sum(math.gcd(n,12)==math.gcd(n,18) for n in range(1,73))==48 and ans('function-wave-12')=='48'
sol=[F(-1),F(1,3),F(5,3)]
assert sum(sol)==1 and all(math.floor(x)==3*(x-math.floor(x))-1 for x in sol) and ans('function-wave-13')=='1'
assert sum(((n//2)-(n//3))%2==0 for n in range(1,101))==50 and ans('function-wave-14')=='50'
sol=[2,2-math.sqrt(3),2+math.sqrt(3)]
assert all(abs(x+1/x-((4-x)+1/(4-x)))<1e-10 for x in sol) and abs(sum(sol)-6)<1e-10 and ans('function-wave-15')=='6'
valid=[a for a in itertools.product(range(5),repeat=5) if all(a[a[x]]==x for x in range(5)) and sum(a[x]==x for x in range(5))==1]
assert len(valid)==15 and ans('function-wave-16')=='15'
assert math.sqrt(0)+math.sqrt(9)==3 and abs(2*math.sqrt(4.5)-3*math.sqrt(2))<1e-12 and ans('function-wave-17')=='[3, 3√2]'
print('Seventeen function candidates screened; novelty and quality review remain open.')
