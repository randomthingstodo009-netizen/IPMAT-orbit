"""Build QA MCQ sectionals 11 and 12 from their separately reviewed drafts.

The 25 independent questions precede a five-item caselet, as in the recent
Indore pattern. The source is kept separate from the verifier, which computes
the keys without consuming these solutions.
"""
from __future__ import annotations
import importlib.util
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
DRAFTS = HERE / 'drafts'


def load_standalones(n):
    path = DRAFTS / f'sectional_{n}_standalones.py'
    spec = importlib.util.spec_from_file_location(f'sectional_{n}_source', path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.ITEMS


def caselet(n):
    text = (DRAFTS / 'sectionals_11_12_caselets.md').read_text(encoding='utf-8')
    sections = re.split(r'^## Sectional \d+ — .*$', text, flags=re.M)
    part = sections[n - 10]
    intro, questions = part.split('### ', 1)
    lines = intro.strip().splitlines()
    table = [line for line in lines if line.startswith('|') and not re.match(r'^\|\s*[-:]', line)]
    assert len(table) == 6, (n, table)
    grid = '\n'.join(' | '.join(cell.strip() for cell in row.strip().strip('|').split('|')) for row in table)
    prose = '\n'.join(line for line in lines if line.strip() and not line.startswith('|'))
    passage = prose + '\n\n' + grid
    chunks = re.split(r'^### ', '### ' + questions, flags=re.M)[1:]
    assert len(chunks) == 5
    output=[]
    for i,chunk in enumerate(chunks):
        heading, body = chunk.split('\n',1)
        assert heading.strip() == f'{n}-DI-{i+1}'
        prompt = body.strip().split('\n\n',1)[0].strip()
        options = dict(re.findall(r'^([A-D])\. (.+?)\s*$', body, flags=re.M))
        match = re.search(r'\*\*Answer: ([A-D])\.\*\*\s*(.*?)(?=\n\n|$)', body, flags=re.S)
        assert len(options)==4 and match
        key = options.pop(match.group(1))
        output.append((prompt,[key]+list(options.values()),match.group(2).strip()))
    return passage,output


DI_NOTES = {
 11: [
  ('Separate full-fee and half-fee students before adding receipts.', 'Counting only full-fee students omits the bursary payments.'),
  ('Add receipts and students across campuses before dividing.', 'The five campus averages cannot be averaged without weighting by enrolment.'),
  ('Calculate the actual receipts at each campus before forming the ratio.', 'Reversing the requested order gives the reciprocal.'),
  ('Convert D’s enrolment into equivalent full-fee students.', 'Bursary students pay half, not the entire listed fee.'),
  ('Each extra bursary reduces a payment by half the listed fee.', 'The extra percentage is an increase on the existing bursary percentage.'),
 ],
 12: [
  ('Compute gross flow for each pump, then retain the post-loss percentage.', 'Gross output includes water lost before delivery.'),
  ('Divide R’s delivered amount by the total delivered by all pumps.', 'Both numerator and denominator must be measured after losses.'),
  ('Apply the five-percentage-point loss change to Q’s gross output.', 'The percentage-point change applies to gross output, not the old delivered amount.'),
  ('Work backwards from R’s delivered total, retaining S’s own loss rate.', 'The new rate is gross flow, so S’s loss must still be applied.'),
  ('Compute delivered volumes first to identify the equal pair.', 'Equal delivered amounts can come from different gross amounts and losses.'),
 ],
}


def build(n):
    result=[]
    for i,(topic,prompt,opts,explanation,shortcut,trap) in enumerate(load_standalones(n),1):
        result.append(dict(id=f'sec-qa-m{n}-q{i:02d}', topic=topic, qtype='mcq',
            prompt=prompt, options=opts, answer=0, explanation=explanation,
            shortcut=shortcut, trap=trap, section='QA', difficulty='exam-plus'))
    passage, qs = caselet(n)
    for i,((prompt,opts,explanation),(shortcut,trap)) in enumerate(zip(qs,DI_NOTES[n]),26):
        result.append(dict(id=f'sec-qa-m{n}-q{i:02d}', topic='Data Interpretation',
            qtype='mcq', prompt=prompt, options=opts, answer=0,
            explanation=explanation, shortcut=shortcut, trap=trap,
            section='QA', difficulty='exam-plus', passage=passage))
    assert len(result)==30
    return result


def build_paper_11(): return build(11)
def build_paper_12(): return build(12)
