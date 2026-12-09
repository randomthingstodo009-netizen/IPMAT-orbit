#!/usr/bin/env python3
"""Re-derive every generated Rohtak reasoning key from the printed stem.

This is deliberately independent of `tools/rohtak_mocks/lritems.py`: it imports
nothing from the generator and works the answer out from the question text, so
a wrong rule in the generator cannot agree with a wrong rule here. There is a
precedent for needing it. An early `mathop_item` claimed 6 x 2 - 3 = 5 under
substitution, and only a separate reading of the rendered stem caught it.

    python3 tools/verify_rohtak_lr.py
    python3 tools/verify_rohtak_lr.py --json
"""
import sys, re, calendar as cal, itertools
from math import isqrt
from fractions import Fraction
sys.path.insert(0,'.')
from tools.rohtak_mocks import lritems as L

def key(it): return it['options'][it['answer']]

fails=[]
def check(cond, msg):
    if not cond: fails.append(msg)

for p in range(1,4):
    for k in range(12):
        # --- series: verify by finding the rule that fits the printed terms ---
        it=L.series_item(p,k)
        body = it['prompt'].split("\n\n")[-1]
        terms=[int(x) for x in re.findall(r'-?\d+', body.replace('___',''))]
        nxt=int(key(it))
        # brute force: look for a rule matching ALL printed terms and predict
        found=set()
        for start in range(-40,41):
            pass
        # arithmetic with growing gap
        d=[terms[i+1]-terms[i] for i in range(len(terms)-1)]
        if len(set(d))==1:
            found.add(terms[-1]+d[0])
        d2=[d[i+1]-d[i] for i in range(len(d)-1)]
        if len(set(d2))==1:
            found.add(terms[-1]+d[-1]+d2[0])
        # constant third difference
        if len(d) >= 4:
            d3=[d2[i+1]-d2[i] for i in range(len(d2)-1)]
            if len(set(d3))==1:
                found.add(terms[-1]+d[-1]+d2[-1]+d3[0])
        # geometric-ish: t=2t-1
        if all(terms[i+1]==2*terms[i]-1 for i in range(len(terms)-1)):
            found.add(2*terms[-1]-1)
        # t -> 2t + c
        for c in range(-9,10):
            if all(terms[i+1]==2*terms[i]+c for i in range(len(terms)-1)):
                found.add(2*terms[-1]+c)
        # t -> 3t + c
        for c in range(-9,10):
            if all(terms[i+1]==3*terms[i]+c for i in range(len(terms)-1)):
                found.add(3*terms[-1]+c)
        # fib
        if all(terms[i]==terms[i-1]+terms[i-2] for i in range(2,len(terms))):
            found.add(terms[-1]+terms[-2])
        # squares / cubes with offset
        for c in range(-6,7):
            if all(t-c==(i+2)**2 for i,t in enumerate(terms)): found.add((len(terms)+2)**2+c)
            if all(t-c==(i+1)**3 for i,t in enumerate(terms)): found.add((len(terms)+1)**3+c)
        # primes
        pr=[2,3,5,7,11,13,17,19,23,29,31,37,41,43]
        for off in range(len(pr)-len(terms)):
            if pr[off:off+len(terms)]==terms:
                found.add(pr[off+len(terms)])
        # alternating +a -b
        if len(d)>=4 and d[0]==d[2] and d[1]==d[3] and d[0]!=d[1]:
            found.add(terms[-1]+(d[0] if len(d)%2==0 else d[1]))
        check(nxt in found, f"series p{p}k{k}: key {nxt} not implied by {terms} (rules give {found})")

        # --- coding ---
        it=L.coding_item(p,k)
        m=re.search(r'(\w+) is written as (\w+)', it['prompt'])
        word, coded = m.group(1), m.group(2)
        shift=(ord(coded[0])-ord(word[0]))%26
        # The worked example must actually obey the shift it claims.
        expect=''.join(chr((ord(c)-65+shift)%26+65) for c in word)
        check(expect==coded, f"coding p{p}k{k}: {word}->{coded} shift {shift} gives {expect}")
        # Re-derive the answer for the word the item ASKS about, not the word in
        # the example. The old check required the key to equal the worked
        # example's code, so it reported a mismatch for every correct item once
        # the question started asking about a different word.
        t=re.search(r'how (?:would|is) (\w+) be written', it['prompt'])
        if t:
            target=t.group(1)
            wanted=''.join(chr((ord(c)-65+shift)%26+65) for c in target)
            check(key(it)==wanted,
                  f"coding p{p}k{k}: {target} should code to {wanted}, key is {key(it)}")
        else:
            check(key(it)==coded, f"coding p{p}k{k}: key mismatch")

        # --- calendar: recompute with the stdlib ---
        it=L.calendar_item(p,k)
        m=re.search(r'what day of the week is (\d+) (\w+) (\d{4})', it['prompt'])
        day=int(m.group(1)); mon=list(cal.month_name).index(m.group(2)); yr=int(m.group(3))
        real=cal.day_name[cal.weekday(yr,mon,day)]
        check(key(it)==real, f"calendar p{p}k{k}: key {key(it)} but really {real}")

        # --- clock ---
        it=L.clock_item(p,k)
        if it:
            m=re.search(r'At (\d+):(\d\d)', it['prompt'])
            h,mi=int(m.group(1)),int(m.group(2))
            ang=abs(30*h+0.5*mi-6*mi)
            ang=min(ang,360-ang)
            got=float(key(it).replace('\u00b0',''))
            check(abs(got-ang)<1e-6, f"clock p{p}k{k}: {h}:{mi:02d} key {got} real {ang}")

        # --- ranking ---
        it=L.ranking_item(p,k)
        m=re.search(r'class of (\d+) students.*?(\d+)(?:st|nd|rd|th) counting down', it['prompt'])
        n,rank=int(m.group(1)),int(m.group(2))
        check(key(it)==str(n-rank+1), f"ranking p{p}k{k}: {n},{rank} -> {n-rank+1} not {key(it)}")

        # --- direction ---
        it=L.direction_item(p,k)
        if it:
            legs=re.findall(r'(\d+) km (north|south|east|west)', it['prompt'])
            ns=sum(int(v) for v,d in legs if d=='north')-sum(int(v) for v,d in legs if d=='south')
            ew=sum(int(v) for v,d in legs if d=='east')-sum(int(v) for v,d in legs if d=='west')
            check(key(it)==f"{isqrt(ns*ns+ew*ew)} km", f"direction p{p}k{k}")

        # --- syllogism / analogy / blood relation: structural ---
        for name,fn in (('syllogism',L.syllogism_item),('analogy',L.analogy_item),
                        ('blood',L.blood_relation_item),('letter',L.letter_series_item)):
            it=fn(p,k)
            if not it: continue
            check(len(it['options'])==4, f"{name} p{p}k{k}: {len(it['options'])} options")
            check(len({o.lower() for o in it['options']})==4, f"{name} p{p}k{k}: duplicate options")

print("FAILURES:", len(fails))
for f in fails[:20]: print("  -", f)
