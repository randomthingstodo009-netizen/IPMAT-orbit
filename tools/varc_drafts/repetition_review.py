#!/usr/bin/env python3
"""Flag lexical near-matches for editorial review, not a semantic uniqueness proof."""
import json, re, subprocess, sys, math
from collections import Counter
from sectional_varc_11_12_completion import ITEMS as completion
from sectional_varc_11_12_correction import ITEMS as correction
from sectional_varc_11_12_vocabulary import VOCAB, IDIOMS
from sectional_varc_11_12_jumbles import ITEMS as jumbles, printed
from sectional_varc_11_12_dialogue import SETS as dialogs
from sectional_varc_11_12_rc import SETS as rc_a
from sectional_varc_11_12_rc_b import SETS as rc_b

dump=json.loads(subprocess.check_output(['node','tools/shelf_counts_dump.js'], text=True, stderr=subprocess.DEVNULL))
bank=dump['bank']
# Limit to VARC content; passage items are compared as passage+stem rather than
# stem alone, since generic comprehension prompts occur on every paper.
existing=[]
for id,q in bank.items():
 if str(q.get('section','')).lower() != 'varc' or id.startswith(('vnc5-', 'vnc6-')): continue
 existing.append((id, ' '.join([q.get('passage') or '', q.get('prompt') or '', ' '.join(q.get('options') or [])])))
new=[]
for block in rc_a+rc_b+dialogs:
 for n,q in enumerate(block['questions'],1):new.append((block['id']+'-'+str(n), block['passage']+' '+q[0]+' '+' '.join(q[1])))
for name,data in [('completion',completion),('correction',correction),('vocab',VOCAB),('idiom',IDIOMS)]:
 for paper,items in data.items():
  for n,q in enumerate(items,1):new.append((f'{paper}-{name}-{n}',q[0]+' '+' '.join(q[1])))
for paper,items in jumbles.items():
 for n,q in enumerate(items,1):new.append((f'{paper}-jumble-{n}',' '.join(q['sentences'])))
def words(s):return re.findall(r'[a-z]{3,}',s.lower())
docs=[(id,set(words(s))) for id,s in existing+new]
freq=Counter(w for _,doc in docs for w in doc)
N=len(docs)
def sim(a,b):
 common=a&b
 return sum(math.log((N+1)/(freq[w]+1))**2 for w in common)/(sum(math.log((N+1)/(freq[w]+1))**2 for w in a|b) or 1)
for i,(id,a) in enumerate(docs[len(existing):]):
 hits=sorted(((sim(a,b),oid) for oid,b in docs[:len(existing)+i] if not (id.startswith('varc') and oid.rsplit('-',1)[0] == id.rsplit('-',1)[0])), reverse=True)[:1]
 if hits and hits[0][0]>=0.22:print(f'{id}: {hits[0][1]} {hits[0][0]:.2f}')
print(f'Reviewed {len(new)} drafts against {len(existing)} bank items and earlier drafts; flagged lexical similarities are leads, not a semantic-uniqueness guarantee.')

# Exact question signatures also check items within a passage set. Shared prose
# alone is expected; the question and options distinguish its six items.
def normalized(text):
 return ' '.join(re.findall(r'[a-z0-9]+',text.lower()))
def signature(prompt,options):
 return (normalized(prompt),tuple(sorted(normalized(o) for o in options)))
existing_sigs={}
for id,q in bank.items():
 if str(q.get('section','')).lower() != 'varc' or id.startswith(('vnc5-','vnc6-')): continue
 existing_sigs.setdefault(signature(q.get('prompt',''),q.get('options') or []),[]).append(id)
new_sigs={}
def check_sig(id,prompt,options):
 sig=signature(prompt,options)
 hits=existing_sigs.get(sig,[])+new_sigs.get(sig,[])
 if hits: raise SystemExit(f'Exact repeated question: {id} and {hits}')
 new_sigs.setdefault(sig,[]).append(id)
for b in rc_a+rc_b+dialogs:
 for i,q in enumerate(b['questions'],1):check_sig(f"{b['id']}-{i}",q[0],q[1])
for name,data in [('completion',completion),('correction',correction),('vocab',VOCAB),('idiom',IDIOMS)]:
 for p,items in data.items():
  for i,q in enumerate(items,1):check_sig(f'{p}-{name}-{i}',q[0],q[1])
for p,items in jumbles.items():
 for i,q in enumerate(items,1):check_sig(f'{p}-jumble-{i}',' '.join(printed(q)[0]),[])
print('No exact prompt-and-option repetitions found, including within passages.')
