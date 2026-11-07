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
window.ORBIT_CONTENT = {
  learn: { QA: [], VARC: [], LRDI: [] },
  practice: { QA: [], VARC: [], LRDI: [] },
  daily: { VARC: [], QA: [] },
  // Mocks are generated from src/mock-data.js (original advanced bank).
  // Learn / Practice / Daily remain placeholders until you supply material.
  mocks: {
    all: (window.ORBIT_MOCK_DATA && window.ORBIT_MOCK_DATA.papers) || [],
    topic: (window.ORBIT_MOCK_DATA && window.ORBIT_MOCK_DATA.topics) || []
  }
};
