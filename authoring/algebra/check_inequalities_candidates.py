"""Independently check draft keys; not a novelty or overall-standard gate."""
import json
from fractions import Fraction as F
from pathlib import Path
q=json.loads(Path(__file__).with_name('inequalities-candidates.json').read_text())['items']
wants=[sum(abs(x-2)+abs(x-6)<abs(x-10) for x in range(-10,21)),
 sum(F((x-3)**2,x-1)<x+1 for x in range(-4,9) if x!=1),
 sum(abs(x+1)<2*abs(x-2) for x in range(-5,11)),
 sum(-k*k+2*k+8>0 for k in range(-20,21)),
 F(6)+4*F(3,2)]
assert len(q)==len(wants)
for item,want in zip(q,wants):
 got=item['options'][item['answer']] if item['qtype']=='mcq' else item['answerText']
 assert got==str(want),(item['id'],got,want)
print('Five inequality draft keys checked; qualitative and novelty review remain necessary.')
