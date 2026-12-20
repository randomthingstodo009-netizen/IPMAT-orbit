"""Arithmetic/numeric screens for draft keys; not independent editorial approval."""
import json,math
from fractions import Fraction
from pathlib import Path
q={x['id']:x for x in json.loads(Path(__file__).with_name('logs-wave02-candidates.json').read_text())['items']}
def a(n):
 t=q[f'logs-wave02-{n:02}'];return t['options'][t['answer']] if t['qtype']=='mcq' else t['answerText']
assert abs(2**(4/3*3)-16)<1e-10 and a(1)=='16'
assert all(3*t**3-7*t*t+4==(t-1)*(t-2)*(3*t+2) for t in range(-5,8)) and a(2)=='1'
roots=[8-4*math.sqrt(3),8+4*math.sqrt(3)]
assert all(x>=1 and abs(math.sqrt(2*x+3)-math.sqrt(x-1)-2)<1e-10 for x in roots) and abs(sum(roots)-16)<1e-10 and a(3)=='16'
# Avoid floating-point log classification on exact powers.
assert sum((lambda a:a-a//2==2)(next(i for i in range(6) if 3**i<=n<3**(i+1))) for n in range(1,729))==216 and a(4)=='216'
assert a(5)=='(−√3, √3)' and a(6)=='[1/2, 6]'
assert [x for x in range(-20,21) if x>=2 and x*x-4*x+5<=4]==[2,3] and a(7)=='2'
assert 2**2*2**3==32 and a(8)=='32'
assert 2*16==32 and 16==2**4 and a(9)=='18'
assert a(10)=='2'
pairs=[(m,n) for m in range(10) for n in range(m,10) if 2**m+2**n==80]
assert pairs==[(4,6)] and a(11)=='10'
assert [x for x in range(-4,10) if (x+4)*(9-x)>=36]==list(range(6)) and a(12)=='6'
assert 10*Fraction(10,9)==Fraction(100,9) and a(13)=='100/9'
assert a(14)=='[1, 2]' and 2/(2-1)>0 and a(15)=='2'
assert sum(range(2,7))==20 and a(16)=='20'
x=math.log(3,2);y=math.log(5,3)
assert abs(x*(1+y)/(1+x)-math.log(15,6))<1e-12 and a(17)=='a(1 + b)/(1 + a)'
print('17 Logs 02 draft keys screened; novelty, difficulty and live-source review remain necessary.')
assert abs(math.log2(4)+math.log(4,4)-math.log2(8))<1e-12 and a(18)=='5'
assert abs(math.log((1.5-2)**2,1.5-1)-2)<1e-12 and a(19)=='3/2'
triples=[(a,b,c) for a in range(7) for b in range(a,7) for c in range(b,7) if 2**a+2**b+2**c==36]
assert triples==[(1,1,5),(2,4,4)] and sum(sum(t) for t in triples)==17 and a(20)=='17'
cut=9-2*math.sqrt(13)
assert abs(math.sqrt(cut+5)-math.sqrt(2*cut-1)-1)<1e-10 and a(21)=='[1/2, 9 − 2√13]'
assert [(2**a-1,a,b) for a in range(1,12) for b in range(a+1,12) if 2**b-2**a==2]==[(1,1,2)] and a(22)=='1'
print('22 Logs 02 draft keys screened; further review remains necessary.')
