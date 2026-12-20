"""Independent answer-key audit for ns_ui_expansion.py payloads."""
from __future__ import annotations
import itertools
import math
import re
import sys

def search(pattern, text):
    return re.search(pattern, text, re.IGNORECASE)
from pathlib import Path

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
import ns_ui_expansion as expansion


def nums(text):
    return [int(x.replace(',','')) for x in re.findall(r'\d[\d,]*',text)]


def factor_nums(prompt):
    return tuple(map(int,search(r'2\^(\d+)\s*×\s*3\^(\d+)\s*×\s*5\^(\d+)',prompt).groups()))


def oracle(track, prompt):
    # Factor/divisor questions.
    if track=='factors':
        m=search(r'2\^(\d+)\s*×\s*3\^(\d+)\s*×\s*5\^(\d+)',prompt)
        if m:
            a,b,c=map(int,m.groups())
            if 'positive square divisors' in prompt: return (a//2+1)*(b//2+1)*(c//2+1)
            if 'odd divisors' in prompt: return (b+1)*(c+1)
            if 'exactly two distinct prime factors' in prompt: return a*b+a*c+b*c
            if 'sum of the positive divisors' in prompt:
                return (2**(a+1)-1)*((3**(b+1)-1)//2)*((5**(c+1)-1)//4)
            if 'positive divisors' in prompt and 'divisible by' not in prompt: return (a+1)*(b+1)*(c+1)
            r=search(r'divisible by 2\^(\d+)\s*×\s*3\^(\d+)\s*×\s*5\^(\d+)',prompt)
            if r:
                x,y,z=map(int,r.groups()); return (a-x+1)*(b-y+1)*(c-z+1)
            if 'sum of the positive divisors' in prompt:
                return (2**(a+1)-1)*((3**(b+1)-1)//2)*((5**(c+1)-1)//4)
        m=search(r'2\^(\d+)\s*×\s*3\^(\d+)',prompt)
        if m and 'sum of the positive divisors' in prompt:
            a,b=map(int,m.groups()); return (2**(a+1)-1)*((3**(b+1)-1)//2)
    # Remainder and modular-arithmetic questions.
    if track=='remainders':
        m=search(r'remainder when (\d+)\^(\d+) is divided by (\d+)',prompt)
        if m:
            a,e,d=map(int,m.groups()); return pow(a,e,d)
        m=search(r'remainder of (\d+)\^(\d+) \+ (\d+)\^(\d+) when divided by (\d+)',prompt)
        if m:
            a,e,b,f,d=map(int,m.groups()); return (pow(a,e,d)+pow(b,f,d))%d
        m=search(r'n ≡ (\d+) \(mod (\d+)\) and n ≡ (\d+) \(mod (\d+)\)',prompt)
        if m:
            r1,m1,r2,m2=map(int,m.groups())
            return next(n for n in range(1,math.lcm(m1,m2)+1) if n%m1==r1%m1 and n%m2==r2%m2)
        m=search(r'x leaves remainder (\d+) on division by (\d+), what remainder does x² \+ (\d+)x',prompt)
        if m:
            x,d,k=map(int,m.groups()); return (x*x+k*x)%d
        m=search(r'remainder when (\d+)! is divided by (\d+)',prompt)
        if m:
            n,d=map(int,m.groups()); return math.factorial(n)%d
    # LCM/HCF and divisibility.
    if track=='lcm-hcf':
        m=search(r'repeat every (\d+), (\d+), and (\d+) minutes',prompt)
        if m: return math.lcm(*map(int,m.groups()))
        m=search(r'from 1 through ([\d,]+), how many integers are divisible by exactly one of (\d+) and (\d+)',prompt)
        if m:
            n,a,b=map(lambda x:int(x.replace(',','')),m.groups()); l=math.lcm(a,b)
            return n//a+n//b-2*(n//l)
        m=search(r'HCF (\d+) and LCM ([\d,]+). If one integer is ([\d,]+), find the other',prompt)
        if m:
            g,l,a=map(lambda x:int(x.replace(',','')),m.groups()); return g*l//a
        m=search(r'at most ([\d,]+) are divisible by all of (\d+), (\d+), and (\d+)',prompt)
        if m:
            n,a,b,c=map(lambda x:int(x.replace(',','')),m.groups()); return n//math.lcm(a,b,c)
        m=search(r'least positive integer divisible by (?:each of )?(\d+), (\d+), and (\d+)',prompt)
        if m: return math.lcm(*map(int,m.groups()))
    # Digit, base, and positional-counting questions.
    if track=='digits-bases':
        m=search(r'Convert \(([\d,]+)\) base (\d+) to base 10',prompt)
        if m:
            raw,base=m.groups(); digits=list(map(int,raw.split(','))) if ',' in raw else list(map(int,raw))
            return sum(d*int(base)**i for i,d in enumerate(digits[::-1]))
        m=search(r'digit (\d+) occur.*?from 1 through ([\d,]+)',prompt)
        if m:
            d,n=map(lambda x:int(x.replace(',','')),m.groups()); return sum(str(x).count(str(d)) for x in range(1,n+1))
        m=search(r'from (\d+) through (\d+), how many times does the digit (\d+) appear',prompt)
        if m:
            lo,hi,d=map(int,m.groups()); return sum(str(x).count(str(d)) for x in range(lo,hi+1))
        m=search(r'form a(\d+)a, with a from 1 through (\d+), are divisible by (\d+)',prompt)
        if m:
            k,top,d=map(int,m.groups()); return sum((101*a+10*k)%d==0 for a in range(1,top+1))
        m=search(r'(\d+)-element subsets can be selected from a set of (\d+) distinct symbols',prompt)
        if m:
            k,n=map(int,m.groups()); return math.comb(n,k)
        m=search(r'four-digit numbers can be formed from 0 through (\d+) without repetition.*?digit sum is divisible by (\d+)',prompt)
        if m:
            top,d=map(int,m.groups()); return sum(1 for t in itertools.permutations(range(top+1),4) if t[0] and sum(t)%d==0)
    # Set/Venn and selection-counting questions.
    if track=='sets-venn':
        m=search(r'(\d+) people like tea, (\d+) like coffee, and (\d+) like both. How many like exactly one',prompt)
        if m:
            a,b,i=map(int,m.groups()); return a+b-2*i
        m=search(r'Of ([\d,]+) people, (\d+) use A, (\d+) use B, (\d+) use C; pairwise intersections are (\d+), (\d+), (\d+), and (\d+) use all three',prompt)
        if m:
            total,a,b,c,ab,ac,bc,t=map(lambda x:int(x.replace(',','')),m.groups()); return a+b+c-ab-ac-bc+t
        m=search(r'In a group of ([\d,]+), (\d+) study subject X, (\d+) study subject Y, and (\d+) study both',prompt)
        if m:
            total,a,b,i=map(lambda x:int(x.replace(',','')),m.groups()); return total-(a+b-i)
        m=search(r'groups of (\d+) can be selected from (\d+) students',prompt)
        if m:
            k,n=map(int,m.groups()); return math.comb(n,k)
        m=search(r'(\d+)-element subsets can be selected from a set of (\d+) distinct symbols',prompt)
        if m:
            k,n=map(int,m.groups()); return math.comb(n,k)
        m=search(r'set has (\d+) elements. How many non-empty proper subsets',prompt)
        if m: return 2**int(m.group(1))-2
        m=search(r'(\d+) people like A and (\d+) like B; (\d+) like both. How many like at least one',prompt)
        if m:
            a,b,i=map(int,m.groups()); return a+b-i
    # Primes, primality and powers.
    if track=='primes-powers':
        m=search(r'primes lie from (\d+) through (\d+), inclusive',prompt)
        if m:
            lo,hi=map(int,m.groups()); return sum(expansion.prime(n) for n in range(lo,hi+1))
        m=search(r'exponent of (\d+) in (\d+)!',prompt)
        if m:
            p,n=map(int,m.groups()); z=0
            while n: n//=p; z+=n
            return z
        m=search(r'N = 2\^(\d+) × 3\^(\d+) × 5\^(\d+), how many divisors are prime powers',prompt)
        if m: return sum(map(int,m.groups()))
        m=search(r'from 1 through (\d+) are relatively prime to (\d+)',prompt)
        if m:
            n,x=map(int,m.groups()); return sum(math.gcd(k,x)==1 for k in range(1,n+1))
        m=search(r'positive divisors does 2\^(\d+) × 7\^(\d+) have',prompt)
        if m:
            a,b=map(int,m.groups()); return (a+1)*(b+1)
    raise AssertionError(f"No independent key rule for {track}: {prompt}")


def main():
    packs=expansion.build_all(); expansion.validate(packs); checked=0
    for pack in packs:
        track=next(t for slug,label,t,versions in expansion.TOPICS if pack['paper']['id'].startswith('b2-ns-'+slug+'-'))
        for q in pack['bank'].values():
            expected=oracle(track,q['prompt'])
            actual=int(q['answerText']) if q['qtype']=='sa' else int(q['options'][q['answer']])
            if actual!=expected:
                raise AssertionError(f"{q['id']}: expected {expected}, got {actual}; {q['prompt']}")
            checked+=1
    print(f"independently recomputed {checked} answer keys across {len(packs)} expansion papers; no mismatches")


if __name__=='__main__': main()
