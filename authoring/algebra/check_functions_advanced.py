"""Finite and endpoint checks for the function drafts; not a review gate."""
import json, math
from fractions import Fraction as F
from pathlib import Path
items=json.loads(Path(__file__).with_name('functions-advanced-candidates.json').read_text())['items']
# h=f-x is monotone on each side of its minimum; test all k and breakpoint counts.
def h(x): return abs(x-1)+abs(x-4)+abs(x-7)-x
assert [h(F(x)) for x in [1,4,7]]==[8,2,2]
assert sum(k>2 for k in range(11))==8
outputs={math.floor(x)+math.floor(2*x) for x in (F(i,2) for i in range(20))}
assert len(outputs)==20 and len([x for x in outputs if x%4==0])==6
f=lambda x:x*x-6*x+5
assert all(0<=f(F(x,100))<=5 if (x<=100 or x==500) else not 0<=f(F(x,100))<=5 for x in range(501))
assert [item['options'][item['answer']] for item in items]==['8','6','[0, 1] ∪ {5}']
print('Three advanced function draft keys checked; full independent review remains necessary.')
