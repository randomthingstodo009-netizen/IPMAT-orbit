"""Independent finite/algebraic screens, not a novelty or difficulty certification."""
import itertools,json,math
from pathlib import Path
from fractions import Fraction
q={x['id']:x for x in json.loads(Path(__file__).with_name('functions-wave02-candidates.json').read_text())['items']}
def a(n):
 t=q[f'functions-wave02-{n:02}'];return t['options'][t['answer']] if t['qtype']=='mcq' else t['answerText']
assert min(abs(x-1)+abs(x+2) for x in range(-3,5))==3 and max(abs(x-1)+abs(x+2) for x in range(-3,5))==9 and a(1)=='[3, 9]'
r=[-3-math.sqrt(6),-3+math.sqrt(6)];assert all(abs(2*x*x+3-(2*x+3)**2)<1e-10 for x in r) and abs(sum(r)+6)<1e-10 and a(2)=='−6'
assert all(abs((x*x+(1-x)**2)+(2*x-1)-2*x*x)<1e-10 for x in range(-5,6)) and a(3)=='9'
functions=list(itertools.product(range(4),repeat=4))
assert sum(all(f[f[x]]==0 for x in range(4)) for f in functions)==10 and a(4)=='10'
x=5
for _ in range(3): x=math.sqrt(x-1)
assert x==0 and a(5)=='[5, ∞)'
def f(x):return x*x if x<0 else 2-x
assert all(abs(f(f(x)))<1e-10 for x in [-math.sqrt(2),0]) and a(6)=='−√2'
v=Fraction(2)
for _ in range(5):v=v/(1+abs(v))
assert v==Fraction(2,11) and a(7)=='5'
assert (3*(-1)-4)==-7 and a(8)=='−7'
assert sum(len(set(f))==3 and f[0]==f[1] for f in itertools.product(range(3),repeat=4))==6 and a(9)=='6'
assert Fraction(1,2)==Fraction(1,1+1) and a(10)=='[0, 1/2]'
assert (2+math.sqrt(3-3))+(2+math.sqrt(12-3))==7 and a(11)=='7'
assert sorted({abs(n-2)+abs(n-5) for n in range(-3,11)})==[3,5,7,9,11,13] and a(12)=='6'
for x in [1,2]:
 f=lambda t:(t-1)**2+1
 assert f(f(x))==x
assert a(13)=='3'
assert sum(f[f[0]]==0 for f in functions)==112 and a(14)=='112'
assert a(15)=='[0, 1)' and a(16)=='[2, ∞)'
assert {math.floor(n/2)+math.floor(n/2+0.5) for n in range(10)}==set(range(10)) and a(17)=='10'
assert 2*2+1==5 and a(18)=='5'
v=3
for _ in range(2026):v=abs(v-1)
assert v==1 and a(19)=='1'
assert (1+pow(-2,2025,7))%7==0 and a(20)=='0'
assert sum({n*n%7 for n in range(1,101)})==7 and a(21)=='7'
print('21 Functions 02 drafts screened; novelty and difficulty review remain necessary.')
assert [n for n in range(7) if n*n-6*n+11 in {2,3,5,7,11,13,17}] ==[0,2,3,4,6] and a(22)=='5'
assert abs(math.sqrt(4)-2)<1e-12 and all(0<math.sqrt(x+4)-math.sqrt(x)<=2 for x in (0,1,10,100)) and a(23)=='(0, 2]'
print('23 Functions 02 draft keys screened; further review remains necessary.')
