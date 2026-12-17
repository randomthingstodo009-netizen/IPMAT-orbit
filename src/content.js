/*
 * ORBIT CONTENT
 * Add your material here, one point at a time. Empty arrays keep the exact
 * placeholder state from the reference. The UI reads this object on load.
 *
 * Lesson:   { title: 'Topic title', body: 'Your explanation or notes.' }
 * Question: { question: 'Question text', options: ['A', 'B', 'C', 'D'],
 *             answer: 0, explanation: 'Why this answer is correct.',
 *             passage: 'Optional reading passage.' }
 * Mock:     { title: 'Mock title', durationMinutes: 40, questions: [question, ...] }
 *
 * For external content, replace this file with your data using the same shape.
 * All visible content is rendered as text, not executable HTML.
 */
(function () {
  var DATA = window.ORBIT_MOCK_DATA || {};
  // One focused, original IIM Indore-level practice set for Linear Equations.
  // It is injected here (after mock-data.js and before the practice shelf is built)
  // so the existing runner, scoring, review and progress systems remain unchanged.
  (function addLinearChallengeSet() {
    var questions = [
      {
        id: 'lin-challenge-01-q01',
        topic: 'Linear Equations & Systems',
        qtype: 'mcq',
        prompt: 'A pair of quantities x and y satisfies 3x + 2y = 18 and 2x + 5y = 23. A report requires the value of 2x + y, not either variable separately. What should be entered?',
        options: ['11', '9', '13', '7'],
        answer: 0,
        explanation: 'Key Concept: Eliminate one variable first, then evaluate the exact expression asked.\nStep-by-Step Solution: Multiply the first equation by 5 and the second by 2: 15x + 10y = 90 and 4x + 10y = 46. Subtraction gives 11x = 44, so x = 4. Substituting gives y = 3. Therefore 2x + y = 8 + 3 = 11.\nShortcut: The y-coefficients are 2 and 5; multiplying the equations by 5 and 2 eliminates y immediately.\nExam Trap: The values x + y = 7 and x = 4 are both tempting, but neither is the requested expression.',
        section: 'QA',
        difficulty: 'IIM Indore focus · Advanced'
      },
      {
        id: 'lin-challenge-01-q02',
        topic: 'Linear Equations & Systems',
        qtype: 'mcq',
        prompt: 'For what value of k does the pair 3x + 2y = 11 and 6x + (k − 1)y = 22 represent the same straight line, giving infinitely many solutions?',
        options: ['3', '5', '7', '9'],
        answer: 1,
        explanation: 'Key Concept: Two linear equations represent the same line when the ratios of their corresponding coefficients and constants are equal.\nStep-by-Step Solution: The second equation must be exactly twice the first. Its x-coefficient and constant already satisfy this: 6 = 2 × 3 and 22 = 2 × 11. Hence k − 1 = 2 × 2 = 4, so k = 5.\nShortcut: Compare the y-coefficient with the scale factor 2; set k − 1 = 4.\nExam Trap: A zero determinant alone is not enough to conclude infinitely many solutions; the constants must also be in the same ratio.',
        section: 'QA',
        difficulty: 'IIM Indore focus · Advanced'
      },
      {
        id: 'lin-challenge-01-q03',
        topic: 'Linear Equations & Systems',
        qtype: 'mcq',
        prompt: 'Three unknown quantities satisfy x + y + z = 10, x + 2y + 3z = 19 and x + 4y + 9z = 39. What is the value of z?',
        options: ['1', '2', '3', '4'],
        answer: 0,
        explanation: 'Key Concept: Subtracting equations with a common x-term reduces a three-variable system to two equations in y and z.\nStep-by-Step Solution: Subtract the first equation from the second to get y + 2z = 9. Subtract the first from the third to get 3y + 8z = 29. Three times the first reduced equation is 3y + 6z = 27. Subtracting gives 2z = 2, hence z = 1.\nShortcut: Eliminate x first, then eliminate y by multiplying the first reduced equation by 3.\nExam Trap: The coefficient 9 on z in the third original equation is not the value of z.',
        section: 'QA',
        difficulty: 'IIM Indore focus · Advanced'
      },
      {
        id: 'lin-challenge-01-q04',
        topic: 'Linear Equations & Systems',
        qtype: 'mcq',
        prompt: 'How many ordered pairs of positive integers (x, y) satisfy 4x + 7y = 100?',
        options: ['2', '3', '4', '5'],
        answer: 1,
        explanation: 'Key Concept: Integer solutions can be counted using a congruence condition rather than checking every pair.\nStep-by-Step Solution: Since x is positive, 7y ≤ 96, so 1 ≤ y ≤ 13. From 4x = 100 − 7y, the right side must be divisible by 4. Thus 7y ≡ 100 (mod 4), or 3y ≡ 0 (mod 4), which means y is a multiple of 4. The possible values are y = 4, 8, 12, giving x = 18, 11, 4 respectively. There are 3 pairs.\nShortcut: Check only y = 4, 8, 12 after the divisibility condition.\nExam Trap: Including y = 0 violates the requirement that both integers be positive.',
        section: 'QA',
        difficulty: 'IIM Indore focus · Advanced'
      },
      {
        id: 'lin-challenge-01-q05',
        topic: 'Linear Equations & Systems',
        qtype: 'mcq',
        prompt: 'A stationery order contains 30 items: some cost ₹20 each and the rest cost ₹35 each. The bill is ₹750. How many items cost ₹35 each?',
        options: ['8', '10', '12', '14'],
        answer: 1,
        explanation: 'Key Concept: A total-count equation and a total-value equation form a simultaneous linear system.\nStep-by-Step Solution: Let n be the number of ₹35 items. Then 30 − n items cost ₹20 each. So 35n + 20(30 − n) = 750. This gives 15n = 150, hence n = 10.\nShortcut: If all 30 items cost ₹20, the bill would be ₹600. The extra ₹150 is ₹15 per upgraded item, so 150 ÷ 15 = 10.\nExam Trap: The number of ₹20 items is 20; the question asks for the higher-priced items.',
        section: 'QA',
        difficulty: 'IIM Indore focus · Advanced'
      },
      {
        id: 'lin-challenge-01-q06',
        topic: 'Linear Equations & Systems',
        qtype: 'mcq',
        prompt: 'The digits of a two-digit number add up to 11. The number exceeds the number formed by reversing its digits by 27. What is the original number?',
        options: ['47', '74', '83', '65'],
        answer: 1,
        explanation: 'Key Concept: Represent a two-digit number as 10a + b and its reverse as 10b + a.\nStep-by-Step Solution: Let a be the tens digit and b the units digit. Then a + b = 11. The difference condition gives (10a + b) − (10b + a) = 27, so 9(a − b) = 27 and a − b = 3. Solving the two linear equations gives a = 7 and b = 4. The number is 74.\nShortcut: The digit difference is 27 ÷ 9 = 3; combine it with the digit sum 11.\nExam Trap: 47 uses the correct digits in the reverse order.',
        section: 'QA',
        difficulty: 'IIM Indore focus · Advanced'
      },
      {
        id: 'lin-challenge-01-q07',
        topic: 'Linear Equations & Systems',
        qtype: 'mcq',
        prompt: 'If 2x + 3y = 16 and 5x + 3y = 31, what is the value of 2x − y?',
        options: ['6', '8', '10', '12'],
        answer: 1,
        explanation: 'Key Concept: When the coefficient of one variable is identical, subtraction eliminates it directly.\nStep-by-Step Solution: Subtract the first equation from the second: 3x = 15, so x = 5. Substitute into 2x + 3y = 16: 10 + 3y = 16, giving y = 2. Therefore 2x − y = 10 − 2 = 8.\nShortcut: Subtract first; do not solve both equations by substitution from the beginning.\nExam Trap: The difference of the right sides gives 3x = 15, not x = 15.',
        section: 'QA',
        difficulty: 'IIM Indore focus · Advanced'
      },
      {
        id: 'lin-challenge-01-q08',
        topic: 'Linear Equations & Systems',
        qtype: 'mcq',
        prompt: 'A 40-litre solution is made by mixing liquids containing 20% and 50% acid. The final mixture contains 35% acid. How many litres of the 50% liquid were used?',
        options: ['16', '18', '20', '24'],
        answer: 2,
        explanation: 'Key Concept: The total-volume equation and the acid-content equation must both be satisfied.\nStep-by-Step Solution: Let y be the litres of 50% liquid; then 40 − y litres are of the 20% liquid. The acid equation is 0.50y + 0.20(40 − y) = 0.35 × 40. Thus 0.30y = 6, so y = 20 litres.\nShortcut: The target concentration is exactly halfway between 20% and 50%, so equal volumes are needed.\nExam Trap: The answer is the volume of the stronger liquid, not the total volume or the acid volume.',
        section: 'QA',
        difficulty: 'IIM Indore focus · Advanced'
      },
      {
        id: 'lin-challenge-01-q09',
        topic: 'Linear Equations & Systems',
        qtype: 'mcq',
        prompt: 'The present ages of an elder and a younger sibling add up to 32 years. Four years ago, the elder sibling was three times as old as the younger sibling. What is the elder sibling’s present age?',
        options: ['20 years', '22 years', '24 years', '26 years'],
        answer: 1,
        explanation: 'Key Concept: Translate statements about different times into equations using present ages first.\nStep-by-Step Solution: Let the present ages be E and Y. Then E + Y = 32 and E − 4 = 3(Y − 4). The second equation simplifies to E = 3Y − 8. Substituting into the first gives 4Y = 40, so Y = 10 and E = 22.\nShortcut: Replace E by 32 − Y in the past-age condition; this leaves one equation.\nExam Trap: Applying the three-times relation to present ages ignores the phrase “four years ago”.',
        section: 'QA',
        difficulty: 'IIM Indore focus · Advanced'
      },
      {
        id: 'lin-challenge-01-q10',
        topic: 'Linear Equations & Systems',
        qtype: 'mcq',
        prompt: 'If x and y are positive integers satisfying 5x + 3y = 60, what is the maximum possible value of 2x + y?',
        options: ['21', '22', '23', '24'],
        answer: 2,
        explanation: 'Key Concept: Use the integer restriction to list only feasible values, then optimise the required expression.\nStep-by-Step Solution: Since 5x + 3y = 60, reducing modulo 3 gives 2x ≡ 0 (mod 3), so x must be a multiple of 3. Positivity of y requires x < 12. Thus x can be 3, 6 or 9, giving y = 15, 10 or 5. The corresponding values of 2x + y are 21, 22 and 23. The maximum is 23.\nShortcut: The congruence forces x = 3m; positivity leaves only m = 1, 2, 3.\nExam Trap: x = 12 gives y = 0, which is excluded because y must be positive.',
        section: 'QA',
        difficulty: 'IIM Indore focus · Advanced'
      }
    ];
    var ids = [];
    var i;
    DATA.bank = DATA.bank || {};
    for (i = 0; i < questions.length; i++) {
      DATA.bank[questions[i].id] = questions[i];
      ids.push(questions[i].id);
    }
    var streams = DATA.practice || [];
    var qa = null;
    for (i = 0; i < streams.length; i++) {
      if (streams[i].stream === 'QA') { qa = streams[i]; break; }
    }
    if (!qa) return;
    qa.groups = qa.groups || [];
    var algebra = null;
    for (i = 0; i < qa.groups.length; i++) {
      if (qa.groups[i].group === 'Algebra') { algebra = qa.groups[i]; break; }
    }
    if (!algebra) return;
    algebra.items = algebra.items || [];
    for (i = 0; i < algebra.items.length; i++) {
      if (algebra.items[i].id === 'topic-qa-algebra-lin-challenge-01') return;
    }
    algebra.items.push({
      id: 'topic-qa-algebra-lin-challenge-01',
      kind: 'practice',
      stream: 'QA',
      title: 'Linear Equations & Systems — Indore Challenge 01',
      subtitle: 'A focused set on elimination, consistency, integer constraints and modelling',
      subject: 'QA',
      category: 'QA',
      subcategory: 'Algebra',
      subtopicGroup: 'Linear Equations & Systems',
      durationMin: 20,
      questionCount: 10,
      correct: 4,
      negative: 1,
      negativeSA: 0,
      locked: false,
      note: '10 original, advanced questions · 20 minutes · +4 correct, −1 incorrect. Covers two- and three-variable systems, consistency, integer solutions and linear modelling.',
      difficulty: 'IIM Indore focus · Advanced · Challenge Set',
      sections: [{
        key: 'main',
        short: 'QA',
        label: 'Linear Equations & Systems — Indore Challenge 01',
        qtype: 'mcq',
        count: 10,
        durationMin: 20,
        questionIds: ids
      }]
    });
  })();

  var bank = DATA.bank || {};
  var drills = DATA.practice || [];

  // Practice sets are the 10-question topic drills. They are timed practice
  // papers in mock-data.js, so hand them to the practice runner in the same
  // question shape it already understands.
  // `source` is the paper a previous-year question was asked in ("IPMAT
  // Indore 2023"). It is looked up from the set, not the bank, because the same
  // question text could sit in more than one paper and the set is what decides.
  function toEntry(qid, source) {
    var q = bank[qid];
    if (!q) return null;
    return {
      source: source || '',
      // The topic decides whether a passage is labelled a caselet or a prose
      // passage, so it has to survive the trip into the runner.
      topic: q.topic || '',
      // A question the paper dropped, or whose key cannot be derived. Carried
      // through so the runner can show it and score it as 0 for everyone.
      void: !!q.void,
      question: q.prompt,
      options: q.options || [],
      answer: q.answer,
      answerText: q.answerText,
      qtype: q.qtype,
      explanation: q.explanation,
      shortcut: q.shortcut,
      trap: q.trap,
      passage: q.passage,
      // A figure the paper printed. Carried through by value, exactly like the
      // passage, so a topic mock built from this question draws the same chart.
      figures: q.figures
    };
  }

  // One practice set: a sectional paper or a drill, flattened into the question
  // shape the practice runner already understands.
  function entriesOf(set) {
    var sources = set.sourceByQuestion || {};
    return (set.sections || []).reduce(function (out, s) {
      (s.questionIds || []).forEach(function (qid) {
        var entry = toEntry(qid, sources[qid]);
        if (entry) out.push(entry);
      });
      return out;
    }, []);
  }

  // Practice is grouped: QA by area, VARC and LRDI by topic. Each group becomes
  // a heading with one card per set. `streams` is what the dialog renders.
  // The exam-style SA sectionals are NOT topic practice, so they do not sit on
  // the practice shelf at all — they live in Mock -> Sectional only. Keeping
  // them out here also keeps the shelf browsable by area.
  function groupsFor(stream) {
    var entry = (DATA.practice || []).filter(function (p) { return p.stream === stream; })[0];
    if (!entry) return [];
    return (entry.groups || []).map(function (g) {
      return {
        title: g.group,
        blurb: g.blurb,
        sets: (g.items || []).map(function (set) {
          return {
            id: set.id,
            title: set.title,
            subtitle: set.subtitle,
            kind: set.kind,
            questionCount: set.questionCount,
            durationMin: set.durationMin,
            note: set.note,
            group: set.subtopicGroup,
            sources: set.sources || '',
            sourceByQuestion: set.sourceByQuestion || null,
            entries: entriesOf(set)
          };
        })
      };
    });
  }

  // Kept for the flat fallback the dialog uses when a subject has no groups.
  function practiceFor(stream) {
    return groupsFor(stream).reduce(function (out, g) {
      g.sets.forEach(function (set) { out = out.concat(set.entries); });
      return out;
    }, []);
  }

  window.ORBIT_CONTENT = {
    learn: { QA: [], VARC: [], LRDI: [] },
    practice: {
      QA: practiceFor('QA'),
      VARC: practiceFor('VARC'),
      LRDI: practiceFor('LRDI')
    },
    // Grouped practice: [{ title, blurb, sets: [...] }] per subject.
    practiceGroups: {
      QA: groupsFor('QA'),
      VARC: groupsFor('VARC'),
      LRDI: groupsFor('LRDI')
    },
    daily: { VARC: [], QA: [] },
    // Mocks are generated from src/mock-data.js (original advanced bank).
    // Sectional papers now live under practice, so `section` is empty and the
    // Mock tab renders the four exam-section cards instead.
    // Learn and Daily remain placeholders until you supply material.
    mocks: {
      all: DATA.papers || [],
      section: DATA.sectional || []
    }
  };
})();
