"""Independent numeric/exact screens for unpublished drafts, not approval."""
import json, math
from fractions import Fraction as F
from pathlib import Path
q={x['id']:x for x in json.loads(Path(__file__).with_name('continuation-candidates.json').read_text())['items']}
def option(id):
 x=q[id];return x['options'][x['answer']]
# Sample away from boundaries and independently compare logarithm and interval test.
lo,hi=3-math.sqrt(2),3+math.sqrt(2)
for i in range(1,6000):
 x=i/1000; base=x-1; arg=x*x-5*x+6
 if base<=0 or abs(base-1)<1e-10 or arg<=0:continue
 actual=math.log(arg,base)<=1
 predicted=(1<x<=lo) or (3<x<=hi)
 assert actual==predicted,(x,actual,predicted)
assert option('cont-logs-01').startswith('(1, 3 − √2]')
# Coefficients and root-symmetric expression using fractions.
a,b,c=F(2),F(-10),F(5)
assert c==5 and a+b+c==-3 and 16*a+4*b+c==-3
assert ((-b/a)-2)/((a+b+c)/a)==-2 and option('cont-poly-01')=='−2'
valid=[];s=F(0)
for n in range(1,1001):
 s+=F(1,(3*n-2)*(3*n+1))
 assert s==F(n,3*n+1)
 if F(3,10)<s<F(13,40):valid.append(n)
assert valid==list(range(4,13)) and option('cont-seq-01')=='9'
from math import floor
v=[F(k,10) for k in range(10) if (4*F(k,10)-floor(4*F(k,10)))+(6*F(k,10)-floor(6*F(k,10)))==1]
assert len(v)==8 and option('cont-func-01')=='8'
pairs=[(m,n) for m in range(1,25) for n in range(1,40) if 3**m-2**n==1]
assert pairs==[(1,1),(2,3)] and option('cont-indices-01')=='7'
pairs=[(x,y) for x in range(1,12) for y in range(1,18) if 3*x+2*y==35 and math.isqrt(x*y)**2==x*y]
assert sum(set(x+y for x,y in pairs))==44 and option('cont-linear-01')=='44'
r=F(-1,5);a=F(72,5)
assert a/(1-r)==12 and a/(1-abs(r))==18 and option('cont-seq-02')=='−1/5'
vals=[]
for r in (2,-2):
 a=F(6,1+r); assert sum(a*r**k for k in range(4))==30;vals.append(a*r**4)
assert sum(vals)==-64 and option('cont-seq-03')=='−64'
assert (9+15+21)==45 and 15**2==9*(21+4) and 9*21==189 and option('cont-seq-04')=='189'
sums=[sum(19-2*k for k in range(n)) for n in range(1,100)]
assert max(sums)==100 and sums[19]==0 and option('cont-seq-05')=='100'
a=2
for n in range(1,6):a=2*a+n
assert a==121 and option('cont-seq-06')=='121'
assert sum(t*t for t in (1,3,5))==35 and 1*3+3*5+5*1==23 and option('cont-seq-07')=='5'
assert sum(math.isqrt(n+1)**2==n+1 for n in range(1,101))==9 and option('cont-seq-08')=='9'
x,y=1,1; seq=[]
for _ in range(100):seq.append(x);x,y=y,y-x
assert sum(seq)==1 and option('cont-seq-09')=='1'
prod=F(1)
for k in range(2,21):prod*=1-F(1,k*k)
assert prod==F(21,40) and option('cont-seq-10')=='21/40'
assert sum((-1)**(k+1)*k*k for k in range(1,21))==-210 and option('cont-seq-11')=='−210'
u,v=1,1;s=F(0)
for n in range(1,100):
 s+=F(u,3**n);u,v=v,u+v
assert abs(s-F(3,5))<F(1,10**15) and option('cont-seq-12')=='3/5'
assert sum(int('3'*k) for k in range(1,21))%11==8 and option('cont-seq-13')=='8'
assert F(1,6)+F(1,12)==F(1,4) and 6+12==18 and option('cont-seq-14')=='18'
assert sum(math.isqrt(4*n+1)**2==4*n+1 for n in range(1,101))==9 and option('cont-seq-15')=='9'
assert len({100//n for n in range(1,101)})==19 and option('cont-seq-16')=='19'
sol=[(b,d) for b in range(2,121) for d in range(1,b) if (b-d)*b*(b+d)==120]
assert sol==[(5,1),(6,4),(8,7)] and option('cont-seq-17')=='19'
assert sum(math.isqrt(n) for n in range(1,101))==625 and option('cont-seq-18')=='625'
digits=''.join(str(n) for n in range(1,1000))
assert digits[299]=='6' and option('cont-seq-19')=='6'
prod=F(1)
for k in range(1,9):prod*=1+F(1,k*(k+2))
assert prod==F(9,5) and option('cont-seq-20')=='log₂(9/5)'
assert sum(k*math.factorial(k) for k in range(1,11))%7==6 and option('cont-seq-21')=='6'
a=F(2); sm=F(0)
for n in range(1,13):sm+=1/a;a=a/(1+a)
assert sm==72 and option('cont-seq-22')=='12'
a=1
for n in range(1,10):a=3*a+2**n
assert a==3**10-2**10 and math.gcd(a,3**10+2**10)==1 and option('cont-seq-23')=='1'
assert sum((F(1,1)/(1+F(2)**k) for k in range(-10,11)),F(0))==F(21,2) and option('cont-seq-24')=='21/2'
print('29 draft keys screened; novelty, calibration and live-bank comparison remain open.')
