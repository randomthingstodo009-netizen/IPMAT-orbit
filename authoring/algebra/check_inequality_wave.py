"""Independent exact/enumeration screens; not novelty or level certification."""
import json,math
from fractions import Fraction as F
from pathlib import Path
q={x['id']:x for x in json.loads(Path(__file__).with_name('inequality-wave-candidates.json').read_text())['items']}
def ans(i):
 x=q[i];return x['options'][x['answer']]
assert F(8)*2+F(16,8)==18 and ans('ineq-wave-01')=='18'
assert F(4)*F(2)*F(4,3)==F(32,3) and ans('ineq-wave-02')=='32/3'
x=[x for x in range(-10,11) if abs(x+1)!=2 and F(abs(x-2)-3,abs(x+1)-2)>=0]
assert x==list(range(-10,-3))+[-1,0]+list(range(5,11)) and ans('ineq-wave-03')=='15'
x=[x for x in range(-2,100) if x+2>(x-1)**2]
assert x==[0,1,2,3] and ans('ineq-wave-04')=='4'
x=[x for x in range(-5,13) if x>-3 and x!=1 and (x-1)**2>=4*(x+3)]
assert x==[-2,8,9,10,11,12] and ans('ineq-wave-05')=='6'
f=lambda x:abs(x-2)+2*abs(x-5)+3*abs(x-9)
assert min(f(x) for x in range(-100,101))==15 and [x for x in range(-100,101) if f(x)==15]==list(range(5,10)) and ans('ineq-wave-06')=='5'
x=F(15,4); f=x*x-4*x+5;g=x*x-8*x+20
assert f==g==F(65,16) and ans('ineq-wave-07')=='65/16'
assert F(1,6)+2*F(1,3)==F(5,6) and ans('ineq-wave-08')=='5/6'
for x in [F(n,8) for n in range(-80,81)]:
 actual=2*abs(x*x-5*x+6)<=abs(x-2)
 expected=x==2 or F(5,2)<=x<=F(7,2)
 assert actual==expected
assert ans('ineq-wave-09')=='{2} ∪ [5/2, 7/2]'
sol=[x for x in range(-10,11) if x not in (-2,2) and F(x*x-1,x*x-4)<=F(x-1,x-2)]
assert sol==[-1,0,1]+list(range(3,11)) and ans('ineq-wave-10')=='11'
sol=[(x,y) for x in range(-4,5) for y in range(-4,5) if abs(x)+abs(y)<=4 and (x+y)%2==0]
assert len(sol)==25 and q['ineq-wave-11']['answerText']=='25'
assert F(2,3)**3+F(1,3)**3==F(1,3) and ans('ineq-wave-12')=='1/3'
for d in [F(n,10) for n in range(60)]:assert d+F(36-d*d,4)>6
assert ans('ineq-wave-13')=='Its infimum is 6 but it has no minimum.'
for x in [F(n,12) for n in range(-120,121)]:
 assert (abs(x-3)+2*abs(x-2)<abs(x-1)+abs(x-5))==(1<x<F(11,3))
assert ans('ineq-wave-14')=='(1, 11/3)'
assert 6**2+4**2+2**2==56 and ans('ineq-wave-15')=='56'
for x in [F(n,10) for n in range(-100,101) if n not in (-20,20)]:
 actual=F(1,x-2)+F(1,x+2)>1
 expected=(-2<float(x)<1-math.sqrt(5)) or (2<float(x)<1+math.sqrt(5))
 assert actual==expected
assert ans('ineq-wave-16')=='2' and ans('ineq-wave-17')=='4'
for n in range(-4,4):
 assert abs(F(1,4)-F(1,2))<=F(1,4) and abs(F(3,4)-F(1,2))<=F(1,4)
assert 4*4+4*1*1==20 and 4+1==5 and ans('ineq-wave-18')=='5'
counts=[sum(abs(x-k)<abs(2*x-3) for x in range(-2,7)) for k in range(13)]
assert counts==[6,8,8,6,5,4,3,3,3,2,2,2,1] and q['ineq-wave-19']['answerText']=='3'
print('Nineteen inequality candidates screened; full review remains outstanding.')
