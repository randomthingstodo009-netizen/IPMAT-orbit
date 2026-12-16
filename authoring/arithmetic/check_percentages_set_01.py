"""Independent rational-number answer checks for the unpublished draft."""
import json
from fractions import Fraction as F
from pathlib import Path

pack = json.loads(Path(__file__).with_name('percentages-set-01.json').read_text())
paper, bank = pack['paper'], pack['bank']
ids = [q for s in paper['sections'] for q in s['questionIds']]
assert paper['questionCount'] == 25 and len(ids) == len(set(ids)) == len(bank) == 25
assert [s['qtype'] for s in paper['sections']] == ['mcq', 'sa']
assert [s['count'] for s in paper['sections']] == [15, 10]
checks = {
  1: ((1800-F(5,100)*12000)/F(20,100), 6000),
  2: (F(1,2), F(1,2)),
  3: (1-F(108,100)/(F(160,100)*F(90,100)), F(1,4)),
  4: (F(855)/(F(1,10)*F(9,10)*F(95,100)), 10000),
  5: (F(2325)/(F(90,100)*F(125,100)+F(120,100)), 1000),
  6: (F(28,58), F(14,29)),
  7: (F(18,100)/F(40,100), F(45,100)),
  8: (100*F(5,205), F(100,41)),
  9: (F(40,100)*F(30)/F(15,100)+12, 92),
  10: (70+65-2*F(65*60,100), 57),
  11: (F(50*30,100)/F(20,100)-50, 25),
  12: (F(600)/(F(5)/(1/F(4,5)-1)), 30),
  13: (F(5,100)/F(15,100), F(1,3)),
  14: (100*(1-F(900)/(F(5,4)*750)), 4),
  15: (F(80*25,100)/F(100*20,100), 1),
  16: (F(2,17)*170000, 20000),
  17: (30*30, 900),
  18: (F(16)*F(9,4), 36),
  19: (F(12)/F(3,4), 16),
  20: ((F(132,120)-1)*100, 10),
  21: (F(440)/(F(120,100)*F(110,100)-F(130,100)), 22000),
  22: (F(300)/F(2,100)*F(4,5), 12000),
  23: (F(144-96,96)*100, 50),
  24: (F(4560)/(F(96,100)*F(95,100)), 5000),
  25: (F(500)/(1-F(80,100)*F(75,100)), 1250),
}
for number, (actual, expected) in checks.items():
    assert actual == expected, (number, actual, expected)
key = ['₹6,000', '50%', '25%', '10000', '₹1,000', '14/29', '45%', '100/41%', '92', '57%', '25 litres', '₹30', '1/3', '4%', '1:1', '20000', '30', '36', '16', '10', '22000', '12000', '50', '5000', '1250']
for i, qid in enumerate(ids):
    q = bank[qid]
    answer = q['options'][q['answer']] if q['qtype'] == 'mcq' else q['answerText']
    assert answer == key[i], (i + 1, answer, key[i])
    assert q['explanation'].strip() and q['prompt'].strip()
print('25 answer, structure and rational-calculation checks passed')
