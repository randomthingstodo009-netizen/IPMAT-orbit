"""Independent rational and integer checks for candidate keys, not a quality gate."""
import json
from fractions import Fraction as F
from pathlib import Path
q=json.loads(Path(__file__).with_name('functions-candidates.json').read_text())['items']
f=lambda x:(2*x-1)/(x-2)
for x in map(F,[-9,-1,0,1,3,7]): assert f(f(x))==x
h=lambda x:(x-1)/(x+1)
def iterate(x):
 try:
  for _ in range(4): x=h(x)
  return x
 except ZeroDivisionError:return None
undefined=[x for x in range(-10,11) if iterate(F(x)) is None]
assert undefined==[-1,0,1]
vals=[x for x in range(3,100) if F(x*x-4*x+7,x-2)<=4]
assert vals==[3,4,5]
wants=['[1, 2]',len(vals),25-2,'All real x except 2',3,len(undefined)]
assert len(q)==len(wants)
for item,want in zip(q,wants):
 got=item['options'][item['answer']] if item['qtype']=='mcq' else item['answerText']
 assert got==str(want),(item['id'],got,want)
print('Six function draft keys checked; explanation, difficulty and novelty reviews remain necessary.')
