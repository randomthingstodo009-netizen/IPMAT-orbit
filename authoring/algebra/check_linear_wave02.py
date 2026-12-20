"""Screen the new second-Linear drafts; not a novelty or difficulty certification."""
import json
from fractions import Fraction
from pathlib import Path

q = {x['id']: x for x in json.loads(Path(__file__).with_name('linear-wave02-candidates.json').read_text())['items']}
ans = lambda ident: q[ident]['options'][q[ident]['answer']]
f = {0: 3}
for n in range(101): f[n + 1] = 2*n + 1 - f[n]
assert f[101] == 98 and ans('linear-wave02-01') == '98'
values = [100*a+10*b+c for a in range(1, 10) for b in range(10) for c in range(10)
          if len({a,b,c}) == 3 and 100*a+10*b+c == 27*(a+b+c)]
assert values == [243,486] and q['linear-wave02-02']['answerText'] == str(sum(values))
counts = []
for t in range(13):
    pairs = [(Fraction(2*t+3,3),Fraction(t-3,3)),(Fraction(2*t-3,3),Fraction(t+3,3))]
    products = {x*y for x,y in pairs if x>=0 and y>=0}
    if len(products) == 2: counts.append(t)
assert counts == list(range(3,13)) and ans('linear-wave02-03') == '10'
print('Three second-Linear draft keys screened; novelty, calibration and broader review remain open.')
from math import floor
from fractions import Fraction as F
assert sum(floor(n/3)+floor(n/5)==floor(8*n/15) for n in range(1,101))==73 and ans('linear-wave02-05')=='73'
assert [F(9,25)*15,F(7,25)*15,F(4,25)*15]==[F(27,5),F(21,5),F(12,5)] and ans('linear-wave02-07')=='15'
xyz=[(x,y,z) for x in range(-7,8) for y in range(x+1,8) for z in range(y+1,8) if x+y+z==0 and x*y+y*z+z*x==-7]
assert xyz==[(-3,1,2),(-2,-1,3)] and ans('linear-wave02-08')=='2'
correct={(m+s) for m in range(21) for s in range(6) if 5*m+4*s==75}
assert correct=={15,16} and ans('linear-wave02-09')=='31'
ans10=[]
for t in range(-5,6):
 if t==-2: continue
 xs={F(0)}
 if t!=2:
  z=F(2,2-t)
  if z>=F(1,2):xs.add(z)
 if len(xs)==1:ans10.append(t)
assert ans10==[-5,-4,-3,2,3,4,5] and ans('linear-wave02-10')=='7'
assert 2*15+7==42+40-45 and ans('linear-wave02-11')=='15'
a,b=2,1
for _ in range(8):a,b=a+b,a-b
assert a+b==48 and ans('linear-wave02-12')=='48'
nums=[n for n in range(1000,2500) if n%10 and 4*n==int(str(n)[::-1])]
assert nums==[2178] and q['linear-wave02-13']['answerText']=='18'
assert sum(x+2*y<=12 and 2*x+y<=12 for x in range(13) for y in range(13))==33 and q['linear-wave02-14']['answerText']=='33'
assert ans('linear-wave02-04')=='−6' and (2*3+3)==9 and ((-2)*(-9)-9)==9
assert ans('linear-wave02-06')=='12/5' and F(24,5)*F(24,5)==F(12,5)*F(48,5)
print('Fourteen second-Linear draft keys screened; broader review remains open.')
from math import gcd
assert ans('linear-wave02-15')=='2a = b + c'
assert [(a,t) for a in range(1,51) for t in range(1,26) if 2*a+7*t==25]==[(2,3),(9,1)] and ans('linear-wave02-16')=='24'
P=lambda x,y:(x+y,x+2*y)
Q=lambda x,y:(2*x+y,x+y)
assert sum(Q(*P(1,2)))*sum(P(*Q(1,2)))==323 and ans('linear-wave02-17')=='323'
assert ans('linear-wave02-18')=='[−3, 0]' and F(1)-4/F(1)==-3 and F(1)-4/F(4)==0
assert [(a,12-a) for a in range(1,12) if 2*F(1,a)+3*F(1,12-a)==1]==[(3,9),(8,4)] and ans('linear-wave02-19')=='59/2'
assert 9+9*F(-12,5)+9*F(-4,5)==F(-99,5) and ans('linear-wave02-20')=='−99/5'
assert q['linear-wave02-21']['answerText']=='18'
xy=[(x,y) for x in range(6,217,6) for y in range(6,155,6) if 5*x+7*y==1080 and gcd(x,y)==6]
assert xy==[(6,150),(174,30)] and q['linear-wave02-22']['answerText']=='2'
def isprime(n):return n>1 and all(n%i for i in range(2,int(n**.5)+1))
xs=[x for x in range(2,9) if len({x,10-x,11-x,1+x})==4 and isprime(2*x+1)]
assert xs==[2,3,6,8] and ans('linear-wave02-23')=='4'
print('Twenty-three second-Linear drafts screened; broader review remains open.')
assert ans('linear-wave02-24')=='(0, 8/5]' and F(4)-F(8,5)/2==2*F(8,5)
assert ans('linear-wave02-25')=='82' and 3**3+(-1)**3==26 and 3**4+(-1)**4==82
assert [p for p in range(-10,11) if p not in (-2,2) and abs(p+2)==1]==[-3,-1] and ans('linear-wave02-26')=='2'
print('Twenty-six second-Linear drafts screened; broader review remains open.')
a=[0,8]
for n in range(1,25):a.append(n-a[n])
assert sum(a[1::2])==182 and sum(a[1:])==164 and q['linear-wave02-27']['answerText']=='164'
pairs=[(k,m) for k in range(1,11) for m in range(1,11) if (k-3)*(m-2)==8]
assert pairs==[(4,10),(5,6),(7,4)] and q['linear-wave02-28']['answerText']=='3'
ns=[n for n in range(1,101) if any(x+y==n and (n+1)*x+(n-1)*y==n*n-1 for x in range(1,n) for y in [n-x])]
assert ns==list(range(3,100,2)) and ans('linear-wave02-29')=='49'
print('Twenty-nine second-Linear drafts screened; broader review remains open.')
