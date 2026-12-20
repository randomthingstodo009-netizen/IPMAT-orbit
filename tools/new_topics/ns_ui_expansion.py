"""Build two original B2 papers for each of the 13 Number System shelf topics.

The topic map deliberately preserves the two visible naming families plus the
Number System & Sets drill chip. These chips currently split six mathematical
tracks into legacy and canonical labels; they are not deduplicated here.
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import math
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
from lib import mcq, sa, slot_for

# Existing chips and the exact `subtopicGroup` head they resolve to in mocks.js.
TOPICS = [
    ("divisors-primes", "Divisors & Primes", "factors", (2, 3)),
    ("remainders-cyclicity", "Remainders & Cyclicity", "remainders", (2, 3)),
    ("hcf-lcm", "HCF & LCM", "lcm-hcf", (2, 3)),
    ("digits-bases-legacy", "Digits & Bases", "digits-bases", (2, 3)),
    ("set-counting", "Set Counting", "sets-venn", (2, 3)),
    ("primes-factorisation", "Primes & Factorisation", "primes-powers", (2, 3)),
    ("factors", "Factors & Divisors", "factors", (4, 5)),
    ("remainders", "Remainders & Modular Arithmetic", "remainders", (4, 5)),
    ("lcm-divisibility", "LCM, HCF & Divisibility", "lcm-hcf", (4, 5)),
    ("digits-bases", "Digits", "digits-bases", (4, 5)),
    ("sets-venn", "Sets, Venn Diagrams & Counting", "sets-venn", (4, 5)),
    ("primes-powers", "Primes, Primality & Powers", "primes-powers", (4, 5)),
    ("number-system-sets", "Number System & Sets", "sets-venn", (6, 7)),
]


def prime(n):
    return n > 1 and all(n % d for d in range(2, math.isqrt(n) + 1))


def phi(n):
    return sum(math.gcd(k, n) == 1 for k in range(1, n + 1))


def crt_first(r1, m1, r2, m2):
    return next(n for n in range(1, math.lcm(m1, m2) + 1)
                if n % m1 == r1 % m1 and n % m2 == r2 % m2)


def distractors(answer, salt):
    a = int(answer)
    candidates = [a + 1, a - 1, a + 2, a * 2, a // 2, a + 5, a + salt + 3, a + 11]
    out = []
    for x in candidates:
        if x >= 0 and x != a and x not in out:
            out.append(x)
        if len(out) == 3:
            return out
    raise ValueError(f"unable to create distinct distractors for {answer}")


def build_items(track, seed, prefix, label):
    items = []
    def add_mc(prompt, answer, steps, concept, trap, i):
        items.append(mcq(f"{prefix}-q{i+1:02d}", label, prompt, answer,
                         distractors(answer, seed + i), concept, steps,
                         "Translate the condition into a count or congruence before calculating.",
                         trap, slot=slot_for(i)))
    def add_sa(prompt, answer, steps, concept, trap, j):
        items.append(sa(f"{prefix}-s{j+1:02d}", label, prompt, answer,
                        concept, steps,
                        "Keep the computation exact and check the stated range or divisibility condition.",
                        trap))

    # Four rounds through five distinct task types give 20 MCQs per paper.
    for i in range(20):
        t = seed + i // 5
        typ = i % 5
        if track == "factors":
            a, b, c = 2 + t % 5 + t//10, 2 + (t + 2) % 5 + t//10, 1 + (t + 1) % 4 + t//15
            if typ == 0:
                ans = (a+1)*(b+1)*(c+1)
                prompt = f"How many positive divisors does N = 2^{a} × 3^{b} × 5^{c} have?"
                steps = f"The exponent choices are 0…{a}, 0…{b}, and 0…{c}; multiply ({a}+1)({b}+1)({c}+1) = {ans}."
                concept, trap = "A divisor independently chooses an exponent for each prime.", "Do not omit the zero exponent choice."
            elif typ == 1:
                ans = (a//2+1)*(b//2+1)*(c//2+1)
                prompt = f"How many positive square divisors does 2^{a} × 3^{b} × 5^{c} have?"
                steps = f"Square exponents are even, giving {a//2+1}, {b//2+1}, and {c//2+1} choices; product = {ans}."
                concept, trap = "A square divisor uses even exponents only.", "The total divisor count includes non-squares."
            elif typ == 2:
                ans = (b+1)*(c+1)
                prompt = f"How many odd divisors does 2^{a} × 3^{b} × 5^{c} have?"
                steps = f"An odd divisor uses exponent zero on 2, leaving ({b}+1)({c}+1) = {ans} choices."
                concept, trap = "Odd divisors exclude every factor of 2.", "The exponent of 2 is fixed at zero, not freely chosen."
            elif typ == 3:
                ra, rb, rc = min(a, 1+t%2), min(b, 1+(t+1)%2), min(c, 1+t%2)
                ans = (a-ra+1)*(b-rb+1)*(c-rc+1)
                prompt = f"How many divisors of 2^{a} × 3^{b} × 5^{c} are divisible by 2^{ra} × 3^{rb} × 5^{rc}?"
                steps = f"The permitted exponent counts are {a-ra+1}, {b-rb+1}, and {c-rc+1}; their product is {ans}."
                concept, trap = "Divisibility imposes a minimum exponent for every prime.", "Include the minimum exponent itself."
            else:
                ans = a*b + a*c + b*c
                prompt = f"For N = 2^{a} × 3^{b} × 5^{c}, how many divisors have exactly two distinct prime factors?"
                steps = f"Choose the prime pair: 2·3 contributes {a*b}, 2·5 contributes {a*c}, and 3·5 contributes {b*c}; total {ans}."
                concept, trap = "Choose two prime bases and give each a positive exponent.", "A divisor containing all three primes is not counted."
        elif track == "remainders":
            m = 11 + (t % 7); a = 2 + (t % 6); e = 41 + 7*t
            if typ == 0:
                ans = pow(a, e, m)
                prompt = f"What is the remainder when {a}^{e} is divided by {m}?"
                steps = f"Reduce powers modulo {m}; modular exponentiation gives {a}^{e} ≡ {ans} (mod {m})."
                concept, trap = "Powers can be reduced at each multiplication modulo the divisor.", "Do not reduce the exponent without establishing a cycle."
            elif typ == 1:
                b, f = 3 + t % 5, 29 + 5*t
                ans = (pow(a, e, m) + pow(b, f, m)) % m
                prompt = f"Find the remainder of {a}^{e} + {b}^{f} when divided by {m}."
                steps = f"The separate residues are {pow(a,e,m)} and {pow(b,f,m)}; their sum modulo {m} is {ans}."
                concept, trap = "Reduce each term first, then combine residues.", "Adding bases or exponents does not combine powers."
            elif typ == 2:
                m1, m2 = 7 + (t%3) + 3*(t//3), 11 + (t%4) + 4*(t//4)
                while math.gcd(m1, m2) != 1: m2 += 1
                r1, r2 = (3*t+1) % m1, (5*t+2) % m2
                ans = crt_first(r1,m1,r2,m2)
                prompt = f"Find the least positive n such that n ≡ {r1} (mod {m1}) and n ≡ {r2} (mod {m2})."
                steps = f"The first term in the {r1} modulo {m1} progression also congruent to {r2} modulo {m2} is {ans}."
                concept, trap = "Simultaneous remainders are an intersection of arithmetic progressions.", "Satisfying only one congruence is insufficient."
            elif typ == 3:
                x, k, mod = (t*3+4) % 13, 2+t%5, 9+t%8
                ans = (x*x+k*x) % mod
                prompt = f"If x leaves remainder {x} on division by {mod}, what remainder does x² + {k}x leave?"
                steps = f"Substitute x ≡ {x}: {x}² + {k}×{x} ≡ {ans} (mod {mod})."
                concept, trap = "A polynomial modulo m depends only on the input residue.", "Reduce the complete expression, not one selected term."
            else:
                n, mod = 7 + t//4, 13 + 2*(t%4)
                ans = math.factorial(n) % mod
                prompt = f"What is the remainder when {n}! is divided by {mod}?"
                steps = f"Multiplying 1 through {n} and reducing modulo {mod} gives residue {ans}."
                concept, trap = "Factorial residues can be computed by reducing after each multiplication.", "Do not apply Wilson's theorem unless its prime-modulus conditions fit."
        elif track == "lcm-hcf":
            a, b, c = 6+t, 8+2*t, 9+3*t
            while b == a: b += 1
            while c in (a, b): c += 1
            if typ == 0:
                ans = math.lcm(a,b,c)
                prompt = f"Three alarms repeat every {a}, {b}, and {c} minutes. If they ring together now, after how many minutes will they next ring together?"
                steps = f"Their next simultaneous ring is after lcm({a}, {b}, {c}) = {ans} minutes."
                concept, trap = "Simultaneous repeating events use the least common multiple.", "The product overcounts shared prime factors."
            elif typ == 1:
                n = 600 + 70*t; l = math.lcm(a,b)
                ans = n//a + n//b - 2*(n//l)
                prompt = f"From 1 through {n}, how many integers are divisible by exactly one of {a} and {b}?"
                steps = f"There are {n//a} multiples of {a}, {n//b} of {b}, and {n//l} of both; exactly one = {ans}."
                concept, trap = "Exactly one removes the intersection from both sets.", "Subtracting the overlap only once counts it as exactly one."
            elif typ == 2:
                g, x, y = 3+t%7, 4+2*(t%5), 5+2*((t+2)%5)
                while math.gcd(x,y) != 1: y += 2
                A, B = g*x, g*y
                ans = B
                prompt = f"Two integers have HCF {g} and LCM {g*x*y}. If one integer is {A}, find the other."
                steps = f"Their product is {g}×{g*x*y}; dividing by {A} gives {ans}."
                concept, trap = "For two integers, product = HCF × LCM.", "Use the given HCF and LCM, not their sum."
            elif typ == 3:
                cap = 900 + 100*t; l = math.lcm(a,b,c); ans = cap//l
                prompt = f"How many positive integers at most {cap} are divisible by all of {a}, {b}, and {c}?"
                steps = f"The common multiples are multiples of lcm({a}, {b}, {c}) = {l}; floor({cap}/{l}) = {ans}."
                concept, trap = "A common multiple must be a multiple of the LCM.", "Using one divisor alone admits values that fail the other conditions."
            else:
                ans = math.lcm(a,b,c)
                prompt = f"Find the least positive integer divisible by each of {a}, {b}, and {c}."
                steps = f"Prime-wise maximum exponents give lcm({a}, {b}, {c}) = {ans}."
                concept, trap = "The least common multiple is the smallest common positive multiple.", "The greatest common divisor answers a different question."
        elif track == "digits-bases":
            base = 5 + (t//4)%8; digits = (1+t%(base-1), 1+(t//3)%(base-2), 1+(2*t//5)%(base-1))
            if typ == 0:
                ans = sum(d*base**(2-j) for j,d in enumerate(digits))
                prompt = f"Convert ({digits[0]},{digits[1]},{digits[2]}) base {base} to base 10."
                steps = f"{digits[0]}×{base}² + {digits[1]}×{base} + {digits[2]} = {ans}."
                concept, trap = "A positional numeral is a sum of digit times place value.", "The leftmost digit has the highest power of the base."
            elif typ == 1:
                n = 250 + 35*t; d = (t%9)+1
                ans = sum(str(x).count(str(d)) for x in range(1,n+1))
                prompt = f"How many times does the digit {d} occur in the decimal representations of the integers from 1 through {n}?"
                steps = f"Counting the digit {d} in every representation from 1 to {n} gives {ans} occurrences."
                concept, trap = "Digit frequency counts positions, not just numbers containing the digit.", "A number may contribute more than one occurrence."
            elif typ == 2:
                dset = list(range(0, 5 + (t//4)%4)); k = 2 + ((t*5 + t//8)%8); divisor=2+t%9
                ans = sum(1 for a0 in dset if a0 and (a0*100 + 10*k + a0) % divisor == 0)
                prompt = f"How many three-digit numbers of the form a{k}a, with a from 1 through {max(dset)}, are divisible by {divisor}?"
                steps = f"Substitute each permitted leading digit into 101a + 10×{k}; exactly {ans} values are divisible by {divisor}."
                concept, trap = "A divisibility condition applies to the complete number, including both copies of a.", "The leading digit cannot be zero."
            elif typ == 3:
                lo, hi = 100+t*5, 999+t*7; d = t%10
                ans = sum(str(n).count(str(d)) for n in range(lo,hi+1))
                prompt = f"Across all integers from {lo} through {hi}, how many times does the digit {d} appear?"
                steps = f"Count each occurrence in the decimal representation of every integer in the closed interval; the total is {ans}."
                concept, trap = "An interval digit count includes repeated occurrences within one number.", "Include both endpoints."
            else:
                n, k = 8 + t//4, 2 + t%4
                ans = math.comb(n,k)
                prompt = f"How many {k}-element subsets can be selected from a set of {n} distinct symbols?"
                steps = f"Selection order is irrelevant, so the count is C({n},{k}) = {ans}."
                concept, trap = "A subset is counted once regardless of the order in which its elements are chosen.", "Do not use permutations for an unordered selection."
        elif track == "sets-venn":
            if typ == 0:
                A,B,I = 55+3*t, 48+2*t, 12+t%10; ans=A+B-2*I
                prompt = f"In a survey, {A} people like tea, {B} like coffee, and {I} like both. How many like exactly one?"
                steps = f"Tea only + coffee only = ({A}−{I}) + ({B}−{I}) = {ans}."
                concept, trap = "Exactly one excludes the intersection from each group.", "The overlap must be removed twice from the sum."
            elif typ == 1:
                A,B,C = 70+2*t, 64+t, 52+2*t; AB,AC,BC,T = 18+t%6, 15+t%5, 12+t%4, 5+t%3
                ans=A+B+C-AB-AC-BC+T
                prompt = f"Of {300+5*t} people, {A} use A, {B} use B, {C} use C; pairwise intersections are {AB}, {AC}, {BC}, and {T} use all three. How many use at least one?"
                steps = f"By inclusion-exclusion, {A}+{B}+{C}−{AB}−{AC}−{BC}+{T} = {ans}."
                concept, trap = "Three-set inclusion-exclusion restores the triple intersection once.", "Pairwise intersections include the people in all three."
            elif typ == 2:
                total,A,B,I = 250+10*t, 100+2*t, 90+t, 30+t%10; ans=total-(A+B-I)
                prompt = f"In a group of {total}, {A} study subject X, {B} study subject Y, and {I} study both. How many study neither?"
                steps = f"At least one = {A}+{B}−{I} = {A+B-I}; neither = {total}−{A+B-I} = {ans}."
                concept, trap = "The complement of the union is the number in neither set.", "Subtract the overlap once when finding the union."
            elif typ == 3:
                n,k = 6+t, 2+t%3; ans=math.comb(n,k)
                prompt = f"How many different groups of {k} can be selected from {n} students?"
                steps = f"Order does not matter, so the count is C({n},{k}) = {ans}."
                concept, trap = "A committee is a combination when internal order is irrelevant.", "Do not count each selected group in multiple orders."
            else:
                n,k = 8+t//4, 2+t%4; ans=math.comb(n,k)
                prompt = f"How many {k}-element subsets can be selected from a set of {n} distinct symbols?"
                steps = f"Selection order is irrelevant, so the count is C({n},{k}) = {ans}."
                concept, trap = "A subset is counted once regardless of the order in which its elements are chosen.", "Do not use permutations for an unordered selection."
        else:  # primes-powers
            if typ == 0:
                lo, hi = 20+5*t, 70+5*t; ans=sum(prime(n) for n in range(lo,hi+1))
                prompt = f"How many primes lie from {lo} through {hi}, inclusive?"
                steps = f"Testing divisibility by primes up to each candidate's square root leaves {ans} primes in the closed interval."
                concept, trap = "A composite has a prime divisor no larger than its square root.", "Check both endpoints and exclude 1 if present."
            elif typ == 1:
                n,p = 80+5*t, [2,3,5][t%3]; q=n; ans=0
                while q: q//=p; ans+=q
                prompt = f"What is the exponent of {p} in {n}! ?"
                steps = f"Legendre's sum floor(n/p) + floor(n/p²) + … equals {ans}."
                concept, trap = "Prime exponents in factorials use Legendre's formula.", "The first quotient alone misses higher powers."
            elif typ == 2:
                a,b,c=2+t, 3+t, 1+t; ans=a+b+c
                prompt = f"For N = 2^{a} × 3^{b} × 5^{c}, how many divisors are prime powers greater than 1?"
                steps = f"There are {a} positive powers of 2, {b} of 3, and {c} of 5; total {ans}."
                concept, trap = "A prime-power divisor uses a positive exponent of exactly one prime.", "A divisor containing two different primes is not a prime power."
            elif typ == 3:
                n = 45 + 4*t; ans=phi(n)
                prompt = f"How many integers from 1 through {n} are relatively prime to {n}?"
                steps = f"Counting k with gcd(k,{n})=1 gives φ({n}) = {ans}."
                concept, trap = "Euler's totient counts positive integers up to n coprime to n.", "Include n in the range; it is not coprime to itself."
            else:
                a,b=3+(t//4)%30, 4+t%5; ans=(a+1)*(b+1)
                prompt = f"How many positive divisors does 2^{a} × 7^{b} have?"
                steps = f"The independent exponent choices give ({a}+1)({b}+1) = {ans}."
                concept, trap = "The divisor count is the product of one-plus-exponent terms.", "Do not add the exponents."
        add_mc(prompt, ans, steps, concept, trap, i)

    # Five typed-answer questions use separate, short computations.
    for j in range(5):
        t = seed + j + 4
        if track == "factors":
            exponent_triples=[(a,b,c) for a in range(1,4) for b in range(1,4) for c in range(1,4)
                              if (2**(a+1)-1)*((3**(b+1)-1)//2)*((5**(c+1)-1)//4) <= 9999]
            start = 0 if label == "Divisors & Primes" and seed % 30 == 0 else 5 if label == "Divisors & Primes" else 10 if label == "Factors & Divisors" and seed % 30 == 0 else 15
            a,b,c=exponent_triples[(start+j)%len(exponent_triples)]
            ans=(2**(a+1)-1)*((3**(b+1)-1)//2)*((5**(c+1)-1)//4)
            prompt=f"Find the sum of the positive divisors of 2^{a} × 3^{b} × 5^{c}."
            steps=f"Multiply the three geometric sums; (2^{a+1}−1)×(3^{b+1}−1)/2×(5^{c+1}−1)/4 = {ans}."
            concept,trap="The divisor-sum function is multiplicative over distinct primes.","Do not confuse the sum of divisors with their count."
        elif track == "remainders":
            a,m=2+t%7, 13+t%9; e=51+3*t; ans=pow(a,e,m)
            prompt=f"Find the remainder when {a}^{e} is divided by {m}."
            steps=f"Repeated modular reduction gives {a}^{e} ≡ {ans} (mod {m})."
            concept,trap="Modular exponentiation keeps intermediate values bounded.","A cycle reduction must use the correct modulus."
        elif track == "lcm-hcf":
            a,b,c=7+t%9, 9+(2*t)%10, 11+(3*t)%8; ans=math.lcm(a,b,c)
            prompt=f"Find the least positive integer divisible by {a}, {b}, and {c}."
            steps=f"Taking the maximum exponent of each prime gives lcm({a},{b},{c}) = {ans}."
            concept,trap="The LCM is the smallest shared positive multiple.","A product may include shared factors more than once."
        elif track == "digits-bases":
            base=6+(t//4)%7; ds=(1+t%(base-1), 1+(t//3)%(base-2), 1+(3*t//5)%(base-1)); ans=sum(d*base**(2-i) for i,d in enumerate(ds))
            prompt=f"Convert ({ds[0]},{ds[1]},{ds[2]}) base {base} to base 10."
            steps=f"Expand by place value: {ds[0]}×{base}² + {ds[1]}×{base} + {ds[2]} = {ans}."
            concept,trap="Each digit is weighted by a power of its base.","The rightmost digit has place value one."
        elif track == "sets-venn":
            A,B,I=62+3*t, 57+2*t, 14+t%12; ans=A+B-I
            prompt=f"In a group, {A} people like A and {B} like B; {I} like both. How many like at least one?"
            steps=f"The union size is {A}+{B}−{I} = {ans}."
            concept,trap="Two-set inclusion-exclusion subtracts the overlap once.","Adding the set sizes alone counts the intersection twice."
        else:
            n=90+4*t; p=[2,3,5][t%3]; q=n; ans=0
            while q: q//=p; ans+=q
            prompt=f"Find the exponent of {p} in {n}! ."
            steps=f"Add the quotients by successive powers of {p}; the total is {ans}."
            concept,trap="Legendre's formula counts every contribution of p to n!.","Do not stop after floor(n/p)."
        add_sa(prompt, ans, steps, concept, trap, j)

    return items


def build_all():
    packs=[]
    for slug,label,track,versions in TOPICS:
        for version in versions:
            pid=f"b2-ns-{slug}-{version:02d}"
            variant_offset = 0 if version == versions[0] else 12
            qs=build_items(track, TOPICS.index((slug,label,track,versions))*30 + variant_offset, pid, label)
            sa_q=[q for q in qs if q['qtype']=='sa']
            mc_q=[q for q in qs if q['qtype']=='mcq']
            if len(qs)!=25 or len(sa_q)!=5 or len(mc_q)!=20:
                raise ValueError(f"{pid}: expected 5 SA + 20 MCQ")
            paper={
                'id':pid,'kind':'practice','subject':'QA','area':'Number System',
                'subtopic':label,'exam':'Original Orbit Number System practice',
                'title':f'{label} — Mock {version:02d}',
                'subtitle':'40-minute timed test · 5 short answers + 20 MCQs',
                'note':'Original Orbit-authored practice. Not a previous-year paper or official IIM content.',
                'durationMin':40,'questionCount':25,
                'sections':[
                    {'key':'short-answer','short':'QA SA','label':f'{label} · Short Answer','qtype':'sa','count':5,'durationMin':10,'questionIds':[q['id'] for q in sa_q]},
                    {'key':'multiple-choice','short':'QA MCQ','label':f'{label} · Multiple Choice','qtype':'mcq','count':20,'durationMin':30,'questionIds':[q['id'] for q in mc_q]},
                ],
            }
            bank={q['id']:{k:v for k,v in q.items() if k in {'id','qtype','prompt','options','answer','answerText','explanation','topic','shortcut','trap'}} for q in qs}
            packs.append({'version':1,'paper':paper,'bank':bank})
    return packs


def validate(packs):
    errors=[]; papers=set(); qids=set(); prompts=set()
    for pack in packs:
        p=pack['paper']; pid=p['id']
        if pid in papers: errors.append(f'{pid}: duplicate paper id')
        papers.add(pid)
        ordered=[qid for s in p['sections'] for qid in s['questionIds']]
        if len(ordered)!=25 or len(set(ordered))!=25 or set(ordered)!=set(pack['bank']): errors.append(f'{pid}: section/bank mismatch')
        paper_prompts=set()
        if p['durationMin']!=40 or sum(s['durationMin'] for s in p['sections'])!=40: errors.append(f'{pid}: duration mismatch')
        if [s['count'] for s in p['sections']] != [5,20]: errors.append(f'{pid}: wrong section counts')
        for qid,q in pack['bank'].items():
            if qid in qids: errors.append(f'{qid}: duplicate question id')
            qids.add(qid)
            norm=' '.join(q['prompt'].casefold().split())
            if norm in paper_prompts: errors.append(f'{qid}: duplicate prompt within paper: {q["prompt"]}')
            if norm in prompts: errors.append(f'{qid}: duplicate prompt across expansion: {q["prompt"]}')
            paper_prompts.add(norm)
            prompts.add(norm)
            if q['qtype']=='mcq' and (len(q.get('options',[]))!=4 or len(set(q['options']))!=4 or not 0<=q['answer']<4): errors.append(f'{qid}: invalid MCQ')
            if q['qtype']=='sa' and (not q.get('answerText','').isdigit() or int(q['answerText'])>9999): errors.append(f'{qid}: invalid typed key')
            if not q.get('explanation','').strip(): errors.append(f'{qid}: missing explanation')
    if len(packs)!=26 or len(qids)!=650: errors.append(f'expected 26 papers / 650 questions, got {len(packs)} / {len(qids)}')
    if errors: raise ValueError('\n'.join(errors))
    return len(papers), len(qids)


def export(outdir, packs):
    outdir.mkdir(parents=True, exist_ok=True); manifest=[]
    for pack in packs:
        data=json.dumps(pack,ensure_ascii=False,separators=(',',':')).encode()
        digest=hashlib.sha256(data).hexdigest(); p=pack['paper']
        (outdir/f"{p['id']}.json").write_bytes(data)
        manifest.append({'id':p['id'],'kind':'mock','title':p['title'],
                         'description':'Original Orbit Number System practice · 25 questions · not official IIM content.',
                         'asset':f'site-assets/sha256-{digest}.json','sha256':digest,
                         'bytes':len(data),'questionCount':25,'metadata':p})
    (outdir/'publish-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
    print(f'Wrote {len(packs)} payloads / {sum(p["paper"]["questionCount"] for p in packs)} questions to {outdir}')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true'); parser.add_argument('--export',type=Path)
    args=parser.parse_args(); packs=build_all(); summary=validate(packs)
    if args.export: export(args.export,packs)
    print(f'Validated {summary[0]} Number System papers, {summary[1]} unique questions across 13 display topics.')
