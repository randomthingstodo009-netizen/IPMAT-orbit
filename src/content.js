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
