"""Structural checks for the six reading and dialogue sets (not a quality verdict)."""
from collections import Counter
import re
from sectional_varc_11_12_rc import SETS as RC
from sectional_varc_11_12_dialogue import SETS as DIALOGUES
from sectional_varc_11_12_rc_b import SETS as RC_B
SETS = RC + RC_B + DIALOGUES

for block in SETS:
    passage = block['passage']
    assert 200 <= len(re.findall(r"\b[\w'-]+\b", passage)) <= 550, block['id']
    assert len(block['questions']) == 6, block['id']
    cues = []
    for i,(prompt, options, key, evidence, explanation) in enumerate(block['questions'],1):
        assert len(options) == len(set(options)) == 4, (block['id'],i)
        assert 0 <= key < 4 and evidence in passage, (block['id'],i)
        assert all(len(opt.split()) >= 5 for opt in options), (block['id'],i)
        assert prompt and explanation and 'Do not publish' not in explanation, (block['id'],i)
        chars = [len(o) for o in options]
        cues.append(round(chars[key] / (sum(chars)/len(chars)), 2))
    print(block['id'], '6 checked; key-length/mean', cues)
print('Structural checks only: editorial, distractor, difficulty and full-paper reviews remain necessary')
