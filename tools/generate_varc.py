#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate exam-level questions with your own API key, outside the sandbox.

Why this exists: the agent's sandbox cannot reach openrouter.ai or Google, so
questions could not be generated from inside it. This script is the bridge. It
runs on YOUR machine, with YOUR key, and writes a JSON file. Drop that file back
into the conversation (or into tools/incoming/) and the questions get merged into
the bank with the normal build.

It never prints, logs or stores the key: it is read from an environment
variable, and only the model's response is written to disk.

    export OPENROUTER_API_KEY=...        # or GEMINI_API_KEY=...
    python3 tools/generate_varc.py --provider openrouter --paper 1 --out out/varc-p1.json

    python3 tools/generate_varc.py --provider gemini --qa --out out/qa-set4.json

Then check the output before trusting it:

    python3 tools/generate_varc.py --validate out/varc-p1.json

The prompt encodes the difficulty rules the papers are held to: long passages
with a real turn, stems that need two parts of the text, at least one option
that is true but does not answer the question, and a named trap per distractor.
The validator rejects anything that breaks the bank's shape, so a bad generation
cannot silently enter the app.
"""

import argparse
import json
import os
import random
import re
import sys
import urllib.error
import urllib.request

# --------------------------------------------------------------------------
# Prompt design. This is the part that decides quality; editing it changes the
# difficulty of every question produced.
# --------------------------------------------------------------------------

VARC_SYSTEM = """You are a senior paper-setter for the IIM Indore IPMAT verbal
section (VARC). You write at the difficulty of the published Indore papers, not
at the difficulty of a coaching warm-up. You are exacting about traps: a wrong
option must be wrong for a nameable reason, and the commonest wrong option is one
that is true according to the passage but does not answer the question asked."""

VARC_USER = """Write one VARC sectional block in strict JSON.

TOPIC THEME: {theme}

REQUIREMENTS (all are mandatory; a block failing any one is rejected):
1. THREE passages, each 450-600 words. Each passage must contain an argumentative
   TURN - a concession, a reversal, or a distinction that changes what the first
   half appeared to claim. No smooth explanatory essays. Use concrete examples.
2. Each passage carries SIX multiple-choice questions, 18 in total.
3. Across the 18, include at least: 4 inference items, 2 items on the function of
   a specific example or sentence, 2 on the author's attitude or tone, 2 on a
   qualification or concession, 2 "which would the author accept / reject", and
   1 on structure or the organisation of the argument.
4. Every item has exactly FOUR options. At least 12 of the 18 must include a
   distractor that is TRUE according to the passage but does not answer the
   question - flag these with "true_but_ineligible": true on the distractor.
5. No item may be answerable by matching words between stem and passage. If a
   stem can be answered by finding a sentence, rewrite it.
6. Each item cites "evidence": an EXACT substring of its passage, at least 40
   characters long, copied character for character.
7. Explanations use three labelled parts, each on its own line, beginning
   "Key Concept: ", "Step-by-Step Solution: " and "Exam Trap: ". The Exam Trap
   must name why the most tempting wrong option fails.

OUTPUT - strict JSON, no markdown fence, no commentary:
{{
  "passages": [ {{"key": "A", "text": "..."}}, {{"key": "B", "text": "..."}}, {{"key": "C", "text": "..."}} ],
  "questions": [
    {{
      "passage_key": "A",
      "topic": "Reading Comprehension",
      "prompt": "...",
      "options": ["...", "...", "...", "..."],
      "answer": 0,
      "evidence": "exact substring of passage A",
      "explanation": "Key Concept: ...\\nStep-by-Step Solution: ...\\nExam Trap: ..."
    }}
  ]
}}

The 18 questions must be ordered A x6, then B x6, then C x6. Return JSON only."""

VARC_STANDALONE_USER = """Write 22 standalone VARC multiple-choice questions in strict JSON,
at IIM Indore sectional difficulty: {blueprint}

Rules:
- Every question has exactly FOUR options and exactly one defensible answer.
- Items must test a decision, not recall: a grammatical choice that turns on a
  subtle rule, a vocabulary item where two options are close and only one fits
  the register, a phrasal verb whose particle changes the meaning, a reasoning
  item where the flaw is structural rather than merely causal.
- At least 8 must include a distractor that is plausible to a well-read candidate
  but wrong for a nameable reason; name that reason in the explanation.
- Explanations use "Key Concept: ", "Step-by-Step Solution: " and "Exam Trap: "
  on their own lines.

OUTPUT strict JSON only:
{{"questions": [{{"topic": "...", "prompt": "...", "options": ["...","...","...","..."], "answer": 0, "explanation": "Key Concept: ...\\nStep-by-Step Solution: ...\\nExam Trap: ..."}}]}}"""

VARC_JUMBLE_USER = """Write 5 typed para-jumbles at IIM Indore difficulty in strict JSON.

Each is a SIX-sentence paragraph presented out of order. Requirements:
- The sentences must form one real argument with a turn, not six statements about
  a topic. Consecutive sentences must be connected by something a reader can see:
  a pronoun with a referent, a concession, a consequence, a contrast marker.
- Exactly one ordering must be clearly best. Three near-miss orderings must be
  genuinely tempting, and each must be wrong for a nameable reason.
- The explanation describes the paragraph by POSITION ("the third sentence
  qualifies the claim"), never by letter, because the letters are re-assigned
  when the item is built. Add one line naming the most tempting wrong order.
- The first sentence must be identifiable without knowing the answer.

OUTPUT strict JSON only:
{{"jumbles": [{{"sentences_reading_order": ["first","second","third","fourth","fifth","sixth"],
  "explanation": "Key Concept: ...\\nStep-by-Step Solution: ...\\nExam Trap: ..."}}]}}
The array is in TRUE READING ORDER; the builder shuffles and letters them."""

QA_SYSTEM = """You set the quantitative section of the IIM Indore IPMAT. You are known
for questions that punish shortcut-taking: every item has two or more steps, at least
one distractor built from the commonest error, and no template reuse."""

QA_SA_USER = """Write 15 IPMAT Indore quantitative-aptitude SHORT-ANSWER questions,
strict JSON. Difficulty: the hardest realistic Indore level - each should take a
strong candidate 2-4 minutes and require two or more steps.

MIX: 3 arithmetic (percentages/ratio/TSD/work), 3 algebra (polynomials,
sequences, functional equations), 3 number system (divisibility, remainders,
digits), 3 geometry/mensuration, 3 modern maths (probability, P&C, logs).

Rules:
- The answer must be a single integer or a simple fraction written exactly as
  "a/b", with no units, no commas, no spaces. No decimals unless unavoidable.
- No question may be solvable by substituting the options - there are no options.
- Avoid template families: no two questions in the set may share a structure.
- Each explanation ends with the numeric answer restated on its own line as
  "ANSWER: <value>".

OUTPUT strict JSON only:
{{"questions": [{{"topic": "...", "prompt": "...", "answerText": "...",
  "explanation": "Key Concept: ...\\nStep-by-Step Solution: ...\\nExam Trap: ...\\nANSWER: ..."}}]}}"""

QA_MCQ_USER = """Write 30 IPMAT Indore quantitative-aptitude MULTIPLE-CHOICE questions,
strict JSON, at hard sectional difficulty.

MIX: 6 arithmetic, 6 algebra, 6 number system, 6 geometry/mensuration, 6 modern maths.

Rules:
- Exactly FOUR options, exactly one correct.
- Distractors must be BUILT from likely errors, not invented: the sign slip, the
  off-by-one, the forgotten case, the wrong formula. Name the error for the most
  tempting distractor in the explanation.
- No two questions may share a template. Vary the surface completely.
- Explanations: "Key Concept: ", "Step-by-Step Solution: ", "Exam Trap: " on
  their own lines.

OUTPUT strict JSON only:
{{"questions": [{{"topic": "...", "prompt": "...", "options": ["...","...","...","..."], "answer": 0, "explanation": "..."}}]}}"""

PROVIDERS = {
    'openrouter': {
        'url': 'https://openrouter.ai/api/v1/chat/completions',
        'env': 'OPENROUTER_API_KEY',
        'default_model': 'anthropic/claude-sonnet-4.5',
    },
    'gemini': {
        'url': 'https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent',
        'env': 'GEMINI_API_KEY',
        'default_model': 'gemini-2.5-pro',
    },
}


def call_openrouter(api_key, model, system, user, max_tokens):
    body = json.dumps({
        'model': model,
        'messages': [{'role': 'system', 'content': system}, {'role': 'user', 'content': user}],
        'max_tokens': max_tokens,
        'temperature': 0.7,
    }).encode()
    req = urllib.request.Request(PROVIDERS['openrouter']['url'], data=body, headers={
        'Authorization': 'Bearer ' + api_key,
        'Content-Type': 'application/json',
    })
    with urllib.request.urlopen(req, timeout=300) as r:
        payload = json.loads(r.read().decode())
    return payload['choices'][0]['message']['content']


def call_gemini(api_key, model, system, user, max_tokens):
    url = PROVIDERS['gemini']['url'].format(model=model)
    body = json.dumps({
        'systemInstruction': {'parts': [{'text': system}]},
        'contents': [{'role': 'user', 'parts': [{'text': user}]}],
        'generationConfig': {'maxOutputTokens': max_tokens, 'temperature': 0.7,
                             'responseMimeType': 'application/json'},
    }).encode()
    req = urllib.request.Request(url, data=body, headers={
        'Content-Type': 'application/json',
        'x-goog-api-key': api_key,
    })
    with urllib.request.urlopen(req, timeout=300) as r:
        payload = json.loads(r.read().decode())
    return payload['candidates'][0]['content']['parts'][0]['text']


def strip_fence(text):
    text = text.strip()
    if text.startswith('```'):
        text = re.sub(r'^```[a-z]*\n', '', text)
        text = re.sub(r'\n```\s*$', '', text)
    return text.strip()


def ask(provider, model, system, user, max_tokens=12000):
    cfg = PROVIDERS[provider]
    key = os.environ.get(cfg['env'])
    if not key:
        sys.exit('Set %s first. The key is read from the environment and never '
                 'written to disk or printed.' % cfg['env'])
    model = model or cfg['default_model']
    caller = call_openrouter if provider == 'openrouter' else call_gemini
    raw = caller(key, model, system, user, max_tokens)
    return json.loads(strip_fence(raw))


# --------------------------------------------------------------------------
# Validation. Everything the builder and the probes will later insist on.
# --------------------------------------------------------------------------

def validate_varc(doc):
    problems = []
    passages = {p['key']: p['text'] for p in doc.get('passages', [])}
    if len(passages) != 3:
        problems.append('expected 3 passages, got %d' % len(passages))
    for k, text in passages.items():
        words = len(text.split())
        if not 430 <= words <= 650:
            problems.append('passage %s is %d words (want 450-600)' % (k, words))
    qs = doc.get('questions', [])
    if len(qs) != 18:
        problems.append('expected 18 RC questions, got %d' % len(qs))
    for i, q in enumerate(qs):
        tag = 'RC[%d]' % i
        opts = q.get('options') or []
        if len(opts) != 4:
            problems.append('%s: %d options' % (tag, len(opts)))
        elif len(set(opts)) != 4:
            problems.append('%s: duplicate options' % tag)
        if not isinstance(q.get('answer'), int) or not 0 <= q['answer'] < 4:
            problems.append('%s: bad answer index' % tag)
        ev = q.get('evidence') or ''
        pk = q.get('passage_key')
        if pk not in passages:
            problems.append('%s: unknown passage_key %r' % (tag, pk))
        elif len(ev) < 40:
            problems.append('%s: evidence shorter than 40 chars' % tag)
        elif ev not in passages[pk]:
            problems.append('%s: evidence is not an exact substring' % tag)
        expl = q.get('explanation') or ''
        for part in ('Key Concept:', 'Step-by-Step Solution:', 'Exam Trap:'):
            if part not in expl:
                problems.append('%s: explanation missing "%s"' % (tag, part))
    counts = {}
    for q in qs:
        counts[q.get('passage_key')] = counts.get(q.get('passage_key'), 0) + 1
    for k, n in counts.items():
        if n != 6:
            problems.append('passage %s has %d questions (want 6)' % (k, n))
    return problems


def validate_standalone(doc, expected=22):
    problems = []
    qs = doc.get('questions', [])
    if len(qs) != expected:
        problems.append('expected %d questions, got %d' % (expected, len(qs)))
    for i, q in enumerate(qs):
        tag = 'Q[%d]' % i
        opts = q.get('options') or []
        if len(opts) != 4:
            problems.append('%s: %d options' % (tag, len(opts)))
        elif len(set(opts)) != 4:
            problems.append('%s: duplicate options' % tag)
        if not isinstance(q.get('answer'), int) or not 0 <= q['answer'] < 4:
            problems.append('%s: bad answer index' % tag)
        if 'Exam Trap:' not in (q.get('explanation') or ''):
            problems.append('%s: no Exam Trap' % tag)
    return problems


def validate_jumbles(doc, expected=5):
    problems = []
    js = doc.get('jumbles', [])
    if len(js) != expected:
        problems.append('expected %d jumbles, got %d' % (expected, len(js)))
    for i, j in enumerate(js):
        s = j.get('sentences_reading_order') or []
        if len(s) != 6:
            problems.append('J[%d]: %d sentences' % (i, len(s)))
        elif len(set(s)) != 6:
            problems.append('J[%d]: repeated sentence' % i)
        if 'Exam Trap:' not in (j.get('explanation') or ''):
            problems.append('J[%d]: no Exam Trap' % i)
    return problems


def validate_sa(doc, expected=15):
    problems = []
    qs = doc.get('questions', [])
    if len(qs) != expected:
        problems.append('expected %d SA questions, got %d' % (expected, len(qs)))
    for i, q in enumerate(qs):
        a = str(q.get('answerText', '')).strip()
        if not a:
            problems.append('S[%d]: no answerText' % i)
        elif not re.fullmatch(r'-?\d+(-\d+)?|\d+/\d+|-\d+/\d+', a):
            problems.append('S[%d]: answer %r is not a clean integer or a/b' % (i, a))
        if 'ANSWER:' not in (q.get('explanation') or '').upper():
            problems.append('S[%d]: explanation does not restate the answer' % i)
    return problems


def validate_file(path):
    doc = json.load(open(path, encoding='utf-8'))
    kind = doc.get('kind')
    problems = []
    if kind == 'varc':
        problems += validate_varc(doc)
        if doc.get('standalone'):
            problems += validate_standalone({'questions': doc['standalone']})
        if doc.get('jumbles'):
            problems += validate_jumbles({'jumbles': doc['jumbles']})
    elif kind == 'varc-standalone':
        problems += validate_standalone(doc)
    elif kind == 'jumbles':
        problems += validate_jumbles(doc)
    elif kind == 'qa-sa':
        problems += validate_sa(doc)
    elif kind == 'qa-mcq':
        problems += validate_standalone(doc, expected=30)
    else:
        problems.append('unknown kind %r' % kind)
    if problems:
        print('INVALID - %d problem(s):' % len(problems))
        for p in problems:
            print('  - ' + p)
        return 1
    print('VALID: %s' % path)
    return 0


BLUEPRINTS = {
    'varc': 'seven vocabulary, five idioms, four phrasal verbs, four grammar',
    'qa-sa': 'IPMAT Indore QA short-answer, hardest realistic level',
    'qa-mcq': 'IPMAT Indore QA multiple choice, hard sectional level',
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--provider', choices=sorted(PROVIDERS), default='openrouter')
    ap.add_argument('--model', default=None)
    ap.add_argument('--kind', choices=['varc', 'varc-standalone', 'jumbles', 'qa-sa', 'qa-mcq'],
                    default='varc')
    ap.add_argument('--paper', type=int, default=1, help='which paper this is for')
    ap.add_argument('--theme', default=None)
    ap.add_argument('--out', default=None)
    ap.add_argument('--validate', default=None, metavar='FILE')
    args = ap.parse_args()

    if args.validate:
        sys.exit(validate_file(args.validate))

    if not args.out:
        sys.exit('--out is required when generating')

    theme = args.theme or 'institutions, expertise, measurement and public reasoning'
    if args.kind == 'varc':
        doc = ask(args.provider, args.model, VARC_SYSTEM, VARC_USER.format(theme=theme))
        doc['kind'] = 'varc'
        doc['paper'] = args.paper
        problems = validate_varc(doc)
    elif args.kind == 'varc-standalone':
        doc = ask(args.provider, args.model, VARC_SYSTEM,
                  VARC_STANDALONE_USER.format(blueprint=BLUEPRINTS['varc']))
        doc['kind'] = 'varc-standalone'
        doc['paper'] = args.paper
        problems = validate_standalone(doc)
    elif args.kind == 'jumbles':
        doc = ask(args.provider, args.model, VARC_SYSTEM, VARC_JUMBLE_USER)
        doc['kind'] = 'jumbles'
        doc['paper'] = args.paper
        problems = validate_jumbles(doc)
    elif args.kind == 'qa-sa':
        doc = ask(args.provider, args.model, QA_SYSTEM, QA_SA_USER)
        doc['kind'] = 'qa-sa'
        problems = validate_sa(doc)
    else:
        doc = ask(args.provider, args.model, QA_SYSTEM, QA_MCQ_USER)
        doc['kind'] = 'qa-mcq'
        problems = validate_standalone(doc, expected=30)

    os.makedirs(os.path.dirname(args.out) or '.', exist_ok=True)
    with open(args.out, 'w', encoding='utf-8') as f:
        json.dump(doc, f, ensure_ascii=False, indent=2)
    print('wrote %s' % args.out)
    if problems:
        print('%d problem(s) - fix or rerun before merging:' % len(problems))
        for p in problems:
            print('  - ' + p)
        sys.exit(1)
    print('validated clean')


if __name__ == '__main__':
    main()
