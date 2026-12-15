#!/usr/bin/env python3
"""Stage the authored data in memory for review; does not publish or register it."""
import argparse
from collections import Counter
import itertools, json, random
from sectional_varc_11_12_rc import SETS as RC_A
from sectional_varc_11_12_rc_b import SETS as RC_B
from sectional_varc_11_12_dialogue import SETS as DIALOGUES
from sectional_varc_11_12_completion import ITEMS as COMPLETION
from sectional_varc_11_12_correction import ITEMS as CORRECTION
from sectional_varc_11_12_vocabulary import VOCAB, IDIOMS
from sectional_varc_11_12_jumbles import ITEMS as JUMBLES, printed
from review_notes import NOTES, JUMBLE_NOTES


def stage(paper):
    rng = random.Random(20261100 + paper)
    positions = [x for x in range(4) for _ in range(10)]
    rng.shuffle(positions)
    rows=[]
    def mcq(id, topic, prompt, options, explanation, passage=None, evidence=None):
        position=positions.pop()
        distractors=list(options[1:])
        rng.shuffle(distractors)
        choices=distractors[:position]+[options[0]]+distractors[position:]
        # Print the chosen text, not its mutable option label. This also makes
        # clear which answer the explanation is defending after the shuffle.
        parts=['Correct choice: '+options[0]]
        if evidence: parts.append('Evidence: “'+evidence+'”')
        parts.append(explanation)
        item={'id':id,'section':'varc','qtype':'mcq','topic':topic,
              'difficulty':'IPMAT Indore · 2025–26 pattern','prompt':prompt,
              'options':choices,'answer':position,'explanation':'\n'.join(parts)}
        if passage: item['passage']=passage
        if evidence: item['evidence']=evidence
        rows.append(item)
    prefix='vnc5' if paper==11 else 'vnc6'
    for n,block in enumerate([x for x in RC_A+RC_B if x['id'].startswith(f'varc{paper}-')],1):
        for i,(prompt,opts,key,evidence,explanation) in enumerate(block['questions']):
            assert key==0
            mcq(f'{prefix}-p{n}{chr(97+i)}','Reading Comprehension',prompt,opts,explanation,block['passage'],evidence)
    categories = [('c','completion','Paragraph Completion',COMPLETION[paper]),
                  ('s','correction','Sentence Correction',CORRECTION[paper]),
                  ('v','vocab','Vocabulary in Context',VOCAB[paper]),
                  ('i','idiom','Idioms & Phrases',IDIOMS.get(paper,[]))]
    for code,group,topic,items in categories:
        for i,(prompt,opts,expl) in enumerate(items):
            # Completion in the real paper includes sentence and paragraph
            # completion; keep both under the existing gate's canonical family.
            item_topic = ('Sentence Completion' if code == 'c' and i < (7 if paper == 11 else 6) else topic)
            mcq(f'{prefix}-{code}{i+1:02}',item_topic,prompt,opts,
                expl+' '+NOTES[group][paper][i])
    block=next(x for x in DIALOGUES if x['id'].startswith(f'varc{paper}-'))
    for i,(prompt,opts,key,evidence,explanation) in enumerate(block['questions']):
        assert key==0
        mcq(f'{prefix}-d{i+1}','Conversation analysis',prompt,opts,explanation,block['passage'],evidence)
    assert not positions
    for i,item in enumerate(JUMBLES[paper]):
        sentences,key=printed(item)
        variants=[]
        for n in range(len(key)-1):
            other=list(key);other[n],other[n+1]=other[n+1],other[n]
            variants.append(''.join(other))
        assert len(variants)>=3
        rows.append({'id':f'{prefix}-j{i+1}','section':'varc','qtype':'pj','topic':'Para-jumbles',
                     'difficulty':'IPMAT Indore · 2025–26 pattern · typed answer',
                     'prompt':'\n'.join(f'{i+1}. {s}' for i,s in enumerate(sentences)),
                     'answerText':key,'traps':variants[:3],
                     'explanation':'Order: '+key+'. '+item['reason']+' '+JUMBLE_NOTES[paper][i],
                     'shortcut':item['reason']})
    assert len(rows)==45
    return rows

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--json',action='store_true');args=ap.parse_args()
    papers={p:stage(p) for p in (11,12)}
    if args.json: print(json.dumps(papers,ensure_ascii=False,indent=2))
    else:
        for p,rows in papers.items():
            mcq=[x for x in rows if x['qtype']=='mcq'];short=min(mcq,key=lambda q:len(q['explanation']))
            print(f"{p}: {len(rows)} rows; option positions {dict(sorted(Counter(q['answer']+1 for q in mcq).items()))}; shortest explanation {len(short['explanation'])} chars ({short['id']})")
        print('In-memory preview only; this command does not modify the registered papers.')
