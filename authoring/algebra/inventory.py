"""Inventory unpublished drafts and validate their basic shape, not their correctness.

Never treats a draft as approved or publishes anything. Cross-topic items are
assigned to their declared primary shelf. Linear and shelf-specific source files
precede the introduction of the explicit topic and qtype fields.
"""
import json
from collections import Counter
from pathlib import Path

HERE=Path(__file__).resolve().parent
TOPICS=('Linear Equations & Systems','Quadratics & Polynomials','Inequalities & Modulus',
        'Logs, Surds & Indices','Sequences & Series','Functions & Extrema')
FILE_TOPIC={
 'linear-candidates.json':TOPICS[0], 'linear-advanced-candidates.json':TOPICS[0],
 'quadratics-candidates.json':TOPICS[1], 'inequalities-candidates.json':TOPICS[2],
 'logs-candidates.json':TOPICS[3], 'sequences-candidates.json':TOPICS[4],
 'functions-candidates.json':TOPICS[5], 'functions-advanced-candidates.json':TOPICS[5],
}
seen=set(); counts={topic:Counter() for topic in TOPICS}
for path in sorted(HERE.glob('*candidates.json')):
 obj=json.loads(path.read_text())
 assert obj.get('status')=='unpublished-candidates', path
 for item in obj['items']:
  ident=item['id']; assert ident not in seen, ('duplicate id',ident); seen.add(ident)
  topic=item.get('topic', FILE_TOPIC.get(path.name)); assert topic in counts,(ident,topic)
  kind=item.get('qtype', 'sa' if 'answerText' in item else 'mcq')
  assert kind in ('sa','mcq'), (ident,kind)
  assert item.get('prompt','').strip() and item.get('explanation','').strip(), ident
  if kind=='mcq':
   options=item['options']; answer=item['answer']
   assert len(options)==4 and all(isinstance(o,str) and o.strip() for o in options), ident
   assert len(set(options))==4 and type(answer) is int and 0<=answer<4, ident
  else: assert str(item['answerText']).strip(),ident
  status=item.get('reviewStatus','unreviewed')
  assert status in ('unreviewed','rejected'),(ident,status)
  counts[topic][status]+=1;counts[topic][kind]+=1
print('UNPUBLISHED drafts, NOT approved papers:')
for topic,c in counts.items():
 print(f'{topic}: {c.total()//2} drafts ({c["mcq"]} MCQ, {c["sa"]} SA; {c["rejected"]} rejected)')
print(f'Total {len(seen)} drafts; {sum(c["rejected"] for c in counts.values())} rejected; approval is tracked separately in paper review records.')
