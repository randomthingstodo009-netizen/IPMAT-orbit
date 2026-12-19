/* Sourced CAT 2018 question extract; intentionally not a complete paper. */
(function () {
  const data = window.ORBIT_MOCK_DATA;
  if (!data) throw new Error('Mock data must load before CAT PYQ extracts');

  data.sources.push({
    id: 'cat-2018-slot-1-qa-apti4all',
    label: 'Apti4all · CAT 2018 Slot 1 QA questions and worked solutions (secondary source)',
    url: 'https://www.apti4all.com/cat-mba/previous-year-papers/cat/cat-2018-qa-slot-1'
  });

  const paperId = 'cat-pyq-2018-slot-1-qa-tita-extract';
  const questions = [
    {
      id: 'cat-2018-slot-1-qa-01', section: 'QA', topic: 'CAT 2018 Slot 1 Quantitative Aptitude',
      difficulty: 'CAT previous-year question', qtype: 'sa',
      prompt: 'Train T leaves station X for station Y at 3 pm. Train S, traveling at three quarters of the speed of T, leaves Y for X at 4 pm. The two trains pass each other at a station Z, where the distance between X and Z is three-fifths of that between X and Y. How many hours does train T take for its journey from X to Y?',
      answerText: '15',
      explanation: 'Let the distance be d and T’s speed be s. At the meeting point, T has covered 3d/5; using the one-hour head start and S’s speed 3s/4 gives d = 15s, so the journey takes 15 hours. Answer and worked solution transcribed from the linked source.'
    },
    {
      id: 'cat-2018-slot-1-qa-02', section: 'QA', topic: 'CAT 2018 Slot 1 Quantitative Aptitude',
      difficulty: 'CAT previous-year question', qtype: 'sa',
      prompt: 'Point P lies between points A and B such that the length of BP is thrice that of AP. Car 1 starts from A and moves towards B. Simultaneously, car 2 starts from B and moves towards A. Car 2 reaches P one hour after car 1 reaches P. If the speed of car 2 is half that of car 1, how many minutes does car 1 take to reach P from A?',
      answerText: '12',
      explanation: 'If AP is x and car 1 takes t minutes, then BP is 3x and car 2 takes t + 60 minutes. Equating the speeds using car 2’s speed as half car 1’s gives t = 12 minutes. Answer transcribed from the linked source.'
    },
    {
      id: 'cat-2018-slot-1-qa-03', section: 'QA', topic: 'CAT 2018 Slot 1 Quantitative Aptitude',
      difficulty: 'CAT previous-year question', qtype: 'sa',
      prompt: 'John borrowed Rs. 2,10,000 from a bank at 10% per annum, compounded annually. The loan was repaid in two equal instalments: the first after one year and the second after another year. The first instalment was one year’s interest plus part of the principal; the second was the rest of the principal plus the interest due on it. What was each instalment, in rupees?',
      answerText: '121000',
      explanation: 'If the principal repaid in the first instalment is x, equality of instalments gives 21,000 + x = 1.1(210,000 − x), so x = 100,000. Each instalment is Rs. 121,000. Answer transcribed from the linked source.'
    },
    {
      id: 'cat-2018-slot-1-qa-04', section: 'QA', topic: 'CAT 2018 Slot 1 Quantitative Aptitude',
      difficulty: 'CAT previous-year question', qtype: 'sa',
      prompt: 'A tank has identical filling pipes and identical draining pipes. The empty tank fills in 6 hours with 6 filling pipes and 5 draining pipes, and in 60 hours with 5 filling pipes and 6 draining pipes. In how many hours will it fill with 2 filling pipes and 1 draining pipe?',
      answerText: '10',
      explanation: 'Let a and b be the per-hour fill and drain rates. The two observations give 6a − 5b = 10(5a − 6b), hence a = 5b/4. Comparing the first setup’s total work with the 2-fill/1-drain setup gives 10 hours. Answer transcribed from the linked source.'
    },
    {
      id: 'cat-2018-slot-1-qa-05', section: 'QA', topic: 'CAT 2018 Slot 1 Quantitative Aptitude',
      difficulty: 'CAT previous-year question', qtype: 'sa',
      prompt: 'A CAT aspirant takes a certain number of tests. His average increases by 1 if the first 10 tests are excluded, and decreases by 1 if the last 10 tests are excluded. The average scores in the first 10 and last 10 tests are 20 and 30, respectively. How many tests did he take?',
      answerText: '60',
      explanation: 'Let there be n tests with overall average x. The two adjusted averages imply (nx − 200)/(n − 10) = x + 1 and (nx − 300)/(n − 10) = x − 1. Equating the resulting expressions gives n = 60. Answer transcribed from the linked source.'
    },
    {
      id: 'cat-2018-slot-1-qa-20', section: 'QA', topic: 'CAT 2018 Slot 1 Quantitative Aptitude',
      difficulty: 'CAT previous-year question', qtype: 'sa',
      prompt: 'A right circular cone of height 12 ft stands on a base of diameter 8 ft. Its tip is cut off by a plane parallel to the base, 9 ft from the base. Using π = 22/7, what is the volume, in cubic feet, of the remaining part?',
      answerText: '198',
      explanation: 'By similar triangles, the removed top cone has height 3 ft and base radius 1 ft. Subtract its volume from that of the original cone: (1/3)π(4²)(12) − (1/3)π(1²)(3) = 63π = 198 cubic feet using π = 22/7. Answer transcribed from the linked source.'
    },
    {
      id: 'cat-2018-slot-1-qa-26', section: 'QA', topic: 'CAT 2018 Slot 1 Quantitative Aptitude',
      difficulty: 'CAT previous-year question', qtype: 'sa',
      prompt: 'For every positive integer x, f(x + 2) = f(x) + f(x + 1). If f(11) = 91 and f(15) = 617, what is f(10)?',
      answerText: '54',
      explanation: 'Repeatedly apply the recurrence: f(15) = 5f(11) + 3f(10). Thus 617 = 5(91) + 3f(10), giving f(10) = 54. Answer transcribed from the linked source.'
    },
    {
      id: 'cat-2018-slot-1-qa-27', section: 'QA', topic: 'CAT 2018 Slot 1 Quantitative Aptitude',
      difficulty: 'CAT previous-year question', qtype: 'sa',
      prompt: 'For integer x, 0.25 ≤ 2^x ≤ 200. How many values of x make 2^x + 2 divisible by either 3 or 4?',
      answerText: '5',
      explanation: 'The bounds allow x = −2, −1, 0, 1, 2, 3, 4, 5, 6, 7. For x = −2 and −1, 2^x + 2 is not an integer, so it cannot be divisible by 3 or 4. Among the remaining values, divisibility holds for x = 0, 1, 2, 4 and 6, giving 5 values. Exponent typography is restored from the source solution. Answer transcribed from the linked source.'
    },
    {
      id: 'cat-2018-slot-1-qa-28', section: 'QA', topic: 'CAT 2018 Slot 1 Quantitative Aptitude',
      difficulty: 'CAT previous-year question', qtype: 'sa',
      prompt: 'While multiplying three real numbers, Ashok used 73 instead of 37 for one number, increasing the product by 720. What is the minimum possible sum of squares of the other two numbers?',
      answerText: '40',
      explanation: 'If the other numbers are x and y, the product difference gives 36xy = 720, so xy = 20. Then x² + y² ≥ 2xy = 40, with equality when x = y. Answer transcribed from the linked source.'
    },
    {
      id: 'cat-2018-slot-1-qa-29', section: 'QA', topic: 'CAT 2018 Slot 1 Quantitative Aptitude',
      difficulty: 'CAT previous-year question', qtype: 'sa',
      prompt: 'How many numbers with two or more digits can be formed from 1 through 9, using each digit at most once, if the digits in every number must appear in ascending order?',
      answerText: '502',
      explanation: 'Every chosen subset of digits has exactly one ascending arrangement. Count subsets of sizes 2 through 9: Σ C(9,k) = 2⁹ − C(9,0) − C(9,1) = 502. Answer transcribed from the linked source.'
    },
    {
      id: 'cat-2018-slot-1-qa-30', section: 'QA', topic: 'CAT 2018 Slot 1 Quantitative Aptitude',
      difficulty: 'CAT previous-year question', qtype: 'sa',
      prompt: 'For positive real x, let f(x) = min{2x², 52 − 5x}. What is the maximum possible value of f(x)?',
      answerText: '32',
      explanation: 'The increasing curve 2x² and decreasing line 52 − 5x meet at positive x = 4. The maximum of their minimum occurs there, with value 2(4²) = 32. Answer transcribed from the linked source.'
    },
    {
      id: 'cat-2018-slot-1-qa-31', section: 'QA', topic: 'CAT 2018 Slot 1 Quantitative Aptitude',
      difficulty: 'CAT previous-year question', qtype: 'sa',
      prompt: 'Among 74 students, each studies at least one of H, E and P. Ten study all three; 20 study H and E but not P. Every P student also studies H or E or both. If the numbers studying H and E are equal, how many students study H?',
      answerText: '52',
      explanation: 'Let a and c be the H-only and E-only counts, and b and d the H∩P-only and E∩P-only counts. No student studies P alone. Then a+b+c+d = 74 − 20 − 10 = 44. Equal H and E totals imply a+b = c+d = 22. Add the 20 in H∩E only and the 10 in all three: H totals 22 + 20 + 10 = 52. Answer transcribed from the linked source.'
    }
  ];

  const ids = questions.map(q => q.id);
  data.papers.push({
    id: paperId,
    kind: 'full',
    patternKey: 'cat',
    exam: 'CAT previous year',
    title: 'CAT 2018 Slot 1 QA — TITA extract (partial)',
    subtitle: '12 sourced type-in questions from the 34-question QA section; not a full CAT paper.',
    difficulty: 'Actual CAT previous-year questions · partial source extract',
    durationMin: 20,
    questionCount: questions.length,
    sections: [{
      key: 'qa', short: 'QA', label: 'Quantitative Aptitude — sourced TITA extract',
      qtype: 'sa', count: questions.length, durationMin: 20, typedNoPenalty: true,
      questionIds: ids
    }],
    notes: [
      'Partial source extract only: 12 of CAT 2018 Slot 1 QA’s 34 questions are included. This is not the complete slot or a full-length mock.',
      'Only type-in questions with question text and a source key/solution were selected; the unavailable MCQ options and VARC/DILR content are not reconstructed.',
      'Keys and worked steps are transcribed from a secondary publisher page, not an official IIM response sheet.'
    ],
    sourceIds: ['cat-2018-slot-1-qa-apti4all']
  });
  questions.forEach(q => { data.bank[q.id] = q; });

  data.sources.push({
    id: 'cat-2018-slot-2-qa-apti4all',
    label: 'Apti4all · CAT 2018 Slot 2 QA questions and worked solutions (secondary source)',
    url: 'https://www.apti4all.com/cat-mba/previous-year-papers/cat/cat-2018-qa-slot-2'
  });
  const slot2Questions = [
    {
      id: 'cat-2018-slot-2-qa-01', section: 'QA', topic: 'CAT 2018 Slot 2 Quantitative Aptitude',
      difficulty: 'CAT previous-year question', qtype: 'sa',
      prompt: 'On a long east-west road, B is 350 km west of A. Two cars start from A and B at the same time. Moving towards each other, they meet after 1 hour. Moving east, they meet in 7 hours. What is the difference between their speeds, in km per hour?',
      answerText: '50',
      explanation: 'When both move east, the faster car from B gains 350 km on the other in 7 hours. The speed difference is 350/7 = 50 km/h. Answer and worked solution transcribed from the linked source.'
    },
    {
      id: 'cat-2018-slot-2-qa-02', section: 'QA', topic: 'CAT 2018 Slot 2 Quantitative Aptitude',
      difficulty: 'CAT previous-year question', qtype: 'sa',
      prompt: 'Points A and B are 150 km apart. Car 1 and car 2 travel from A to B. Car 2 starts when car 1 is already 20 km from A. Each car travels at 100 km/h for the first 50 km, 50 km/h for the next 50 km and 25 km/h for the last 50 km. How far, in km, is car 2 from B when car 1 reaches B?',
      answerText: '5',
      explanation: 'Car 2 starts 12 minutes after car 1 reaches the 20 km mark, since the first segment is travelled at 100 km/h. When car 1 reaches B, car 2 is 12 minutes from B at 25 km/h: 25 × 12/60 = 5 km. Answer transcribed from the linked source.'
    },
    {
      id: 'cat-2018-slot-2-qa-03', section: 'QA', topic: 'CAT 2018 Slot 2 Quantitative Aptitude',
      difficulty: 'CAT previous-year question', qtype: 'sa',
      prompt: 'The arithmetic mean of x, y and z is 80, and the arithmetic mean of x, y, z, u and v is 75, where u = (x + y)/2 and v = (y + z)/2. If x ≥ z, what is the minimum possible value of x?',
      answerText: '105',
      explanation: 'x + y + z = 240 and x + y + z + u + v = 375, so u + v = 135 and x + 2y + z = 270. Subtracting gives y = 30 and x + z = 210. With x ≥ z, the minimum x is 105. Answer transcribed from the linked source.'
    },
    {
      id: 'cat-2018-slot-2-qa-04', section: 'QA', topic: 'CAT 2018 Slot 2 Quantitative Aptitude',
      difficulty: 'CAT previous-year question', qtype: 'sa',
      prompt: 'A tank fills in 30 minutes with 10 type-A inlets and 45 type-B inlets, and in 60 minutes with 8 type-A and 18 type-B inlets. Assuming each inlet type has a constant rate, how many minutes does it take with 7 type-A and 27 type-B inlets?',
      answerText: '48',
      explanation: 'Let the type-A and type-B rates be a and b. Equating tank capacity gives 30(10a + 45b) = 60(8a + 18b), hence a = 1.5b. The capacity is 1800b and the new rate is 37.5b, so the time is 48 minutes. Answer transcribed from the linked source.'
    },
    {
      id: 'cat-2018-slot-2-qa-05', section: 'QA', topic: 'CAT 2018 Slot 2 Quantitative Aptitude',
      difficulty: 'CAT previous-year question', qtype: 'sa',
      prompt: 'Gopal borrows Rs. X at 8% annual interest, adds Rs. Y of his own, and lends Rs. X + Y at 10%. After one year, the net interest he retains equals the interest accrued to Ankit. If instead he lent Rs. X + 2Y at 10%, his retained interest would increase by Rs. 150. What is X + Y?',
      answerText: '4000',
      explanation: 'The extra Rs. Y lent in the second case yields 0.1Y = 150, so Y = 1500. Equal retained interest in the first case gives 0.1(X + Y) − 0.08X = 0.08X, so X = 2500 and X + Y = 4000. Answer transcribed from the linked source.'
    },
    {
      id: 'cat-2018-slot-2-qa-20', section: 'QA', topic: 'CAT 2018 Slot 2 Quantitative Aptitude',
      difficulty: 'CAT previous-year question', qtype: 'sa',
      prompt: 'A circle with diameter BC intersects sides AB and AC of triangle ABC at P and Q. If AB = 30 cm, AC = 25 cm and CP = 20 cm, what is BQ in cm?',
      answerText: '24',
      explanation: 'Since BC is the circle’s diameter, angles BPC and BQC are right angles. Equating the area expressions for triangle ABC gives BQ = AB × CP / AC = 30 × 20 / 25 = 24 cm. Answer transcribed from the linked source.'
    },
    {
      id: 'cat-2018-slot-2-qa-27', section: 'QA', topic: 'CAT 2018 Slot 2 Quantitative Aptitude',
      difficulty: 'CAT previous-year question', qtype: 'sa',
      prompt: 'If integers a and b satisfy 2x² − ax + 2 > 0 and x² − bx + 8 ≥ 0 for every real x, what is the largest possible value of 2a − 6b?',
      answerText: '36',
      explanation: 'The first quadratic is positive for all real x when its discriminant is negative, giving −4 < a < 4 and maximum integer a = 3. The second requires b² ≤ 32, so minimum integer b = −5. Thus 2a − 6b = 36. Answer transcribed from the linked source.'
    },
    {
      id: 'cat-2018-slot-2-qa-28', section: 'QA', topic: 'CAT 2018 Slot 2 Quantitative Aptitude',
      difficulty: 'CAT previous-year question', qtype: 'sa',
      prompt: 'What is the smallest integer n for which n³ − 11n² + 32n − 28 > 0?',
      answerText: '8',
      explanation: 'Factor the polynomial as (n − 2)²(n − 7). For integer n, it is positive when n > 7; the smallest such integer is 8. Answer transcribed from the linked source.'
    },
    {
      id: 'cat-2018-slot-2-qa-29', section: 'QA', topic: 'CAT 2018 Slot 2 Quantitative Aptitude',
      difficulty: 'CAT previous-year question', qtype: 'sa',
      prompt: 'There are 43 junior and 51 senior tournament participants. Every pair within the same level plays once; there are no junior-senior matches. There are 153 girl-girl junior matches and 276 boy-boy senior matches. How many boy-girl matches are played in total?',
      answerText: '1098',
      explanation: '153 = C(18,2), so the junior group has 18 girls and 25 boys. 276 = C(24,2), so the senior group has 24 boys and 27 girls. The cross-gender matches total 25×18 + 24×27 = 1098. Answer transcribed from the linked source.'
    },
    {
      id: 'cat-2018-slot-2-qa-30', section: 'QA', topic: 'CAT 2018 Slot 2 Quantitative Aptitude',
      difficulty: 'CAT previous-year question', qtype: 'sa',
      prompt: 'For every integer n ≥ 2, t₁ + t₂ + ⋯ + tₙ = 2n² + 9n + 13. If tₖ = 103, what is k?',
      answerText: '24',
      explanation: 'The term tₖ is Sₖ − Sₖ₋₁. Subtracting the two given partial sums gives tₖ = 4k + 7. Solving 4k + 7 = 103 yields k = 24. Answer transcribed from the linked source.'
    },
    {
      id: 'cat-2018-slot-2-qa-31', section: 'QA', topic: 'CAT 2018 Slot 2 Quantitative Aptitude',
      difficulty: 'CAT previous-year question', qtype: 'sa',
      prompt: 'For positive real x, let f(x) = max{5x, 52 − 2x²}. What is the minimum possible value of f(x)?',
      answerText: '20',
      explanation: 'The increasing line and decreasing parabola intersect where 5x = 52 − 2x², giving positive x = 4. Their maximum is minimized at this intersection, where the value is 20. Answer transcribed from the linked source.'
    }
  ];
  const slot2Ids = slot2Questions.map(q => q.id);
  data.papers.push({
    id: 'cat-pyq-2018-slot-2-qa-tita-extract',
    kind: 'full', patternKey: 'cat', exam: 'CAT previous year',
    title: 'CAT 2018 Slot 2 QA — TITA extract (partial)',
    subtitle: '11 sourced type-in questions from the 34-question QA section; not a full CAT paper.',
    difficulty: 'Actual CAT previous-year questions · partial source extract',
    durationMin: 20, questionCount: slot2Questions.length,
    sections: [{ key: 'qa', short: 'QA', label: 'Quantitative Aptitude — sourced TITA extract',
      qtype: 'sa', count: slot2Questions.length, durationMin: 20, typedNoPenalty: true,
      questionIds: slot2Ids }],
    notes: [
      'Partial source extract only: 11 of CAT 2018 Slot 2 QA’s 34 questions are included. This is not the complete slot or a full-length mock.',
      'Only type-in questions with preserved wording and a source answer/solution were selected; the unavailable MCQ options and VARC/DILR content are not reconstructed.',
      'Keys and worked steps are transcribed from a secondary publisher page, not an official IIM response sheet.'
    ],
    sourceIds: ['cat-2018-slot-2-qa-apti4all']
  });
  slot2Questions.forEach(q => { data.bank[q.id] = q; });
})();
