/*
 * CAT 2026 Slot 1 partial memory-based transcription.
 * The source PDF contains only 9 recalled questions: 1 VARC + 8 QA.
 * It is intentionally not represented as a complete CAT paper or mock.
 */
(function () {
  const data = window.ORBIT_MOCK_DATA;
  if (!data) throw new Error('Mock data must load before CAT PYQ extracts');

  const sourceId = 'cat-2026-slot-1-memory-partial-collegedunia';
  data.sources.push({
    id: sourceId,
    label: 'Collegedunia · CAT 2026 Slot 1 9-question memory-based partial (candidate recall; not official response sheet)',
    url: 'https://image-static.collegedunia.com/public/image/1795935414_cat-2026-slot-1-question-paper.pdf'
  });

  data.patterns['cat-2026-partial'] = {
    key: 'cat-2026-partial', label: 'CAT 2026 recalled partial practice',
    durationMin: 40, correct: 3, negative: 1, negativeSA: 0, locked: false,
    sections: [
      { key: 'varc', short: 'VARC', qtype: 'mcq', count: 1 },
      { key: 'qa', short: 'QA', qtype: 'sa', count: 8, typedNoPenalty: true }
    ]
  };

  const topic = 'CAT 2026 Slot 1';
  const questions = [
    {
      id: 'cat-pyq-2026-s1-memory-q01', section: 'VARC', topic: `${topic} VARC`,
      difficulty: 'CAT 2026 memory-based partial question', qtype: 'mcq',
      prompt: 'When we encounter new situations, concepts, or problems, we make (1) of them by (2) them onto older experiences and structures. Far from being a (3) mental shortcut, analogy is a process by which humans generalize, adapt, and grow in (4).',
      options: [
        'meaning, linking, inconsequential, life',
        'sense, mapping, minor, understanding',
        'use, engaging, quick, confidence',
        'fun, connecting, serious, skills',
        'most, relating, comprehensive, experiences'
      ],
      answer: 1,
      explanation: '“Make sense of” and “mapping them onto older experiences” fit the first two blanks. “A minor mental shortcut” and “grow in understanding” complete the sentence coherently. The answer is B.'
    },
    {
      id: 'cat-pyq-2026-s1-memory-q02', section: 'QA', topic: `${topic} QA`,
      difficulty: 'CAT 2026 memory-based partial question', qtype: 'sa',
      prompt: 'If a and b are positive integers with HCF(a, b) = 3, and a/b = log₉(∛32) × (log₂ 3 + log₄ 9 + log₈ 27), find 2a + 3b.',
      answerText: '48',
      explanation: 'Each term in the sum equals log₂ 3, so the sum is 3 log₂ 3. Also log₉(∛32) = (5/3)log₉ 2. Their product is (5/2), hence a:b = 5:2. With HCF 3, a = 15 and b = 6, giving 2a + 3b = 48.'
    },
    {
      id: 'cat-pyq-2026-s1-memory-q03', section: 'QA', topic: `${topic} QA`,
      difficulty: 'CAT 2026 memory-based partial question', qtype: 'sa',
      prompt: 'If x > 23 and (x − 17)(x − 19)(x − 21)(x − 23) = 384, find x.',
      answerText: '25',
      explanation: 'Let y = x − 20. The product becomes (y² − 9)(y² − 1) = 384. Setting z = y² gives z² − 10z − 375 = 0, whose nonnegative solution is z = 25. Since x > 23, y > 3, so y = 5 and x = 25.'
    },
    {
      id: 'cat-pyq-2026-s1-memory-q04', section: 'QA', topic: `${topic} QA`,
      difficulty: 'CAT 2026 memory-based partial question', qtype: 'sa',
      prompt: 'Three quantities A, B, and C have initial values satisfying A:C = 3:5, while B = 0. A transfers one-third of its initial value to B, and C transfers one-fourth of its initial value minus 3 to B. After these transfers, the ratio of the remaining value of A to the new value of B is 9:10. Find the initial values of A, B, and C. Enter the values in A; B; C order, separated by semicolons.',
      answerText: '324;0;540',
      explanation: 'Let A = 3k and C = 5k. B receives k + 5k/4 − 3 = 9k/4 − 3, while A has 2k remaining. From 2k/(9k/4 − 3) = 9/10, k = 108. Thus A = 324, B = 0, and C = 540.'
    },
    {
      id: 'cat-pyq-2026-s1-memory-q05', section: 'QA', topic: `${topic} QA`,
      difficulty: 'CAT 2026 memory-based partial question', qtype: 'sa',
      prompt: 'If x and y are positive real numbers, find the minimum value of (1/(5x) + y)(x + 1/(5y)).',
      answerText: '4/5',
      explanation: 'Expanding gives xy + 2/5 + 1/(25xy). By AM-GM, xy + 1/(25xy) ≥ 2/5, with equality when xy = 1/5. Therefore the minimum is 4/5.'
    },
    {
      id: 'cat-pyq-2026-s1-memory-q06', section: 'QA', topic: `${topic} QA`,
      difficulty: 'CAT 2026 memory-based partial question', qtype: 'sa',
      prompt: 'How many four-digit numbers contain the digits 4 and 7 next to each other, in either order, and are divisible by 15?',
      answerText: '22',
      explanation: 'A four-digit number divisible by 15 must end in 0 or 5 and have digit sum divisible by 3. Enumerating the valid placements of the adjacent block 47 or 74 under those constraints gives 22 numbers.'
    },
    {
      id: 'cat-pyq-2026-s1-memory-q07', section: 'QA', topic: `${topic} QA`,
      difficulty: 'CAT 2026 memory-based partial question', qtype: 'sa',
      prompt: 'A product is marked 60% above its cost price. It is sold at a discount of Rs 225 on the marked price, giving a profit of 40%. Find the cost price of the product, in rupees.',
      answerText: '1125',
      explanation: 'If the cost price is C, the marked price is 1.6C and the selling price is 1.4C. Thus 1.6C − 225 = 1.4C, giving C = Rs 1,125.'
    },
    {
      id: 'cat-pyq-2026-s1-memory-q08', section: 'QA', topic: `${topic} QA`,
      difficulty: 'CAT 2026 memory-based partial question', qtype: 'sa',
      prompt: 'The diagonals of a rhombus are 24 units and 10 units long. Find the area of the quadrilateral formed by joining the midpoints of its sides.',
      answerText: '60',
      explanation: 'The rhombus area is (24 × 10)/2 = 120. Joining the side midpoints forms the Varignon parallelogram, whose area is half the original quadrilateral’s area, so the answer is 60.'
    },
    {
      id: 'cat-pyq-2026-s1-memory-q09', section: 'QA', topic: `${topic} QA`,
      difficulty: 'CAT 2026 memory-based partial question', qtype: 'sa',
      prompt: 'Find the domain of the real function f(x) = (x + 2)/(√(x + 3) − 1).',
      answerText: '[-3,-2)∪(-2,∞)',
      explanation: 'The square root requires x ≥ −3. The denominator cannot be zero, which excludes √(x + 3) = 1, or x = −2. Therefore the domain is [−3, −2) ∪ (−2, ∞).'
    }
  ];

  const ids = questions.map(q => q.id);
  data.papers.push({
    id: 'cat-pyq-2026-slot-1-memory-partial',
    kind: 'full', patternKey: 'cat', patternOverride: data.patterns['cat-2026-partial'], exam: 'CAT previous year',
    title: 'CAT 2026 Slot 1 — Memory-based recall (9-question partial)',
    subtitle: '9 of 68 recalled questions: 1 VARC and 8 QA. No DILR questions; not a complete paper or full-length mock.',
    difficulty: 'CAT 2026 candidate-recalled questions · partial transcription',
    durationMin: 40, questionCount: questions.length,
    sections: [
      { key: 'varc', short: 'VARC', label: 'VARC — one recalled question only', qtype: 'mcq', count: 1, questionIds: [ids[0]] },
      { key: 'qa', short: 'QA', label: 'QA — eight recalled questions only', qtype: 'sa', count: 8, typedNoPenalty: true, questionIds: ids.slice(1) }
    ],
    notes: [
      'This is a native, interactive partial practice set containing exactly the nine question records in the cited memory-based PDF. It is not the complete CAT 2026 Slot 1 paper: the PDF itself contains one VARC and eight QA recalls, and no DILR questions.',
      'The original paper had 68 questions across VARC, DILR and QA. Do not treat this extract as a full mock or infer that omitted questions were not asked.',
      'Question text is transcribed from a secondary memory-based source, not an official IIM response sheet. Answers and explanations here were independently solved from the printed stems; they are not represented as official IIM keys.',
      'Orbit uses a single 40-minute practice timer for this partial set so the two included sections can be attempted interactively without simulating missing CAT section locks. This is not the original CAT timing or a full mock.'
    ],
    sourceIds: [sourceId]
  });
  questions.forEach(q => { data.bank[q.id] = q; });
})();
