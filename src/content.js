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

  // One practice set: a sectional paper or a drill, flattened into the question
  // shape the practice runner already understands.
  function entriesOf(set) {
    return (set.sections || []).reduce(function (out, s) {
      (s.questionIds || []).forEach(function (qid) {
        var entry = toEntry(qid);
        if (entry) out.push(entry);
      });
      return out;
    }, []);
  }

  // Practice is grouped: QA by area, VARC and LRDI by topic. Each group becomes
  // a heading with one card per set. `streams` is what the dialog renders.
  // Exam-style sectional papers (the IIM Indore short-answer block) are not
  // topic drills, so they get their own group at the top of the QA shelf.
  function sectionalGroup(stream) {
    var papers = (DATA.topics || []).filter(function (p) { return (p.subject || 'QA') === stream; });
    if (!papers.length) return null;
    return {
      title: 'SA sectionals',
      blurb: '15 numeric answers · 60 marks · 45 minutes · +4, no negative marking',
      sets: papers.map(function (set) {
        return {
          id: set.id,
          title: set.title,
          subtitle: set.subtitle,
          kind: 'sectional',
          questionCount: set.questionCount,
          durationMin: set.durationMin,
          note: set.note,
          group: 'Short answer',
          entries: entriesOf(set)
        };
      })
    };
  }

  function groupsFor(stream) {
    var entry = (DATA.practice || []).filter(function (p) { return p.stream === stream; })[0];
    var sectional = sectionalGroup(stream);
    if (!entry) return sectional ? [sectional] : [];
    var groups = (entry.groups || []).map(function (g) {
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
            entries: entriesOf(set)
          };
        })
      };
    });
    if (sectional) groups.unshift(sectional);
    return groups;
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
