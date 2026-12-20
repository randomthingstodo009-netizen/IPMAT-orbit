#!/usr/bin/env python3
"""Independently re-derive keys for the 400 additional Modern Maths questions.

The derivations below parse the displayed prompts and, for DI, the printed
figure rows. They do not import mm_full_sets.py or call its arithmetic.
"""
from __future__ import annotations
import json, math, re, sys
from fractions import Fraction
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/'src/mock-data.js'

def F(text):
    text=str(text).strip().replace('−','-').replace(',','')
    if ':' in text:
        a,b=text.split(':');return (int(a),int(b))
    if '/' in text:
        a,b=text.split('/');return Fraction(int(a),int(b))
    try:return Fraction(text)
    except Exception:return text

def ints(s): return [int(x) for x in re.findall(r'(?<![A-Za-z])\d+',s)]
def m(pattern,s):
    z=re.search(pattern,s,re.I)
    if not z: raise ValueError(f'cannot parse {pattern}: {s}')
    return z

def pnc(prompt,qno):
    t=(qno-1)%10
    if t==0:
        a=m(r'A (\d+)-person committee is selected from (\d+) men and (\d+) women\. Exactly (\d+) members',prompt); n,men,women,k=map(int,a.groups());return math.comb(women,k)*math.comb(men,n-k)
    if t==1:
        n=int(m(r'(\d+) distinct speakers are arranged',prompt).group(1));return math.factorial(n)-2*math.factorial(n-1)
    if t==2:
        n=int(m(r'(\d+) distinct books are placed',prompt).group(1));return 2*math.factorial(n-1)
    if t==3:
        a,b,c=map(int,m(r'from (\d+) identical A-tiles, (\d+) identical B-tiles and (\d+) identical C-tiles',prompt).groups());n=a+b+c;return math.factorial(n)//(math.factorial(a)*math.factorial(b)*math.factorial(c))
    if t==4:
        n=int(m(r'ways can (\d+) distinct people sit around a circular table',prompt).group(1));return math.factorial(n-1)
    if t==5:
        n,k=map(int,m(r'(\d+) identical tokens .*? among (\d+) labelled boxes',prompt).groups());return math.comb(n-1,k-1)
    if t==6:
        n,w,men,k=map(int,m(r'A panel of (\d+) is selected from (\d+) women and (\d+) men\. At least (\d+) women',prompt).groups());return sum(math.comb(w,j)*math.comb(men,n-j) for j in range(k,min(w,n)+1) if 0<=n-j<=men)
    if t==7:
        r,n=map(int,m(r'A (\d+)-letter code is formed from (\d+) distinct letters',prompt).groups());return math.factorial(n)//math.factorial(n-r)
    if t==8:
        n=int(m(r'x\+y\+z=(\d+)',prompt).group(1));return math.comb(n+2,2)
    a,b=map(int,m(r'from a team of (\d+) and one designer from a different team of (\d+)',prompt).groups());return a*b

def prob(prompt,qno):
    t=(qno-1)%10
    if t==0:
        n=int(m(r'sum is at least (\d+)',prompt).group(1));return Fraction(sum(a+b>=n for a in range(1,7) for b in range(1,7)),36)
    if t==1:
        r,b,g=map(int,m(r'contains (\d+) red, (\d+) blue and (\d+) green',prompt).groups());return Fraction(math.comb(r,2)+math.comb(b,2)+math.comb(g,2),math.comb(r+b+g,2))
    if t==2:
        w1,w2=map(int,m(r'deliver (\d+) and (\d+) equal-sized crates',prompt).groups());rates=m(r'first supplier has defect probability ([\d/]+); from the second it is ([\d/]+)',prompt);r1,r2=map(F,rates.groups());return w1*r1/(w1*r1+w2*r2)
    if t==3:
        n=int(m(r'die is rolled (\d+) times',prompt).group(1));return 1-Fraction(5,6)**n
    if t==4:
        n=int(m(r'sum is at least (\d+)',prompt).group(1));space=[(a,b) for a in range(1,7) for b in range(1,7) if a+b>=n];return Fraction(sum(max(a,b)==6 for a,b in space),len(space))
    if t==5:return Fraction(math.comb(13,2),math.comb(52,2))
    if t==6:
        a,b=map(F,m(r'probabilities ([\d/]+) and ([\d/]+)',prompt).groups());return a*(1-b)+(1-a)*b
    if t==7:
        n=int(m(r'coin is tossed (\d+) times',prompt).group(1));return Fraction(sum(math.comb(n,k) for k in range(2,n+1)),2**n)
    if t==8:
        r,b=map(int,m(r'holds (\d+) red and (\d+) blue balls',prompt).groups());return Fraction(math.comb(r,2)*b,math.comb(r+b,3))
    n=int(m(r'total is at least (\d+)',prompt).group(1));space=[(a,b) for a in range(1,7) for b in range(1,7) if a+b>=n];return Fraction(sum(a==b for a,b in space),len(space))

def sets_key(prompt,qno):
    t=(qno-1)%10
    if t==0:
        a,b,c=map(int,m(r'(\d+) people use service A, (\d+) use B and (\d+) use both',prompt).groups());return a+b-2*c
    if t==1:
        # Three singles, pairwise intersections and the all-three count.
        a,b,c,ab,ac,bc,abc=map(int,m(r'(\d+) use A, (\d+) use B and (\d+) use C\. The pairwise intersections AB, AC, BC are (\d+), (\d+), (\d+); (\d+) use all three',prompt).groups());return a+b+c-ab-ac-bc+abc
    if t==2:
        total,a,b,ab=map(int,m(r'Of (\d+) students, (\d+) study economics, (\d+) study statistics and (\d+) study both',prompt).groups());return total-a-b+ab
    if t==3:
        ab,ac,bc,abc=map(int,m(r'intersection counts AB, AC and BC are (\d+), (\d+) and (\d+); (\d+) students belong to all three',prompt).groups());return ab+ac+bc-3*abc
    if t==4:
        a,ab,ac,abc=map(int,m(r'Of \d+ respondents, (\d+) read A; (\d+) read both A and B, (\d+) read both A and C, and (\d+) read all three',prompt).groups());return a-ab-ac+abc
    if t==5:
        total,a,b,c,ab,ac,bc,abc=map(int,m(r'A group has (\d+) members\. (\d+), (\d+) and (\d+) members take courses A, B and C; pair overlaps AB, AC, BC are (\d+), (\d+), (\d+), and (\d+) take all three',prompt).groups());return total-a-b-c+ab+ac+bc-abc
    if t==6:
        n,a,b,c=map(int,m(r'from 1 to (\d+), (\d+) are divisible by 2, (\d+) are divisible by 3 and (\d+) are divisible by both',prompt).groups());return a+b-c
    if t==7:
        a,ab=map(int,m(r'of \d+ people, (\d+) selected option A and (\d+) selected both A and B',prompt).groups());return a-ab
    if t==8:
        total,a,b,ab=map(int,m(r'At a college with (\d+) students, (\d+) study French, (\d+) study German and (\d+) study both',prompt).groups());return total-a-b+ab
    a,b,c=map(int,m(r'Among \d+ households, (\d+) subscribe to A, (\d+) to B and (\d+) to both',prompt).groups());return a+b-2*c

def stat(prompt,qno):
    t=(qno-1)%10
    if t==0:
        n1,mean1,n2,mean2=map(int,m(r'A group of (\d+) candidates has mean score (\d+); another group of (\d+) has mean (\d+)',prompt).groups());return Fraction(n1*mean1+n2*mean2,n1+n2)
    if t==1:
        n,old,new=map(int,m(r'mean of (\d+) observations was calculated as (\d+). One entry was recorded as \d+ but should have been (\d+)',prompt).groups());return Fraction(n*old-old+new,n)
    if t==2:
        n,mean=map(int,m(r'mean of (\d+) test scores is (\d+)',prompt).groups());known=ints(m(r'Four scores are ([^.]+)',prompt).group(1));return n*mean-sum(known)
    if t==3:
        n,mean,removed=map(int,m(r'mean of (\d+) values is (\d+). One value (\d+) is removed',prompt).groups());return Fraction(n*mean-removed,n-1)
    if t==4:
        vals=list(map(int,m(r'observations ([\d, ]+)',prompt).group(1).split(', ')));vals.sort();return vals[len(vals)//2]
    if t==5:
        vals=list(map(int,m(r'data set is ([\d, ]+)',prompt).group(1).split(', ')));return max(vals)-min(vals)
    if t==6:
        n1,mean1,n2,mean2=map(int,m(r'average of (\d+) employees.*? is (\d+). A new group of (\d+) employees averages (\d+)',prompt).groups());return Fraction(n1*mean1+n2*mean2,n1+n2)
    if t==7:
        a,b=map(int,m(r'even integers from (\d+) through (\d+)',prompt).groups());return Fraction(a+b,2)
    if t==8:
        vals=ints(m(r'population data ([^.]+)',prompt).group(1));mean=Fraction(sum(vals),len(vals));return sum((Fraction(x)-mean)**2 for x in vals)/len(vals)
    total,n=map(int,m(r'completes (\d+) packages over (\d+) working days',prompt).groups());return Fraction(total,n)

def matrix(prompt,qno):
    t=(qno-1)%10
    if t in (0,7,8):
        a,b,c,d=map(int,m(r'\[\[(\d+),\s*(\d+)\],\s*\[(\d+),\s*(\d+)\]\]',prompt).groups());det=a*d-b*c
        return det if t!=8 else det*det
    if t==1:
        a,b,c=map(int,m(r'diagonal entries (\d+), (\d+) and (\d+)',prompt).groups());return a*b*c
    if t==2:
        d,k=map(int,m(r'determinant (\d+).*?det\((\d+)A\)',prompt).groups());return k*k*d
    if t==3:
        d=int(m(r'det\(A\)=(\d+)',prompt).group(1));return Fraction(1,d)
    if t==4:
        d,b=map(int,m(r'det\(A\)=(-?\d+) and det\(B\)=(-?\d+)',prompt).groups());return d*b
    if t==5:
        a,b,r1,c,d,r2=map(int,m(r'(\d+)x\+(\d+)y=(\d+), (\d+)x\+(\d+)y=(\d+)',prompt).groups());return Fraction(r1*d-b*r2,a*d-b*c)
    if t==6:
        e,tr=map(int,m(r'eigenvalues (\d+) and λ\. Its trace is (\d+)',prompt).groups());return tr-e
    if t==9:
        a,b,c=map(int,m(r'matrix \[\[(\d+),(\d+)\],\[(\d+),t\]\]',prompt).groups());return Fraction(b*c,a)
    raise ValueError(prompt)

def functions(prompt,qno):
    t=(qno-1)%10
    if t==0:
        a,b,x=map(int,m(r'f\(x\)=(\d+)x\+(\d+), find f\((\d+)\)',prompt).groups());return a*x+b
    if t==1:
        a,b,x=map(int,m(r'f\(x\)=(\d+)x and g\(x\)=x\+(\d+). Find \(f∘g\)\((\d+)\)',prompt).groups());return a*(x+b)
    if t==2:
        a,b,y=map(int,m(r'f\(x\)=(\d+)x\+(\d+), what is f⁻¹\((-?\d+)\)',prompt).groups());return Fraction(y-b,a)
    if t==3:
        b,k=map(int,m(r'log_(\d+)\(x\)=(\d+)',prompt).groups());return b**k
    if t==4:
        a,d,n=map(int,m(r'first term (\d+) and common difference (\d+). Find its (\d+)th term',prompt).groups());return a+(n-1)*d
    if t==5:
        n,a,d=map(int,m(r'first (\d+) terms .*? first term (\d+) and common difference (\d+)',prompt).groups());return n*(2*a+(n-1)*d)//2
    if t==6:
        a,r,n=map(int,m(r'starts at (\d+) with common ratio (\d+). Find its (\d+)th term',prompt).groups());return a*r**(n-1)
    if t==7:
        a,r,n=map(int,m(r'first term (\d+) and common ratio (\d+). Find the sum of its first (\d+) terms',prompt).groups());return a*(r**n-1)//(r-1)
    if t==8:
        b,v=map(int,m(r'log_(\d+)\((\d+)\)',prompt).groups());return int(round(math.log(v,b)))
    n=int(m(r'1\+2\+3\+⋯\+(\d+)',prompt).group(1));return n*(n+1)//2

def sa(topic,prompt,qno,q):
    if topic=='pnc':
        if qno==1:
            n=int(m(r'(\d+) distinct runners',prompt).group(1));return math.factorial(n)//2
        if qno==2:
            n=int(m(r'=([0-9]+)\?',prompt).group(1));return math.comb(n-1,4)
        if qno==3:
            n=int(m(r'committee of 3 is selected from (\d+)',prompt).group(1));return math.comb(n,3)
        if qno==4:
            n=int(m(r'circular seatings are possible for (\d+)',prompt).group(1));return math.factorial(n-1)
        a,b=map(int,m(r'move (\d+) steps east and (\d+) steps north',prompt).groups());return math.comb(a+b,a)
    if topic=='prob':
        if qno==1:
            n=int(m(r'spun (\d+) times',prompt).group(1));return 1-Fraction(4,5)**n
        if qno==2:
            a,b=map(int,m(r'contains (\d+) white and (\d+) black tokens',prompt).groups());return Fraction(math.comb(a,2),math.comb(a+b,2))
        if qno==3:
            target=int(m(r'sum is (\d+)',prompt).group(1));pairs=[(a,b) for a in range(1,7) for b in range(1,7) if a+b==target];return Fraction(sum(a==b for a,b in pairs),len(pairs))
        if qno==4:return Fraction(1,3)
        a,b=map(int,m(r'has (\d+) green and (\d+) yellow',prompt).groups());return Fraction(math.comb(a,2)+math.comb(b,2),math.comb(a+b,2))
    if topic=='sets':
        if qno==1:
            a,b,c=map(int,m(r'has (\d+) users of A, (\d+) users of B and (\d+) users of both',prompt).groups());return a+b-2*c
        if qno==2:
            a,b,c,ab,ac,bc,abc=map(int,m(r'Counts for sets A, B and C are (\d+), (\d+) and (\d+); pairwise overlaps AB, AC and BC are (\d+), (\d+) and (\d+); (\d+) are in all three',prompt).groups());return a+b+c-ab-ac-bc+abc
        if qno==3:
            total,a,b,c=map(int,m(r'In a group of (\d+), (\d+) study A, (\d+) study B and (\d+) study both',prompt).groups());return total-a-b+c
        if qno==4:
            a,b,c,t=map(int,m(r'Pairwise overlap counts are AB=(\d+), AC=(\d+), BC=(\d+); (\d+) people are in all three',prompt).groups());return a+b+c-3*t
        total,a,b,c=map(int,m(r'There are (\d+) people; (\d+) use A, (\d+) use B, and (\d+) use both',prompt).groups());return total-a-b+c
    if topic=='statistics':
        if qno==1:
            n,old,inc=map(int,m(r'mean of (\d+) observations is (\d+). One observation is increased by (\d+)',prompt).groups());return old+Fraction(inc,n)
        if qno==2:
            n,mean=map(int,m(r'mean of (\d+) values is (\d+)',prompt).groups());vals=ints(m(r'Three values are ([^.]+)',prompt).group(1));return n*mean-sum(vals)
        if qno==3:
            vals=list(map(int,m(r'median of ([\d, ]+)',prompt).group(1).split(', ')));return sorted(vals)[len(vals)//2]
        if qno==4:
            m1,m2=map(int,m(r'Ten workers average (\d+) units per shift. Two workers averaging (\d+) units',prompt).groups());return Fraction(10*m1+2*m2,12)
        n,mean,x=map(int,m(r'mean of (\d+) readings is (\d+). The reading (\d+) is removed',prompt).groups());return Fraction(n*mean-x,n-1)
    if topic=='matrices':
        if qno==1:
            a,d=map(int,m(r'det\(\[\[(\d+),2\],\[3,(\d+)\]\]\)',prompt).groups());return a*d-6
        if qno==2:
            d=int(m(r'determinant (\d+)',prompt).group(1));return Fraction(1,d)
        if qno==3:
            d,k=map(int,m(r'det\(A\)=(\d+), find det\((\d+)A\)',prompt).groups());return k*k*d
        if qno==4:
            tr,e=map(int,m(r'trace (\d+) and eigenvalues (\d+) and λ',prompt).groups());return tr-e
        d=int(m(r'det\(A\)=(\d+)',prompt).group(1));return d*d
    if topic=='functions':
        if qno==1:
            a,b,x=map(int,m(r'f\(x\)=(\d+)x\+(\d+), find f\((\d+)\)',prompt).groups());return a*x+b
        if qno==2:
            b,k=map(int,m(r'log_(\d+)\(x\)=(\d+)',prompt).groups());return b**k
        if qno==3:
            a,d,n=map(int,m(r'first term (\d+) and common difference (\d+). Find its (\d+)th term',prompt).groups());return a+(n-1)*d
        if qno==4:
            a,r=map(int,m(r'first term (\d+) and common ratio (\d+)',prompt).groups());n=int(m(r'first (\d+) terms',prompt).group(1));return a*(r**n-1)//(r-1)
        n=int(m(r'first (\d+) positive integers',prompt).group(1));return n*(n+1)//2
    raise ValueError(topic)

def derive(q,topic,qno):
    if topic=='di':
        fig=q['figures'][0]['spec']; rows=fig['rows']; col=fig['columns']
        if q['qtype']=='sa':
            row=next(r for r in rows if r[0]=='C');return int(row[3])-int(row[1])
        if 'total in April' in q['prompt']:return sum(int(r[1]) for r in rows)
        if 'percentage increase' in q['prompt']:
            rowname=re.search(r'row ([A-D])',q['prompt']).group(1);r=next(r for r in rows if r[0]==rowname);return Fraction((int(r[3])-int(r[1]))*100,int(r[1]))
        if 'ratio of the combined May' in q['prompt']:
            a=sum(int(r[2]) for r in rows);b=sum(int(r[3]) for r in rows);g=math.gcd(a,b);return f'{a//g}:{b//g}'
        diffs={r[0]:int(r[3])-int(r[1]) for r in rows};return max(diffs,key=diffs.get)
    if q['qtype']=='sa':return sa(topic,q['prompt'],qno,q)
    if topic=='pnc':return pnc(q['prompt'],qno)
    if topic=='prob':return prob(q['prompt'],qno)
    if topic=='sets':return sets_key(q['prompt'],qno)
    if topic=='statistics':return stat(q['prompt'],qno)
    if topic=='matrices':return matrix(q['prompt'],qno)
    if topic=='functions':return functions(q['prompt'],qno)
    return None

def equal(actual,expected):
    a,b=F(actual),F(expected)
    return a==b

def main():
    text=DATA.read_text();data=json.loads(text[text.index('{'):text.rindex('}')+1]);bank=data['bank']
    prefixes={'mmf-pnc-':'pnc','mmf-prob-':'prob','mmf-sets-':'sets','mmf-stat-':'statistics','mmf-mat-':'matrices','mmf-di-':'di','mmf-fun-':'functions'}
    checks=0;problems=[]
    for qid,q in bank.items():
        topic=next((v for k,v in prefixes.items() if qid.startswith(k)),None)
        if not topic:continue
        is_sa=qid.split('-')[-1].startswith('s')
        qno=int(qid.split('-')[-1][1:]) if is_sa else int(qid.split('-')[-1][1:])
        try: expected=derive(q,topic,qno)
        except Exception as e:
            problems.append(f'{qid}: could not independently derive: {e}');continue
        actual=q.get('answerText') if q['qtype']=='sa' else q['options'][q['answer']]
        if not equal(actual,expected):problems.append(f'{qid}: key {actual!r}, independent derivation {expected!r}')
        checks+=1
    if checks!=400:problems.append(f'expected 400 additional items, independently checked {checks}')
    if problems:
        print(f'{len(problems)} issue(s) across {checks} derived keys')
        for x in problems[:80]:print(' -',x)
        raise SystemExit(1)
    print(f'independently re-derived {checks} keys across the 16 additional Modern Maths full sets')

if __name__=='__main__':main()
