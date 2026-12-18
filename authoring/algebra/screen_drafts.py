"""Flag likely local-bank/template matches for manual review; not a proof of novelty.

The local mock bank includes its Indore previous-year papers. Live B2 content is
not read here and must be checked separately before publication. Simple textual
scores miss paraphrases and can overflag standard mathematical phrasing.
"""
import json
import re
import sys
from difflib import SequenceMatcher
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
raw=(ROOT/'src/mock-data.js').read_text()
prefix='window.ORBIT_MOCK_DATA = '
assert raw.startswith(prefix) and raw.rstrip().endswith(';')
bank=json.loads(raw[len(prefix):].rstrip()[:-1])['bank']
text=(ROOT/'src/algebra-linear-challenge.js').read_text()
line=next(line for line in text.splitlines() if line.strip().startswith('var questions = '))
challenge=json.loads(line.strip().removeprefix('var questions = ').removesuffix(';'))
for question in challenge: bank[question['id']]=question

def normalize(s):
 s=re.sub(r'\d+', '#',s.casefold())
 return re.sub(r'\s+', ' ',re.sub(r'[^a-z#]+',' ',s)).strip()

sources=[(ident, normalize(item.get('prompt',''))) for ident,item in bank.items() if item.get('prompt')]
drafts=[]; focus=[]
names=set(sys.argv[1:])
for file in sorted(Path(__file__).parent.glob('*candidates.json')):
 items=json.loads(file.read_text())['items']; drafts += items
 if not names or file.name in names: focus += items
assert not names or focus, 'No candidate files matched the requested focus names'
print(f'{len(focus)} selected drafts (of {len(drafts)}) compared with {len(sources)} local bank prompts. Digit-masked text only; review matches and live B2 content separately.')
for item in focus:
 a=normalize(item['prompt']); best=(0.,'')
 for ident,b in sources:
  if abs(len(a)-len(b))>max(len(a),len(b))*.45: continue
  matcher=SequenceMatcher(None,a,b,autojunk=False)
  # These are upper bounds on ratio(), so pruning cannot change the best match.
  if matcher.real_quick_ratio() <= best[0] or matcher.quick_ratio() <= best[0]: continue
  score=matcher.ratio()
  if score>best[0]:best=score,ident
 if best[0]>=.68: print(f'{item["id"]}: {best[0]:.3f} local match {best[1]} — manual review required')
focus_ids={item['id'] for item in focus}
for i,left in enumerate(drafts):
 for right in drafts[:i]:
  if left['id'] not in focus_ids and right['id'] not in focus_ids: continue
  score=SequenceMatcher(None,normalize(left['prompt']),normalize(right['prompt']),autojunk=False).ratio()
  if score>=.70: print(f'{left["id"]} vs {right["id"]}: {score:.3f} — manual review required')
