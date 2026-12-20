"""Independent arithmetic and boundary screens; not a novelty/difficulty certification."""
import json,math
from fractions import Fraction
from pathlib import Path
items=json.loads(Path(__file__).with_name('inequalities-wave02-candidates.json').read_text())['items']
q={x['id']:x for x in items}
def a(n):
 t=q[f'inequalities-wave02-{n:02}']; return t['options'][t['answer']] if t['qtype']=='mcq' else t['answerText']
assert a(1)=='(3 + 2√2)/8' and abs((1/(8*math.sqrt(2)/(2+math.sqrt(2)))+1/(8/(2+math.sqrt(2))))-(3+2*math.sqrt(2))/8)<1e-12
assert a(2)=='4' and 1*(3-1)**2==4
assert sum(x*x-6*x+5<=abs(x-3) for x in range(-20,21))==5 and a(3)=='5'
for x in [Fraction(-4),Fraction(-2),Fraction(-3,2),Fraction(-1,2),Fraction(0),Fraction(1),Fraction(3,2)]:
 assert (Fraction(1,2)<x/(x+1)<2)==(x< -2 or x>1)
assert a(4)=='(−∞, −2) ∪ (1, ∞)' and 4*4+3*3==25 and 4-3>=1 and a(5)=='7'
assert sum(abs(abs(x-2)-3)<=1 for x in range(-20,21))==6 and a(6)=='6'
assert 1+1+Fraction(1,2)==Fraction(5,2) and a(7)=='5/2'
assert 8+2==10 and 8*2==16 and a(8)=='4'
for x in [-2,-1,0,1,2,3,4,10]:
 assert ((x>=-1 and math.sqrt(x+1)>=x-1) if x>=-1 else False)==(-1<=x<=3)
assert a(9)=='[−1, 3]' and abs(1-1)-abs(1-4)==-3 and abs(4-1)-abs(4-4)==3 and a(10)=='[−3, 3]'
for e in [.1,.01,.001]:
 x,y,z=4-2*e,4-e,4+3*e
 assert 0<x<y<z and abs(x+y+z-12)<1e-9 and x*y<16
assert a(11)=='Its supremum is 16 but it has no maximum'
assert [x for x in range(1,11) if x+9/x<=10 and x+4/x>=5]==[1,4,5,6,7,8,9] and a(12)=='5'
assert max(x*x-2*x for x in [-1,1])==3 and a(13)=='3'
x=3*math.sqrt(2);y=3/math.sqrt(2)
assert abs(x*y-9)<1e-12 and abs(min(x,2*y)-3*math.sqrt(2))<1e-12 and a(14)=='3√2'
assert sum((2*2)/(2+2) for _ in range(3))==3 and a(15)=='3'
assert a(16)=='2'
for x in [0,1.5,2.5,3,4]:
 assert (2/(x-1)>1/(x-2))==((1<x<2) or x>3)
assert a(17)=='(1, 2) ∪ (3, ∞)'
ks=[k for k in range(11) if sum((x-2)**2+1<=k for x in range(-20,21))==3]
assert ks==[2,3,4] and a(18)=='3'
for e in [.1,.01]:
 x,y=(6-e)/2,e
 assert x+y<=4 and 2*x+y<=6 and x-2*y<3
assert a(19)=='Its supremum is 3 but it has no maximum'
assert sum(x+y<=10 and x-y>=2 for x in range(1,11) for y in range(1,11))==16 and a(20)=='16'
assert sum(Fraction(1,n)+Fraction(1,n+1)>Fraction(1,4) for n in range(1,100))==7 and a(21)=='7'
assert [n for n in range(-1,30) if math.sqrt(n+1)>n-3]==list(range(-1,6)) and a(22)=='7'
assert [k for k in range(-10,11) if k>1 and 2*k-6>=0]==list(range(3,11)) and a(23)=='8'
assert [n for n in range(-20,21) if Fraction(2)**n+Fraction(2)**(-n)<=Fraction(17,4)]==[-2,-1,0,1,2] and a(24)=='5'
assert [n for n in range(-30,31) if n*n-5*n+4>=0 and n*n-5*n-14<0]==[-1,0,1,4,5,6] and a(25)=='6'
print('25 inequalities draft keys screened; editorial and novelty review remain required.')
pairs=[(a,b) for a in range(1,31) for b in range(1,31) if abs(a-b)<=3 and 20<=a*b<=30]
assert len(pairs)==9 and a(26)=='9'
assert Fraction(2+2*8,2*2+8)==Fraction(3,2) and a(27)=='3/2'
x=3+math.sqrt(3)
assert abs((x*x-4*x+5)-(5+2*math.sqrt(3)))<1e-10 and abs((-x*x+8*x-7)-(5+2*math.sqrt(3)))<1e-10 and a(28)=='5 + 2√3'
assert Fraction(3)*Fraction(3,2)**2==Fraction(27,4) and a(29)=='27/4'
print('29 inequalities drafts screened; further editorial review is required.')
assert abs(2*((math.sqrt(5)-1)/2+2-(math.sqrt(5)+1)/2)-2)<1e-10 and a(30)=='2'
for x in [-4,-1,0,.5,1.5,2,3]:assert (x/(x-1)>=abs(x))==(x==0 or 1<x<=2)
assert a(31)=='{0} ∪ (1, 2]'
print('Thirty-one inequalities drafts screened; novelty and quality review remain necessary.')
