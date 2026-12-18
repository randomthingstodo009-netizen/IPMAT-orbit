"""Independent key checks for unpublished algebra drafts, not approval."""
import json, math
from pathlib import Path
from fractions import Fraction as F
q={v['id']:v for v in json.loads(Path(__file__).with_name('second-wave-candidates.json').read_text())['items']}
def answer(i):
 x=q[i];return x.get('answerText',x['options'][x['answer']] if 'options' in x else None)
# Polynomial multiplication, ascending coefficient order.
def mul(a,b):
 r=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):r[i+j]+=x*y
 return r
assert mul([-2,0,1],[-1,-2,1])==[2,4,-3,-2,1] and answer('wave-poly-01')=='−3'
# Square root of -1 formal reduction, P(x)P(-x).
prod=mul([3,2],[3,-2]);assert prod[0]-prod[2]==13 and answer('wave-poly-02')=='13'
for b in (-4,4):
 disc=b*b+20;r=(-b+math.sqrt(disc))/2;s=(-b-math.sqrt(disc))/2
 assert abs(abs(r)+abs(s)-6)<1e-12
assert answer('wave-poly-03')=='−16'
for t in (-3,3):assert abs(t**3-3*t)==18
assert answer('wave-poly-04')=='−324'
def prime(n):return n>=2 and all(n%d for d in range(2,math.isqrt(n)+1))
assert [k for k in range(1,31) if prime(k-3) and prime(k+3)]==[8,10,14,16,20,26] and answer('wave-poly-05')=='6'
sol=[]
for k in range(-1000,1001):
 d=k*k-k-6
 if d>=0 and math.isqrt(d)**2==d:sol.append(k)
assert sol==[-6,-2,3,7] and answer('wave-poly-06')=='4'
assert 3**3-3*3==18 and 3*3-4>0 and answer('wave-poly-07')=='3'
assert [m for m in range(2,31) if prime(m) and prime(abs(m-2))]==[5,7,13,19] and answer('wave-poly-08')=='4'
from fractions import Fraction
valid=[]
for m in range(-20,21):
 disc=Fraction(1)+Fraction(m,16)
 if disc>0 and float(disc)<(5/4)**2:valid.append(m)
assert valid==list(range(-15,9)) and answer('wave-poly-09')=='24'
r=F(-3)*F(-4)*F(-3,2)*F(-4,3)
assert r==24 and answer('wave-poly-10')=='24'
for k in (math.sqrt(18),-math.sqrt(18)):
 d=k*k-16;r=(k+math.sqrt(d))/2;s=(k-math.sqrt(d))/2
 assert abs(r**4+s**4-68)<1e-9
assert answer('wave-poly-11')=='−18'
assert (-F(2,3))*3==-2 and -(-F(2,3)+3)==-F(7,3) and answer('wave-poly-12')=='−7/3'
assert [k for k in range(-20,21) if -2<k<2]==[-1,0,1] and answer('wave-poly-13')=='3'
assert 4+8==12 and 4**3==8**2 and 4*8==32 and answer('wave-poly-14')=='32'
cases=[(1,1,4),(1,F(5,2),F(5,2))]
vals=[]
for a,b,c in cases:
 assert a+b+c==6 and 1 in (a,b,c)
 vals.append(a*b+a*c+b*c+a*b*c)
assert sum(vals)==F(61,2) and answer('wave-poly-15')=='61/2'
for x in (2-math.sqrt(3),2+math.sqrt(3)):
 assert abs(x**4-5*x**3+6*x*x-5*x+1)<1e-10
assert answer('wave-poly-16')=='4'
# k=3: (x-3)^2; k=5: (x-5)*((x-1)*(x-4)-1)
for f in (lambda x:(x-3)**2,lambda x:(x-5)*((x-1)*(x-4)-1)):
 assert f(1)==4 and f(4)==1
assert [k for k in range(-100,101) if k!=1 and k!=4 and 4%(1-k)==0 and 1%(4-k)==0]==[3,5]
assert answer('wave-poly-17')=='8'
print('Seventeen draft keys screened; semantic novelty and exam quality still require review.')
