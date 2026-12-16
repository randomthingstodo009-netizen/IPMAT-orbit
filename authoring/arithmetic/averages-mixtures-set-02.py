"""Original, multi-step averages, mixtures and alligation practice."""
import json
from pathlib import Path
mcq = [('Nine distinct positive integers have average 24. Their greatest is 32. After the greatest and the least are removed, the remaining seven average '
  '25. What is the least integer?',
  ['9', '10', '7', '8'],
  0,
  'The nine sum to 216 and the middle seven sum to 175. The two removed numbers total 41, so the least is 41 − 32 = 9. For instance 9, 20, 22, 24, '
  '25, 27, 28, 29, 32 satisfies the conditions.'),
 ("In a group of 50 candidates, 40% are women. The men's mean score is 10 marks less than the women's. After five men leave, the remaining men's "
  'mean rises by 2 marks. If the original group mean was 72, what was the mean score of the five men who left?',
  ['56', '58', '60', '54'],
  1,
  "Let the women's mean be w; men's is w − 10. The weighted mean gives 0.4w + 0.6(w − 10) = 72, so w = 78 and the 30 men averaged 68. The remaining "
  '25 average 70; the five removed average (30 × 68 − 25 × 70)/5 = 58.'),
 ('A merchant blends 20 kg of grain costing ₹48 per kg with 30 kg costing ₹60 per kg. Before selling, 10% of the blended mass is lost. At what price '
  'per kg of the remainder must it be sold to make a 20% profit on the original cost?',
  ['₹70.40', '₹72', '₹73.60', '₹76.80'],
  2,
  'Original cost is 20 × 48 + 30 × 60 = ₹2760. After loss 45 kg remain; a 20% profit requires revenue ₹3312, so the selling price is 3312/45 = '
  '₹73.60 per kg.'),
 ('A container initially has 60 litres of a well-mixed milk-water blend in the ratio 2:1. Fifteen litres are removed and replaced with water. After '
  'mixing again, a further 20 litres are removed. How many litres of milk remain?',
  ['24', '15', '18', '20'],
  3,
  'After the first removal 30 litres of milk remain; replacing the removed volume restores the total to 60 litres. The second removal takes one '
  'third of that milk, leaving 20 litres.'),
 ('The mean of five consecutive odd integers is 31. What is the mean of the squares of the smallest and largest of them?',
  ['977', '985', '997', '961'],
  0,
  'The integers run from 27 to 35. The required mean is (27² + 35²)/2 = (729 + 1225)/2 = 977.'),
 ('Two acid solutions are mixed in the ratio 2:3 by volume. The first is 20% acid. After 10 litres of pure acid are added to 50 litres of the blend, '
  'the resulting concentration is 50%. What was the acid percentage in the second solution?',
  ['50%', '160/3%', '55%', '45%'],
  1,
  'The final 60 litres contain 30 litres of acid, so the original blend contained 20 litres. Of the original blend, 20 litres of the first solution '
  'contain 4 litres of acid. The remaining 16 litres of acid are in 30 litres of the second solution, giving 160/3%.'),
 ("A batter's average score over 20 innings is 42. In the next three innings the scores are in arithmetic progression with common difference 8, and "
  'the new total over all 23 innings is 1020. What is the highest of those three scores?',
  ['60', '64', '68', '72'],
  2,
  'The next three scores total 1020 − 20 × 42 = 180. The middle score is 60, and the highest is 68.'),
 ('An 80-litre tank holds a 25% saline solution. Twenty litres are removed, replaced with water, and the contents mixed. Then 16 litres are removed '
  'and replaced with pure salt solution. What percentage of the final 80 litres is salt? Assume additive volumes.',
  ['40%', '31%', '32%', '35%'],
  3,
  'Initially there are 20 litres of salt. The first replacement leaves 15 litres. The second removal leaves 15 × 64/80 = 12 litres; adding 16 litres '
  'of pure salt gives 28 litres in 80, or 35%.'),
 ('Two classes have mean scores 24 and 36. Their combined mean is 29. After six students scoring 36 each join the second class, the combined mean '
  'becomes 30. How many students were originally in the first class?',
  ['21', '24', '28', '18'],
  0,
  'The original class sizes are in ratio (36 − 29):(29 − 24) = 7:5. If their total was n, then (29n + 6 × 36)/(n + 6) = 30, giving n = 36. The first '
  'class had 7/12 × 36 = 21 students.'),
 ('The mean of 12 recorded values is 25. Two values were recorded incorrectly: 48 was entered as 84, while another value was entered as 15 instead '
  'of its true value. After both errors are corrected, the mean is 23. What was the other true value?',
  ['24', '27', '30', '21'],
  1,
  'The recorded sum is 300 and the true sum is 276. Correcting the first error subtracts 36, so the other correction must add 12. The second true '
  'value is 15 + 12 = 27.'),
 ('A dealer blends tea costing ₹200/kg and ₹320/kg, then sells the blend at ₹294/kg for a 20% profit on cost. If 8 kg of the dearer tea was used, '
  'how many kilograms of the cheaper tea were used?',
  ['10', '12', '40/3', '15'],
  2,
  "The blend's cost is 294/1.2 = ₹245/kg. Equating costs gives 200x + 320 × 8 = 245(x + 8), so 45x = 600 and x = 40/3 kg."),
 ('Twelve numbers have mean 20. The first five average 16, the last eight average 23, and the fifth number is counted in both groups. If the sixth '
  'number is 18, what is the average of the other eleven numbers?',
  ['21', '224/11', '20', '222/11'],
  3,
  'The total of all twelve is 240. Removing the sixth leaves 222, so the other eleven average 222/11. The overlap is consistent: the fifth is 5 × 16 '
  '+ 8 × 23 − 240 = 24.'),
 ('A jar contains red and blue balls. The proportion of red is initially 3/8. Twelve red balls are added, then 8 blue balls are removed; the two '
  'colours are equally numerous. How many balls were initially in the jar?',
  ['80', '96', '64', '72'],
  0,
  'Initially the numbers are 3k and 5k. The final equality is 3k + 12 = 5k − 8, so k = 10 and the original total is 8k = 80.'),
 ('A car travels equal distances at 40 km/h and 60 km/h, with a 15-minute stop between them. Its overall average speed including the stop is 40 '
  'km/h. How many kilometres does it travel in total?',
  ['24', '30', '36', '40'],
  1,
  'If each leg is d km, moving time is d/40 + d/60 = d/24 hours. The condition 2d/(d/24 + 1/4) = 40 gives d = 15; total distance is 30 km.'),
 ('For a year, average monthly expenditure in the first four months is ₹18,000 and in the last eight months ₹21,000. Income is ₹25,000 each month. '
  'If the savings in the first four months are then invested at 10% simple interest per annum for six months, what is the total savings plus this '
  'interest for the year?',
  ['₹60,000', '₹61,000', '₹61,400', '₹62,800'],
  2,
  "Income is ₹300,000 and expenditure is 4 × 18000 + 8 × 21000 = ₹240,000, leaving ₹60,000 savings. The first four months' savings are ₹28,000; six "
  "months' interest is 28000 × 0.10 × 1/2 = ₹1,400. Total is ₹61,400."),
 ('A vessel contains 40 litres of a 60% alcohol solution. A quantity is removed and replaced with water; the operation is repeated with the same '
  'quantity after thorough mixing. If the resulting concentration is 33.75%, how many litres were removed each time?',
  ['12', '5', '8', '10'],
  3,
  'If x litres are replaced each time, 0.60(1 − x/40)² = 0.3375. Hence (1 − x/40)² = 9/16. Since 0 ≤ x ≤ 40, 1 − x/40 = 3/4 and x = 10.'),
 ('The mean of nine numbers is 17. The mean of the first five is 14, and the mean of the last five is 20. What is the fifth number?',
  ['17', '18', '15', '16'],
  0,
  'The two five-number sums count the fifth number twice. Thus it equals 5 × 14 + 5 × 20 − 9 × 17 = 17.'),
 ('A 40-litre vessel contains milk and water in the ratio 3:2. Ten litres are removed, then 10 litres of milk added. After mixing, 8 litres of the '
  'new mixture are removed. How much water remains?',
  ['8 litres', '9.6 litres', '10 litres', '12 litres'],
  1,
  'The first removal leaves 18 litres of milk and 12 of water. Adding milk restores 40 litres. The second removal removes one fifth of each '
  'component, leaving 12 × 4/5 = 9.6 litres of water.'),
 ('A student averages 68 over five equally weighted tests. The three scores other than the highest and lowest average 70, and the highest exceeds '
  'the lowest by 40. What is the difference between the sixth-test score needed to bring the six-test average to 72 and the highest of the original '
  'five scores?',
  ['3', '5', '7', '9'],
  2,
  'The original five total 340; the three middle scores total 210, so the highest and lowest sum to 130. With difference 40, the highest is 85. The '
  'sixth score must be 6 × 72 − 340 = 92, which exceeds 85 by 7.'),
 ('A laboratory has 100 litres of 40% acid. It adds x litres of 70% acid, then adds 10 litres of water, producing a 50% acid solution. Find x.',
  ['80', '50', '60', '75'],
  3,
  'The final acid balance is 40 + 0.7x = 0.5(110 + x). Thus 0.2x = 15 and x = 75 litres.')]
sa = [('Seven numbers have average 24. Two of them, whose difference is 13, are replaced by 24 and 30; the new average is 25. What is the smaller of the '
  'two removed numbers?',
  '17',
  'The total increases by 7. The removed pair therefore sums to 24 + 30 − 7 = 47. With difference 13, the smaller is (47 − 13)/2 = 17.'),
 ('A 50-litre solution contains 20% salt. Five litres of the well-mixed solution are removed, and then pure water is evaporated until the salt '
  'concentration is 25%. How many litres of water evaporate?',
  '9',
  'After removal 9 litres of salt remain in 45 litres of solution. At 25% concentration the final volume is 36 litres, so 45 − 36 = 9 litres of '
  'water evaporate.'),
 ('The average of three numbers is 20. If the first is increased by 20%, the second by 25%, and the third is unchanged, their new average is 23. If '
  'the first number is 20, what is the second?',
  '20',
  'The total increase is 3 × (23 − 20) = 9. The first increases by 4; the second increases by 5, which is 25% of 20.'),
 ('A 50-litre drink contains 30 litres of juice and 20 litres of water. Ten litres are removed and replaced by water. After thorough mixing, how '
  'many litres of this new mixture must be removed and replaced by pure juice to make the final juice concentration 58.4%?',
  '10',
  'After the first replacement, 24 litres of juice remain in 50 litres. If x litres of this 48% mixture are replaced by juice, the final juice is 24 '
  '− 0.48x + x. Setting this equal to 0.584 × 50 = 29.2 gives 0.52x = 5.2, so x = 10 litres.'),
 ('Five distinct positive integers average 20. The smallest is 14, the largest is 26, and the middle integer is 20. The second smallest and second largest are in the ratio 2:3. What is their product?',
  '384',
  'The total is 100. After removing 14, 20 and 26, the remaining two sum to 40. Their ratio 2:3 makes them 16 and 24, whose product is 384.')]
assert len(mcq)==20 and len(sa)==5
ids=[f'b2-arith-ama-exam02-q{i:02d}' for i in range(1,26)]
paper={'id':'b2-arith-ama-exam-02','kind':'practice','subject':'QA','area':'Arithmetic','subtopic':'AMA','exam':'IIM Indore level practice','title':'Averages, Mixtures & Alligations | Indore Practice 02','subtitle':'25 original questions · 20 MCQs + 5 short answer · 42 minutes','note':'Original practice inspired by IIM Indore arithmetic styles, not official questions. One shared 42-minute timer. MCQ: +4, -1; short answer: +4, no negative marking.','durationMin':42,'questionCount':25,'sections':[{'key':'mcq','short':'MCQ','label':'Averages, Mixtures & Alligations: multiple choice','qtype':'mcq','count':20,'durationMin':27,'questionIds':ids[:20]},{'key':'sa','short':'SA','label':'Averages, Mixtures & Alligations: short answer','qtype':'sa','count':5,'durationMin':15,'questionIds':ids[20:]}]}
bank={}
for i,(prompt,options,answer,explanation) in enumerate(mcq):
 qid=ids[i];shift=(answer-i%4)%4;options=options[shift:]+options[:shift];answer=(answer-shift)%4
 bank[qid]={'id':qid,'qtype':'mcq','topic':'AMA','prompt':prompt,'options':options,'answer':answer,'explanation':explanation}
for i,(prompt,answer,explanation) in enumerate(sa,20):
 qid=ids[i];bank[qid]={'id':qid,'qtype':'sa','topic':'AMA','prompt':prompt,'answerText':answer,'explanation':explanation}
Path(__file__).with_suffix('.json').write_text(json.dumps({'version':1,'paper':paper,'bank':bank},ensure_ascii=False,indent=2)+'\n')
