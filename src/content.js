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
  function toEntry(qid) {
    var q = bank[qid];
    if (!q) return null;
    return {
      question: q.prompt,
      options: q.options || [],
      answer: q.answer,
      answerText: q.answerText,
      qtype: q.qtype,
      explanation: q.explanation,
      shortcut: q.shortcut,
      trap: q.trap,
      passage: q.passage
    };
  }

  function practiceFor(stream) {
    return drills
      .filter(function (d) { return d.stream === stream; })
      .reduce(function (out, d) {
        d.sections.forEach(function (s) {
          (s.questionIds || []).forEach(function (qid) {
            var entry = toEntry(qid);
            if (entry) out.push(entry);
          });
        });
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
    daily: { VARC: [], QA: [] },
    // Mocks are generated from src/mock-data.js (original advanced bank).
    // `section` is the sectional library: one section, one stream, exam length.
    // Learn and Daily remain placeholders until you supply material.
    mocks: {
      all: DATA.papers || [],
      section: DATA.topics || []
    }
  };
})();
