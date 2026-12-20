"""Calculation screens only: these do not prove uniqueness or exam-level quality."""
import json
from fractions import Fraction as F
from pathlib import Path
q=json.loads(Path(__file__).with_name('linear-completion-candidates.json').read_text())['items']
f=lambda x:max(2*x+1,10-x)
g=lambda x:max(x+4,7-2*x)
assert f(-3)==g(-3) and f(3)==g(3)
assert [x for x in (F(n,20) for n in range(-200,201)) if f(x)==g(x)]==[-3,3]
assert q[0]['options'][q[0]['answer']]=='0'
h=lambda x:x+2
assert all(h(3*x+2)==2*h(x)+x for x in range(-20,21))
assert h(2)==4 and h(-1)+h(0)==3 and q[1]['answerText']=='3'
valid={(x+y) for x in range(1,81) for y in range(1,81) if x*x-y*y==80}
assert valid=={10,20,40} and q[2]['options'][q[2]['answer']]==str(len(valid))
print('Three more linear candidate keys screened; quality review remains.')
