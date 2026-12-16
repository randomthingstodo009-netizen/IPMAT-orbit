"""Original ratio, proportion and partnership practice."""
import json
from pathlib import Path
mcq = [('A invests ₹40,000 for a year. B invests ₹60,000 for the first four months and ₹30,000 for the remaining eight. C invests ₹20,000 for the last six '
  "months. A first receives 10% of a ₹45,000 annual profit for management; the balance is divided by capital-months. What is A's total share?",
  ['₹22,500', '₹24,000', '₹18,000', '₹20,250'],
  0,
  "Capital-months are 480000:480000:120000 = 4:4:1. A first receives ₹4,500; A's share of the remaining ₹40,500 is 4/9 × 40500 = ₹18,000. Total "
  '₹22,500.'),
 ('Three siblings initially hold money in the ratio 4:5:6. B gives ₹30 to A, then C gives ₹20 to B. A and B now have equal amounts. How much does C '
  'now have?',
  ['₹200', '₹220', '₹240', '₹180'],
  1,
  'With initial amounts 4k, 5k and 6k, equality gives 4k + 30 = 5k − 10, so k = 40. C has 6 × 40 − 20 = ₹220.'),
 ("The price of A is 25% above that of B. A buyer spends equal amounts on A and B, then A's price rises by 20% and B's falls by 20%. Without "
  'changing quantities, by what percentage does the total bill change?',
  ['4% increase', '5% decrease', '0%', '2% increase'],
  2,
  'The initial expenditure on each item is equal. The two expenditures change by +20% and −20%, so their equal-weighted net change is 0%. The '
  'relative prices determine quantities, but do not alter this conclusion.'),
 ('A father and daughter currently have ages in the ratio 7:2. Six years ago their ages were in the ratio 5:1. What will the ratio of their ages be '
  'four years from now?',
  ['5:2', '3:1', '7:3', '4:1'],
  1,
  'Let the present ages be 7k and 2k. Six years ago, 7k − 6 = 5(2k − 6), so k = 8. Their present ages are 56 and 16, and in four years their ages '
  'will be 60 and 20, giving 3:1.'),
 ('Three printers P, Q and R have output rates in the ratio 2:3:5. P and Q work for four hours, then Q and R work for two hours. The total output is '
  '720 pages. How many pages did R print?',
  ['200', '240', '300', '180'],
  0,
  'If one rate unit is k pages/hour, output is 4(2 + 3)k + 2(3 + 5)k = 36k = 720, so k = 20. R works two hours at 5k per hour and prints 200 pages.'),
 ("A company divides a bonus among A, B and C in the ratio of their individual sales. A's sales are 20% higher than B's, and C's are 25% lower than "
  "A's. If C receives ₹9,000, what is the total bonus?",
  ['₹30,000', '₹31,000', '₹27,000', '₹28,000'],
  1,
  "Taking B's sales as 10 units gives A = 12 and C = 9. The bonus ratio is 12:10:9. Nine units equal ₹9,000; all 31 units total ₹31,000."),
 ('A sum is split among A, B and C in the ratio 2:3:5. A saves half, B saves one third, and C saves one fifth of their respective shares. Their '
  'combined spending is ₹3,500. How much was the original sum?',
  ['₹4,000', '₹4,500', '₹5,000', '₹6,000'],
  2,
  'If shares are 2k, 3k and 5k, savings are k each, so spending is 7k. Thus k = 500 and the initial sum 10k = ₹5,000.'),
 ('A and B invest for 12 months. A begins with ₹60,000 but withdraws one third after four months. B invests a constant amount and receives 3/7 of '
  "their profit, divided by capital-months. What is B's constant investment?",
  ['₹40,000', '₹45,000', '₹30,000', '₹35,000'],
  3,
  'A contributes 60000 × 4 + 40000 × 8 = 560000 capital-months. Since B:A = 3:4, B contributes 420000 capital-months, corresponding to ₹35,000 for '
  '12 months.'),
 ('An alloy contains copper and zinc in the ratio 7:3 by mass. Eight kg of the alloy are removed, then 6 kg of zinc added; the final copper-to-zinc '
  'ratio is 7:5. What was the original mass?',
  ['38 kg', '42 kg', '30 kg', '36 kg'],
  0,
  'After removing well-mixed alloy, write the remaining masses as 7k and 3k. The condition 5(7k) = 7(3k + 6) gives k = 3. The remaining alloy '
  'weighed 30 kg; originally it weighed 38 kg.'),
 ("A map uses a scale of 1:50,000. A rectangular park measures 4 cm by 2.5 cm on the map. If a path covers 10% of the real park's area, how many "
  'hectares does the path cover? Use 1 hectare = 10,000 square metres.',
  ['5', '25', '2', '2.5'],
  1,
  'The dimensions are 2000 m and 1250 m. The real area is 2,500,000 m² = 250 hectares. Ten percent is 25 hectares.'),
 ('A and B start a business with capitals in the ratio 3:4. After six months A doubles the capital while B reduces it by one quarter. At year-end '
  'their profit is shared by capital-months. What is A:B in profit?',
  ['3:2', '1:1', '9:7', '7:6'],
  2,
  'Take the initial capitals as 3k and 4k. A contributes 3k × 6 + 6k × 6 = 54k-months; B contributes 4k × 6 + 3k × 6 = 42k-months. The ratio is '
  '9:7.'),
 ('A number is divided into three positive parts inversely proportional to 2, 3 and 6. If the largest part exceeds the smallest by 80, what is the '
  'number?',
  ['260', '200', '220', '240'],
  3,
  'The parts are proportional to 1/2:1/3:1/6 = 3:2:1. Their difference is 2 units = 80, so the total is 6 units = 240.'),
 ('A team plays 22 matches. Its numbers of wins and draws are in the ratio 3:2; the rest are losses. A win earns 3 points, a draw 1 point, and a '
  'loss none. If the team earns 44 points, what fraction of its matches are losses?',
  ['1/11', '1/9', '2/11', '3/11'],
  0,
  'Write wins and draws as 3k and 2k. The points total is 3(3k) + 2k = 11k = 44, so k = 4. The team wins 12 and draws 8, leaving 2 losses out of 22, '
  'or 1/11.'),
 ('A can complete a task in 12 days and B in 18 days. They work together for three days and then A works alone to finish it. If ₹8,100 is paid in '
  "proportion to work done, what is B's share?",
  ['₹900', '₹1,350', '₹1,800', '₹2,700'],
  1,
  'B works three days at 1/18 of the task per day, doing 1/6 of the whole. The payment in proportion to work gives B 8100/6 = ₹1,350.'),
 ('Two trains travel equal distances. Their speeds are in the ratio 5:6. The faster train waits 20 minutes en route but still finishes 10 minutes '
  'earlier. How many minutes does the slower train take?',
  ['150', '165', '180', '210'],
  2,
  'Moving times are in ratio 6:5. The slower moving time exceeds the faster moving time by 20 + 10 = 30 minutes, so one ratio unit is 30 minutes. '
  'The slower train takes 6 × 30 = 180 minutes.'),
 ('A box has ₹1, ₹2 and ₹5 coins in the ratio 5:4:3 by number. The value of the ₹5 coins exceeds the value of the ₹1 coins by ₹100. How many coins '
  'are in the box?',
  ['144', '100', '110', '120'],
  3,
  'Let the counts be 5k, 4k and 3k. The values differ by 15k − 5k = 10k = 100, so k = 10. The total number is 12k = 120.'),
 ('For positive x and y, x:y = 1:4. Their arithmetic mean exceeds their geometric mean by 3. What is x + y?',
  ['30', '40', '15', '20'],
  0,
  'Set x = k and y = 4k. Their arithmetic mean is 5k/2 and geometric mean is 2k. Thus k/2 = 3, so k = 6 and x + y = 30.'),
 ("The monthly salaries of A and B are in the ratio 5:4, and their monthly expenses are in the ratio 7:5. Each saves ₹6,000 a month. What is A's "
  'salary?',
  ['₹36,000', '₹20,000', '₹24,000', '₹30,000'],
  1,
  'Let salaries be 5k, 4k and expenses 7h, 5h. Subtracting the equal-saving equations gives k = 2h. Then 4k − 5h = 3h = 6000, so h = 2000 and A '
  'earns 5k = ₹20,000.'),
 ('Three numbers have ratio 2:3:4. If their product is 81,000, what is the greatest number?',
  ['40', '50', '60', '80'],
  2,
  'The numbers are 2k, 3k and 4k, so their product is 24k³ = 81000. Thus k³ = 3375 and k = 15. The greatest is 4k = 60.'),
 ("A, B and C share ₹15,000. The ratio of A's share to B's is 4:5, while B's share to C's is 10:7. After A transfers ₹500 to C, what is the ratio of "
  "A's share to C's?",
  ['7:8', '8:9', '41:49', '43:47'],
  3,
  'The initial ratio is 8:10:7, totalling 25 units; each unit is ₹600. A begins with ₹4,800 and C ₹4,200. After the transfer they have ₹4,300 and '
  '₹4,700, a ratio 43:47.')]
sa = [('A invests ₹30,000 for a full year. B joins after some whole number of months, invests ₹40,000, and stays until the end of the year. If B receives '
  '40% of the profit under capital-month sharing, how many months after A did B join?',
  '6',
  "A contributes 30,000 × 12 = 360,000 capital-months. B's 40% share means B:A = 2:3, so B contributes 240,000 capital-months. At ₹40,000, B invests "
  'for six months and joins six months after A.'),
 ('Three positive quantities are in the ratio 4:7:9. If 20 is added to each, the largest is twice the smallest. Find their original total.',
  '400',
  'Write the quantities as 4k, 7k and 9k. The condition 9k + 20 = 2(4k + 20) gives k = 20. Their total is 20k = 400.'),
 ('A and B complete a contract. A works 12 days and B works 15 days, and their hourly efficiencies are in the ratio 5:4. A works 8 hours a day; B '
  "works 6 hours a day. A total of ₹28,000 is divided in proportion to work. Find A's share in rupees.",
  '16000',
  'Their work contributions are 12 × 8 × 5 : 15 × 6 × 4 = 480:360 = 4:3. Thus A receives 4/7 of ₹28,000, or ₹16,000.'),
 ('A sum is divided between A and B. After A spends 25% and B spends 40% of their shares, their remaining amounts are equal. The original total was '
  "₹18,000. What was B's original share in rupees?",
  '10000',
  "Let original shares be A and B. Equality gives 0.75A = 0.60B, so A:B = 4:5. B's share is 5/9 × 18000 = ₹10,000."),
 ('Two positive integers are in the ratio 4:9. Their sum is greater than 100 and less than 150, and their greatest common divisor is a perfect '
  'square. Find the larger integer.',
  '81',
  'Write the integers as 4k and 9k. Their gcd is k, since 4 and 9 are coprime. The sum condition gives 100 < 13k < 150, so k is 8, 9, 10 or 11. Only '
  '9 is a perfect square; the larger integer is 9 × 9 = 81.')]
assert len(mcq)==20 and len(sa)==5
ids=[f'b2-arith-rpp-exam02-q{i:02d}' for i in range(1,26)]
paper={'id':'b2-arith-ratio-exam-02','kind':'practice','subject':'QA','area':'Arithmetic','subtopic':'Ratio, Proportion & Partnership','exam':'IIM Indore level practice','title':'Ratio, Proportion & Partnership | Indore Practice 02','subtitle':'25 original questions · 20 MCQs + 5 short answer · 42 minutes','note':'Original practice inspired by IIM Indore arithmetic styles, not official questions. One shared 42-minute timer. MCQ: +4, -1; short answer: +4, no negative marking.','durationMin':42,'questionCount':25,'sections':[{'key':'mcq','short':'MCQ','label':'Ratio & partnership: multiple choice','qtype':'mcq','count':20,'durationMin':27,'questionIds':ids[:20]},{'key':'sa','short':'SA','label':'Ratio & partnership: short answer','qtype':'sa','count':5,'durationMin':15,'questionIds':ids[20:]}]}
bank={}
for i,(prompt,options,answer,explanation) in enumerate(mcq):
 qid=ids[i];shift=(answer-i%4)%4;options=options[shift:]+options[:shift];answer=(answer-shift)%4
 bank[qid]={'id':qid,'qtype':'mcq','topic':'Ratio, Proportion & Partnership','prompt':prompt,'options':options,'answer':answer,'explanation':explanation}
for i,(prompt,answer,explanation) in enumerate(sa,20):
 qid=ids[i];bank[qid]={'id':qid,'qtype':'sa','topic':'Ratio, Proportion & Partnership','prompt':prompt,'answerText':answer,'explanation':explanation}
Path(__file__).with_suffix('.json').write_text(json.dumps({'version':1,'paper':paper,'bank':bank},ensure_ascii=False,indent=2)+'\n')
