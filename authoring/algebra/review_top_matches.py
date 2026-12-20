"""TF-IDF local-bank shortlist for manual mathematical comparison only.

This does not search live B2, detect paraphrases reliably, or certify novelty.
"""
import json, math, re, sys
from collections import Counter
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).parent
raw=(ROOT/'src/mock-data.js').read_text();bank=json.loads(raw.removeprefix('window.ORBIT_MOCK_DATA = ').rstrip()[:-1])['bank']
text=(ROOT/'src/algebra-linear-challenge.js').read_text();line=next(x for x in text.splitlines() if x.strip().startswith('var questions = '))
for q in json.loads(line.strip().removeprefix('var questions = ').removesuffix(';')): bank[q['id']]=q
src={}
for file in HERE.glob('*candidates.json'):
 for q in json.loads(file.read_text())['items']:src[q['id']]=q
plan=Path(sys.argv[1]) if len(sys.argv)>1 else HERE/'linear-provisional-01-plan.json'
ids=json.loads(plan.read_text()); selected=ids['mcq']+ids['sa']
STOP=set('the a an and or in of for to be is are was have has how many what that this which does do if its as from by on can all with than each their they it at then two three one real positive integer integers numbers number values value x y z k n a b c'.split())
def toks(s):
 words=re.findall(r'[^\W\d_]+',s.casefold(),re.UNICODE)
 return Counter(w for w in words if len(w)>2 and w not in STOP)
docs={k:toks(v.get('prompt','')) for k,v in bank.items() if v.get('prompt')}
df=Counter(w for d in docs.values() for w in d);N=len(docs)
idf={w:math.log((N+1)/(n+1))+1 for w,n in df.items()}
def vec(d):
 v={w:c*idf.get(w,math.log(N+1)) for w,c in d.items()};return v,math.sqrt(sum(x*x for x in v.values()))
vecs={k:vec(v) for k,v in docs.items()}
print('LOCAL text-word shortlist. Must review actual mathematical structure; not a novelty certificate.')
for ident in selected:
 v,n=vec(toks(src[ident]['prompt']));matches=[]
 for k,(u,m) in vecs.items():
  if not n or not m:continue
  score=sum(x*u.get(w,0) for w,x in v.items())/(n*m)
  if score:matches.append((score,k))
 matches.sort(reverse=True)
 print(f'\n{ident}: {src[ident]["prompt"]}')
 for score,k in matches[:3]:print(f'  {score:.3f} {k}: {bank[k]["prompt"]}')
