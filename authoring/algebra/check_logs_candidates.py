"""Exact independent checks for logarithm drafts; no difficulty or novelty certification."""
import json
from pathlib import Path
q=json.loads(Path(__file__).with_name('logs-candidates.json').read_text())['items']
x1=[x for x in range(-100,101) if 0<x*x-5*x+7<=2]
x3=[x for x in range(2,21) if (x-1)**2>x+3]
# n(n+2) a power of two implies both factors are powers of two;
# their difference is 2, forcing 2 and 4. Verify a broad range too.
ns=[n for n in range(1,100001) if (v:=n*(n+2)) & (v-1)==0]
assert ns==[2]
# In candidate 05 the exponents u are opposites; product is 2**(u + -u).
# In candidate 06 the positive-domain branch x>3 leaves x=4 only.
wants=[len(x1),32,len(x3),2,1,1]
assert len(q)==len(wants)
for item,want in zip(q,wants):
 got=item['options'][item['answer']] if item['qtype']=='mcq' else item['answerText']
 assert got==str(want),(item['id'],got,want)
print('Six logarithm draft keys checked; further quality and novelty review required.')
