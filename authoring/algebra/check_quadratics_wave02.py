"""Exact/numeric screens for unpublished Quadratics 02 drafts, not approval."""
import json, math
from pathlib import Path
q={x['id']:x for x in json.loads(Path(__file__).with_name('quadratics-wave02-candidates.json').read_text())['items']}
def ans(i):
 x=q[i];return x['options'][x['answer']] if x['qtype']=='mcq' else x['answerText']
P=lambda x:x**3+3*x*x+3*x+2
assert P(0)==2 and all(P(x+1)-P(x)==3*x*x+9*x+7 for x in range(-10,11)) and P(3)==65 and ans('quadratics-wave02-01')=='65'
# Remainders modulo x²+x+1 are represented by pairs for constant and x.
r=(1,0); total=(0,0)
for _ in range(101):
 total=(total[0]+r[0],total[1]+r[1]);r=(-r[1],r[0]-r[1])
assert total==(1,1) and ans('quadratics-wave02-02')=='1 + x'
u=(7+math.sqrt(33))/2;v=(7-math.sqrt(33))/2
assert abs(math.sqrt(u)+math.sqrt(v)-math.sqrt(11))<1e-12 and ans('quadratics-wave02-03')=='√11'
values=[]
for a in (2,-6):
 b=-a-1;assert b-a*a/4==-4 and 1+a+b==0;values.append(4+2*a+b)
assert values==[5,-3] and ans('quadratics-wave02-04')=='−15'
print('Four Quadratics 02 draft keys screened; novelty, quality and live-bank review remain open.')
P=lambda x:(x*(x-1))**2+x*(x-1)
assert all(P(x)==P(1-x) for x in range(-10,11)) and P(0)==0 and P(2)==6 and P(3)==42 and ans('quadratics-wave02-05')=='42'
P=lambda x:x*x-3*x+2
rr=[1,-1,(3+math.sqrt(5))/2,(3-math.sqrt(5))/2]
assert all(abs(P(x)-P(1/x))<1e-10 for x in rr) and abs(sum(rr)-3)<1e-10 and ans('quadratics-wave02-06')=='3'
P=lambda x:x*x-4*x+3
vals=[(5+math.sqrt(13))/2,(5-math.sqrt(13))/2]
roots=[2+sign*math.sqrt(1+t) for t in vals for sign in (-1,1)]
assert len({round(x,10) for x in roots})==4 and all(abs(P(P(x))-P(x))<1e-9 for x in roots) and abs(sum(roots)-8)<1e-9 and ans('quadratics-wave02-07')=='8'
print('Seven Quadratics 02 drafts screened; novelty, quality and live-bank review remain open.')
P=lambda x:x**3+2*x*x-4*x+1
assert P(0)==1 and P(2)==P(-2) and P(1)+P(-1)==6 and P(3)==34 and ans('quadratics-wave02-08')=='34'
assert [(x,y) for x in range(8) for y in range(9) if (x-2)**2+(y-3)**2==25]==[(2,8),(5,7),(6,0),(6,6),(7,3)] and ans('quadratics-wave02-09')=='5'
assert sum((n**3-n)%8==0 for n in range(-10,11))==13 and ans('quadratics-wave02-10')=='13'
assert 5**2-2*5==15 and ans('quadratics-wave02-11')=='15'
print('Eleven Quadratics 02 drafts screened; novelty, quality and live-bank review remain open.')
assert ans('quadratics-wave02-12')=='-8' and (-4+math.sqrt(24))+(-4-math.sqrt(24))==-8
assert 1+6+9+1==17 and ans('quadratics-wave02-13')=='17'
assert abs(((2+math.sqrt(2))**2-4*(2+math.sqrt(2))+1)**2+2*((2+math.sqrt(2))-2)**2-5)<1e-9 and ans('quadratics-wave02-14')=='5'
roots=[1,5,-7]
assert all(x*x-6*abs(x-1)-1==0 for x in roots) and math.prod(roots)==-35 and ans('quadratics-wave02-15')=='−35'
print('Fifteen Quadratics 02 drafts screened; novelty, quality and live-bank review remain open.')
P=lambda x:x*x+(x-1)*(x-2)*(x-3)*(x-4)
assert all(P(k)==k*k for k in range(1,5)) and P(0)==24 and ans('quadratics-wave02-16')=='24'
m=-4+math.sqrt(28)
assert abs(m*(m+8)-12)<1e-10 and (m+4-4)/2>0 and ans('quadratics-wave02-17')=='12'
assert all(x**3-7*x*x+14*x-8==0 for x in (1,2,4)) and ans('quadratics-wave02-18')=='11/6'
print('Eighteen Quadratics 02 drafts screened; novelty, quality and live-bank review remain open.')
count=[]
for a in range(-4,1):
 for b in range(5):
  d=a*a-4*b
  if d>=0 and 0<=(-a-math.sqrt(d))/2 and (-a+math.sqrt(d))/2<=2:count.append((a,b))
assert len(count)==6 and ans('quadratics-wave02-19')=='6'
for t in [0,1,3,5,10]:
 y=(t-8)/(t-4);assert (y>=2 if t<4 else y<1)
assert ans('quadratics-wave02-20')=='(−∞, 1) ∪ [2, ∞)'
u,v=0,1
for _ in range(5):u,v=v,3*v-u
assert u==55 and ans('quadratics-wave02-21')=='55'
assert sum(x*x for x in (-1,2))==5 and ans('quadratics-wave02-22')=='5'
P=lambda x:x*x+2*x-1
assert all(P(P(x))==x**4+4*x**3+4*x*x-2 for x in range(-10,11)) and P(3)==14 and ans('quadratics-wave02-23')=='14'
a,b=0,1
for _ in range(7):a,b=b,a+b
assert (a,b)==(13,21) and ans('quadratics-wave02-24')=='21x + 13'
print('Twenty-four Quadratics 02 drafts screened; novelty, quality and live-bank review remain open.')
roots=[2-math.sqrt(3),2+math.sqrt(3)]
assert all(abs(math.sqrt(x*x-4*x+5)+math.sqrt(x*x-4*x+10)-5)<1e-10 for x in roots) and abs(sum(roots)-4)<1e-10 and ans('quadratics-wave02-25')=='4'
print('Twenty-five Quadratics 02 drafts screened; novelty, quality and live-bank review remain open.')
assert [(r,1*3*r) for r in (-1,2,5)] == [(-1,-3),(2,6),(5,15)]
assert (2-1)*(2-3)*(2-5)==3 and ans('quadratics-wave02-26')=='3'
print('Twenty-six Quadratics 02 drafts screened; novelty, quality and live-bank review remain open.')
for b in (-3,3):
 P=lambda x:x*x-x+b
 assert P(2)==P(-1) and P(P(0))==9
assert (6-3)*(6+3)==27 and ans('quadratics-wave02-27')=='27'
print('Twenty-seven Quadratics 02 drafts screened; novelty, quality and live-bank review remain open.')
# New drafts: direct substitution, exhaustive integer-factor enumeration, and symmetric sums.
for k, common in [(-1,-1),(2,2)]:
 assert common**2-(k+2)*common+2*k==0 and common**2-(2*k+1)*common+2*k+2==0
assert ans('quadratics-wave02-28')=='2'
assert all(2*(x-1)*(x-5)==2*(x-3)**2-8 for x in range(-10,11)) and ans('quadratics-wave02-29')=='(−8, 10)'
pairs=[(a,36//a) for a in range(1,37) if 36%a==0 and a<=36//a and (1-a)*(1-36//a)>0 and (5-a)*(5-36//a)<0]
assert pairs==[(2,18),(3,12),(4,9)] and sum((1-a)*(1-b) for a,b in pairs)==63 and ans('quadratics-wave02-30')=='63'
r=(5+math.sqrt(5))/2;s=(5-math.sqrt(5))/2
assert abs((r/(1+s*s)+s/(1+r*r))-55/41)<1e-12 and ans('quadratics-wave02-31')=='55/41'
print('Thirty-one Quadratics 02 drafts screened; novelty and quality review remain open.')
