"""Review-only provisional paper report, never generates a publishable asset."""
import json, statistics, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).parent
sys.path.insert(0,str(ROOT/'tools'))
from rohtak_standard import rigor
items={}
for file in HERE.glob('*candidates.json'):
 for q in json.loads(file.read_text())['items']:
  assert q['id'] not in items
  items[q['id']]=q
plan=json.loads((HERE/'linear-provisional-01-plan.json').read_text())
assert plan['status']=='provisional-do-not-publish'
ids=plan['mcq']+plan['sa']
assert len(plan['mcq'])==20 and len(plan['sa'])==5 and len(set(ids))==25
scores=[]
for typ in ('mcq','sa'):
 for ident in plan[typ]:
  q=items[ident];kind=q.get('qtype','sa' if 'answerText' in q else 'mcq')
  assert kind==typ and q.get('reviewStatus')!='rejected'
  score=rigor(q,'qa');scores.append(score)
  print(f'{ident:24} {typ:3} heuristic={score:2} {q["prompt"]}')
print(f'Heuristic median {statistics.median(scores)}; hard share {sum(x>=10 for x in scores)}/{len(scores)}. A proxy only, not proof of Indore-level difficulty.')
