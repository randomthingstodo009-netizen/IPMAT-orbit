/* Three long-form video masterclasses spanning the entire Percentages chapter. */
window.ORBIT_PERCENTAGE_LECTURES = [
  {
    id:'foundations',
    title:'Percentages from Zero to Confident',
    subtitle:'Meaning, conversions, finding a percentage, and increase or decrease.',
    lessons:['intro','conversions','increase-decrease'],
    introAudio:'foundations-intro',
    opening:'We will build percentages from the meaning of per hundred, connect fractions and decimals, and then use the original amount as the base for increases and decreases. Stay with the worked examples, pause before each answer, and keep asking: what is the whole?',
    closing:'You can now read a percentage in three ways, calculate a part of a quantity, and measure change against the correct original base. In the next masterclass, we will make those ideas compound, reverse, and compare.'
  },
  {
    id:'change-growth',
    title:'Percentage Change, Growth and Reverse Problems',
    subtitle:'Successive changes, comparison, compound growth, and working backwards.',
    lessons:['successive','comparison','growth','reverse'],
    introAudio:'change-growth-intro',
    opening:'This masterclass is about changing bases. A percentage in a chain acts on the amount that exists at that step; a comparison changes when its reference changes; growth compounds; and a reverse problem undoes a multiplier. We will make every base visible.',
    closing:'The unifying habit is to turn each percentage into a multiplier, label the base, and carry the result forward—or divide to undo it. You are ready to combine these tools in commercial and mixed IPMAT questions.'
  },
  {
    id:'commercial',
    title:'Profit, Loss, Discounts and the IPMAT Challenge',
    subtitle:'Commercial percentages, multi-step applications, and mixed revision.',
    lessons:['profit-loss'],
    recapLessons:['intro','conversions','increase-decrease','successive','comparison','growth','reverse'],
    introAudio:'commercial-intro',
    opening:'Welcome to the application masterclass. We will keep cost price, marked price, and selling price distinct, follow markup and discount multipliers in order, and then bring the whole chapter together in an exam-style challenge.',
    closing:'One last check before you finish: identify the base before calculating any percentage. Cost price anchors profit or loss; marked price anchors discount; and every later percentage in a chain uses the amount at that point.' ,
    mixed:[
      {prompt:'A quantity falls from 800 to 680. What is the percentage decrease?',solution:['Decrease = 800 − 680 = 120.','Use the original 800 as the base.','120/800 × 100% = 15% decrease.']},
      {prompt:'A value rises by 20% and then falls by 10%. What is the net percentage change?',solution:['Use multipliers 1.20 and 0.90.','Their product is 1.08.','The final is 108% of the start, so net change is an 8% increase.']},
      {prompt:'A is 25% less than B. By what percentage is B greater than A?',solution:['Set B = 100, so A = 75.','The gap is 25, now compared with A.','25/75 × 100% = 33 1/3% greater.']},
      {prompt:'A population grows 10% for two years. What is the total percentage growth?',solution:['The multiplier is 1.10² = 1.21.','The final is 121% of the start.','Total growth is 21%, not 20%.']},
      {prompt:'After a 20% reduction, 960 units remain. What was the original quantity?',solution:['A 20% reduction leaves 80%.','Original = 960 ÷ 0.80.','The original quantity was 1,200.']},
      {prompt:'An item costs ₹750 and sells for ₹900. Find the profit percentage.',solution:['Profit = 900 − 750 = ₹150.','Profit percentage uses cost price.','150/750 × 100% = 20%.']},
      {prompt:'A shirt marked ₹2,400 receives discounts of 10% and then 20%. Find its selling price.',solution:['After 10% off: 2,400 × 0.90 = ₹2,160.','Then take 20% off the new price: 2,160 × 0.80.','Selling price = ₹1,728.']},
      {prompt:'A shop marks an item 40% above its ₹1,000 cost, then offers a 15% discount. Find profit percentage.',solution:['Marked price = 1,000 × 1.40 = ₹1,400.','Selling price = 1,400 × 0.85 = ₹1,190.','Profit = ₹190; profit rate = 190/1,000 × 100% = 19%.']},
      {prompt:'A rate rises from 20% to 26%. State the point increase and relative percentage increase.',solution:['Point increase = 26 − 20 = 6 percentage points.','Relative increase = 6/20 × 100%.','That is a 30% relative increase.']},
      {prompt:'A marked price is 25% above cost. A 10% discount is offered. Find the profit percentage.',solution:['Set cost = 100. Marked price = 125.','After a 10% discount, selling price = 125 × 0.90 = 112.5.','Profit = 12.5 on cost 100, so profit is 12.5%.']}
    ]
  }
];
