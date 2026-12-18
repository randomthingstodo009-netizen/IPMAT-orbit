"""Recompute draft keys from explicit constraints; not a novelty/difficulty gate."""
import json
from fractions import Fraction
from math import gcd
from pathlib import Path

items=json.loads(Path(__file__).with_name('cross-topic-candidates.json').read_text())['items']
# If roots are positive integers r,s, evaluating at 1 proves (r−1)(s−1)=6.
# Thus each is bounded by 7; no unexamined larger roots exist.
ks={r+s-1 for r in range(1,8) for s in range(1,8)
    if r!=s and r*s==(r+s-1)+6}
assert ks == {6,8}
# Exact fractions exclude poles before the strict sign comparison.
ineq=[x for x in range(-10,11) if x not in (-3,5)
      and Fraction((x-2)*(x+1)**2,(x-5)*(x+3))>0]
logs=[n for n in range(2,9) if (n-1)*(9-n)>=8]
# u and v are the two real roots of t²−3t+1; compute the cube sum
# via the recurrence S_n=3S_{n−1}−S_{n−2}.
s0,s1=2,3
for _ in range(2,4): s0,s1=s1,3*s1-s0
aps=[(a,d) for a in range(1,50) for d in range(1,50) if gcd(a,d)==1
     and 10*(2*a+9*d)==5*4*(2*a+3*d)]
assert aps == [(3,2)]
seq=sum((3+(n-1)*2)%7==0 for n in range(1,101))
vals=[x for x in range(-30,31) if abs(x-1)+abs(x-5)+abs(x-9)<=10]
assert vals==list(range(3,8))
expected=[len(ks),len(ineq),len(logs),s1,seq,len(vals)]
for q,want in zip(items,expected):
    if q['qtype']=='mcq':
        assert len(q['options'])==len(set(q['options']))==4
        got=q['options'][q['answer']]
    else: got=q['answerText']
    assert got==str(want),(q['id'],got,want)
print('Six cross-topic candidate keys checked; no quality or originality certification.')
