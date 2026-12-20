"""Authored, deterministic IIM Indore-style Number System tests for B2.

Twelve original 40-minute papers: two each for the six Number System subtopics.
Each mirrors the current Indore QA order and marking (5 typed answers, then 20
MCQs; +4/-1 only on MCQs) and the existing Number System test length. Keys are
derived from exact arithmetic in the builders below.

The patterns are calibrated against the Notion IPMAT Indore analysis (the
2022-26 90-question shape; hidden conditions, count-then-deduplicate,
complement counting, and short rule-first work) and the checked-in CAT QA
records/audit (prime-exponent thresholds, power cycles, CRT, divisibility,
and digit constraints). These are original Orbit practice questions, not PYQs,
not source transcriptions, and not official IIM material.

Usage:
  python3 tools/new_topics/ns_b2_papers.py --check
  python3 tools/new_topics/ns_b2_papers.py --export /tmp/ns-number-b2
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
from lib import mcq as make_mcq, sa as make_sa, slot_for

TRACKS = [
    ('factors', 'Factors & Divisors'),
    ('remainders', 'Remainders & Modular Arithmetic'),
    ('lcm-hcf', 'LCM, HCF & Divisibility'),
    ('digits-bases', 'Digits, Bases & Positional Counting'),
    ('sets-venn', 'Sets, Venn Diagrams & Counting'),
    ('primes-powers', 'Primes, Primality & Powers'),
]


def _mcq(qid, topic, prompt, answer, wrong, concept, steps, shortcut, trap, slot):
    # Keep the author-supplied misconception distractors where they are distinct;
    # for small modular answers, replace accidental collisions with nearby residues.
    width = len(str(answer)) if isinstance(answer, str) else 0
    wrong = list(wrong)
    used = {str(answer)}
    for idx, option in enumerate(wrong):
        if str(option) in used:
            try:
                base = int(answer)
                candidate = base + 1
                while str(candidate).zfill(width) in used:
                    candidate += 1
                wrong[idx] = str(candidate).zfill(width) if width else candidate
            except (TypeError, ValueError):
                candidate = f'{answer} (alternate {idx+1})'
                wrong[idx] = candidate
        used.add(str(wrong[idx]))
    if len(wrong) != 3 or len({str(answer), *(str(x) for x in wrong)}) != 4:
        raise ValueError(f'{qid}: MCQ key/distractors are not four distinct answers')
    return make_mcq(qid, topic, prompt, answer, wrong, concept, steps,
                    shortcut, trap, slot=slot_for(slot))


def _sa(qid, topic, prompt, answer, concept, steps, shortcut, trap):
    answer = str(answer)
    if not answer.isdigit():
        raise ValueError(f'{qid}: Indore-style typed key must be a non-negative integer')
    return make_sa(qid, topic, prompt, answer, concept, steps, shortcut, trap)


def _factor_text(factors):
    return ' × '.join(f'{p}^{e}' for p, e in factors)


def _divisors_from_exp(exps):
    return math.prod(e + 1 for e in exps)


def _factors(version, prefix, topic):
    # Each stem makes a candidate identify the constrained exponent choices;
    # distractors capture total-divisor, floor and missing-prime slips.
    if version == 2:
        exps=(6,4,2); exps_req=(7,4,3); required=(3,2,1)
        cube=(8,5,2); two=(4,3,2); odd=(5,4,1); fourth=(9,7,4)
        sa_odd=(6,3,2); sa_sum=(4,2); sa_mix=(8,5,3,4,2)
    else:
        exps=(5,6,4); exps_req=(7,4,1,3); required=(2,1,0,2)
        cube=(6,8,2); two=(5,4,3); odd=(3,6,2); fourth=(8,5,3)
        sa_odd=(7,4,2); sa_sum=(3,3); sa_mix=(7,6,2,2,2)
    out=[]; i=0
    def m(prompt, ans, wrong, concept, steps, shortcut, trap):
        nonlocal i
        out.append(_mcq(f'{prefix}-q{i+1:02d}',topic,prompt,ans,wrong,concept,steps,shortcut,trap,i)); i+=1
    def s(prompt, ans, concept, steps, shortcut, trap):
        nonlocal i
        out.append(_sa(f'{prefix}-q{i+1:02d}',topic,prompt,ans,concept,steps,shortcut,trap)); i+=1
    square=math.prod(e//2+1 for e in exps)
    m(f'How many positive divisors of N = {_factor_text(list(zip((2,3,5),exps)))} are perfect squares?', square,
      [math.prod(e+1 for e in exps),square*2,square//2],
      'A square divisor can use only even exponents of each prime.',
      f'The exponent choices are 0,2,… for each prime, giving {" × ".join(str(e//2+1) for e in exps)} = {square}.',
      'Replace each exponent e by floor(e/2)+1, then multiply.',
      'The total divisor count permits odd exponents; choosing half the divisors is not generally valid.')
    div_count=math.prod(e-r+1 for e,r in zip(exps_req,required))
    m(f'How many divisors of N = {_factor_text(list(zip((2,3,5,7),exps_req)))} are divisible by D = {_factor_text(list(zip((2,3,5,7),required)))}?',div_count,
      [div_count-9,math.prod(e+1 for e in exps_req),div_count+15],
      'Divisibility by D imposes a lower bound on each prime exponent.',
      f'The allowed exponent counts are {" × ".join(str(e-r+1) for e,r in zip(exps_req,required))}; their product is {div_count}.',
      'For each prime use e−r+1 choices, not e+1.',
      'Counting every divisor ignores D; multiplying only the required exponents counts one divisor, not all of them.')
    cubes=math.prod(e//3+1 for e in cube)
    m(f'How many cube divisors does N = {_factor_text(list(zip((2,3,7),cube)))} have?',cubes,
      [math.prod(e+1 for e in cube),cubes*2,cubes+3],
      'A cube divisor uses exponents divisible by three.',
      f'The exponent choices are {" × ".join(str(e//3+1) for e in cube)}, so there are {cubes}.',
      'Use floor(e/3)+1 independently for each prime.',
      'This counts all divisors or square divisors instead of cube divisors.')
    exactly2=two[0]*two[1]+two[0]*two[2]+two[1]*two[2]
    m(f'For N = {_factor_text(list(zip((2,3,5),two)))}, how many divisors have exactly two distinct prime factors?',exactly2,
      [exactly2+3,_divisors_from_exp(two),two[0]+two[1]+two[2]],
      'Choose which two primes occur, then choose a positive exponent for each.',
      f'The three choices of prime pair contribute {two[0]}×{two[1]}, {two[0]}×{two[2]}, and {two[1]}×{two[2]}; total {exactly2}.',
      'Sum eᵢeⱼ over prime pairs; exponent zero is excluded for the unused prime.',
      'The full divisor count includes one-prime and three-prime divisors too.')
    odd_div=(odd[1]+1)*(odd[2]+1)
    m(f'How many odd divisors does N = {_factor_text(list(zip((2,3,5),odd)))} have?',odd_div,
      [math.prod(e+1 for e in odd),odd_div*2,odd_div-1],
      'An odd divisor must use exponent zero on every factor of 2.',
      f'Fix the 2-exponent at zero; the remaining choices are {(odd[1]+1)}×{(odd[2]+1)} = {odd_div}.',
      'Delete the power of 2, then count divisors of the odd part.',
      'The total number of divisors includes even divisors.')
    fourths=math.prod(e//4+1 for e in fourth)
    m(f'How many divisors of N = {_factor_text(list(zip((2,3,5),fourth)))} are perfect fourth powers?',fourths,
      [math.prod(e+1 for e in fourth),fourths+6,max(1,fourths//2)],
      'A fourth-power divisor uses only exponents 0, 4, 8, … .',
      f'The choices are {" × ".join(str(e//4+1) for e in fourth)} = {fourths}.',
      'Use floor(e/4)+1 for each prime exponent.',
      'The condition is stricter than being a square; halving the square-divisor count need not work.')
    odd2=(sa_odd[0]+1)//2
    s(f'How many divisors of {_factor_text(list(zip((2,3,5),sa_odd)))} have an odd exponent of 2?',
      odd2*(sa_odd[1]+1)*(sa_odd[2]+1),
      'Count the odd exponent choices for 2, then multiply by the unrestricted choices for the other primes.',
      f'For 2^{sa_odd[0]}, the odd exponents are 1,3,…, giving {odd2} choices. The other factors contribute {sa_odd[1]+1}×{sa_odd[2]+1}; total {odd2*(sa_odd[1]+1)*(sa_odd[2]+1)}.',
      'Split the exponent choices into odd and even before multiplying.',
      'Using half of (e+1) without checking parity fails when e+1 is odd.')
    sigma=(2**(sa_sum[0]+1)-1)*(3**(sa_sum[1]+1)-1)//2
    s(f'Find the sum of all positive divisors of 2^{sa_sum[0]} × 3^{sa_sum[1]}.',sigma,
      'The divisor-sum function is multiplicative across distinct primes.',
      f'(1+2+…+2^{sa_sum[0]})×(1+3+…+3^{sa_sum[1]}) = (2^{sa_sum[0]+1}−1)×((3^{sa_sum[1]+1}−1)/2) = {sigma}.',
      'Use the geometric-series factor for each prime.',
      'The number of divisors is not their sum.')
    a,b,c,ra,rb=sa_mix
    # Count square divisors divisible by 2^ra*3^rb; the exponent must be even.
    choices_a=max(0,a//2-ra//2+1) if ra%2==0 else max(0,(a-(ra+1))//2+1)
    choices_b=max(0,b//2-rb//2+1) if rb%2==0 else max(0,(b-(rb+1))//2+1)
    choices_c=c//2+1
    count=choices_a*choices_b*choices_c
    s(f'How many perfect-square divisors of 2^{a} × 3^{b} × 5^{c} are divisible by 2^{ra} × 3^{rb}?',count,
      'A qualifying divisor must satisfy both the lower bounds and the even-exponent rule.',
      f'Even exponents meeting the 2-bound: {choices_a}; meeting the 3-bound: {choices_b}; for 5: {choices_c}. Product = {count}.',
      'List the allowed even exponents, not all exponents above the threshold.',
      'A lower bound alone is not enough: odd exponents do not make square divisors.')
    return out


def _remainders(version,prefix,topic):
    out=[]; i=0
    def m(prompt,ans,wrong,concept,steps,shortcut,trap):
        nonlocal i
        out.append(_mcq(f'{prefix}-q{i+1:02d}',topic,prompt,ans,wrong,concept,steps,shortcut,trap,i)); i+=1
    def s(prompt,ans,concept,steps,shortcut,trap):
        nonlocal i
        out.append(_sa(f'{prefix}-q{i+1:02d}',topic,prompt,ans,concept,steps,shortcut,trap)); i+=1
    if version==2:
        a,e,mod=5,2026,13; a1,e1,a2,e2,mod2=4,53,7,53,9
        crt=(3,4,5,7); xrem,polycoef,mod3=5,4,9; powpair=(13,100,3,100,100)
        last=(7,15,17); sa1=(7,81,11); sa_crt=(3,8,4,5); sa_poly=(2025,2025,7)
    else:
        a,e,mod=3,101,17; a1,e1,a2,e2,mod2=5,44,2,44,13
        crt=(9,5,7,3); xrem,polycoef,mod3=7,3,10; powpair=(11,75,4,75,100)
        last=(16,16,19); sa1=(2,100,7); sa_crt=(3,4,5,7); sa_poly=(3,2026,13)
    ans=pow(a,e,mod)
    m(f'What is the remainder when {a}^{e} is divided by {mod}?',ans,[(ans+1)%mod,(ans+mod-1)%mod,(ans+4)%mod],
      'Powers modulo m repeat in a cycle; reduce the exponent before evaluating.',
      f'The cycle of {a} modulo {mod} has length {next((k for k in range(1,mod*2) if pow(a,k,mod)==1),1)}; reducing the exponent gives remainder {ans}.',
      'Find the cycle length, then compute a small power.',
      'Reducing the base but not the exponent leaves the hard part untouched.')
    ans2=(pow(a1,e1,mod2)+pow(a2,e2,mod2))%mod2
    m(f'Find the remainder of {a1}^{e1} + {a2}^{e2} when divided by {mod2}.',ans2,
      [(ans2+1)%mod2,(ans2+3)%mod2,(ans2+mod2-1)%mod2],
      'Reduce each power separately, then add the residues.',
      f'{a1}^{e1} ≡ {pow(a1,e1,mod2)} and {a2}^{e2} ≡ {pow(a2,e2,mod2)} (mod {mod2}); their sum reduces to {ans2}.',
      'Work modulo the divisor throughout.',
      'Adding exponents or bases is not a valid shortcut for a sum of powers.')
    r1,m1,r2,m2=crt
    r1, r2 = r1 % m1, r2 % m2
    crt_ans=next(n for n in range(1,m1*m2+1) if n%m1==r1 and n%m2==r2)
    m(f'What is the least positive n such that n ≡ {r1} (mod {m1}) and n ≡ {r2} (mod {m2})?',crt_ans,
      [crt_ans+m1*m2,crt_ans-m1 if crt_ans>m1 else crt_ans+1,(r1+r2)],
      'A remainder pair identifies one residue class modulo the LCM when the moduli are coprime.',
      f'Checking the {m1}-sequence {r1}, {r1+m1}, … gives {crt_ans} as the first value with remainder {r2} modulo {m2}.',
      'Generate one short residue sequence and stop at the first match.',
      'A value satisfying only the first congruence is not yet a solution.')
    ans3=(xrem*xrem+polycoef*xrem)%mod3
    m(f'If x leaves remainder {xrem} on division by {mod3}, what remainder does x² + {polycoef}x leave?',ans3,
      [(ans3+1)%mod3,(xrem+polycoef)%mod3,(ans3+mod3-1)%mod3],
      'A polynomial modulo m depends only on the residue of its input.',
      f'Substitute x ≡ {xrem}: {xrem}² + {polycoef}×{xrem} = {xrem*xrem+polycoef*xrem}, which is {ans3} modulo {mod3}.',
      'Substitute the given residue before expanding.',
      'Reducing each term separately is safe; replacing x² by x is not.')
    p,q,r,s_,m5=powpair
    ans4=(pow(p,q,m5)-pow(r,s_,m5))%m5
    m(f'What are the last two digits of {p}^{q} − {r}^{s_}?',f'{ans4:02d}',
      [f'{(ans4+1)%m5:02d}',f'{(ans4+10)%m5:02d}',f'{(ans4+m5-1)%m5:02d}'],
      'Last two digits are a remainder modulo 100; reduce the powers before subtracting.',
      f'Modulo 100, the two powers are {pow(p,q,m5)} and {pow(r,s_,m5)}; their difference is {ans4} (mod 100).',
      'Use the cycle modulo 4 and 25, or compute residues directly, then combine.',
      'Subtracting the unreduced powers is unnecessary and risks losing the last digits.')
    p,e,m6=last
    ans5=math.factorial(p)%m6
    m(f'What is the remainder when {p}! is divided by {m6}?',ans5,
      [(ans5+1)%m6,(ans5+2)%m6,(ans5+m6-1)%m6],
      'Factorial residues can be simplified by pairing factors or using a complete residue system.',
      f'Multiplying 1 through {p} and reducing modulo {m6} at each step gives {ans5}.',
      'Reduce after every multiplication; values stay small.',
      'Wilson’s theorem applies directly only when the factorial is (p−1)! for prime p.')
    p,e,m7=sa1
    ans6=pow(p,e,m7)
    s(f'Find the remainder when {p}^{e} is divided by {m7}.',ans6,
      'Use the period of the powers modulo the divisor.',
      f'The powers repeat with period {next((k for k in range(1,m7*2) if pow(p,k,m7)==1),m7)}; reducing the exponent gives {ans6}.',
      'Reduce the exponent modulo the cycle length first.',
      'A large exponent does not require a large calculation.')
    r1,m1,r2,m2=sa_crt
    r1, r2 = r1 % m1, r2 % m2
    ans7=next(n for n in range(1,m1*m2+1) if n%m1==r1 and n%m2==r2)
    s(f'Find the least positive n such that n ≡ {r1} (mod {m1}) and n ≡ {r2} (mod {m2}).',ans7,
      'The least positive solution is found by intersecting the two residue progressions.',
      f'The values congruent to {r1} modulo {m1} are checked until one is {r2} modulo {m2}; the first is {ans7}.',
      'Start at the smaller remainder and step by its modulus.',
      'Do not report a later solution before checking the first residue class.')
    b,ee,mm=sa_poly
    ans8=pow(b,ee,mm)
    s(f'Find the remainder when {b}^{ee} is divided by {mm}.',ans8,
      'Reduce the base and exponent using a modular cycle.',
      f'{b} ≡ {b%mm} (mod {mm}); repeated multiplication gives {b}^{ee} ≡ {ans8} (mod {mm}).',
      'Track residues rather than expanding the power.',
      'A cycle may start after the first multiplication when base and modulus are not coprime.')
    return out


def _lcm_hcf(version,prefix,topic):
    out=[]; i=0
    def m(prompt,ans,wrong,concept,steps,shortcut,trap):
        nonlocal i
        out.append(_mcq(f'{prefix}-q{i+1:02d}',topic,prompt,ans,wrong,concept,steps,shortcut,trap,i)); i+=1
    def s(prompt,ans,concept,steps,shortcut,trap):
        nonlocal i
        out.append(_sa(f'{prefix}-q{i+1:02d}',topic,prompt,ans,concept,steps,shortcut,trap)); i+=1
    if version==2:
        vals=(18,24,40); cap=500; a,b=12,18; h,l,known=12,420,60
        pair_sum=20; r1,m1,r2,m2=5,8,9,12; interval=600; nums=(6,10,15)
        h2,l2,k2=18,630,90; h3,sum3=8,120; crt=(2,5,5,7)
    else:
        vals=(16,30,42); cap=1000; a,b=14,21; h,l,known=15,900,75
        pair_sum=24; r1,m1,r2,m2=7,9,3,10; interval=1800; nums=(8,12,18)
        h2,l2,k2=24,840,120; h3,sum3=10,210; crt=(3,8,7,11)
    L=math.lcm(*vals)
    m(f'Three recurring events repeat every {vals[0]}, {vals[1]} and {vals[2]} minutes. If they coincide now, after how many minutes will they next coincide?',L,
      [math.prod(vals),math.lcm(vals[0],vals[1]),L*2],
      'An LCM keeps the largest exponent of each prime appearing in any input.',
      f'Prime-factor maxima give LCM = {L}.',
      'Factor once and take prime-wise maxima.',
      'Multiplying all three numbers double-counts common prime factors.')
    l1=math.lcm(a,b); only=cap//a+cap//b-2*(cap//l1)
    m(f'Among records numbered 1 through {cap}, a flag is triggered at multiples of {a} and a second flag at multiples of {b}. How many records trigger exactly one flag?',only,
      [cap//a+cap//b-(cap//l1),cap//a+cap//b,cap//l1],
      'Exactly one is the sum of the two multiples counts minus twice the common multiples.',
      f'There are {cap//a} multiples of {a}, {cap//b} of {b}, and {cap//l1} of both. Thus {cap//a}+{cap//b}−2×{cap//l1}={only}.',
      'Subtract the overlap from each set once.',
      'Subtracting the overlap only once counts common multiples as belonging to exactly one set.')
    other=h*l//known
    m(f'Two positive integers have HCF {h} and LCM {l}. One is {known}; find the other.',other,
      [h+l-known,known*h,other+h],
      'For two integers, product = HCF × LCM.',
      f'Their product is {h}×{l}={h*l}; divide by {known} to get {other}.',
      'Use the product identity, then verify the HCF.',
      'The identity uses the product of both integers, not their sum.')
    pair_count=sum(1 for x in range(1,pair_sum//2+1) if math.gcd(x,pair_sum-x)==1)
    m(f'How many unordered positive coprime pairs (x,y), x<y, satisfy x+y={pair_sum}?',pair_count,
      [pair_count*2,pair_sum//2,pair_count+2],
      'With a fixed sum S, gcd(x,S−x)=gcd(x,S); count coprime x only once per unordered pair.',
      f'Checking x=1,…,{pair_sum//2} and keeping gcd(x,{pair_sum})=1 gives {pair_count} pairs.',
      'Use the gcd identity and stop at half the sum.',
      'Counting both (x,y) and (y,x) doubles an unordered answer.')
    r1, r2 = r1 % m1, r2 % m2
    crt_ans=next(n for n in range(1,math.lcm(m1,m2)+1) if n%m1==r1 and n%m2==r2)
    m(f'Find the least positive n with n ≡ {r1} (mod {m1}) and n ≡ {r2} (mod {m2}).',crt_ans,
      [crt_ans+math.lcm(m1,m2),crt_ans-1,crt_ans+2],
      'Remainder constraints define intersecting arithmetic progressions.',
      f'Stepping by {m1} from {r1} reaches {crt_ans}, which leaves remainder {r2} modulo {m2}.',
      'Check one progression against the second condition.',
      'The first matching value, not any later period-equivalent value, is requested.')
    common=math.lcm(*nums); mc=interval//common
    m(f'How many positive integers at most {interval} are divisible by all of {nums[0]}, {nums[1]} and {nums[2]}?',mc,
      [interval//math.gcd(*nums),interval//nums[0],mc+1],
      'A number divisible by every listed integer is a multiple of their LCM.',
      f'LCM({nums[0]}, {nums[1]}, {nums[2]})={common}; floor({interval}/{common})={mc}.',
      'Find the LCM, then divide the endpoint by it.',
      'Using the HCF or only one divisor counts numbers that fail at least one condition.')
    s(f'If HCF(a,b)={h2}, LCM(a,b)={l2}, and a={k2}, find b.',h2*l2//k2,
      'For two numbers, ab = HCF(a,b)·LCM(a,b).',
      f'b=({h2}×{l2})/{k2}={h2*l2//k2}.',
      'Divide HCF×LCM by the known number.',
      'A candidate should also be a multiple of the HCF.')
    pair_norm=sum(1 for x in range(1,sum3//(2*h3)+1) if math.gcd(x,sum3//h3-x)==1)
    s(f'How many unordered pairs of positive integers have HCF {h3}, sum {sum3}, and first number smaller than the second?',pair_norm,
      f'Write the numbers as {h3}x and {h3}y with gcd(x,y)=1.',
      f'x+y={sum3//h3}; checking x<{sum3//(2*h3)} gives {pair_norm} coprime pairs.',
      'Divide the sum by the HCF before counting coprime pairs.',
      'A pair of scaled numbers with a common factor would make the HCF larger than stated.')
    r1,m1,r2,m2=crt
    r1, r2 = r1 % m1, r2 % m2
    sa_crt=next(n for n in range(1,math.lcm(m1,m2)+1) if n%m1==r1 and n%m2==r2)
    s(f'Find the least positive integer that leaves remainder {r1} on division by {m1} and {r2} on division by {m2}.',sa_crt,
      'This is a simultaneous-remainder problem.',
      f'The first term of the {m1}-remainder progression that meets the modulo-{m2} condition is {sa_crt}.',
      'Step through one progression by its modulus.',
      'Check both remainders in the proposed answer.')
    return out


def _digits(version,prefix,topic):
    out=[]; i=0
    def m(prompt,ans,wrong,concept,steps,shortcut,trap):
        nonlocal i
        out.append(_mcq(f'{prefix}-q{i+1:02d}',topic,prompt,ans,wrong,concept,steps,shortcut,trap,i)); i+=1
    def s(prompt,ans,concept,steps,shortcut,trap):
        nonlocal i
        out.append(_sa(f'{prefix}-q{i+1:02d}',topic,prompt,ans,concept,steps,shortcut,trap)); i+=1
    if version==2:
        base_digits,base=(2,3,1),4
        pool=[0,1,2,4,6]
        parity_digits=list(range(5))
        leading,tail=(4,7),(0,2,4,6,8)
        threshold,digit_pool=30000,(0,1,2,3,4)
        repeat_digits=(1,2,3,4,5)
        small_pool,small_limit=(0,1,2,3,4),5000
        div5_pool=range(7)
    else:
        base_digits,base=(4,2,1),5
        pool=[0,1,2,4,6,8]
        parity_digits=list(range(1,7))
        leading,tail=(3,8),(0,2,4,6,8)
        threshold,digit_pool=40000,(0,1,2,3,4,5)
        repeat_digits=(1,2,3,4,6)
        small_pool,small_limit=(0,1,2,3,4,5),6000
        div5_pool=range(8)
    decimal_value=sum(d*base**(len(base_digits)-j-1) for j,d in enumerate(base_digits))
    m(f'Convert ({",".join(map(str,base_digits))}) base {base} to base 10.',decimal_value,
      [decimal_value+base,decimal_value-1,decimal_value+2*base],
      'Each digit is weighted by its positional power of the base.',
      f'{base_digits[0]}×{base}² + {base_digits[1]}×{base} + {base_digits[2]} = {decimal_value}.',
      'Expand using place values base², base, and 1.',
      'The final digit contributes its face value, not face value times the base.')
    # No digit 5 is present, so a base-10 multiple of 5 must end in zero.
    count_end0=sum(1 for ds in itertools.permutations(pool,4)
                   if ds[0]!=0 and ds[-1]==0)
    m(f'How many 4-digit numbers without repeated digits can be formed from {pool} and be divisible by 5?',count_end0,
      [sum(1 for ds in itertools.permutations(pool,4) if ds[0]!=0),count_end0+6,count_end0//2],
      'A multiple of 5 ends in 0 or 5; only 0 is available in this digit pool.',
      f'Fix 0 in the units place, exclude it from the leading place, and arrange the remaining two places: {count_end0} numbers.',
      'Fix the final digit before counting the leading and middle positions.',
      'A digit absent from the set cannot be used as a possible ending digit.')
    parity_pool=parity_digits
    lead=[d for d in parity_pool if d!=0]
    count_even=sum(1 for a in lead for b in parity_pool for c in parity_pool if (a+b+c)%2==0)
    leading_rule=('zero is excluded only from the hundreds place.' if 0 in parity_pool else
                  'all allowed digits are nonzero, so each position has the same digit choices.')
    m(f'How many 3-digit numbers can be made with repetition from {min(parity_pool)} through {max(parity_pool)} whose digit sum is even?',count_even,
      [count_even+2,count_even+5,count_even-2],
      'The parity of a digit sum is determined by the number of odd digits.',
      f'Count allowed leading digits separately from the unrestricted last two places; the total is {count_even}.',
      f'Split each position into even and odd choices; {leading_rule}',
      'Exactly half of all strings need not qualify when the leading-digit choices are restricted.')
    a0,b0=leading
    pairs=[(a,b) for a in range(10) for b in tail if (a0+a+b0+b)%9==0]
    m(f'For how many digit pairs (a,b) does the four-digit number {a0}a{b0}b have even b and be divisible by 9?',len(pairs),
      [len(pairs)+1,len(pairs)+3,10-len(pairs)],
      'Divisibility by 9 depends on the sum of the digits.',
      f'Require a+b ≡ {(-a0-b0)%9} (mod 9), with b in {tail}; the qualifying pairs are {pairs}, giving {len(pairs)}.',
      'Apply the digit-sum congruence first, then filter the allowed even final digits.',
      'A single valid a for each b is not necessarily the only one because the congruence is modulo 9.')
    numbers=[n for n in itertools.permutations(digit_pool,5)
             if n[0]!=0 and sum(d*10**(4-j) for j,d in enumerate(n))>threshold]
    greater=len(numbers)
    m(f'How many 5-digit numbers greater than {threshold:,} can be formed by using each digit in {digit_pool} exactly once?',greater,
      [math.factorial(5),greater+24,greater-24],
      'The first digit controls the threshold, after which remaining digits are permuted without restriction.',
      f'Enumerating allowable leading digits above the threshold and arranging the remaining four distinct digits gives {greater}.',
      'Choose the leading digit first; then use 4! arrangements for each eligible choice.',
      'The boundary leading digit may require a closer comparison, depending on the remaining digits.')
    rep=repeat_digits
    repeat_count=sum(1 for seq in itertools.product(rep,repeat=4)
                     if len([d for d in rep if seq.count(d)==2])==1 and
                     sorted(seq.count(d) for d in set(seq))==[1,1,2])
    m(f'How many 4-digit strings from {list(rep)} have exactly one pair of equal digits and two other distinct digits?',repeat_count,
      [repeat_count+10,repeat_count//2,math.perm(len(rep),4)],
      'Choose the repeated digit and its positions, then choose and order two distinct other digits.',
      f'The repeated pair has {len(rep)} choices and C(4,2) position choices; the two other digits are ordered. Total {repeat_count}.',
      'Position order matters for the two singleton digits.',
      'Do not count patterns with a triple or two separate pairs.')
    small_numbers=sum(1 for seq in itertools.permutations(small_pool,4)
                      if seq[0]!=0 and sum(d*10**(3-j) for j,d in enumerate(seq))<small_limit)
    s(f'How many 4-digit numbers below {small_limit:,} can be formed from {list(small_pool)} without repetition?',small_numbers,
      'The leading digit must be nonzero and small enough to stay below the threshold.',
      f'Choose each valid leading digit, then permute three of the remaining digits; the total is {small_numbers}.',
      'Separate choices by the thousands digit when the threshold cuts through the available range.',
      'Zero cannot lead, and the strict “below” condition excludes the threshold itself.')
    sa_digits=(3,1,4) if version==2 else (2,3,4)
    sa_base=5
    sa_value=sum(d*sa_base**(2-j) for j,d in enumerate(sa_digits))
    s(f'Convert ({",".join(map(str,sa_digits))}) base {sa_base} to base 10.',sa_value,
      'Expand each digit against base², base, and units.',
      f'{sa_digits[0]}×{sa_base}² + {sa_digits[1]}×{sa_base} + {sa_digits[2]} = {sa_value}.',
      'Write place values before substituting the digits.',
      'The least-significant digit is multiplied by 1.')
    div5_count=sum(1 for a in range(1,max(div5_pool)+1)
                   for b in div5_pool for c in (0,5) if len({a,b,c})==3)
    s(f'How many 3-digit numbers with distinct digits from 0 through {max(div5_pool)} are divisible by 5?',div5_count,
      'The final digit must be 0 or 5; each choice changes the available leading and middle digits.',
      f'Splitting by final digit and enforcing distinctness gives {div5_count} numbers.',
      'Count endings 0 and 5 separately to avoid reusing either in the other positions.',
      'A valid hundreds digit cannot be zero or equal to the final digit.')
    return out


def _sets(version,prefix,topic):
    out=[]; i=0
    def m(prompt,ans,wrong,concept,steps,shortcut,trap):
        nonlocal i
        out.append(_mcq(f'{prefix}-q{i+1:02d}',topic,prompt,ans,wrong,concept,steps,shortcut,trap,i)); i+=1
    def s(prompt,ans,concept,steps,shortcut,trap):
        nonlocal i
        out.append(_sa(f'{prefix}-q{i+1:02d}',topic,prompt,ans,concept,steps,shortcut,trap)); i+=1
    if version==2:
        A,B,I,C,D,E,AB,AC,BC,T,N=(84,73,31,45,39,28,18,14,12,6,250)
        two=(120,95,38,24,9,7,5)
        vals=(16,12,5,2,25)
        cond=(250,120,95,38)
    else:
        A,B,I,C,D,E,AB,AC,BC,T,N=(96,78,34,52,44,31,20,16,13,7,300)
        two=(140,110,46,30,11,8,6)
        vals=(21,17,8,2,32)
        cond=(300,140,110,46)
    exactly_one=A+B-2*I
    m(f'In a survey, {A} people like tea, {B} like coffee and {I} like both. How many like exactly one?',exactly_one,
      [A+B-I,A+B,exactly_one+I],
      'Exactly one excludes the intersection from each set.',
      f'Tea only={A}−{I}; coffee only={B}−{I}; total={exactly_one}.',
      'Add the two “only” regions directly.',
      'The union includes the overlap once; exactly one includes it zero times.')
    union=A+B+C-AB-AC-BC+T
    m(f'Of {N} people, {A} use app A, {B} app B and {C} app C; pairwise overlaps are {AB}, {AC}, {BC}, and {T} use all three. How many use at least one?',union,
      [A+B+C-AB-AC-BC, A+B+C, union-T],
      'Three-set inclusion–exclusion adds singles, subtracts pairwise overlaps, then restores the triple.',
      f'{A}+{B}+{C}−{AB}−{AC}−{BC}+{T}={union}.',
      'Write the inclusion–exclusion signs before substituting numbers.',
      'The all-three group was subtracted three times, so it must be added back once.')
    exactly_two=AB+AC+BC-3*T
    m(f'In a survey with pairwise overlaps {AB}, {AC}, {BC} and {T} people in all three groups, how many use exactly two of the three apps?',exactly_two,
      [AB+AC+BC-T,AB+AC+BC-2*T,exactly_two+T],
      'Each pairwise overlap includes the people in all three sets.',
      f'The pairwise total is {AB+AC+BC}; each all-three person appears three times, so subtract 3×{T}. Answer {exactly_two}.',
      'Pairwise sum minus three times the triple gives exactly two.',
      'Subtracting the triple only once leaves each triple-user counted twice.')
    neither=N-union
    m(f'How many of the {N} people use none of the three apps?',neither,
      [union,N-(A+B+C),neither+T],
      'The complement of the union is the “none” region.',
      f'At least one is {union}, so none={N}−{union}={neither}.',
      'Compute the union first, then subtract from the total.',
      'The three single-set totals overlap and cannot be subtracted directly.')
    x=vals
    # two-set conditional: total A, total B, both, none (numbers all valid).
    a,b,both,none=x[:4]; total=x[4]
    union2=a+b-both
    exactly_one2=a+b-2*both
    m(f'Among {total} applicants, {a} chose QA, {b} chose VA, {both} chose both, and {none} chose neither. How many chose exactly one?',exactly_one2,
      [union2, a+b, exactly_one2+both],
      'Exactly one is the union without its overlap.',
      f'{a}−{both} chose only QA and {b}−{both} only VA; the total is {exactly_one2}.',
      'Subtract the shared group twice from the sum of the two totals.',
      'The “neither” count is a consistency check, not part of the exactly-one calculation.')
    # Multiplicity condition: of 1..n, count divisible by either of two coprime numbers but not both.
    n,xdiv,ydiv=cond[:3]; l=math.lcm(xdiv,ydiv)
    val=n//xdiv+n//ydiv-2*(n//l)
    m(f'Among labels 1 through {n}, one scanner detects multiples of {xdiv} and another detects multiples of {ydiv}. How many labels are detected by exactly one scanner?',val,
      [n//xdiv+n//ydiv-n//l,n//xdiv+n//ydiv,val+2],
      'Treat the multiples as two sets; their intersection consists of multiples of the LCM.',
      f'Counts are {n//xdiv} and {n//ydiv}; common multiples are {n//l}. Exactly one={n//xdiv}+{n//ydiv}−2×{n//l}={val}.',
      'For “exactly one,” subtract the intersection once from each count.',
      'The common multiples are those divisible by both, not the smaller divisor.')
    s(f'In a group of {N} students, {A} study economics, {B} statistics, {C} finance; pairwise overlaps are {AB}, {AC}, {BC}, and {T} study all three. How many study none?',N-union,
      'Use three-set inclusion–exclusion, then take the complement.',
      f'The union is {union}; {N}−{union}={N-union}.',
      'Find “at least one” before “none.”',
      'Adding the three totals counts overlaps multiple times.')
    # Exactly one of three; singles and pairwise intersections as above.
    only_one=A+B+C-2*(AB+AC+BC)+3*T
    s(f'In a survey with set sizes {A}, {B}, {C}, pairwise overlaps {AB}, {AC}, {BC}, and {T} in all three, how many use exactly one app?',only_one,
      'Subtract pairwise overlap twice and restore the triple three times.',
      f'Exactly one = singles − 2×(pairwise total) + 3×(triple) = {A+B+C}−2×{AB+AC+BC}+3×{T}={only_one}.',
      'Apply the region formula, not just the union formula.',
      'The all-three region must be added back three times after the pairwise subtraction.')
    # Set of choices with conditions: a known population; count intersection complement.
    total,aa,bb,ii=cond
    s(f'In a group of {total} candidates, {aa} take Quant, {bb} take Verbal and {ii} take both. How many take neither?',total-(aa+bb-ii),
      'For two sets, union = |A|+|B|−|A∩B|.',
      f'Union={aa}+{bb}−{ii}={aa+bb-ii}; neither={total}−{aa+bb-ii}={total-(aa+bb-ii)}.',
      'Subtract the overlap once, then complement.',
      'Subtracting the overlap twice gives exactly-one, not the union.')
    return out


def _primes(version,prefix,topic):
    out=[]; i=0
    def m(prompt,ans,wrong,concept,steps,shortcut,trap):
        nonlocal i
        out.append(_mcq(f'{prefix}-q{i+1:02d}',topic,prompt,ans,wrong,concept,steps,shortcut,trap,i)); i+=1
    def s(prompt,ans,concept,steps,shortcut,trap):
        nonlocal i
        out.append(_sa(f'{prefix}-q{i+1:02d}',topic,prompt,ans,concept,steps,shortcut,trap)); i+=1
    if version==2:
        div=(168,1134); prime=3; fact=100; interval=(40,80); n_exp=75
        equation=(180,2,3,7); distinct=(2,3,5,7)
    else:
        div=(360,2100); prime=5; fact=125; interval=(60,100); n_exp=90
        equation=(360,2,3,5); distinct=(2,3,5,11)
    # CAT-inspired: least exponent needed to make a composite divide a power.
    target,base=div
    tf={p:0 for p in (2,3,5,7,11,13)}
    bf={p:0 for p in tf}
    for p in list(tf):
        while target%p==0: tf[p]+=1; target//=p
        while base%p==0: bf[p]+=1; base//=p
    if target != 1 or base != 1 or any(e and not bf[p] for p,e in tf.items()):
        raise ValueError(f'{prefix}: unsupported prime factor in exponent-divisibility item')
    need=max((math.ceil(e/bf[p]) if e else 0) for p,e in tf.items())
    m(f'What is the least positive n such that {div[0]} divides {div[1]}^n?',need,
      [need-1,need+1,need*2],
      'For each prime, the exponent in the base power must reach the exponent required by the target.',
      f'Prime-exponent thresholds are checked separately; the tightest requires n={need}.',
      'Factor the divisor and the base; take the maximum required exponent ratio.',
      'The largest prime is not necessarily the limiting one; compare exponents prime by prime.')
    # Exponent in a factorial quotient (binomial coefficient), a classic CAT-style valuation.
    N=fact; k=fact//2; p=prime
    def vp(n,p):
        total=0
        while n:
            n//=p; total+=n
        return total
    val=vp(N,p)-vp(k,p)-vp(N-k,p)
    m(f'What is the exponent of {p} in the prime factorisation of C({N},{k})?',val,
      [vp(N,p),vp(k,p),val+1],
      'Legendre’s formula gives the valuation in each factorial; subtract the denominator valuations.',
      f'v_{p}({N}!)-v_{p}({k}!)-v_{p}({N-k}!)={vp(N,p)}−{vp(k,p)}−{vp(N-k,p)}={val}.',
      'Compute floor divisions by p, p², p³… for each factorial.',
      'The valuation of N! alone is not the exponent in the binomial coefficient.')
    lo,hi=interval
    primes=[n for n in range(lo,hi+1) if n>1 and all(n%d for d in range(2,math.isqrt(n)+1))]
    m(f'How many primes lie from {lo} through {hi}, inclusive?',len(primes),
      [len(primes)-1,len(primes)+2,len([n for n in range(lo,hi+1) if n%2])],
      'Check the interval endpoints and eliminate composites; 1 is not prime.',
      f'The primes in the interval are {primes}; there are {len(primes)}.',
      'Test odd candidates only after handling 2, then use small-prime divisibility.',
      'Counting odd numbers is only a first filter; several odd candidates are composite.')
    # Largest exponent of p dividing n!.
    power=1
    while power*p<=n_exp: power*=p
    v=vp(n_exp,p)
    m(f'What is the largest integer e such that {prime}^e divides {n_exp}!?',v,
      [n_exp//prime,v+1,v-1],
      'The exponent of p in n! is floor(n/p)+floor(n/p²)+… .',
      f'Adding the successive quotients for p={prime} gives {v}.',
      'Keep dividing the running power of p, not the factorial itself.',
      'floor(n/p) misses all additional factors supplied by multiples of p² and above.')
    # Number of prime-power divisors of a fixed integer (positive exponent on one prime only).
    facs=[]
    for valp in distinct:
        x=equation[0]; e=0
        while x%valp==0: e+=1; x//=valp
        if e: facs.append((valp,e))
    pp_div=sum(e for _,e in facs)
    m(f'How many divisors of {equation[0]} are prime powers greater than 1?',pp_div,
      [math.prod(e+1 for _,e in facs)-1,pp_div+len(facs),len(facs)],
      'A prime-power divisor chooses one prime and one positive exponent.',
      f'{equation[0]} has prime exponents {facs}; summing the positive exponent choices gives {pp_div}.',
      'Count p, p²,…,pᵉ for each prime separately.',
      'Including the divisor 1 or mixed-prime divisors changes the question.')
    # Number of ways exponents can be chosen so divisor has exactly 2 distinct primes.
    es=[e for _,e in facs]
    if len(es)<3: es += [2,1,1][:3-len(es)]
    exactly_two=es[0]*es[1]+es[0]*es[2]+es[1]*es[2]
    m(f'For N = 2^{es[0]}×3^{es[1]}×5^{es[2]}, how many divisors have exactly two distinct prime factors?',exactly_two,
      [math.prod(e+1 for e in es),exactly_two+3,es[0]+es[1]+es[2]],
      'Choose two primes to appear with positive exponent; the third exponent must be zero.',
      f'The three pair contributions are {es[0]}×{es[1]}, {es[0]}×{es[2]}, {es[1]}×{es[2]}; sum={exactly_two}.',
      'Use eᵢeⱼ for each pair of primes.',
      'The total divisor count includes divisors with one or three prime factors.')
    # Short-answer: valuation, interval primes, and prime divisors count.
    sa_v=vp(n_exp,p)
    s(f'Find the exponent of {prime} in {n_exp}!.',sa_v,
      'Use Legendre’s sum of successive quotients.',
      f'⌊{n_exp}/{prime}⌋ + ⌊{n_exp}/{prime**2}⌋ + … = {sa_v}.',
      'Stop when the power of p exceeds n.',
      'Do not stop after the first quotient.')
    lo2,hi2=lo+5,hi-5
    primes2=[n for n in range(lo2,hi2+1) if n>1 and all(n%d for d in range(2,math.isqrt(n)+1))]
    s(f'How many primes are there from {lo2} to {hi2}, inclusive?',len(primes2),
      'The interval is inclusive and 1 is not prime.',
      f'The primes are {primes2}; count={len(primes2)}.',
      'List candidates then remove multiples of primes up to the square root.',
      'An odd integer is not automatically prime.')
    N=equation[0]
    # Count distinct prime bases: the crisp typed response requested.
    div_count=len(facs)
    s(f'How many distinct prime divisors does {N} have?',div_count,
      'Distinct prime divisors count prime bases, not their exponents.',
      f'Its prime factorisation has {len(facs)} different prime bases: {facs}.',
      'Count distinct bases in the factorisation.',
      'The total exponent sum counts factors with multiplicity, not distinct primes.')
    return out


def _supplement(key, version, prefix, topic):
    """Add the second half of each 25-question paper from targeted families."""
    out=[]; qi=10
    def m(prompt,answer,wrong,concept,steps,shortcut,trap):
        nonlocal qi
        out.append(_mcq(f'{prefix}-q{qi:02d}',topic,prompt,answer,wrong,concept,steps,shortcut,trap,qi-10)); qi+=1
    def s(prompt,answer,concept,steps,shortcut,trap):
        out.append(_sa(f'{prefix}-q{24+sum(q["qtype"]=="sa" for q in out):02d}',topic,prompt,answer,concept,steps,shortcut,trap))
    v=version
    if key=='factors':
        p,q,r=(2,3,5)
        specs=[(5+v,3+v,2),(6,4+v,3)]
        for idx,(a,b,c) in enumerate(specs):
            N=p**a*q**b*r**c
            ans=(a+1)*(b+1)*(c+1)
            m(f'How many positive divisors does {p}^{a}×{q}^{b}×{r}^{c} have?',ans,[ans+2,ans-1,(a*b*c)],
              'For a prime factorisation, each divisor independently chooses an exponent from zero through the exponent in N.',
              f'The exponent-choice counts are {a+1}, {b+1} and {c+1}; multiply to get {ans}.',
              'Add one to every prime exponent and multiply.',
              'The exponent itself is not the number of choices; zero is also allowed.')
        for a,b,c in [(7,4,2+v),(8,5+v,3)]:
            ans=(a//2+1)*(b//2+1)*(c//2+1)
            m(f'How many square divisors does 2^{a}×3^{b}×5^{c} have?',ans,[ans+3,ans*2,ans-2],
              'A square divisor uses even exponents only.',
              f'Allowed exponent counts are {a//2+1}, {b//2+1}, {c//2+1}, giving {ans}.',
              'Use floor(e/2)+1 for each prime.',
              'The odd top exponent contributes one fewer choice than e+1.')
        for a,b,c,ra,rb,rc in [(7+v-2,5,4,3,2,1),(8,6+v-2,5,4,3,2)]:
            ans=(a-ra+1)*(b-rb+1)*(c-rc+1)
            m(f'How many divisors of 2^{a}×3^{b}×5^{c} are divisible by 2^{ra}×3^{rb}×5^{rc}?',ans,[ans+6,ans-3,(a+1)*(b+1)*(c+1)],
              'Divisibility imposes a minimum exponent for every prime in the required factor.',
              f'Exponent choices are {a-ra+1}, {b-rb+1}, {c-rc+1}; product={ans}.',
              'Count the exponents from each required minimum to the maximum, inclusive.',
              'Forgetting to include the minimum exponent loses one choice per prime.')
        for a,b,c in [(6+v-2,4,3),(8,3+v,5)]:
            ans=(b+1)*(c+1)
            m(f'How many odd divisors does 2^{a}×3^{b}×5^{c} have?',ans,[ans+a+1,ans//2,ans+1],
              'Odd divisors must use exponent zero on the factor of 2.',
              f'Only the 3- and 5-exponents vary: ({b}+1)({c}+1)={ans}.',
              'Ignore the power of 2, then count divisors of the odd part.',
              'The full divisor count includes even divisors.')
        for a,b in [(10+v-2,7),(11,8+v-2)]:
            ans=(a//3+1)*(b//3+1)
            m(f'How many cube divisors does 2^{a}×3^{b} have?',ans,[ans+2,(a+1)*(b+1),ans-1],
              'A cube divisor uses exponents divisible by three.',
              f'The choices are floor({a}/3)+1 and floor({b}/3)+1; product={ans}.',
              'Count multiples of three from zero up to each exponent.',
              'Use floor(e/3), not round(e/3).')
        for a,b in [(7+v-2,4),(8,5+v-2)]:
            ans=a*b
            m(f'For N=2^{a}×3^{b}, how many divisors have exactly two distinct prime factors?',ans,[ans+2,(a+1)*(b+1),a+b],
              'Such a divisor must use a positive exponent of both primes.',
              f'There are {a} positive choices for the power of 2 and {b} for the power of 3, giving {ans}.',
              'Exclude exponent zero for both prime factors.',
              'Including the divisor 1 or one-prime divisors changes the count.')
        for a,b in [(4+v-2,3),(5,2+v)]:
            ans=(2**(a+1)-1)*(3**(b+1)-1)//2
            m(f'Find the sum of all divisors of 2^{a}×3^{b}.',ans,[ans+6,ans//2,(a+1)*(b+1)],
              'The sum-of-divisors function factors into geometric series for distinct primes.',
              f'(1+2+…+2^{a})(1+3+…+3^{b})={ans}.',
              'Multiply the two geometric-series sums.',
              'The divisor count gives the number of terms, not the sum of their values.')
        s(f'How many square divisors of 2^{8+v}×3^{6}×5^{4} are divisible by 2^{4}×3^{2}?',
          ((8+v)//2-2+1)*(6//2-1+1)*(4//2+1),
          'Combine divisibility lower bounds with the even-exponent requirement.',
          'Allowed even exponents for 2 and 3 start at 4 and 2; the 5-exponent can be 0, 2 or 4.',
          'List only even exponents meeting each threshold.',
          'The lower bound does not make an odd exponent valid for a square.')
        s(f'How many divisors of 2^{7+v}×3^{5} have an odd exponent of 2?',
          ((7+v+1)//2)*6,
          'The exponent of 2 must be selected from the odd integers; the 3-exponent is unrestricted.',
          f'There are {(7+v+1)//2} odd exponents for 2 and 6 choices for 3, giving {((7+v+1)//2)*6}.',
          'Split 2-exponent choices into odd/even and multiply by the other divisor choices.',
          'Using half of e+1 without checking parity can be off by one.')
    elif key=='remainders':
        for a,e,m0 in [(2,100+v,13),(5,200+v,17)]:
            ans=pow(a,e,m0)
            m(f'What is the remainder when {a}^{e} is divided by {m0}?',ans,[(ans+1)%m0,(ans+3)%m0,(ans+m0-1)%m0],
              'Power residues repeat; reduce the exponent by the cycle length.',
              f'Reducing the exponent modulo the period of {a} (mod {m0}) gives remainder {ans}.',
              'Work modulo the divisor at every multiplication.',
              'Reducing the exponent by the wrong period changes the residue.')
        for a,e,b,f,m0 in [(3,40+v,7,30,100),(7,60,2,80+v,100)]:
            ans=(pow(a,e,m0)-pow(b,f,m0))%m0
            m(f'What are the last two digits of {a}^{e}−{b}^{f}?',f'{ans:02d}',[f'{(ans+1)%100:02d}',f'{(ans+10)%100:02d}',f'{(ans+99)%100:02d}'],
              'The last two digits are the residue modulo 100.',
              f'Reducing the powers modulo 100 gives a difference congruent to {ans} (mod 100).',
              'Find both residues before subtracting, then normalize to 0–99.',
              'The answer must be two digits, so a residue below 10 needs a leading zero.')
        for n,p0 in [(100+v,3),(120+v-2,5)]:
            ans=sum(n//(p0**k) for k in range(1,10) if p0**k<=n)
            m(f'What is the exponent of {p0} in {n}!?',ans,[n//p0,ans+1,ans-2],
              'Legendre’s formula sums floor(n/p), floor(n/p²), and so on.',
              f'The successive quotients for powers of {p0} sum to {ans}.',
              'Keep dividing by the prime and add every quotient.',
              'The first quotient alone misses factors contributed by higher powers.')
        for a,m1,r,b,m2,sr in [(4+v-2,7,1+v-2,5,9,2),(5,8,3,7,11,4+v-2)]:
            ans=next(n for n in range(1,math.lcm(m1,m2)+1) if n%m1==r and n%m2==sr)
            m(f'Find the least positive n with n≡{r} (mod {m1}) and n≡{sr} (mod {m2}).',ans,[ans+math.lcm(m1,m2),ans+1,ans+3],
              'Two remainder conditions define the intersection of arithmetic progressions.',
              f'The first value in the {r} modulo {m1} progression that also leaves {sr} modulo {m2} is {ans}.',
              'Step by one modulus and test the other condition.',
              'A solution to one congruence alone is insufficient.')
        for x,coef,mod0 in [(4+v-2,3,7),(5,2+v-2,9)]:
            ans=(x*x+coef*x)%mod0
            m(f'If x≡{x} (mod {mod0}), what is the remainder of x²+{coef}x on division by {mod0}?',ans,[(ans+1)%mod0,(ans+2)%mod0,(x+coef)%mod0],
              'A polynomial preserves congruence when the input is replaced by its residue.',
              f'Substitute x={x}: {x}²+{coef}×{x} is congruent to {ans} modulo {mod0}.',
              'Substitute the residue first, then reduce.',
              'The residue of x² is the square of the residue, not generally the residue itself.')
        n,r,mod0=(500,3,7) if v==2 else (600,5,11)
        ans=(n-r)//mod0+1
        m(f'How many integers from 1 through {n} leave remainder {r} when divided by {mod0}?',ans,[n//mod0,ans-1,ans+mod0],
          'Numbers with a fixed remainder form an arithmetic progression.',
          f'They are {r}, {r+mod0}, …, {r+(ans-1)*mod0}; there are {ans}.',
          'Count terms in the remainder progression rather than testing every integer.',
          'The endpoint may truncate the final term; use the quotient, not a rounded division.')
        lo,hi,rem,mod0=(101,700,4,9) if v==2 else (151,850,2,13)
        first=lo+((rem-lo)%mod0); ans=(hi-first)//mod0+1
        m(f'How many integers from {lo} through {hi}, inclusive, are congruent to {rem} modulo {mod0}?',ans,[ans+1,ans-1,hi//mod0-lo//mod0],
          'Restrict the remainder progression to the specified interval.',
          f'The first qualifying integer is {first}; stepping by {mod0} through {hi} gives {ans} terms.',
          'Find the first term in range, then count equal steps.',
          'Subtracting two floor quotients can be off by one when the lower endpoint is included.')
        for n in [6+v,8+v]:
            ans=math.factorial(n)%17
            m(f'What is the remainder when {n}! is divided by 17?',ans,[(ans+1)%17,(ans+2)%17,(ans+16)%17],
              'Reduce a running factorial product modulo 17.',
              f'Multiplying 1 through {n} and reducing modulo 17 at each step gives {ans}.',
              'Keep each intermediate residue small.',
              'Wilson’s theorem directly gives (p−1)!, not every shorter factorial.')
        s(f'Find the least positive n such that n≡{2+v} (mod 7) and n≡{4+v} (mod 9).',
          next(n for n in range(1,64) if n%7==(2+v)%7 and n%9==(4+v)%9),
          'Find the first intersection of the two residue progressions.',
          'Step through numbers congruent to the first stated remainder and check the second.',
          'Use a progression rather than checking every integer.',
          'Normalize a remainder that exceeds its modulus.')
        s(f'What are the last two digits of 7^{100+v}?',f'{pow(7,100+v,100):02d}',
          'Last two digits equal the remainder modulo 100.',
          f'Repeated squaring or the cycle modulo 100 gives residue {pow(7,100+v,100)}.',
          'Reduce the exponent by the cycle length modulo 100.',
          'The period modulo 100 need not equal the period modulo 10.')
    elif key=='lcm-hcf':
        for idx,nums in enumerate([(18+v-2,24+v,30),(28,42+v-2,63+v)]):
            ans=math.lcm(*nums)
            prompt=(f'Three bells ring every {nums[0]}, {nums[1]} and {nums[2]} minutes. Starting together, how long until they first ring together again?'
                    if idx==0 else f'What is the first positive integer appearing in all three lists of multiples of {nums[0]}, {nums[1]} and {nums[2]}?')
            m(prompt,ans,[math.prod(nums),ans//2,ans+nums[0]],
              'An LCM takes the maximum prime exponent across the numbers.',
              f'Prime-wise maxima give LCM={ans}.',
              'Factor each number once and retain the largest exponent of every prime.',
              'Multiplying all inputs duplicates shared prime factors.')
        for n,a,b in [(600+100*(v-2),12,18),(840+100*(v-2),14,21)]:
            ans=n//a+n//b-2*(n//math.lcm(a,b))
            m(f'From 1 to {n}, how many integers are divisible by exactly one of {a} and {b}?',ans,[ans+1, n//a+n//b, n//math.lcm(a,b)],
              'Exactly one counts multiples of each divisor and removes the common multiples twice.',
              f'The counts are {n//a}, {n//b}, with {n//math.lcm(a,b)} common multiples; answer={ans}.',
              'Subtract the overlap from each set once.',
              'Subtracting the common count only once counts common multiples as exactly-one.')
        for h,l in [(12+v-2,420),(18+v-2,630+100*(v-2))]:
            # Construct a valid pair via coprime multipliers; HCF is h and LCM is h*u*w.
            u,w=2,5
            a,b=h*u,h*w; l=h*u*w
            ans=b
            m(f'Two positive integers have HCF {h} and LCM {l}. If one is {a}, find the other.',ans,[ans+h, h*l//a+1, a],
              'For two integers, their product equals HCF times LCM.',
              f'The other number is ({h}×{l})/{a}={ans}; the coprime multipliers are {u} and {w}.',
              'Use the product identity and check the claimed HCF.',
              'The HCF and LCM are not themselves the two numbers.')
        for x,y in [(5+v-2,8),(7,9+v-2)]:
            ans=math.gcd(x,y)
            m(f'What is the HCF of {x*12} and {y*12}?',ans*12,[ans,ans*6,ans*12+12],
              'A common scale factor multiplies the HCF by that same factor.',
              f'HCF({x}×12,{y}×12)=12×HCF({x},{y})={ans*12}.',
              'Factor out the common 12, then compute the small HCF.',
              'The HCF of the scaled pair is not merely the HCF of x and y.')
        for n,a,b in [(500+100*(v-2),18,24),(800+100*(v-2),21,35)]:
            ans=n//math.lcm(a,b)
            m(f'How many positive integers at most {n} are divisible by both {a} and {b}?',ans,[n//a,n//b,ans+1],
              'Common multiples are multiples of the LCM.',
              f'LCM({a},{b})={math.lcm(a,b)}; there are floor({n}/{math.lcm(a,b)})={ans}.',
              'Compute the LCM before dividing the endpoint.',
              'Using the smaller divisor counts values not divisible by the other.')
        for vals in [(102+v-2,162+v-2,222+v-2),(137+v-2,221+v-2,305+v-2)]:
            ans=math.gcd(vals[1]-vals[0],vals[2]-vals[0])
            m(f'What is the greatest integer that divides {vals[0]}, {vals[1]} and {vals[2]} leaving the same remainder each time?',ans,[vals[1]-vals[0],ans*2,ans+1],
              'If several integers leave the same remainder, their pairwise differences are divisible by the common divisor.',
              f'The differences are {vals[1]-vals[0]} and {vals[2]-vals[0]}; their HCF is {ans}.',
              'Take the HCF of differences, then verify it exceeds the common remainder.',
              'The largest difference is not necessarily the greatest common divisor.')
        for h,ratio in [(6+v-2,30),(5,35+v-2)]:
            ans=sum(1 for d in range(1,ratio+1) if ratio%d==0 and math.gcd(d,ratio//d)==1)*2
            m(f'How many ordered positive integer pairs (a,b) have HCF {h} and LCM {h*ratio}?',ans,[ans//2,ans+2,ratio],
              'Write a=hx and b=hy with gcd(x,y)=1; then xy=LCM/HCF.',
              f'Here xy={ratio}; count its factor pairs with coprime components, in both orders: {ans}.',
              'Factor LCM/HCF and count ordered coprime factor pairs.',
              'The HCF-scaled factors must be coprime; unrestricted factor pairs overcount.')
        s(f'Find the greatest integer that gives the same remainder when {84+v} and {126+v} are divided by it.',
          42,
          'If two numbers leave the same remainder when divided by d, their difference must be a multiple of d.',
          f'The difference is 42, so the largest possible d is 42. Both numbers leave remainder {(84+v)%42} on division by 42.',
          'Take the difference as the maximum possible divisor, then verify its remainder is smaller than it.',
          'The common remainder need not be zero; requiring d to divide either dividend is an extra condition.')
        x,y=7+v,11+v
        s(f'Find the least positive integer divisible by both {x} and {y}.',math.lcm(x,y),
          'The least common multiple is the first shared positive multiple.',
          f'Prime factorisation gives LCM({x},{y})={math.lcm(x,y)}.',
          'Take the largest exponent of each prime.',
          'A product is the LCM only when the numbers are coprime.')
    elif key=='digits-bases':
        for base,digs in ([(5,(3,2,1))] if v==2 else [(7,(4,3,2))]):
            ans=sum(d*base**(2-i) for i,d in enumerate(digs))
            m(f'Convert ({digs[0]},{digs[1]},{digs[2]}) base {base} to base 10.',ans,[ans+base,ans-1,ans+2],
              'Digits are weighted by powers of the base.',
              f'{digs[0]}×{base}²+{digs[1]}×{base}+{digs[2]}={ans}.',
              'Expand by place value from left to right.',
              'The final digit contributes only its face value.')
        for base,digs in ([(4,(2,1,3))] if v==2 else [(6,(5,1,4))]):
            val=sum(d*base**(2-i) for i,d in enumerate(digs))
            ans=[]; n=val
            while n: ans.append(str(n%base)); n//=base
            numeral=''.join(reversed(ans))
            m(f'Write {val} in base {base}.',numeral,[str(val%base),numeral+'0',str(int(numeral)+1)],
              'Repeated division by the base yields digits from right to left.',
              f'The remainders in base-{base} division, read backwards, give ({numeral}) base {base}.',
              'Divide by the base and record each remainder.',
              'The first remainder is the units digit, so the remainder sequence must be reversed.')
        base=5 if v==2 else 6
        decimal=base*base+2*base+3
        m(f'In which base b does the numeral (123) base b represent {decimal} in base 10?',base,[base-1,base+1,base+2],
          'Expand a numeral by place value and solve the resulting quadratic.',
          f'b²+2b+3={decimal}; testing admissible integer bases gives b={base}.',
          'Use the leading digit to set the minimum valid base, then solve.',
          'The base must exceed every digit; a numerical solution below the digit limit is invalid.')
        left=(2,1,3); right=(1,4,2)
        lv=sum(d*base**(2-i) for i,d in enumerate(left));rv=sum(d*base**(2-i) for i,d in enumerate(right))
        greater='(2,1,3)' if lv>rv else '(1,4,2)'
        m(f'Which numeral is greater in base {base}: (2,1,3) or (1,4,2)?',greater,[ '(2,1,3)' if greater=='(1,4,2)' else '(1,4,2)', '(2,1,3) plus (1,4,2)', 'They are equal'],
          'Compare positional values, starting with the highest place.',
          f'The leading digits differ, so compare {lv} with {rv} in base 10; {greater} is greater.',
          'If leading digits differ, no lower-place comparison is needed.',
          'Do not compare the digit strings lexicographically without considering base place values.')
        for pool,n in ([([0,1,2,3,4,6],4),([0,1,2,4,5,7,8],4),([0,1,3,4,6,8,9],5)] if v==2 else [([0,2,3,4,5,7],4),([0,1,3,4,6,7,8],4),([0,1,2,5,6,8,9],5)]):
            ans=sum(1 for ds in itertools.permutations(pool,n) if ds[0]!=0 and ds[-1]%5==0)
            m(f'How many {n}-digit numbers without repeated digits can be formed from {pool} and be divisible by 5?',ans,[ans+math.perm(len(pool)-1,n-1),ans//2,ans+1],
              'A multiple of five ends in zero or five; the leading digit cannot be zero.',
              f'Enumerating the allowed final digits and then arranging the remaining distinct digits gives {ans}.',
              'Split cases by the last digit, then apply the leading-zero restriction.',
              'Zero cannot simultaneously be fixed in the units place and used as the leading digit.')
        for a,b in [(1+v-2,3),(2+v-2,4)]:
            count=sum(1 for x in range(10) for y in range(10) if (a+x+b+y)%9==0)
            m(f'How many digit pairs (x,y) make the four-digit number {a}x{b}y divisible by 9?',count,[count+1,count-2,10],
              'The sum of digits must be divisible by nine.',
              f'x+y ≡ {(-a-b)%9} (mod 9); counting digit pairs from 0 to 9 gives {count}.',
              'For each x, test the one or two possible y values in 0–9.',
              'The digit sum can be 9 or 18; do not restrict to a single target sum.')
        digit_sets=([(tuple(range(5)),5),(tuple(range(6)),6),((0,1,2,4,5,6),6)] if v==2 else [((0,1,3,4,5),5),((0,1,2,3,5,6),6),((0,2,3,5,6,7),7)])
        for digits,_ in digit_sets:
            ans=sum(1 for seq in itertools.permutations(digits,3) if seq[0]!=0 and sum(seq)%3==0)
            m(f'How many 3-digit numbers with distinct digits from {digits} have digit sum divisible by 3?',ans,[ans+3,ans-1,math.perm(len(digits)-1,2)],
              'Digit-sum divisibility reduces to residue classes modulo three.',
              f'Checking distinct digits with a nonzero hundreds digit and sum 0 mod 3 gives {ans}.',
              'Group digits by their residues modulo three and enforce distinctness.',
              'A leading zero is not a three-digit number.')
        for ds in ([(1,2,3,4),(2,3,4,5)] if v==2 else [(1,3,4,5),(2,4,5,6)]):
            n=1000*ds[0]+100*ds[1]+10*ds[2]+ds[3]
            rev=1000*ds[3]+100*ds[2]+10*ds[1]+ds[0]
            m(f'A four-digit number has digits {ds} in that order. What is the number obtained by reversing its digits?',rev,[n,rev+9,rev-9],
              'Reversal swaps the thousands with units and hundreds with tens.',
              f'The reversed number is {ds[3]}{ds[2]}{ds[1]}{ds[0]}={rev}.',
              'Write the reversed digit string before converting to a number.',
              'Reversing the digits does not reverse their values by subtraction.')
        s(f'How many 4-digit numbers below {5000+1000*(v-2)} can be formed from digits 0 through {4+v-2} without repetition?',
          sum(1 for seq in itertools.permutations(range(5+v-2),4) if seq[0]!=0 and sum(d*10**(3-i) for i,d in enumerate(seq))<5000+1000*(v-2)),
          'Choose a nonzero leading digit consistent with the strict upper bound, then arrange remaining digits.',
          'Count eligible thousands digits, then permute the remaining three places.',
          'The upper bound can exclude a leading-digit class or only some suffixes.',
          'Do not allow a leading zero or include the bound itself.')
        base=6+v-2; digs=(3,2,1)
        s(f'Convert ({digs[0]},{digs[1]},{digs[2]}) base {base} to base 10.',digs[0]*base**2+digs[1]*base+digs[2],
          'Expand the three positional digits using base squared, base, and units.',
          f'{digs[0]}×{base}²+{digs[1]}×{base}+{digs[2]}={digs[0]*base**2+digs[1]*base+digs[2]}.',
          'Write place values first.',
          'The rightmost digit is not multiplied by the base.')
    elif key=='sets-venn':
        for A,B,I in [(84+v,67,23),(96,72+v,31)]:
            ans=A+B-2*I
            m(f'{A} students like chess, {B} like debate, and {I} like both. How many like exactly one?',ans,[A+B-I,A+B,ans+I],
              'Exactly one excludes the intersection from both set totals.',
              f'Chess only={A}-{I}; debate only={B}-{I}; total={ans}.',
              'Add the two “only” regions.',
              'The union counts the overlap once; exactly one counts it zero times.')
        for A,B,C,AB,AC,BC,T in [(80+v-2,70,55,20,18,15,6),(92,75+v-2,64,22,17,16,5+v)]:
            ans=A+B+C-AB-AC-BC+T
            m(f'How many people are in at least one of three groups of sizes {A}, {B}, {C}, with pair overlaps {AB}, {AC}, {BC} and {T} in all three?',ans,[A+B+C-AB-AC-BC,A+B+C,ans-T],
              'Three-set inclusion–exclusion subtracts pairwise overlaps and restores the triple intersection.',
              f'{A}+{B}+{C}-{AB}-{AC}-{BC}+{T}={ans}.',
              'Write the signs before substituting.',
              'The all-three group was subtracted three times, so add it once back.')
        for total,A,B,I in [(250+100*(v-2),120,95,38),(300+100*(v-2),140,110,46)]:
            ans=total-(A+B-I)
            m(f'Of {total} people, {A} study A, {B} study B, and {I} study both. How many study neither?',ans,[total-A-B,total-(A+B),ans+I],
              'The complement of the union is the number in neither set.',
              f'Union={A}+{B}-{I}={A+B-I}; neither={total}-{A+B-I}={ans}.',
              'Subtract the overlap once before taking the complement.',
              'The neither count is not total minus the sum of the two set sizes.')
        for AB,AC,BC,T in [(18+v-2,14,12,6),(20,16+v-2,13,7)]:
            ans=AB+AC+BC-3*T
            m(f'The three pairwise intersections have sizes {AB}, {AC}, {BC}; {T} people lie in all three. How many are in exactly two sets?',ans,[AB+AC+BC-T,AB+AC+BC-2*T,ans+T],
              'Each all-three person appears in all three pairwise intersections.',
              f'Pairwise total={AB+AC+BC}; subtract 3×{T}; answer={ans}.',
              'Pairwise sum minus three times the triple is exactly two.',
              'Subtracting the triple once leaves triple-members counted twice.')
        for n,k in ([(8,3),(9,4)] if v==2 else [(10,3),(11,4)]):
            ans=math.comb(n,k)
            m(f'How many {k}-person committees can be chosen from {n} people?',ans,[math.perm(n,k),math.comb(n,k-1),ans*k],
              'A committee is an unordered selection.',
              f'C({n},{k})={ans}; order within the committee does not matter.',
              'Use combinations rather than permutations.',
              'Multiplying by k! counts different orderings of the same committee.')
        for n,k in ([(8,2),(9,3)] if v==2 else [(10,2),(11,3)]):
            ans=math.comb(n-k+1,k)
            m(f'How many ways can {k} people be chosen from {n} people seated in a row so that no two chosen people are adjacent?',ans,[math.comb(n,k),math.comb(n-k,k),ans+k],
              'A gap transformation reduces choosing non-adjacent positions to an ordinary combination.',
              f'For positions 1≤i₁<…<iₖ≤{n} with gaps, shift by 0,1,…,k−1; count C({n-k+1},{k})={ans}.',
              'Use the standard gap formula C(n−k+1,k).',
              'C(n,k) counts adjacent choices too.')
        for n in ([6,7] if v==2 else [8,9]):
            ans=2**n-1
            m(f'How many non-empty subsets does a set of {n} elements have?',ans,[2**n,2**(n-1),ans+1],
              'Each element is either included or excluded, giving 2ⁿ subsets.',
              f'Subtract the one empty subset: 2^{n}−1={ans}.',
              'Count all subsets, then remove the empty set.',
              'The empty subset is included in 2ⁿ.')
        s(f'In a group of {300+v*10} people, {140+v} study economics, {110+v} study finance, and {46+v} study both. How many study neither?',300+v*10-((140+v)+(110+v)-(46+v)),
          'Use inclusion–exclusion for the union and subtract it from the population.',
          'Union=Economics+Finance−Both; the complement gives the count studying neither.',
          'Avoid double-counting the intersection.',
          'Neither is not the sum of the two “only” groups.')
        A,B,C=80+v,65,48; AB,AC,BC,T=18,13,10,4
        s(f'For sets with sizes {A}, {B}, {C}, pair overlaps {AB}, {AC}, {BC}, and triple overlap {T}, how many belong to exactly one set?',A+B+C-2*(AB+AC+BC)+3*T,
          'Exactly one equals the sum of singles minus twice the pairwise overlaps plus three times the triple.',
          f'{A}+{B}+{C}−2({AB}+{AC}+{BC})+3×{T}={A+B+C-2*(AB+AC+BC)+3*T}.',
          'Work region-wise or apply the formula carefully.',
          'The triple region needs coefficient +3 after the pairwise subtraction.')
    elif key=='primes-powers':
        for modulus,base in ([(72,5),(55,2)] if v==2 else [(63,2),(91,2)]):
            ans=next(n for n in range(1,100) if pow(base,n,modulus)==1)
            m(f'What is the least positive n such that {modulus} divides {base}^n−1?',ans,[ans-1,ans+1,ans+2],
              'The least such exponent is the multiplicative order of the base modulo the composite modulus.',
              f'Check the cycle of {base} modulo each prime-power factor of {modulus}; the first return to residue 1 occurs at n={ans}.',
              'Find the orders for the coprime prime-power factors, then take their LCM.',
              'Fermat’s theorem gives a period bound for prime moduli, not automatically the least order for a composite modulus.')
        for n,p0 in [(100+v,2),(120+v-2,3)]:
            def vp_fact(n,p):
                z=0
                while n:n//=p;z+=n
                return z
            k=n//2; ans=vp_fact(n,p0)-vp_fact(k,p0)-vp_fact(n-k,p0)
            m(f'What is the exponent of {p0} in C({n},{k})?',ans,[vp_fact(n,p0),ans+1,ans-1],
              'Use Legendre’s formula on the three factorials in a binomial coefficient.',
              f'vₚ({n}!)-vₚ({k}!)-vₚ({n-k}!)={ans}.',
              'Compute each factorial valuation as a sum of floor divisions.',
              'The valuation of n! alone is not the valuation of the binomial coefficient.')
        for lo,hi in [(30+5*(v-2),70+5*(v-2)),(50+5*(v-2),90+5*(v-2))]:
            ps=[n for n in range(lo,hi+1) if n>1 and all(n%d for d in range(2,math.isqrt(n)+1))]
            m(f'How many primes lie from {lo} to {hi}, inclusive?',len(ps),[len(ps)+1,len(ps)-1,len([n for n in range(lo,hi+1) if n%2])],
              'Eliminate composites using prime divisors up to the square root.',
              f'The primes in the interval are {ps}; there are {len(ps)}.',
              'Include endpoints and check divisibility by primes no larger than √hi.',
              'Odd numbers are only candidates; some are composite.')
        for n,p0 in [(75+v,3),(100+v-2,5)]:
            ans=0;x=n
            while x:x//=p0;ans+=x
            m(f'What is the exponent of {p0} in {n}! according to Legendre’s formula?',ans,[n//p0,ans+1,ans-1],
              'The valuation is the sum of the floor quotients by successive powers of p.',
              f'Adding floor({n}/{p0}), floor({n}/{p0**2}), … gives {ans}.',
              'Keep dividing the running quotient by p.',
              'Stop only after every higher prime power has been considered.')
        for a,b in [(2+v-2,3),(4,2+v-2)]:
            ans=a*b
            m(f'For N=2^{a}×3^{b}, how many divisors are prime powers greater than 1?',a+b,[ (a+1)*(b+1)-1,ans,a+b+2],
              'A prime-power divisor uses one prime base with a positive exponent.',
              f'There are {a} powers of 2 and {b} powers of 3, hence {a+b} prime-power divisors.',
              'Count each prime’s positive exponents and add.',
              'A divisor containing both primes is not a prime power.')
        for a,b,c in [(3+v-2,2,1),(4,2+v-2,2)]:
            ans=a*b+a*c+b*c
            m(f'For N=2^{a}×3^{b}×5^{c}, how many divisors have exactly two distinct prime factors?',ans,[ans+3,(a+1)*(b+1)*(c+1),a+b+c],
              'Choose a pair of primes, give each a positive exponent, and set the third exponent to zero.',
              f'Counts are {a}×{b}+{a}×{c}+{b}×{c}={ans}.',
              'Sum eᵢeⱼ over the three prime pairs.',
              'The total divisor count includes one- and three-prime divisors.')
        for n,p0 in [(50+v,2),(60+v-2,3)]:
            ans=n//p0-n//(p0*p0)
            m(f'How many integers from 1 through {n} are divisible by {p0} but not by {p0**2}?',ans,[n//p0,n//(p0*p0),ans+1],
              'Count multiples of p, then remove those that are also multiples of p squared.',
              f'There are floor({n}/{p0})={n//p0} multiples of {p0} and floor({n}/{p0**2})={n//(p0*p0)} multiples of {p0**2}; difference={ans}.',
              'Use the complement within the multiples of p.',
              'Subtracting multiples of p squared only once from the entire interval is not the relevant comparison.')
        sa_prime=3 if v==2 else 5
        s(f'Find the exponent of {sa_prime} in {100+v}!.',
          sum((100+v)//(sa_prime**k) for k in range(1,20) if sa_prime**k<=100+v),
          'Apply Legendre’s formula to the prime factorial valuation.',
          'Add the quotients by p, p², p³, and stop once the power exceeds n.',
          'The first quotient alone is incomplete.',
          'The given base must be prime for this to be a prime valuation.')
        lo,hi=40+5*v,85+5*v
        ps=[n for n in range(lo,hi+1) if n>1 and all(n%d for d in range(2,math.isqrt(n)+1))]
        s(f'How many primes lie from {lo} through {hi}, inclusive?',len(ps),
          'Count primes in the closed interval and exclude 1.',
          f'The primes are {ps}; there are {len(ps)}.',
          'Check divisors only up to the square root of each candidate.',
          'The endpoint is included.')
    else:
        raise KeyError(key)
    mc=[q for q in out if q['qtype']=='mcq']; sa=[q for q in out if q['qtype']=='sa']
    if len(mc)!=14 or len(sa)!=2: raise ValueError(f'{prefix}: supplement expected 14 MCQ + 2 SA, got {len(mc)} + {len(sa)}')
    return mc+sa

def build_all():
    result=[]
    for key,topic in TRACKS:
        for version in (2,3):
            paper_id=f'b2-ns-{key}-{version:02d}'
            prefix=paper_id
            fn={'factors':_factors,'remainders':_remainders,'lcm-hcf':_lcm_hcf,
                'digits-bases':_digits,'sets-venn':_sets,'primes-powers':_primes}[key]
            questions=fn(version,prefix,topic) + _supplement(key,version,prefix,topic)
            sa=[q for q in questions if q['qtype']=='sa']
            mc=[q for q in questions if q['qtype']=='mcq']
            if len(questions)!=25 or len(sa)!=5 or len(mc)!=20:
                raise ValueError(f'{paper_id}: expected 5 SA + 20 MCQ, got {len(sa)} + {len(mc)}')
            if any(not q['explanation'] or not q['prompt'] for q in questions):
                raise ValueError(f'{paper_id}: missing prompt or explanation')
            paper={
                'id':paper_id,'kind':'practice','subject':'QA','area':'Number System',
                'subtopic':topic,'exam':'IPMAT Indore-style practice',
                'title':f'{topic} — Mock {version:02d}',
                'subtitle':'40-minute timed test · 5 short answers + 20 MCQs',
                'note':'Original Orbit-authored practice. Calibrated to IPMAT Indore QA style; not a previous-year paper or official IIM content.',
                'durationMin':40,'questionCount':25,
                'sections':[
                    {'key':'short-answer','short':'QA SA','label':f'{topic} · Short Answer',
                     'qtype':'sa','count':5,'durationMin':10,
                     'questionIds':[q['id'] for q in sa]},
                    {'key':'multiple-choice','short':'QA MCQ','label':f'{topic} · Multiple Choice',
                     'qtype':'mcq','count':20,'durationMin':30,
                     'questionIds':[q['id'] for q in mc]},
                ],
            }
            # Preserve exam order: the source puts the typed-answer block first.
            bank={q['id']:{k:v for k,v in q.items() if k in {
                'id','qtype','prompt','options','answer','answerText','explanation','topic','shortcut','trap'
            }} for q in questions}
            result.append({'version':1,'paper':paper,'bank':bank})
    return result


def validate(packs):
    errors=[]; ids=set(); prompts=set(); paper_ids=set()
    for pack in packs:
        p=pack['paper']; pid=p['id']
        if pid in paper_ids: errors.append(f'{pid}: duplicate paper id')
        paper_ids.add(pid)
        if p['durationMin'] != 40 or p['durationMin'] != sum(s['durationMin'] for s in p['sections']): errors.append(f'{pid}: duration mismatch')
        ordered=[qid for section in p['sections'] for qid in section['questionIds']]
        if len(ordered)!=25 or len(set(ordered))!=25 or set(ordered)!=set(pack['bank']): errors.append(f'{pid}: question id count/uniqueness/reference mismatch')
        if [s['qtype'] for s in p['sections']] != ['sa','mcq'] or [s['count'] for s in p['sections']] != [5,20]: errors.append(f'{pid}: wrong Indore SA/MCQ structure')
        for section in p['sections']:
            if section['count']!=len(section['questionIds']): errors.append(f'{pid}: section count mismatch')
        for qid,q in pack['bank'].items():
            if qid in ids: errors.append(f'{qid}: duplicate id across B2 packs')
            ids.add(qid)
            if q['id']!=qid or q['qtype'] not in ('mcq','sa'): errors.append(f'{qid}: invalid id or type')
            if not q['prompt'].strip() or not q['explanation'].strip(): errors.append(f'{qid}: empty content')
            norm=' '.join(q['prompt'].casefold().split())
            if norm in prompts: errors.append(f'{qid}: repeated prompt')
            prompts.add(norm)
            if q['qtype']=='mcq' and (len(q['options'])!=4 or len(set(q['options']))!=4 or not 0<=q['answer']<4):
                errors.append(f'{qid}: invalid MCQ options/key')
            if q['qtype']=='sa' and (not q['answerText'].isdigit() or int(q['answerText']) < 1 or int(q['answerText']) > 9999): errors.append(f'{qid}: typed key must be a small positive number-pad integer')
        if len(pack['bank'])!=p['questionCount']: errors.append(f'{pid}: bank/paper count mismatch')
    if errors: raise ValueError('\n'.join(errors))
    return {'papers':len(packs),'questions':len(ids),'tracks':len(TRACKS)}


def export(outdir:Path,packs):
    outdir.mkdir(parents=True,exist_ok=True); manifest=[]
    for pack in packs:
        data=json.dumps(pack,ensure_ascii=False,separators=(',',':')).encode()
        sha=hashlib.sha256(data).hexdigest()
        path=outdir/f'{pack["paper"]["id"]}.json'
        path.write_bytes(data)
        manifest.append({'id':pack['paper']['id'],'kind':'mock','title':pack['paper']['title'],
                         'description':'Original Orbit Number System practice · 25 questions · not an official IIM paper.',
                         'asset':f'site-assets/sha256-{sha}.json','sha256':sha,
                         'bytes':len(data),'questionCount':pack['paper']['questionCount'],
                         'metadata':pack['paper']})
    (outdir/'publish-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
    print(f'Wrote {len(packs)} immutable B2 payloads ({sum(p["paper"]["questionCount"] for p in packs)} questions) to {outdir}')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true')
    parser.add_argument('--export',type=Path)
    args=parser.parse_args()
    packs=build_all(); summary=validate(packs)
    if args.export: export(args.export,packs)
    print(f'Validated {summary["papers"]} B2 Number System papers: {summary["tracks"]} tracks, {summary["questions"]} unique questions; every test is 5 SA + 20 MCQ.')

if __name__=='__main__': main()
