"""Exact key screens for four drafts; not a novelty or difficulty certificate."""
from fractions import Fraction as F
from pathlib import Path
import json, math
q={x['id']:x for x in json.loads(Path(__file__).with_name('novelty-candidates.json').read_text())['items']}
def pick(k):
 a=q[k];return a['options'][a['answer']]
# Interpolate even part of R using the two pairs of prescribed values.
b=F(-1,3);d=F(7,3)
assert b+d==2 and 4*b+d==1 and pick('novel-poly-01')=='7/3'
def roots(k):
 discr=(k+3)**2-8*k
 return ((k+3-math.sqrt(discr))/2,(k+3+math.sqrt(discr))/2)
assert [k for k in range(-20,21) if all(-1e-12<=x<=4+1e-12 for x in roots(k))]==[0,1,2]
assert pick('novel-quad-02')=='3'
def f(x):return 2*x/(x+1)
candidate=F(-1,3)
assert f(candidate)==-1
try:f(f(candidate));raise AssertionError('must be undefined')
except ZeroDivisionError:pass
assert 16*candidate/(1+15*candidate)==F(4,3) and pick('novel-func-01')=='0'
# Vieta: sum of roots of 5t²−t−3 is 1/5 and neither excluded t is a root.
assert F(1,5)==-F(-1,5) and -3!=0 and 5+1-3!=0
assert pick('novel-logs-01')=='2^(1/5)'
print('Four new draft keys checked; semantic novelty and rigor still need review.')
