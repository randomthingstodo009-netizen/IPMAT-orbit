#!/usr/bin/env python3
"""Structural gate for authoring data, not a semantic/content review."""
from collections import Counter
import itertools
from sectional_varc_11_12_rc import SETS as RC_A
from sectional_varc_11_12_rc_b import SETS as RC_B
from sectional_varc_11_12_dialogue import SETS as DIALOGUES
from sectional_varc_11_12_completion import ITEMS as COMPLETION
from sectional_varc_11_12_correction import ITEMS as CORRECTION
from sectional_varc_11_12_vocabulary import VOCAB, IDIOMS
from sectional_varc_11_12_jumbles import ITEMS as JUMBLES, printed
from stage_papers import stage

for paper in (11, 12):
 blocks = [x for x in RC_A + RC_B + DIALOGUES if x['id'].startswith(f'varc{paper}-')]
 assert len(blocks) == 3 and all(len(x['questions']) == 6 for x in blocks)
 for block in blocks:
  for prompt, opts, key, evidence, explanation in block['questions']:
   assert len(opts) == len(set(opts)) == 4 and key == 0
   assert prompt and evidence and evidence in block['passage'] and explanation
 categories = [COMPLETION[paper], CORRECTION[paper], VOCAB[paper], IDIOMS.get(paper, [])]
 assert [len(x) for x in categories] == ([11,5,6,0] if paper == 11 else [10,5,3,4])
 # The 2025 paper has seven single-blank sentence completions; 2026 has
 # six multi-blank sentence completions. Topic labels alone miss this change.
 count, blanks = (7, 1) if paper == 11 else (6, 3)
 for prompt, options, _ in COMPLETION[paper][:count]:
  assert prompt.count('____') == blanks
  assert all(len(option.split(';')) == blanks for option in options)
 for group in categories:
  for prompt, opts, explanation in group:
   assert prompt and len(opts) == len(set(opts)) == 4 and explanation
 assert len(JUMBLES[paper]) == 5
 for item in JUMBLES[paper]:
  sentences, key = printed(item)
  assert len(sentences) in (4,5) and sorted(key) == [str(x) for x in range(1,len(key)+1)]
  assert item['reason'] and all(len(s) >= 63 for s in sentences)
  assert len(' '.join(sentences).split()) >= 90
 mcq=sum(len(b['questions']) for b in blocks)+sum(map(len,categories))
 assert mcq == 40
 staged = stage(paper)
 assert len(staged) == len({q['id'] for q in staged}) == 45
 assert Counter(q['answer'] for q in staged if q['qtype'] == 'mcq') == {0:10, 1:10, 2:10, 3:10}
 for q in (x for x in staged if x['qtype'] == 'pj'):
  key = q['answerText']
  assert len(q['traps']) == len(set(q['traps'])) == 3
  assert all(sorted(t) == sorted(key) and t != key for t in q['traps'])
 print(f'Paper {paper}: {mcq} MCQs + {len(JUMBLES[paper])} typed items; {sum(len(x["sentences"])==5 for x in JUMBLES[paper])} five-sentence jumbles')
print('Structural checks only. Authoring keys are first; stage_papers.py rotates them.')
