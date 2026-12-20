/* Sourced CAT 2019 QA extracts; only preserved TITA items are included. */
(function () {
  const data = window.ORBIT_MOCK_DATA;
  if (!data) throw new Error('Mock data must load before CAT PYQ extracts');

  const sources = [
    {
      id: 'cat-2019-slot-1-qa-apti4all',
      label: 'Apti4all · CAT 2019 Slot 1 QA questions and worked solutions (secondary source)',
      url: 'https://www.apti4all.com/cat-mba/previous-year-papers/cat/cat-2019-qa-slot-1'
    },
    {
      id: 'cat-2019-slot-2-qa-apti4all',
      label: 'Apti4all · CAT 2019 Slot 2 QA questions and worked solutions (secondary source)',
      url: 'https://www.apti4all.com/cat-mba/previous-year-papers/cat/cat-2019-qa-slot-2'
    }
  ];
  data.sources.push(...sources);

  const defs = [
    {
      slot: 1,
      items: [
        [2, 'With rectangular coordinate axes, how many paths go from (1, 1) to (8, 10) via (4, 6), if each move is either from (x, y) to (x, y + 1) or to (x + 1, y)?', '3920', 'There are 8 moves from (1,1) to (4,6), with 3 horizontal, giving C(8,3) = 56 paths. From (4,6) to (8,10), there are 8 moves with 4 horizontal, giving C(8,4) = 70. Total: 56 × 70 = 3920.'],
        [6, 'Let S contain points (x, y) satisfying |x| + |y| ≤ 2 and |x| ≥ 1. What is the area, in square units, of S?', '2', 'The region is the union of two congruent triangles, each with base 2 and height 1. Their total area is 2.'],
        [8, 'The line 3x + 5y − 45 = 0 and the coordinate axes form a triangle. If its circumcircle has radius L, what integer is closest to L?', '9', 'The intercepts are (15,0) and (0,9), and the triangle is right-angled at the origin. Its circumcircle diameter is the hypotenuse √(15² + 9²) = √306, so L = √306/2 ≈ 8.75.'],
        [12, 'For every n ≥ 1, a₁ + a₂ + ⋯ + aₙ = 3(2⁽ⁿ⁺¹⁾ − 2). What is a₁₁?', '6144', 'The 11th term is S₁₁ − S₁₀ = 3(2¹² − 2) − 3(2¹¹ − 2) = 3 × 2¹¹ = 6144. Exponent typography is restored from the source solution.'],
        [15, 'How many real solutions does |x|(6x² + 1) = 5x² have?', '5', 'For x > 0, solve 6x² − 5x + 1 = 0, giving 1/2 and 1/3. x = 0 is also a solution. For x < 0, solve 6x² + 5x + 1 = 0, giving −1/2 and −1/3. Total: 5.'],
        [16, 'Three men and eight machines finish a job in half the time taken by eight men and three machines. If two machines finish the job in 13 days, how many men would finish it in 13 days?', '13', 'Let one man’s and one machine’s daily work be m and r. The relation implies 3m + 8r = 2(8m + 3r), so 2r = 13m. Thus two machines do the same daily work as 13 men.'],
        [19, 'For positive integer n, f(n) = n(n + 1) when n is even, and f(n) = n + 3 when n is odd. If m is a positive integer and 8f(m + 1) − f(m) = 2, find m.', '10', 'If m is odd, the resulting quadratic has no positive root. If m is even, substitution gives m² − 7m − 30 = 0, whose positive root is 10.'],
        [20, 'In a three-horse race, the first horse beats the second by 11 m and the third by 90 m; the second beats the third by 80 m. What is the length of the racecourse, in metres?', '880', 'If the course length is x, the first horse covers x, the second x − 11 and the third x − 90 at the first horse’s finish. The second/third speed ratio also gives x/(x−80). Equating ratios yields x = 880.'],
        [23, 'A class has 60% girls, with 30 more girls than boys. 68% of the class pass, including 30 boys. What percentage of the girls fail?', '20', 'Let the class size be 100k. The 20 percentage-point difference gives 20k = 30, so k = 1.5 and there are 90 girls. There are 102 passes, 30 by boys, so 72 girls pass; 18/90 = 20% fail.'],
        [29, 'A person invests Rs. 15 lakh. One part earns 6% annual interest; the rest is split in a 2:1 ratio between deposits earning 4% and 3%. Total annual interest is Rs. 76,000. How many lakh rupees were invested at 6%?', '9', 'Let the 4% and 3% deposits be 2x and x lakh. The interest equation is 0.06(15−3x) + 0.08x + 0.03x = 0.76, giving x = 2. The 6% deposit is 15−6 = 9 lakh.'],
        [33, 'For positive integers x and y, f(x + y) = f(x)f(y) and f(1) = 2. If f(a + 1) + f(a + 2) + ⋯ + f(a + n) = 16(2ⁿ − 1), find a.', '3', 'The recurrence gives f(k) = 2ᵏ. The sum is 2ᵃ⁺¹(2ⁿ − 1), so 2ᵃ⁺¹ = 16 and a = 3. Superscripts are restored from the source solution.']
      ]
    },
    {
      slot: 2,
      items: [
        [6, 'How many perfect-square factors greater than 1 does 2⁴ × 3⁵ × 10⁴ have?', '44', 'Rewrite the number as 2⁸ × 3⁵ × 5⁴. For a square factor, the exponents can be 0,2,4,6,8 for 2; 0,2,4 for 3; and 0,2,4 for 5. There are 5×3×3 = 45 choices, including 1, so 44 are greater than 1.'],
        [10, 'A function on positive integers satisfies f(mn) = f(m)f(n). If f(1), f(2), f(3) are positive integers, f(1) < f(2), and f(24) = 54, what is f(18)?', '12', 'Multiplicativity gives f(1)=1 and f(24)=f(2)³f(3)=54. With f(2)>1 and integer values, f(2)=3 and f(3)=2. Thus f(18)=f(2)f(3)²=12.'],
        [11, 'Regular polygons A and B have a and b sides, with b = 2a. Each interior angle of B is 3/2 times that of A. What is each interior angle, in degrees, of a regular polygon with a + b sides?', '150', 'Using (n−2)180/n for interior angles and b=2a gives a=4 and b=8. The resulting 12-sided polygon has interior angle (12−2)180/12 = 150°.'],
        [14, 'John runs on track A at 6 km/h and Mary on track B at 7.5 km/h. The tracks total 325 m. While John completes 9 rounds of A, Mary completes 5 rounds of B. How many seconds does Mary take for one round of track A?', '48', 'Equal elapsed time gives 9a/6 = 5b/7.5, hence a=4b/9. With a+b=325 m, a=100 m. At 7.5 km/h, 100 m takes 48 seconds.'],
        [17, 'A scores 10% less than B; B scores 25% more than C; C scores 20% less than D. If A scores 72, what is D’s score?', '80', 'B = 72/0.9 = 80, C = 80/1.25 = 64, and C = 0.8D, so D = 80.'],
        [22, 'How many pairs (m,n) of positive integers satisfy m² + 105 = n²?', '4', 'Factor n² − m² = (n−m)(n+m) = 105. The positive odd factor pairs (1,105), (3,35), (5,21), and (7,15) each yield a positive integer pair (m,n), for 4 pairs.'],
        [26, 'In a six-digit number, digit 6 is the sum of digits 1–3; digit 5 is the sum of digits 1–2; digit 3 equals digit 1; digit 2 is twice digit 1; and digit 4 is the sum of digits 5 and 6. What is the largest possible digit 4?', '7', 'If the first digit is a, then digits 2,3,5,6 are 2a,a,3a,4a and digit 4 is 7a. Since digit 4 must be a single digit, the largest possible a is 1, giving 7.'],
        [29, 'If (2n+1) + (2n+3) + (2n+5) + ⋯ + (2n+47) = 5280, what is 1 + 2 + ⋯ + n?', '4851', 'There are 24 terms. The odd constants sum to 24² = 576, so 48n + 576 = 5280 and n = 98. Then 1+⋯+98 = 98×99/2 = 4851.'],
        [31, 'If 5ˣ − 3ʸ = 13438 and 5⁽ˣ⁻¹⁾ + 3⁽ʸ⁺¹⁾ = 9686, what is x + y?', '13', 'Set k = 5⁽ˣ⁻¹⁾ and m = 3ʸ. Then 5k−m=13438 and k+3m=9686. Solving gives k=3125=5⁵ and m=2187=3⁷, so x=6, y=7 and x+y=13. Exponent formatting is normalized from the source solution.'],
        [32, 'Amal invests Rs. 12,000 at 8% compounded annually and Rs. 10,000 at 6% compounded semi-annually for one year. Bimal earns the same total interest at 7.5% simple interest. How much does Bimal invest?', '20920', 'Amal earns Rs. 960 on the first investment and Rs. 609 on the second, for total interest Rs. 1,569. At 7.5%, Bimal’s principal is 1,569/0.075 = Rs. 20,920.'],
        [34, 'John earns Rs. 57 per regular hour and Rs. 114 per overtime hour. He works 172 hours total, and overtime income is 15% of regular income. How many hours does he work overtime?', '12', 'If r and o are regular and overtime hours, then r+o=172 and 114o=0.15×57r, so o=0.075r. This gives r=160 and o=12.']
      ]
    }
  ];

  defs.forEach(({ slot, items }) => {
    const paperId = `cat-pyq-2019-slot-${slot}-qa-tita-extract`;
    const questions = items.map(([number, prompt, answerText, explanation]) => ({
      id: `cat-2019-slot-${slot}-qa-${String(number).padStart(2, '0')}`,
      section: 'QA', topic: `CAT 2019 Slot ${slot} Quantitative Aptitude`,
      difficulty: 'CAT previous-year question', qtype: 'sa', prompt, answerText,
      explanation: `${explanation} Answer transcribed from the linked secondary source.`
    }));
    const ids = questions.map(q => q.id);
    data.papers.push({
      id: paperId, kind: 'full', patternKey: 'cat', exam: 'CAT previous year',
      title: `CAT 2019 Slot ${slot} QA — TITA extract (partial)`,
      subtitle: `${questions.length} sourced type-in questions from the 34-question QA section; not a full CAT paper.`,
      difficulty: 'Actual CAT previous-year questions · partial source extract',
      durationMin: 20, questionCount: questions.length,
      sections: [{ key: 'qa', short: 'QA', label: 'Quantitative Aptitude — sourced TITA extract',
        qtype: 'sa', count: questions.length, durationMin: 20, typedNoPenalty: true, questionIds: ids }],
      notes: [
        `Partial source extract only: ${questions.length} of CAT 2019 Slot ${slot} QA’s 34 questions are included. This is not the complete slot or a full-length mock.`,
        'Only type-in questions with preserved wording and a source answer/solution were selected; the unavailable MCQ options and VARC/DILR content are not reconstructed.',
        'Keys and worked steps are transcribed from a secondary publisher page, not an official IIM response sheet.'
      ],
      sourceIds: [`cat-2019-slot-${slot}-qa-apti4all`]
    });
    questions.forEach(q => { data.bank[q.id] = q; });
  });
})();
