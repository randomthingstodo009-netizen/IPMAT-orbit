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
