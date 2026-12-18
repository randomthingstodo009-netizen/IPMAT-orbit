"""Independent calculations for new linear drafts; this is not approval."""
from fractions import Fraction as F
from pathlib import Path
import json, math
q={i['id']:i for i in json.loads(Path(__file__).with_name('linear-review-candidates.json').read_text())['items']}
def ans(i):
 x=q[i];return x['options'][x['answer']] if x['qtype']=='mcq' else x['answerText']
seen=set()
for n in range(41):
 v=F(n,4);u=(30-3*v)/2
 if u>=0:seen.add(math.floor(u)+math.floor(v))
assert seen==set(range(9,16)) and ans('linear-review-01')=='7'
# Intersect x+y=k with the diamond edgewise, deduplicating the vertices.
def edge_solutions(k):
 pairs=set()
 for sx in [-1,1]:
  for sy in [-1,1]:
   if sx==sy:continue
   x=F(5-sy*k,sx-sy);y=k-x
   if sx*x>=0 and sy*y>=0:pairs.add((x,y))
 return pairs
assert all(len(edge_solutions(k))==2 for k in range(-4,5))
assert ans('linear-review-02')=='9'
valid=[]
for a in range(-5,11):
 d=a*a-6;x=F(10*(a-3),d);y=F(10*(a-2),d)
 assert a*x+3*y==10 and 2*x+a*y==10
 if x>0 and y>0:valid.append(a)
assert valid==[-2,-1,0,1,4,5,6,7,8,9,10] and ans('linear-review-03')=='11'
x,y,z=20,-30,10
assert x+y+z==0 and 2*x+3*y+5*z==0 and sum(F(1,n) for n in (x,y,z))==F(7,60)
assert str(x*y*z).replace('-', '−')==ans('linear-review-04')
f=lambda x:4*x-1
assert f(2)==7 and f(8)+f(-4)==14 and ans('linear-review-05')=='14'
print('Five additional linear draft keys checked; no qualitative approval implied.')
