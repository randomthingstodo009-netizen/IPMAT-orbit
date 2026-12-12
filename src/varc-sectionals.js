/*
 * ORBIT VARC SECTIONAL MOCKS
 *
 * Twelve full-length VARC sectionals in the IPMAT Indore shape: 45 questions
 * in 40 minutes, marked +4 / −1 on every question, MCQ and typed alike. Each
 * one holds five typed para-jumbles and either two or three reading passages of
 * six questions, the rest being standalone verbal items (vocabulary, idioms,
 * grammar, completion) — because a sectional that is all RC is not a sectional,
 * it is a reading drill with a timer.
 *
 * These twelve predate the 2025 change in the section's shape and keep the
 * older, vocabulary-heavy balance on purpose: they are harder-than-required
 * practice, not a model of the current paper. src/varc-sectionals-latest.js is
 * the pair built to the measured 2025-26 composition; do not read the mix here
 * as a prediction of the paper.
 *
 * MARKING: the typed para-jumbles here carry the −1, and that is deliberate.
 * A typed answer is exempt from the penalty only in a QUANT short-answer
 * section, which declares qtype 'sa'; a verbal section is one scheme, and
 * src/mocks.js typedIsFree() reads the section's qtype to the same effect.
 * Every paper below declares 'mixed', so its five typed jumbles are scored
 * +4 / −1. The notes used to say "+4/0" and the notes were wrong.
 *
 * Why a separate file: src/mock-data.js is generated from the curated bank and
 * carries its own audit history. Adding authored papers here keeps that file
 * untouched, and keeps this content reviewable on its own.
 *
 * The file registers itself into window.ORBIT_MOCK_DATA after mock-data.js has
 * loaded, so the practice shelf, the Sectional tab and the examiner all see the
 * same sets through the same code path as the existing papers. Nothing is
 * copied, nothing is special-cased.
 *
 * Question shape is the bank's, exactly: {id, topic, qtype, prompt, options,
 * answer, explanation, passage?, evidence?, difficulty}. Every answer key here
 * was verified by hand against the passage or the usage rule it tests; the
 * evidence field, where present, quotes the sentence the key rests on.
 */
(function () {
  var DATA = window.ORBIT_MOCK_DATA;
  if (!DATA) return; // built after mock-data.js; absent only in a partial build

  /* ---------------------------------------------------------------------
   * The papers. Each entry is a 30-question blueprint. `ids` is the authored
   * order, so a student meets passages before the standalone items, which is
   * how the section actually runs.
   * ------------------------------------------------------------------- */
  /* MARKER:PAPERS */
  var PAPERS = [
    {
      id: "sec-varc-indore-a1",
      title: "VARC 01 — Easy Practice Set",
      subtitle: "Expertise and accountability, and the institutional case against inherited advantage",
      note: "Two passages of six questions each, then 33 verbal-ability items. 45 questions in 40 minutes, every one marked +4/−1 including the five typed para-jumbles. Every option is defensible until the passage is read closely.",
      shelf: "starter",
      mix: "easy",
      group: "VARC Easy Practice — Warm-up",
      durationMin: 40,
      ids: [
        "vx1-a1",
        "vx1-a2",
        "vx1-a3",
        "vx1-a4",
        "vx1-a5",
        "vx1-a6",
        "vx1-b1",
        "vx1-b2",
        "vx1-b3",
        "vx1-b4",
        "vx1-b5",
        "vx1-b6",
        "vx1-s01",
        "vx1-s02",
        "vx1-s04",
        "vx1-s06",
        "vx1-s07",
        "vx1-s08",
        "vx1-s10",
        "vx1-s12",
        "vx1-s13",
        "vx1-s14",
        "vx1-s15",
        "vx1-s16",
        "vx1-s17",
        "vx1-s18",
        "vx1-s19",
        "vx1-s20",
        "vx1-s21",
        "vx1-s22",
        "vx1-s23",
        "vx1-s24",
        "vx1-s26",
        "vx1-s27",
        "vx1-s28",
        "vx1-s29",
        "vx1-s30",
        "vx1-s32",
        "vx1-s36",
        "vx1-s37",
        "vx1-j1",
        "vx1-j2",
        "vx1-j3",
        "vx1-j4",
        "vx1-j5"
      ]
    },
    {
      id: "sec-varc-indore-02",
      title: "IPMAT Indore VARC 02 — Exam Standard",
      subtitle: "The attention economy and what an index measures; verbal ability in six blocks",
      note: "Two passages of six questions each, then 33 verbal-ability items including paragraph cloze, a four-blank matrix, confusing words and typed para-jumbles. 45 questions in 40 minutes, every one marked +4/−1 including the five typed para-jumbles.",
      shelf: "exam",
      mix: "exam",
      group: "IPMAT Indore VARC — Exam Standard",
      durationMin: 40,
      ids: [
        "vx2-a1",
        "vx2-a2",
        "vx2-a3",
        "vx2-a4",
        "vx2-a5",
        "vx2-a6",
        "vx2-b1",
        "vx2-b2",
        "vx2-b3",
        "vx2-b4",
        "vx2-b5",
        "vx2-b6",
        "vx2-c01",
        "vx2-c02",
        "vx2-c03",
        "vx2-c04",
        "vx2-c05",
        "vx2-p01",
        "vx2-p02",
        "vx2-p03",
        "vx2-p04",
        "vx2-i01",
        "vx2-i02",
        "vx2-i03",
        "vx2-i04",
        "vx2-g01",
        "vx2-g02",
        "vx2-g03",
        "vx2-g04",
        "vx2-f01",
        "vx2-f02",
        "vx2-f03",
        "vx2-f04",
        "vx2-pc1",
        "vx2-pc2",
        "vx2-mx1",
        "vx2-q01",
        "vx2-q02",
        "vx2-q03",
        "vx2-q04",
        "vx2-j1",
        "vx2-j2",
        "vx2-j3",
        "vx2-j4",
        "vx2-j5"
      ]
    },
    {
      id: "sec-varc-indore-03",
      title: "IPMAT Indore VARC 03 — Exam Standard",
      subtitle: "Forecasts that authorise rather than inform; waiting lists and the rule behind them",
      note: "Two passages of six questions each, then 33 verbal-ability items in six blocks: confusing words, phrasal verbs, idioms, grammar, double-blank fillers, paragraph cloze, completion and summary, and five typed para-jumbles. 45 questions in 40 minutes, every one marked +4/−1 including the five typed para-jumbles.",
      shelf: "exam",
      mix: "exam",
      group: "IPMAT Indore VARC — Exam Standard",
      durationMin: 40,
      ids: [
        "vx3-a1",
        "vx3-a2",
        "vx3-a3",
        "vx3-a4",
        "vx3-a5",
        "vx3-a6",
        "vx3-b1",
        "vx3-b2",
        "vx3-b3",
        "vx3-b4",
        "vx3-b5",
        "vx3-b6",
        "vx3-c01",
        "vx3-c02",
        "vx3-c03",
        "vx3-c04",
        "vx3-c05",
        "vx3-p01",
        "vx3-p02",
        "vx3-p03",
        "vx3-p04",
        "vx3-i01",
        "vx3-i02",
        "vx3-i03",
        "vx3-i04",
        "vx3-g01",
        "vx3-g02",
        "vx3-g03",
        "vx3-g04",
        "vx3-f01",
        "vx3-f02",
        "vx3-f03",
        "vx3-f04",
        "vx3-pc1",
        "vx3-pc2",
        "vx3-mx1",
        "vx3-q01",
        "vx3-q02",
        "vx3-q03",
        "vx3-q04",
        "vx3-j1",
        "vx3-j2",
        "vx3-j3",
        "vx3-j4",
        "vx3-j5"
      ]
    },
    {
      id: "sec-varc-indore-04",
      title: "IPMAT Indore VARC 04 — Exam Standard",
      subtitle: "Citation counts and the language of mandate",
      note: "Two passages of six questions each, then 33 verbal-ability items in six blocks: confusing words, phrasal verbs, idioms, grammar, double-blank fillers, paragraph cloze, completion and summary, and five typed para-jumbles. 45 questions in 40 minutes, every one marked +4/−1 including the five typed para-jumbles.",
      shelf: "exam",
      mix: "exam",
      group: "IPMAT Indore VARC — Exam Standard",
      durationMin: 40,
      ids: [
        "vx4-a1",
        "vx4-a2",
        "vx4-a3",
        "vx4-a4",
        "vx4-a5",
        "vx4-a6",
        "vx4-b1",
        "vx4-b2",
        "vx4-b3",
        "vx4-b4",
        "vx4-b5",
        "vx4-b6",
        "vx4-c01",
        "vx4-c02",
        "vx4-c03",
        "vx4-c04",
        "vx4-c05",
        "vx4-p01",
        "vx4-p02",
        "vx4-p03",
        "vx4-p04",
        "vx4-i01",
        "vx4-i02",
        "vx4-i03",
        "vx4-i04",
        "vx4-g01",
        "vx4-g02",
        "vx4-g03",
        "vx4-g04",
        "vx4-f01",
        "vx4-f02",
        "vx4-f03",
        "vx4-f04",
        "vx4-pc1",
        "vx4-pc2",
        "vx4-mx1",
        "vx4-q01",
        "vx4-q02",
        "vx4-q03",
        "vx4-q04",
        "vx4-j1",
        "vx4-j2",
        "vx4-j3",
        "vx4-j4",
        "vx4-j5"
      ]
    },
    {
      id: "sec-varc-indore-05",
      title: "IPMAT Indore VARC 05 — Exam Standard",
      subtitle: "Benchmarks and their life cycle; archives that keep everything",
      note: "Two passages of six questions each, then 33 verbal-ability items in six blocks: confusing words, phrasal verbs, idioms, grammar, double-blank fillers, paragraph cloze, completion and summary, and five typed para-jumbles. 45 questions in 40 minutes, every one marked +4/−1 including the five typed para-jumbles.",
      shelf: "exam",
      mix: "exam",
      group: "IPMAT Indore VARC — Exam Standard",
      durationMin: 40,
      ids: [
        "vx5-a1",
        "vx5-a2",
        "vx5-a3",
        "vx5-a4",
        "vx5-a5",
        "vx5-a6",
        "vx5-b1",
        "vx5-b2",
        "vx5-b3",
        "vx5-b4",
        "vx5-b5",
        "vx5-b6",
        "vx5-c01",
        "vx5-c02",
        "vx5-c03",
        "vx5-c04",
        "vx5-c05",
        "vx5-p01",
        "vx5-p02",
        "vx5-p03",
        "vx5-p04",
        "vx5-i01",
        "vx5-i02",
        "vx5-i03",
        "vx5-i04",
        "vx5-g01",
        "vx5-g02",
        "vx5-g03",
        "vx5-g04",
        "vx5-f01",
        "vx5-f02",
        "vx5-f03",
        "vx5-f04",
        "vx5-pc1",
        "vx5-pc2",
        "vx5-mx1",
        "vx5-q01",
        "vx5-q02",
        "vx5-q03",
        "vx5-q04",
        "vx5-j1",
        "vx5-j2",
        "vx5-j3",
        "vx5-j4",
        "vx5-j5"
      ]
    },
    {
      id: "sec-varc-indore-06",
      title: "IPMAT Indore VARC 06 — Exam Standard",
      subtitle: "The scope of expertise; written rules and applied rules",
      note: "Two passages of six questions each, then 33 verbal-ability items in six blocks: confusing words, phrasal verbs, idioms, grammar, double-blank fillers, paragraph cloze, completion and summary, and five typed para-jumbles. 45 questions in 40 minutes, every one marked +4/−1 including the five typed para-jumbles.",
      shelf: "exam",
      mix: "exam",
      group: "IPMAT Indore VARC — Exam Standard",
      durationMin: 40,
      ids: [
        "vx6-a1",
        "vx6-a2",
        "vx6-a3",
        "vx6-a4",
        "vx6-a5",
        "vx6-a6",
        "vx6-b1",
        "vx6-b2",
        "vx6-b3",
        "vx6-b4",
        "vx6-b5",
        "vx6-b6",
        "vx6-c01",
        "vx6-c02",
        "vx6-c03",
        "vx6-c04",
        "vx6-c05",
        "vx6-p01",
        "vx6-p02",
        "vx6-p03",
        "vx6-p04",
        "vx6-i01",
        "vx6-i02",
        "vx6-i03",
        "vx6-i04",
        "vx6-g01",
        "vx6-g02",
        "vx6-g03",
        "vx6-g04",
        "vx6-f01",
        "vx6-f02",
        "vx6-f03",
        "vx6-f04",
        "vx6-pc1",
        "vx6-pc2",
        "vx6-mx1",
        "vx6-q01",
        "vx6-q02",
        "vx6-q03",
        "vx6-q04",
        "vx6-j1",
        "vx6-j2",
        "vx6-j3",
        "vx6-j4",
        "vx6-j5"
      ]
    },
    {
      id: "sec-varc-mock-01",
      title: "Sectional VARC 01 — Markets, Instruments & Precaution",
      subtitle: "Hayek and the limits of prices, instrumentation in science, and the precautionary principle",
      note: "Indore VARC shape: 45 questions in 40 minutes. 40 MCQs and 5 typed para-jumbles, every one at +4 / −1 — a typed answer is exempt from the penalty only in a quant short-answer section, not here. Three passages carrying 18 questions, then 22 standalone verbal items. Every reading key is anchored to a sentence quoted from its passage.",
      shelf: "starter",
      mix: "exam",
      durationMin: 40,
      ids: [
        "va1-a1",
        "va1-a2",
        "va1-a3",
        "va1-a4",
        "va1-a5",
        "va1-a6",
        "va1-b1",
        "va1-b2",
        "va1-b3",
        "va1-b4",
        "va1-b5",
        "va1-b6",
        "va1-c1",
        "va1-c2",
        "va1-c3",
        "va1-c4",
        "va1-c5",
        "va1-c6",
        "va1-s01",
        "va1-s02",
        "va1-s03",
        "va1-s04",
        "va1-s05",
        "va1-s06",
        "va1-s07",
        "va1-s08",
        "va1-s09",
        "va1-s10",
        "va1-s11",
        "va1-g01",
        "va1-g02",
        "va1-g03",
        "va1-g04",
        "va1-g05",
        "va1-g06",
        "va1-r01",
        "va1-r02",
        "va1-r03",
        "va1-r04",
        "va1-r05",
        "va1-j1",
        "va1-j2",
        "va1-j3",
        "va1-j4",
        "va1-j5"
      ]
    },
    {
      id: "sec-varc-mock-02",
      title: "Sectional VARC 02 — Resilience, Peer Review & Simplicity",
      subtitle: "What resilience hides, the two different jobs called peer review, and the costs of the simple life",
      note: "Indore VARC shape: 45 questions in 40 minutes. 40 MCQs and 5 typed para-jumbles, every one at +4 / −1. Three passages carrying 18 questions, then 22 standalone items weighted towards idioms, phrasal verbs and sentence correction.",
      shelf: "starter",
      mix: "exam",
      durationMin: 40,
      ids: [
        "va2-a1",
        "va2-a2",
        "va2-a3",
        "va2-a4",
        "va2-a5",
        "va2-a6",
        "va2-b1",
        "va2-b2",
        "va2-b3",
        "va2-b4",
        "va2-b5",
        "va2-b6",
        "va2-c1",
        "va2-c2",
        "va2-c3",
        "va2-c4",
        "va2-c5",
        "va2-c6",
        "va2-s01",
        "va2-s02",
        "va2-s03",
        "va2-s04",
        "va2-s05",
        "va2-s06",
        "va2-s07",
        "va2-s08",
        "va2-s09",
        "va2-s10",
        "va2-s11",
        "va2-s12",
        "va2-s13",
        "va2-s14",
        "va2-s15",
        "va2-s16",
        "va2-s17",
        "va2-s18",
        "va2-s19",
        "va2-s20",
        "va2-s21",
        "va2-s22",
        "va2-j1",
        "va2-j2",
        "va2-j3",
        "va2-j4",
        "va2-j5"
      ]
    },
    {
      id: "sec-varc-mock-03",
      title: "Sectional VARC 03 — Metrics, Nature & Attention",
      subtitle: "What counting does to judgement, the two jobs of “natural”, and the price of distraction",
      note: "Indore VARC shape: 45 questions in 40 minutes. 40 MCQs and 5 typed para-jumbles, every one at +4 / −1. The passages are longer and more argumentative than a drill set; the standalone block covers vocabulary, idioms, grammar and verbal logic.",
      shelf: "starter",
      mix: "exam",
      durationMin: 40,
      ids: [
        "va3-a1",
        "va3-a2",
        "va3-a3",
        "va3-a4",
        "va3-a5",
        "va3-a6",
        "va3-b1",
        "va3-b2",
        "va3-b3",
        "va3-b4",
        "va3-b5",
        "va3-b6",
        "va3-c1",
        "va3-c2",
        "va3-c3",
        "va3-c4",
        "va3-c5",
        "va3-c6",
        "va3-s01",
        "va3-s02",
        "va3-s03",
        "va3-s04",
        "va3-s05",
        "va3-s06",
        "va3-s07",
        "va3-s08",
        "va3-s09",
        "va3-s10",
        "va3-s11",
        "va3-s12",
        "va3-s13",
        "va3-s14",
        "va3-s15",
        "va3-s16",
        "va3-s17",
        "va3-s18",
        "va3-s19",
        "va3-s20",
        "va3-s21",
        "va3-s22",
        "va3-j1",
        "va3-j2",
        "va3-j3",
        "va3-j4",
        "va3-j5"
      ]
    },
    {
      id: "sec-varc-mock-04",
      title: "Sectional VARC 04 — Numbers, Forgetting & Repair",
      subtitle: "Misleading true statistics, what search did to publication, and why legislation cannot redesign a phone",
      note: "Indore VARC shape: 45 questions in 40 minutes. 40 MCQs and 5 typed para-jumbles, every one at +4 / −1. Stem variety is deliberate: inference, tone, function of an example, and “which would the author accept” items, not just factual recall.",
      shelf: "starter",
      mix: "exam",
      durationMin: 40,
      ids: [
        "va4-a1",
        "va4-a2",
        "va4-a3",
        "va4-a4",
        "va4-a5",
        "va4-a6",
        "va4-b1",
        "va4-b2",
        "va4-b3",
        "va4-b4",
        "va4-b5",
        "va4-b6",
        "va4-c1",
        "va4-c2",
        "va4-c3",
        "va4-c4",
        "va4-c5",
        "va4-c6",
        "va4-s01",
        "va4-s02",
        "va4-s03",
        "va4-s04",
        "va4-s05",
        "va4-s06",
        "va4-s07",
        "va4-s08",
        "va4-s09",
        "va4-s10",
        "va4-s11",
        "va4-s12",
        "va4-s13",
        "va4-s14",
        "va4-s15",
        "va4-s16",
        "va4-s17",
        "va4-s18",
        "va4-s19",
        "va4-s20",
        "va4-s21",
        "va4-s22",
        "va4-j1",
        "va4-j2",
        "va4-j3",
        "va4-j4",
        "va4-j5"
      ]
    },
    {
      id: "sec-varc-mock-05",
      title: "Sectional VARC 05 — Translation, Reading & Institutional Memory",
      subtitle: "Why fidelity is a decision, what surveys of reading actually measure, and how institutions forget",
      note: "Indore VARC shape: 45 questions in 40 minutes. 40 MCQs and 5 typed para-jumbles, every one at +4 / −1. The passages reward close reading of concessions and scope words; several stems turn on a single clause.",
      shelf: "starter",
      mix: "exam",
      durationMin: 40,
      ids: [
        "va5-a1",
        "va5-a2",
        "va5-a3",
        "va5-a4",
        "va5-a5",
        "va5-a6",
        "va5-b1",
        "va5-b2",
        "va5-b3",
        "va5-b4",
        "va5-b5",
        "va5-b6",
        "va5-c1",
        "va5-c2",
        "va5-c3",
        "va5-c4",
        "va5-c5",
        "va5-c6",
        "va5-s01",
        "va5-s02",
        "va5-s03",
        "va5-s04",
        "va5-s05",
        "va5-s06",
        "va5-s07",
        "va5-s08",
        "va5-s09",
        "va5-s10",
        "va5-s11",
        "va5-s12",
        "va5-s13",
        "va5-s14",
        "va5-s15",
        "va5-s16",
        "va5-s17",
        "va5-s18",
        "va5-s19",
        "va5-s20",
        "va5-s21",
        "va5-s22",
        "va5-j1",
        "va5-j2",
        "va5-j3",
        "va5-j4",
        "va5-j5"
      ]
    },
    {
      id: "sec-varc-mock-06",
      title: "Sectional VARC 06 — Prediction, Nature & Consensus",
      subtitle: "What a market price and a poll each report, the unearned work of “artificial”, and when agreement is evidence",
      note: "Indore VARC shape: 45 questions in 40 minutes. 40 MCQs and 5 typed para-jumbles, every one at +4 / −1. Several items test the author’s qualifications, which is where the real paper separates candidates.",
      shelf: "starter",
      mix: "exam",
      durationMin: 40,
      ids: [
        "va6-a1",
        "va6-a2",
        "va6-a3",
        "va6-a4",
        "va6-a5",
        "va6-a6",
        "va6-b1",
        "va6-b2",
        "va6-b3",
        "va6-b4",
        "va6-b5",
        "va6-b6",
        "va6-c1",
        "va6-c2",
        "va6-c3",
        "va6-c4",
        "va6-c5",
        "va6-c6",
        "va6-s01",
        "va6-s02",
        "va6-s03",
        "va6-s04",
        "va6-s05",
        "va6-s06",
        "va6-s07",
        "va6-s08",
        "va6-s09",
        "va6-s10",
        "va6-s11",
        "va6-s12",
        "va6-s13",
        "va6-s14",
        "va6-s15",
        "va6-s16",
        "va6-s17",
        "va6-s18",
        "va6-s19",
        "va6-s20",
        "va6-s21",
        "va6-s22",
        "va6-j1",
        "va6-j2",
        "va6-j3",
        "va6-j4",
        "va6-j5"
      ]
    }
  ];
  /* END:PAPERS */

  /* MARKER:BANK */
  var BANK = {};

  BANK["vx1-a1"] = {
    id: "vx1-a1", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author claims that the accountability relationship \"reverses the direction in which authority was supposed to run\". Which observation supports that claim?",
    options: [
      "Experts are rarely asked to appear before a committee, and when they are, only about points of fact.",
      "Committees are not competent to judge technical answers, so the answer is accepted on other grounds.",
      "Committees sometimes ignore the specialist’s answer when it is inconvenient to accept what it implies.",
      "The correctness of the question is what the specialist was consulted to establish, and it is then imposed on her."
    ],
    answer: 3,
    explanation: "Key Concept: The reversal is a loop, not a hierarchy: the specialist is consulted about the adequacy of the question, and then required to answer that same question.\nStep-by-Step Solution: sentence three of the first paragraph: \"the correctness of the question is precisely what an expert is being consulted about\", and the demand then assumes that question is correctly put.\nExam Trap: Option 2 is true according to the passage but does not support the claim being asked about: incompetence in judging answers is a different defect from the loop in authority.",
    evidence: "the correctness of the question is precisely what an expert is being consulted about",
    passage: "The demand that experts be held to account is usually presented as a democratic corrective, and in most of its applications it is one. But the demand has a structure that its advocates rarely examine, and the structure does some work that is not democratic at all. To hold someone to account is to require an answer; to require an answer is to assume that the question has been correctly put; and the correctness of the question is precisely what an expert is being consulted about. The accountability relationship therefore reverses the direction in which authority was supposed to run, while appearing to constrain it.\n\nConsider the form the demand takes in practice. A committee summons a specialist and asks whether the proposed measure will work. When the specialist answers that the question cannot be answered as put — that the measure will work for one population and not another, or over one horizon and not another — the committee hears a refusal to answer, and a refusal is what accountability was designed to detect. The specialist is now in the position of having to defend a technical judgement to people who are entitled to ask why, but who are not equipped to distinguish a qualified answer from an evasive one.\n\nNone of this is an argument for deference, and it is worth being exact about why not. The alternative to accountability is not the expert's autonomy; it is the expert's unexamined discretion, which is a worse thing and which accountability does at least partially constrain. The point is that accountability as currently practised is calibrated to a failure mode — the expert who will not answer — that is less common and less dangerous than the one it cannot see: the expert who answers a badly put question because the badly put question is the one that will be accepted.\n\nA better arrangement would ask the specialist not for an answer but for a revision of the question, and would treat that revision as the deliverable rather than as a preliminary. This is not a small change. A committee that has asked a question has usually already decided what would count as an answer, and a specialist who returns with a different question has, in the committee's eyes, returned empty-handed. The incentive to answer the question as put is therefore built into the format, and it operates most strongly on the specialists who understand the question best.\n\nOne can imagine the objection that this is merely a plea for expertise to set its own terms, and the objection should be taken seriously, because that is exactly what it sounds like. The reply is that every arrangement sets terms; the question is only whether the terms are visible. A committee that insists on its question has made a decision about what is relevant, and it has made that decision in advance of hearing from the person it appointed to advise it on relevance. Making the question revisable would not transfer authority to the expert; it would make an existing transfer visible, and visibility is the only form of constraint that survives contact with a bad question."
  };

  BANK["vx1-a2"] = {
    id: "vx1-a2", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "It can be inferred that the author would regard a specialist who answers a badly put question as:",
    options: ["personally at fault, since a competent specialist can always rephrase", "more accountable than one who refuses, and therefore preferable", "more dangerous than one who refuses, though the format rewards him", "no different from one who refuses, since both avoid the question"],
    answer: 2,
    explanation: "Key Concept: The third paragraph ranks the two failure modes explicitly, and the fourth explains why the format pushes toward the worse one.\nStep-by-Step Solution: \"the expert who answers a badly put question\" is \"less common and less dangerous\" inverted — it is the failure accountability \"cannot see\", and \"the incentive to answer the question as put is therefore built into the format\".\nExam Trap: Option 1 converts a structural incentive into individual blame, which the passage is written to resist: the pressure \"operates most strongly on the specialists who understand the question best\".",
    passage: "The demand that experts be held to account is usually presented as a democratic corrective, and in most of its applications it is one. But the demand has a structure that its advocates rarely examine, and the structure does some work that is not democratic at all. To hold someone to account is to require an answer; to require an answer is to assume that the question has been correctly put; and the correctness of the question is precisely what an expert is being consulted about. The accountability relationship therefore reverses the direction in which authority was supposed to run, while appearing to constrain it.\n\nConsider the form the demand takes in practice. A committee summons a specialist and asks whether the proposed measure will work. When the specialist answers that the question cannot be answered as put — that the measure will work for one population and not another, or over one horizon and not another — the committee hears a refusal to answer, and a refusal is what accountability was designed to detect. The specialist is now in the position of having to defend a technical judgement to people who are entitled to ask why, but who are not equipped to distinguish a qualified answer from an evasive one.\n\nNone of this is an argument for deference, and it is worth being exact about why not. The alternative to accountability is not the expert's autonomy; it is the expert's unexamined discretion, which is a worse thing and which accountability does at least partially constrain. The point is that accountability as currently practised is calibrated to a failure mode — the expert who will not answer — that is less common and less dangerous than the one it cannot see: the expert who answers a badly put question because the badly put question is the one that will be accepted.\n\nA better arrangement would ask the specialist not for an answer but for a revision of the question, and would treat that revision as the deliverable rather than as a preliminary. This is not a small change. A committee that has asked a question has usually already decided what would count as an answer, and a specialist who returns with a different question has, in the committee's eyes, returned empty-handed. The incentive to answer the question as put is therefore built into the format, and it operates most strongly on the specialists who understand the question best.\n\nOne can imagine the objection that this is merely a plea for expertise to set its own terms, and the objection should be taken seriously, because that is exactly what it sounds like. The reply is that every arrangement sets terms; the question is only whether the terms are visible. A committee that insists on its question has made a decision about what is relevant, and it has made that decision in advance of hearing from the person it appointed to advise it on relevance. Making the question revisable would not transfer authority to the expert; it would make an existing transfer visible, and visibility is the only form of constraint that survives contact with a bad question."
  };

  BANK["vx1-a3"] = {
    id: "vx1-a3", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The phrase \"a bad question\" in the final sentence is doing which work?",
    options: [
      "It distinguishes committees from specialists in competence and in the authority to define the question.",
      "It weakens the argument by admitting the very objection that the passage has raised against itself.",
      "It concedes that the committee’s question may be ill-formed, which the earlier paragraphs deny.",
      "It names the object that any arrangement must survive, so that visibility rather than expertise becomes the test."
    ],
    answer: 3,
    explanation: "Key Concept: Read the last sentence against the objection it answers: the defence of the proposal is that visibility constrains regardless of whether the question is good.\nStep-by-Step Solution: \"the only form of constraint that survives contact with a bad question\" — the constraint that matters is exposure to objections, not the quality of the asker.\nExam Trap: Option 3 is the trap of reading the concession as contradiction: the passage never denies that questions are badly put; its whole argument assumes they often are.",
    evidence: "the only form of constraint that survives contact with a bad question",
    passage: "The demand that experts be held to account is usually presented as a democratic corrective, and in most of its applications it is one. But the demand has a structure that its advocates rarely examine, and the structure does some work that is not democratic at all. To hold someone to account is to require an answer; to require an answer is to assume that the question has been correctly put; and the correctness of the question is precisely what an expert is being consulted about. The accountability relationship therefore reverses the direction in which authority was supposed to run, while appearing to constrain it.\n\nConsider the form the demand takes in practice. A committee summons a specialist and asks whether the proposed measure will work. When the specialist answers that the question cannot be answered as put — that the measure will work for one population and not another, or over one horizon and not another — the committee hears a refusal to answer, and a refusal is what accountability was designed to detect. The specialist is now in the position of having to defend a technical judgement to people who are entitled to ask why, but who are not equipped to distinguish a qualified answer from an evasive one.\n\nNone of this is an argument for deference, and it is worth being exact about why not. The alternative to accountability is not the expert's autonomy; it is the expert's unexamined discretion, which is a worse thing and which accountability does at least partially constrain. The point is that accountability as currently practised is calibrated to a failure mode — the expert who will not answer — that is less common and less dangerous than the one it cannot see: the expert who answers a badly put question because the badly put question is the one that will be accepted.\n\nA better arrangement would ask the specialist not for an answer but for a revision of the question, and would treat that revision as the deliverable rather than as a preliminary. This is not a small change. A committee that has asked a question has usually already decided what would count as an answer, and a specialist who returns with a different question has, in the committee's eyes, returned empty-handed. The incentive to answer the question as put is therefore built into the format, and it operates most strongly on the specialists who understand the question best.\n\nOne can imagine the objection that this is merely a plea for expertise to set its own terms, and the objection should be taken seriously, because that is exactly what it sounds like. The reply is that every arrangement sets terms; the question is only whether the terms are visible. A committee that insists on its question has made a decision about what is relevant, and it has made that decision in advance of hearing from the person it appointed to advise it on relevance. Making the question revisable would not transfer authority to the expert; it would make an existing transfer visible, and visibility is the only form of constraint that survives contact with a bad question."
  };

  BANK["vx1-a4"] = {
    id: "vx1-a4", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which of the following best captures the author’s attitude to \"deference\" in the third paragraph?",
    options: [
      "Deference is rejected — not because the expert should be autonomous, but because its absence leaves discretion unexamined.",
      "Deference is defended against its critics as the only honest option that is available to a committee.",
      "Deference is impossible in practice, and the discussion of it is therefore entirely academic in character.",
      "No arrangement can be preferable to deference, since every arrangement sets terms of some kind or another."
    ],
    answer: 0,
    explanation: "Key Concept: The concession \"None of this is an argument for deference\" is immediately qualified by what the alternative is.\nStep-by-Step Solution: \"The alternative to accountability is not the expert’s autonomy; it is the expert’s unexamined discretion\" — deference is rejected for a specific reason, stated in the negative.\nExam Trap: Option 4 misreads \"every arrangement sets terms\" as an argument for indifference between arrangements, when it is used to support the visibility proposal.",
    passage: "The demand that experts be held to account is usually presented as a democratic corrective, and in most of its applications it is one. But the demand has a structure that its advocates rarely examine, and the structure does some work that is not democratic at all. To hold someone to account is to require an answer; to require an answer is to assume that the question has been correctly put; and the correctness of the question is precisely what an expert is being consulted about. The accountability relationship therefore reverses the direction in which authority was supposed to run, while appearing to constrain it.\n\nConsider the form the demand takes in practice. A committee summons a specialist and asks whether the proposed measure will work. When the specialist answers that the question cannot be answered as put — that the measure will work for one population and not another, or over one horizon and not another — the committee hears a refusal to answer, and a refusal is what accountability was designed to detect. The specialist is now in the position of having to defend a technical judgement to people who are entitled to ask why, but who are not equipped to distinguish a qualified answer from an evasive one.\n\nNone of this is an argument for deference, and it is worth being exact about why not. The alternative to accountability is not the expert's autonomy; it is the expert's unexamined discretion, which is a worse thing and which accountability does at least partially constrain. The point is that accountability as currently practised is calibrated to a failure mode — the expert who will not answer — that is less common and less dangerous than the one it cannot see: the expert who answers a badly put question because the badly put question is the one that will be accepted.\n\nA better arrangement would ask the specialist not for an answer but for a revision of the question, and would treat that revision as the deliverable rather than as a preliminary. This is not a small change. A committee that has asked a question has usually already decided what would count as an answer, and a specialist who returns with a different question has, in the committee's eyes, returned empty-handed. The incentive to answer the question as put is therefore built into the format, and it operates most strongly on the specialists who understand the question best.\n\nOne can imagine the objection that this is merely a plea for expertise to set its own terms, and the objection should be taken seriously, because that is exactly what it sounds like. The reply is that every arrangement sets terms; the question is only whether the terms are visible. A committee that insists on its question has made a decision about what is relevant, and it has made that decision in advance of hearing from the person it appointed to advise it on relevance. Making the question revisable would not transfer authority to the expert; it would make an existing transfer visible, and visibility is the only form of constraint that survives contact with a bad question."
  };

  BANK["vx1-a5"] = {
    id: "vx1-a5", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author says the change is \"not a small change\". The reason given is that:",
    options: [
      "committees are unwilling to revise the terms of reference they set",
      "a committee has usually decided what would count as an answer before it asks",
      "specialists rarely understand the questions they are asked by committees",
      "a revision of terms requires more time than committees have available"
    ],
    answer: 1,
    explanation: "Key Concept: The claim is supported by a mechanism, not by an attitude.\nStep-by-Step Solution: \"A committee that has asked a question has usually already decided what would count as an answer, and a specialist who returns with a different question has, in the committee’s eyes, returned empty-handed.\"\nExam Trap: Option 1 substitutes motives for mechanism; unwillingness is not what the paragraph argues, and it would not explain why the format itself is the problem.",
    evidence: "has usually already decided what would count as an answer",
    passage: "The demand that experts be held to account is usually presented as a democratic corrective, and in most of its applications it is one. But the demand has a structure that its advocates rarely examine, and the structure does some work that is not democratic at all. To hold someone to account is to require an answer; to require an answer is to assume that the question has been correctly put; and the correctness of the question is precisely what an expert is being consulted about. The accountability relationship therefore reverses the direction in which authority was supposed to run, while appearing to constrain it.\n\nConsider the form the demand takes in practice. A committee summons a specialist and asks whether the proposed measure will work. When the specialist answers that the question cannot be answered as put — that the measure will work for one population and not another, or over one horizon and not another — the committee hears a refusal to answer, and a refusal is what accountability was designed to detect. The specialist is now in the position of having to defend a technical judgement to people who are entitled to ask why, but who are not equipped to distinguish a qualified answer from an evasive one.\n\nNone of this is an argument for deference, and it is worth being exact about why not. The alternative to accountability is not the expert's autonomy; it is the expert's unexamined discretion, which is a worse thing and which accountability does at least partially constrain. The point is that accountability as currently practised is calibrated to a failure mode — the expert who will not answer — that is less common and less dangerous than the one it cannot see: the expert who answers a badly put question because the badly put question is the one that will be accepted.\n\nA better arrangement would ask the specialist not for an answer but for a revision of the question, and would treat that revision as the deliverable rather than as a preliminary. This is not a small change. A committee that has asked a question has usually already decided what would count as an answer, and a specialist who returns with a different question has, in the committee's eyes, returned empty-handed. The incentive to answer the question as put is therefore built into the format, and it operates most strongly on the specialists who understand the question best.\n\nOne can imagine the objection that this is merely a plea for expertise to set its own terms, and the objection should be taken seriously, because that is exactly what it sounds like. The reply is that every arrangement sets terms; the question is only whether the terms are visible. A committee that insists on its question has made a decision about what is relevant, and it has made that decision in advance of hearing from the person it appointed to advise it on relevance. Making the question revisable would not transfer authority to the expert; it would make an existing transfer visible, and visibility is the only form of constraint that survives contact with a bad question."
  };

  BANK["vx1-a6"] = {
    id: "vx1-a6", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which finding, if true, would most weaken the passage’s argument?",
    options: ["Specialists who revise the question are usually invited back and their revisions adopted.", "Some committees ask questions that specialists cannot answer at all.", "Accountability procedures are more common in democracies than elsewhere.", "Experts sometimes disagree with one another about the same question."],
    answer: 0,
    explanation: "Key Concept: The argument rests on an incentive: returning a revised question is treated as returning empty-handed, so the pressure runs toward answering as put.\nStep-by-Step Solution: if revisions were routinely adopted and their authors rewarded, the claimed incentive would not exist.\nExam Trap: Option 1 of your instinct — that specialists cannot answer — is exactly the case the passage already accommodates; unanswerable questions are its premise, not a counterexample.",
    passage: "The demand that experts be held to account is usually presented as a democratic corrective, and in most of its applications it is one. But the demand has a structure that its advocates rarely examine, and the structure does some work that is not democratic at all. To hold someone to account is to require an answer; to require an answer is to assume that the question has been correctly put; and the correctness of the question is precisely what an expert is being consulted about. The accountability relationship therefore reverses the direction in which authority was supposed to run, while appearing to constrain it.\n\nConsider the form the demand takes in practice. A committee summons a specialist and asks whether the proposed measure will work. When the specialist answers that the question cannot be answered as put — that the measure will work for one population and not another, or over one horizon and not another — the committee hears a refusal to answer, and a refusal is what accountability was designed to detect. The specialist is now in the position of having to defend a technical judgement to people who are entitled to ask why, but who are not equipped to distinguish a qualified answer from an evasive one.\n\nNone of this is an argument for deference, and it is worth being exact about why not. The alternative to accountability is not the expert's autonomy; it is the expert's unexamined discretion, which is a worse thing and which accountability does at least partially constrain. The point is that accountability as currently practised is calibrated to a failure mode — the expert who will not answer — that is less common and less dangerous than the one it cannot see: the expert who answers a badly put question because the badly put question is the one that will be accepted.\n\nA better arrangement would ask the specialist not for an answer but for a revision of the question, and would treat that revision as the deliverable rather than as a preliminary. This is not a small change. A committee that has asked a question has usually already decided what would count as an answer, and a specialist who returns with a different question has, in the committee's eyes, returned empty-handed. The incentive to answer the question as put is therefore built into the format, and it operates most strongly on the specialists who understand the question best.\n\nOne can imagine the objection that this is merely a plea for expertise to set its own terms, and the objection should be taken seriously, because that is exactly what it sounds like. The reply is that every arrangement sets terms; the question is only whether the terms are visible. A committee that insists on its question has made a decision about what is relevant, and it has made that decision in advance of hearing from the person it appointed to advise it on relevance. Making the question revisable would not transfer authority to the expert; it would make an existing transfer visible, and visibility is the only form of constraint that survives contact with a bad question."
  };

  BANK["vx1-b1"] = {
    id: "vx1-b1", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author describes the fairness argument as \"self-defeating\". The ground for that description is that it:",
    options: ["invites a reply that applies equally to any difference it proposes to correct", "has been refuted by empirical evidence about inherited advantage", "depends on a comparison between institutions rather than people", "concedes that individuals differ in ways no policy can equalise"],
    answer: 0,
    explanation: "Key Concept: \"Self-defeating\" is a structural charge: the argument supplies its opponent with a move that defeats every instance of it.\nStep-by-Step Solution: \"the reply is not decisive, but it is good enough to make the argument circular, since it can be made against any particular difference chosen for correction.\"\nExam Trap: Option 4 names the content of the reply, not the ground for calling the argument self-defeating; the objection is that the reply generalises, not that it is true.",
    evidence: "since it can be made against any particular difference chosen for correction",
    passage: "The case against inherited advantage is usually made in the currency of fairness, and it is a strong case, but it is not the strongest one available and in one respect it is self-defeating. Fairness locates the objection in the comparison between two people, one of whom began with more. That framing invites exactly the reply it gets: that the comparison is between individuals, that individuals differ in a thousand ways no policy can equalise, and that a demand to neutralise one difference while leaving the rest is arbitrary. The reply is not decisive, but it is good enough to make the argument circular, since it can be made against any particular difference chosen for correction.\n\nThe objection that does not have this problem is about what inherited advantage does to the stock of reasons in circulation. A position filled by inheritance is a position for which no reason had to be given, and the absence of a reason is not a local failure but a cumulative one: an institution that fills its places without reasons gradually loses its capacity to say what the places are for. This is a claim about institutions rather than about the individuals inside them, which is why the fairness reply cannot reach it.\n\nConsider what happens to a profession that recruits substantially through connection. It does not collapse; several do not. What it loses is the ability to answer the question of why its senior people are its senior people, and that ability turns out to be load-bearing in ways that are invisible until it is gone. The profession cannot defend a judgement against a challenge from outside, because the only defence available is a reason, and reasons were not the currency in which its positions were allocated. It cannot reform itself, for the same reason: reform requires an argument about what a position is for, and that argument has not been maintained.\n\nThere is a version of this claim that is merely rhetorical, and it should be distinguished from the one being made. It is not being said that inherited advantage produces incompetence; it often produces competence, and the competence is real. It is being said that competence acquired through inheritance is not accompanied by the institutional understanding of why the position exists, and that this understanding is what an institution draws on when it has to change. The loss is invisible in normal times and decisive in a crisis, which is why the argument is so hard to make politically: the evidence for it arrives only when it is too late to act on.\n\nThis also explains why the two arguments recommend different remedies, and why the fairness argument so often produces measures that do not work. A quota corrects a comparison; it does not restore a capacity to give reasons. An institution that has filled its places by quota and still cannot say what the places are for has corrected the comparison and left the defect intact."
  };

  BANK["vx1-b2"] = {
    id: "vx1-b2", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author says the institutional objection is one \"the fairness reply cannot reach\". The reason is that:",
    options: [
      "it accepts the fairness reply but denies that the reply is important to the argument being made",
      "it concerns the stock of reasons available to an institution, not a comparison between two people",
      "it is a stronger empirical claim than the fairness argument, and one that is easier to test",
      "it addresses only the professions that recruit through personal connection rather than openly"
    ],
    answer: 1,
    explanation: "Key Concept: The whole passage turns on a shift of object: from a comparison between individuals to a property of an institution.\nStep-by-Step Solution: \"This is a claim about institutions rather than about the individuals inside them, which is why the fairness reply cannot reach it.\"\nExam Trap: Option 4 takes the profession example as the claim itself; the example illustrates the mechanism and the claim is general.",
    passage: "The case against inherited advantage is usually made in the currency of fairness, and it is a strong case, but it is not the strongest one available and in one respect it is self-defeating. Fairness locates the objection in the comparison between two people, one of whom began with more. That framing invites exactly the reply it gets: that the comparison is between individuals, that individuals differ in a thousand ways no policy can equalise, and that a demand to neutralise one difference while leaving the rest is arbitrary. The reply is not decisive, but it is good enough to make the argument circular, since it can be made against any particular difference chosen for correction.\n\nThe objection that does not have this problem is about what inherited advantage does to the stock of reasons in circulation. A position filled by inheritance is a position for which no reason had to be given, and the absence of a reason is not a local failure but a cumulative one: an institution that fills its places without reasons gradually loses its capacity to say what the places are for. This is a claim about institutions rather than about the individuals inside them, which is why the fairness reply cannot reach it.\n\nConsider what happens to a profession that recruits substantially through connection. It does not collapse; several do not. What it loses is the ability to answer the question of why its senior people are its senior people, and that ability turns out to be load-bearing in ways that are invisible until it is gone. The profession cannot defend a judgement against a challenge from outside, because the only defence available is a reason, and reasons were not the currency in which its positions were allocated. It cannot reform itself, for the same reason: reform requires an argument about what a position is for, and that argument has not been maintained.\n\nThere is a version of this claim that is merely rhetorical, and it should be distinguished from the one being made. It is not being said that inherited advantage produces incompetence; it often produces competence, and the competence is real. It is being said that competence acquired through inheritance is not accompanied by the institutional understanding of why the position exists, and that this understanding is what an institution draws on when it has to change. The loss is invisible in normal times and decisive in a crisis, which is why the argument is so hard to make politically: the evidence for it arrives only when it is too late to act on.\n\nThis also explains why the two arguments recommend different remedies, and why the fairness argument so often produces measures that do not work. A quota corrects a comparison; it does not restore a capacity to give reasons. An institution that has filled its places by quota and still cannot say what the places are for has corrected the comparison and left the defect intact."
  };

  BANK["vx1-b3"] = {
    id: "vx1-b3", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "It can be inferred that the author would consider an inherited position filled by a competent person:",
    options: ["a genuine competence that leaves the institution without a reason it will need later", "evidence that inheritance produces competence reliably", "irrelevant to the argument, which concerns fairness rather than competence", "unproblematic, since competence is what the position requires"],
    answer: 0,
    explanation: "Key Concept: The fourth paragraph concedes the competence so that the loss can be located elsewhere.\nStep-by-Step Solution: \"It is not being said that inherited advantage produces incompetence; it often produces competence, and the competence is real… competence acquired through inheritance is not accompanied by the institutional understanding of why the position exists.\"\nExam Trap: Option 4 grants competence and then treats the matter as closed, which is exactly the step the passage forbids.",
    passage: "The case against inherited advantage is usually made in the currency of fairness, and it is a strong case, but it is not the strongest one available and in one respect it is self-defeating. Fairness locates the objection in the comparison between two people, one of whom began with more. That framing invites exactly the reply it gets: that the comparison is between individuals, that individuals differ in a thousand ways no policy can equalise, and that a demand to neutralise one difference while leaving the rest is arbitrary. The reply is not decisive, but it is good enough to make the argument circular, since it can be made against any particular difference chosen for correction.\n\nThe objection that does not have this problem is about what inherited advantage does to the stock of reasons in circulation. A position filled by inheritance is a position for which no reason had to be given, and the absence of a reason is not a local failure but a cumulative one: an institution that fills its places without reasons gradually loses its capacity to say what the places are for. This is a claim about institutions rather than about the individuals inside them, which is why the fairness reply cannot reach it.\n\nConsider what happens to a profession that recruits substantially through connection. It does not collapse; several do not. What it loses is the ability to answer the question of why its senior people are its senior people, and that ability turns out to be load-bearing in ways that are invisible until it is gone. The profession cannot defend a judgement against a challenge from outside, because the only defence available is a reason, and reasons were not the currency in which its positions were allocated. It cannot reform itself, for the same reason: reform requires an argument about what a position is for, and that argument has not been maintained.\n\nThere is a version of this claim that is merely rhetorical, and it should be distinguished from the one being made. It is not being said that inherited advantage produces incompetence; it often produces competence, and the competence is real. It is being said that competence acquired through inheritance is not accompanied by the institutional understanding of why the position exists, and that this understanding is what an institution draws on when it has to change. The loss is invisible in normal times and decisive in a crisis, which is why the argument is so hard to make politically: the evidence for it arrives only when it is too late to act on.\n\nThis also explains why the two arguments recommend different remedies, and why the fairness argument so often produces measures that do not work. A quota corrects a comparison; it does not restore a capacity to give reasons. An institution that has filled its places by quota and still cannot say what the places are for has corrected the comparison and left the defect intact."
  };

  BANK["vx1-b4"] = {
    id: "vx1-b4", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Why does the author say the evidence for the claim \"arrives only when it is too late to act on\"?",
    options: [
      "because no research has ever been funded on the question, so nothing is known either way",
      "because the claim is a rhetorical one rather than an empirical one, and cannot be tested",
      "because institutions destroy their records when they change their practices and their staff",
      "because the capacity in question is only tested by a crisis, by which time it must already exist"
    ],
    answer: 3,
    explanation: "Key Concept: The claim concerns a latent capacity, and a latent capacity is observed only in the circumstances that demand it.\nStep-by-Step Solution: \"The loss is invisible in normal times and decisive in a crisis\" — the deficit becomes visible at the moment it becomes consequential.\nExam Trap: Option 2 picks up the preceding paragraph’s distinction between the rhetorical and the real claim, and applies it to the wrong sentence.",
    evidence: "The loss is invisible in normal times and decisive in a crisis",
    passage: "The case against inherited advantage is usually made in the currency of fairness, and it is a strong case, but it is not the strongest one available and in one respect it is self-defeating. Fairness locates the objection in the comparison between two people, one of whom began with more. That framing invites exactly the reply it gets: that the comparison is between individuals, that individuals differ in a thousand ways no policy can equalise, and that a demand to neutralise one difference while leaving the rest is arbitrary. The reply is not decisive, but it is good enough to make the argument circular, since it can be made against any particular difference chosen for correction.\n\nThe objection that does not have this problem is about what inherited advantage does to the stock of reasons in circulation. A position filled by inheritance is a position for which no reason had to be given, and the absence of a reason is not a local failure but a cumulative one: an institution that fills its places without reasons gradually loses its capacity to say what the places are for. This is a claim about institutions rather than about the individuals inside them, which is why the fairness reply cannot reach it.\n\nConsider what happens to a profession that recruits substantially through connection. It does not collapse; several do not. What it loses is the ability to answer the question of why its senior people are its senior people, and that ability turns out to be load-bearing in ways that are invisible until it is gone. The profession cannot defend a judgement against a challenge from outside, because the only defence available is a reason, and reasons were not the currency in which its positions were allocated. It cannot reform itself, for the same reason: reform requires an argument about what a position is for, and that argument has not been maintained.\n\nThere is a version of this claim that is merely rhetorical, and it should be distinguished from the one being made. It is not being said that inherited advantage produces incompetence; it often produces competence, and the competence is real. It is being said that competence acquired through inheritance is not accompanied by the institutional understanding of why the position exists, and that this understanding is what an institution draws on when it has to change. The loss is invisible in normal times and decisive in a crisis, which is why the argument is so hard to make politically: the evidence for it arrives only when it is too late to act on.\n\nThis also explains why the two arguments recommend different remedies, and why the fairness argument so often produces measures that do not work. A quota corrects a comparison; it does not restore a capacity to give reasons. An institution that has filled its places by quota and still cannot say what the places are for has corrected the comparison and left the defect intact."
  };

  BANK["vx1-b5"] = {
    id: "vx1-b5", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The final paragraph implies that a quota is:",
    options: [
      "the only remedy the fairness argument can justify in principle",
      "an adequate remedy wrongly rejected by the institutions concerned",
      "a correction of the comparison that leaves the institutional defect untouched",
      "preferable to restoring a capacity to give reasons for a decision"
    ],
    answer: 2,
    explanation: "Key Concept: The distinction is between correcting a comparison and restoring a capacity; the paragraph explains why one remedy addresses one argument.\nStep-by-Step Solution: \"A quota corrects a comparison; it does not restore a capacity to give reasons.\"\nExam Trap: Option 1 is true of the fairness argument and is not the author’s claim about the quota; the passage takes no view on whether the fairness argument justifies it.",
    passage: "The case against inherited advantage is usually made in the currency of fairness, and it is a strong case, but it is not the strongest one available and in one respect it is self-defeating. Fairness locates the objection in the comparison between two people, one of whom began with more. That framing invites exactly the reply it gets: that the comparison is between individuals, that individuals differ in a thousand ways no policy can equalise, and that a demand to neutralise one difference while leaving the rest is arbitrary. The reply is not decisive, but it is good enough to make the argument circular, since it can be made against any particular difference chosen for correction.\n\nThe objection that does not have this problem is about what inherited advantage does to the stock of reasons in circulation. A position filled by inheritance is a position for which no reason had to be given, and the absence of a reason is not a local failure but a cumulative one: an institution that fills its places without reasons gradually loses its capacity to say what the places are for. This is a claim about institutions rather than about the individuals inside them, which is why the fairness reply cannot reach it.\n\nConsider what happens to a profession that recruits substantially through connection. It does not collapse; several do not. What it loses is the ability to answer the question of why its senior people are its senior people, and that ability turns out to be load-bearing in ways that are invisible until it is gone. The profession cannot defend a judgement against a challenge from outside, because the only defence available is a reason, and reasons were not the currency in which its positions were allocated. It cannot reform itself, for the same reason: reform requires an argument about what a position is for, and that argument has not been maintained.\n\nThere is a version of this claim that is merely rhetorical, and it should be distinguished from the one being made. It is not being said that inherited advantage produces incompetence; it often produces competence, and the competence is real. It is being said that competence acquired through inheritance is not accompanied by the institutional understanding of why the position exists, and that this understanding is what an institution draws on when it has to change. The loss is invisible in normal times and decisive in a crisis, which is why the argument is so hard to make politically: the evidence for it arrives only when it is too late to act on.\n\nThis also explains why the two arguments recommend different remedies, and why the fairness argument so often produces measures that do not work. A quota corrects a comparison; it does not restore a capacity to give reasons. An institution that has filled its places by quota and still cannot say what the places are for has corrected the comparison and left the defect intact."
  };

  BANK["vx1-b6"] = {
    id: "vx1-b6", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The passage’s argument would be undermined if it were shown that:",
    options: [
      "inherited advantage is far less common than the author assumes it to be in practice",
      "quotas have sometimes produced competent office-holders, which the passage denies",
      "professions differ from one another in their recruitment practices and their standards",
      "some institutions that recruit through connection produce sound reasons for their appointments"
    ],
    answer: 3,
    explanation: "Key Concept: The claim is that allocation without reasons erodes the capacity to give reasons; a counterexample would need an institution that allocates by connection and nonetheless retains that capacity.\nStep-by-Step Solution: the claim is characterised as cumulative (\"a local failure but a cumulative one\"), and one institution doing both would falsify the mechanism.\nExam Trap: Option 1 is an empirical quibble about frequency and leaves the mechanism intact; the argument does not rest on how common the practice is.",
    passage: "The case against inherited advantage is usually made in the currency of fairness, and it is a strong case, but it is not the strongest one available and in one respect it is self-defeating. Fairness locates the objection in the comparison between two people, one of whom began with more. That framing invites exactly the reply it gets: that the comparison is between individuals, that individuals differ in a thousand ways no policy can equalise, and that a demand to neutralise one difference while leaving the rest is arbitrary. The reply is not decisive, but it is good enough to make the argument circular, since it can be made against any particular difference chosen for correction.\n\nThe objection that does not have this problem is about what inherited advantage does to the stock of reasons in circulation. A position filled by inheritance is a position for which no reason had to be given, and the absence of a reason is not a local failure but a cumulative one: an institution that fills its places without reasons gradually loses its capacity to say what the places are for. This is a claim about institutions rather than about the individuals inside them, which is why the fairness reply cannot reach it.\n\nConsider what happens to a profession that recruits substantially through connection. It does not collapse; several do not. What it loses is the ability to answer the question of why its senior people are its senior people, and that ability turns out to be load-bearing in ways that are invisible until it is gone. The profession cannot defend a judgement against a challenge from outside, because the only defence available is a reason, and reasons were not the currency in which its positions were allocated. It cannot reform itself, for the same reason: reform requires an argument about what a position is for, and that argument has not been maintained.\n\nThere is a version of this claim that is merely rhetorical, and it should be distinguished from the one being made. It is not being said that inherited advantage produces incompetence; it often produces competence, and the competence is real. It is being said that competence acquired through inheritance is not accompanied by the institutional understanding of why the position exists, and that this understanding is what an institution draws on when it has to change. The loss is invisible in normal times and decisive in a crisis, which is why the argument is so hard to make politically: the evidence for it arrives only when it is too late to act on.\n\nThis also explains why the two arguments recommend different remedies, and why the fairness argument so often produces measures that do not work. A quota corrects a comparison; it does not restore a capacity to give reasons. An institution that has filled its places by quota and still cannot say what the places are for has corrected the comparison and left the defect intact."
  };

  BANK["vx1-s01"] = {
    id: "vx1-s01", topic: "Vocabulary", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Select the option that best preserves the meaning of the sentence: \"The minister’s statement was so hedged that reporters treated it as a non-denial denial.\"",
    options: ["reporters treated it as a refusal to comment", "reporters treated it as a denial of the original report", "reporters treated it as a correction of an earlier statement", "reporters treated it as a denial that did not deny anything"],
    answer: 3,
    explanation: "Key Concept: A \"non-denial denial\" is a statement that reads like a denial without denying; \"hedged\" supplies the evasive form.\nStep-by-Step Solution: the term preserves both halves: the shape of a denial, and the absence of a denial in it.\nExam Trap: Option 1 is close but wrong: a refusal to comment is openly evasive, whereas a non-denial denial works by appearing to answer.",
  };

  BANK["vx1-s02"] = {
    id: "vx1-s02",
    topic: "Vocabulary in context",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The report was ______: it set out the evidence for the scheme, gave the figures for its opponents only in a footnote, and concluded that the case was “substantially made out”.",
    options: [
      "tendentious, framed so as to favour one conclusion",
      "cursory, written quickly and without full consideration",
      "polemical, hostile in tone towards everyone involved",
      "exhaustive, setting out every figure that was available"
    ],
    answer: 0,
    explanation: "Key Concept: The colon shows a report whose arrangement does the arguing — supporting evidence in the text, contrary figures in a footnote.\nStep-by-Step Solution: “Tendentious” describes writing framed to favour a particular conclusion, which is what the placement of the figures achieves.\nExam Trap: “Polemical” is nearly right in register and is the strongest distractor — but polemic attacks openly, and this report makes no attack; its bias is in what it omits and where."
  };

  BANK["vx1-s04"] = {
    id: "vx1-s04", topic: "Vocabulary", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which pair are closest in meaning?",
    options: ["profligate / prodigal", "profligate / prolific", "prodigal / prodigious", "prolific / prodigious"],
    answer: 0,
    explanation: "Key Concept: Profligate and prodigal both mean recklessly wasteful.\nStep-by-Step Solution: prolific means producing much; prodigious means enormous; only the first pair share the sense of waste.\nExam Trap: The four words are chosen for their shared prefix, which is precisely what makes them impossible to distinguish by shape.",
  };

  BANK["vx1-s06"] = {
    id: "vx1-s06", topic: "Vocabulary", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the sentence in which the italicised word is used in its standard sense: \"*Ingenuous* as the question was, it exposed a real gap.\"",
    options: ["The word should be \"disingenuous\".", "The word should be \"ingenious\".", "The word should be \"ingénue\".", "The sentence is standard as it stands."],
    answer: 0,
    explanation: "Key Concept: Ingenuous means innocently frank; disingenuous means insincere while pretending frankness.\nStep-by-Step Solution: a question that exposes a gap is being described as artfully naïve, which is disingenuous.\nExam Trap: \"Ingenious\" is the near-homophone and the more common misspelling, which is why this item exists.",
  };

  BANK["vx1-s07"] = {
    id: "vx1-s07", topic: "Vocabulary", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Select the best word: \"The chair’s ruling was criticised not for being wrong but for being ___: it settled the point without anyone having argued it.\"",
    options: ["provisional", "peremptory", "perfunctory", "pre-emptive"],
    answer: 1,
    explanation: "Key Concept: Peremptory means putting an end to debate by authority rather than by argument.\nStep-by-Step Solution: the colon clause describes exactly a ruling that forecloses argument.\nExam Trap: \"Perfunctory\" describes carelessness; the objection here is not carelessness but the closure of argument. \"Pre-emptive\" is close but implies anticipation rather than authority.",
  };

  BANK["vx1-s08"] = {
    id: "vx1-s08", topic: "Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "\"The committee decided to draw a line under the episode.\" The decision was to:",
    options: ["distance itself from those responsible", "record the episode formally", "investigate the episode further", "treat the matter as closed"],
    answer: 3,
    explanation: "Key Concept: To draw a line under something is to close the account of it.\nStep-by-Step Solution: the accounting metaphor in \"under\" is the total of a column, after which nothing is added.\nExam Trap: Option 1 confuses closing a matter with disowning it; the idiom reports closure, not blame.",
  };

  BANK["vx1-s10"] = {
    id: "vx1-s10", topic: "Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "\"To call the result a mixed blessing\" is to say that it:",
    options: [
      "brought a benefit and a cost that could not be separated from it",
      "was neither good nor bad, and cannot be judged either way",
      "was good for some of those involved and bad for others",
      "was worse than the people who proposed it had expected"
    ],
    answer: 0,
    explanation: "Key Concept: The blessing is real; the mixture is within the benefit, not between people.\nStep-by-Step Solution: the idiom applies to a single outcome whose good and harm come together.\nExam Trap: Option 3 redistributes the mixture across people, which is a different claim (and one the idiom does not make).",
  };

  BANK["vx1-s12"] = {
    id: "vx1-s12", topic: "Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "\"The proposal was given short shrift.\" It was:",
    options: ["dismissed with little consideration", "summarised before discussion", "rejected after long debate", "postponed for lack of time"],
    answer: 0,
    explanation: "Key Concept: Shrift was the brief confession allowed before execution; short shrift is minimal attention.\nStep-by-Step Solution: the idiom records a decision taken quickly, not a delay.\nExam Trap: Option 3 is the trap of assuming that rejection implies debate; the point of the idiom is that there was none.",
  };

  BANK["vx1-s13"] = {
    id: "vx1-s13", topic: "Phrasal Verbs", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The auditor’s report ___, and the department conceded the error.",
    options: ["bore with", "bore out", "bore on", "bore up"],
    answer: 1,
    explanation: "Key Concept: Bear out means to confirm.\nStep-by-Step Solution: the concession in the second clause tells you the report was vindicated, so \"bore out\" with the objection understood.\nExam Trap: \"Bore on\" means was relevant to, which would leave the concession unexplained. \"Bore with\" means tolerated, which describes the committee’s patience rather than the report’s effect on the objection.",
  };

  BANK["vx1-s14"] = {
    id: "vx1-s14", topic: "Phrasal Verbs", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Two members ___ at the last moment, and the quorum failed.",
    options: ["stood by", "stood out", "stood down", "stood in"],
    answer: 2,
    explanation: "Key Concept: Stand down means to withdraw from a role or commitment.\nStep-by-Step Solution: the lost quorum requires withdrawal, not mere absence: stand down.\nExam Trap: \"Stood by\" means did nothing, which would not explain a formal failure of quorum. \"Stood in\" means substituted for somebody, which explains who was present and not why the body could not proceed.",
  };

  BANK["vx1-s15"] = {
    id: "vx1-s15", topic: "Phrasal Verbs", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The two accounts of the meeting ___, which is why the inquiry reopened.",
    options: [
      "tallied with each other on every point that was checked",
      "came off as intended by the people who arranged them",
      "put across the argument more clearly than the summary did",
      "cut across each other on the central question of liability"
    ],
    answer: 3,
    explanation: "Key Concept: Cut across, of accounts, means to contradict or conflict with.\nStep-by-Step Solution: an inquiry reopening is a response to conflict between accounts, not to agreement.\nExam Trap: \"Tallied with\" means agreed, which reverses the cause of a reopened inquiry. \"Came off\" means succeeded or happened as planned, which would close an inquiry rather than reopen one.",
  };

  BANK["vx1-s16"] = {
    id: "vx1-s16", topic: "Phrasal Verbs", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The committee was asked to ___ the earlier decision before the deadline.",
    options: ["revisit to", "revise about", "revisit", "revise on"],
    answer: 2,
    explanation: "Key Concept: Revisit is transitive and takes no preposition.\nStep-by-Step Solution: only option 3 is grammatical; the others attach prepositions the verb cannot take.\nExam Trap: Options 4 and 4 borrow the prepositional pattern of \"decide on\" and \"consult about\", which is why they read smoothly.",
  };

  BANK["vx1-s17"] = {
    id: "vx1-s17", topic: "Grammar", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the sentence that is grammatically correct.",
    options: ["Neither the chair nor the members is willing to comment.", "Neither the chair nor the members has been willing to comment.", "Neither the chair nor the members was willing to comment.", "Neither the chair nor the members were willing to comment."],
    answer: 3,
    explanation: "Key Concept: With \"neither… nor…\", the verb agrees with the nearer subject.\nStep-by-Step Solution: the nearer subject is \"members\", plural, so \"were\".\nExam Trap: Option 3 agrees with the first subject, which is the error proximity deliberately punishes. Option 1 follows the nearer noun but then uses a singular verb with a plural one, so it fails on the same principle it appears to satisfy.",
  };

  BANK["vx1-s18"] = {
    id: "vx1-s18", topic: "Grammar", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Identify the error, if any: \"Hardly had the findings been released when the ministry announced a review, which critics said was an attempt to change the subject.\"",
    options: ["which critics said was", "no error", "Hardly had the findings been released", "when the ministry announced"],
    answer: 1,
    explanation: "Key Concept: The construction is inverted and the tense sequence is correct.\nStep-by-Step Solution: \"Hardly had… when…\" is standard; the relative clause attaches to \"review\".\nExam Trap: \"Hardly… than\" would be the error, and its absence is what draws the eye away from \"no error\".",
  };

  BANK["vx1-s19"] = {
    id: "vx1-s19", topic: "Grammar", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the option that best completes the sentence: \"So complete was the consensus ___ no one thought to record the dissent.\"",
    options: ["that", "as", "which", "so that"],
    answer: 0,
    explanation: "Key Concept: \"So + adjective\" at the head of a clause takes \"that\" to introduce the result clause.\nStep-by-Step Solution: \"So complete was the consensus that…\".\nExam Trap: \"As\" belongs with \"such… as\" or \"so… as to\", neither of which fits a finite result clause. \"So that\" introduces a purpose, and the clause here is a result, which is why the two cannot be swapped without changing the meaning.",
  };

  BANK["vx1-s20"] = {
    id: "vx1-s20", topic: "Grammar", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the sentence with correct use of the subjunctive.",
    options: ["It is essential that the report will be submitted by Friday.", "It is essential for the report being submitted by Friday.", "It is essential that the report is submitted by Friday.", "It is essential that the report be submitted by Friday."],
    answer: 3,
    explanation: "Key Concept: After \"it is essential that\", formal usage takes the bare subjunctive.\nStep-by-Step Solution: \"be submitted\".\nExam Trap: Option 3 is standard in British usage and is still not the form tested here; when a paper tests the subjunctive, it wants the subjunctive. Option 1 uses \"will\", which states a future fact rather than the requirement the sentence is expressing.",
  };

  BANK["vx1-s21"] = {
    id: "vx1-s21", topic: "Grammar", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "\"The number of applicants ___ risen, and a number of them ___ still unqualified.\" Choose the correct pair.",
    options: ["has / is", "have / are", "has / are", "have / is"],
    answer: 2,
    explanation: "Key Concept: \"The number of\" is singular; \"a number of\" is plural.\nStep-by-Step Solution: \"has risen\" and \"a number of them are\".\nExam Trap: The two constructions are adjacent in the sentence, which is what makes the slip easy and the rule worth testing. Option 2 treats both subjects as plural; option 4 treats both as singular. The item is testing that the two constructions differ, not that either is difficult.",
  };

  BANK["vx1-s22"] = {
    id: "vx1-s22", topic: "Grammar", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the option that corrects the sentence without changing its meaning: \"Having been told the results, the decision to postpone seemed wise to us.\"",
    options: ["The decision to postpone, having been told the results, seemed wise to us.", "Having been told the results, the decision seemed wise to us to postpone.", "Being told the results, the decision seemed wise.", "Having been told the results, we thought the decision to postpone wise."],
    answer: 3,
    explanation: "Key Concept: The participle must attach to the subject that was told the results.\nStep-by-Step Solution: only option 4 makes \"we\" the subject of both the participle and the main clause.\nExam Trap: Option 1 keeps the words but leaves the dangling modifier intact, since \"the decision\" is still what was told.",
  };

  BANK["vx1-s23"] = {
    id: "vx1-s23", topic: "Grammar", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the sentence that is NOT grammatically correct.",
    options: ["Hardly had she spoken when the room fell silent.", "Barely had she spoken when the room fell silent.", "Scarcely had she spoken than the room fell silent.", "No sooner had she spoken than the room fell silent."],
    answer: 2,
    explanation: "Key Concept: Scarcely pairs with \"when\"; \"than\" pairs with \"no sooner\".\nStep-by-Step Solution: option 3 mixes the pairings, which is the classic confusion.\nExam Trap: The other three are correct and look interchangeable, so the item cannot be answered by ear. Option 1 and option 2 are both acceptable pairings, which is what makes the third look acceptable too: only the pairing of \"scarcely\" with \"than\" is wrong.",
  };

  BANK["vx1-s24"] = {
    id: "vx1-s24", topic: "Grammar", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "\"Neither of the proposals ___ acceptable, and each of the members ___ a reason.\"",
    options: ["were / have", "was / has", "were / has", "was / have"],
    answer: 1,
    explanation: "Key Concept: Both \"neither of\" and \"each of\" take singular verbs in formal usage.\nStep-by-Step Solution: \"was acceptable\" and \"has a reason\".\nExam Trap: The plural nouns immediately before each verb pull the agreement astray in both clauses. Option 1 turns both verbs plural and option 3 turns only the second, which is the commonest form of the error in each half.",
  };

  BANK["vx1-s26"] = {
    id: "vx1-s26", topic: "Verbal Ability", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "A report states: \"Complaints fell by 40% after the new form was introduced.\" Which additional fact would most undermine the inference that the form reduced complaints?",
    options: ["The form was shorter than its predecessor.", "Complaints had been falling before the form was introduced.", "Staff disliked the new form.", "The form was introduced in the same month as a change in how complaints were counted."],
    answer: 1,
    explanation: "Key Concept: A pre-existing trend is a competing explanation that survives the comparison.\nStep-by-Step Solution: if complaints were already falling, the fall after the form need not be caused by it. Option 4 is also damaging, but it attacks the measurement rather than the inference.\nExam Trap: Option 4 is the more dramatic answer and the weaker one for this question, which asks about the inference rather than about the data.",
  };

  BANK["vx1-s27"] = {
    id: "vx1-s27", topic: "Verbal Ability", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which pair of statements is inconsistent?",
    options: ["\"No member objected.\" / \"The chair objected.\"", "\"Fewer than ten attended.\" / \"Nine attended.\"", "\"All candidates passed.\" / \"One candidate failed.\"", "\"Most of the sample improved.\" / \"Some of the sample did not improve.\""],
    answer: 0,
    explanation: "Key Concept: Inconsistency requires contradiction, not just difference in strength.\nStep-by-Step Solution: \"no member\" is contradicted by a member objecting, and the chair is a member.\nExam Trap: Options 4 and 4 look inconsistent but only one of them is: \"most\" is compatible with \"some did not\".",
  };

  BANK["vx1-s28"] = {
    id: "vx1-s28", topic: "Verbal Ability", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The passage: \"Every audit we have run has found the accounts in order. We may therefore conclude that our accounting is sound.\" The reasoning assumes that:",
    options: [
      "no other firm has found errors in the same accounts",
      "the audits were conducted by competent and independent people",
      "the audits sampled the periods in which the errors would have occurred",
      "the accounts have never been altered since they were published"
    ],
    answer: 2,
    explanation: "Key Concept: The conclusion generalises from audits to the whole system, which requires the audits to have covered the risky parts.\nStep-by-Step Solution: if the audits sampled quiet periods, the evidence says nothing about the risky ones.\nExam Trap: Option 2 is plausible and insufficient: competent auditors sampling the wrong periods would still leave the inference broken.",
  };

  BANK["vx1-s29"] = {
    id: "vx1-s29", topic: "Paragraph Completion", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Complete the paragraph: \"The ministry has promised that the new rules will be reviewed after two years. It has not said who will conduct the review, or what would count as evidence that the rules had failed. ___\"",
    options: [
      "Two years is a long time in policy terms and the delay is notable.",
      "The ministry has been criticised for the delay by the opposition.",
      "The rules are therefore likely to succeed where earlier ones failed.",
      "A review whose terms are unspecified is a promise to look, not a commitment to act."
    ],
    answer: 3,
    explanation: "Key Concept: The paragraph supplies two omissions and expects the sentence that names their combined effect.\nStep-by-Step Solution: the omissions are about terms, so the completion must be about what an unspecified review can amount to.\nExam Trap: Option 1 is true and inert; it does not follow from the two omissions.",
  };

  BANK["vx1-s30"] = {
    id: "vx1-s30", topic: "Paragraph Completion", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Complete the paragraph: \"Critics of the settlement argue that it rewards the party that broke the agreement. That is true of this settlement. It is also true of nearly every settlement ever reached, since ___\"",
    options: ["settlements are usually decided by courts.", "the party with the stronger case has less need to settle.", "critics of settlements are rarely parties to them.", "the terms of a settlement are usually confidential."],
    answer: 1,
    explanation: "Key Concept: \"It is also true of nearly every settlement\" needs a reason drawn from the structure of settling, not from this case.\nStep-by-Step Solution: the minority position — the party that would lose at trial is the one that agrees to settle — supplies the general mechanism.\nExam Trap: Option 4 is a fact about settlements and not a reason for the pattern.",
  };

  BANK["vx1-s32"] = {
    id: "vx1-s32", topic: "Verbal Ability", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which sentence uses \"only\" so that the meaning is that the chair, and nobody else, approved?",
    options: ["The chair approved the minutes only.", "Only the chair approved the minutes.", "The chair only approved the minutes.", "The chair approved only the minutes."],
    answer: 1,
    explanation: "Key Concept: \"Only\" modifies the constituent immediately following it.\nStep-by-Step Solution: in option 2 it precedes \"the chair\", which is what the question asks to be singled out.\nExam Trap: Options 3 to 4 are all grammatical and all mean something else, which is why position rather than correctness decides.",
  };

  BANK["vx1-s36"] = {
    id: "vx1-s36", topic: "Verbal Ability", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "\"The policy failed because it was badly communicated.\" Which fact would most weaken that explanation?",
    options: [
      "The communication budget was cut shortly before the launch.",
      "Surveys showed that most people had heard of the policy by name.",
      "The policy was communicated through three separate channels at once.",
      "A nearly identical policy, communicated well, failed in the same way a year earlier."
    ],
    answer: 3,
    explanation: "Key Concept: An explanation is weakened by a case in which the cause was different and the effect still occurred.\nStep-by-Step Solution: if good communication still produced the same failure, communication is not doing the explanatory work.\nExam Trap: Option 1 names a communication weakness and so supports the explanation rather than undermining it.",
  };

  BANK["vx1-s37"] = {
    id: "vx1-s37", topic: "Verbal Ability", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "\"Every candidate we have hired from that institute has done well, so we should hire more.\" The reasoning is weakest because:",
    options: [
      "past performance never predicts future performance in any field of work whatsoever",
      "the sample may include candidates who left the firm early on, which distorts the result",
      "the hires had already passed the firm’s own selection, so their success is partly the filter’s",
      "the institute may be expensive to recruit from relative to other institutes in the region"
    ],
    answer: 2,
    explanation: "Key Concept: A conclusion about a source population drawn from people who passed a filter measures the filter as much as the source.\nStep-by-Step Solution: the successes are the ones who survived selection, so the evidence is contaminated by the selection.\nExam Trap: Option 1 is too strong; hiring always predicts, and the defect is the contaminated sample, not the attempt to predict.",
  };

  BANK["vx1-j1"] = {
    id: "vx1-j1", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as six letters, for example A B C D E F.\n\nA. Confidence is cheap where it cannot be checked, and expensive where it can.\nB. Organisations that score their forecasts discover within a year which of their experts are worth listening to.\nC. This is why the most confident voices in a room are so rarely the ones who keep records.\nD. The resistance to scoring is therefore not intellectual; it is a defence of an existing ranking.\nE. A forecast that is never scored is a statement about the forecaster’s intentions, not about the world.\nF. The discovery is unwelcome, because it attaches numbers to people who were previously measured by their fluency.",
    answerText: "AFCBED",
    traps: ["FACBED", "AFBCED", "AFCBDE"],
    explanation: "Key Concept: The claim about confidence has to be established before the organisational consequence is drawn.\nStep-by-Step Solution: the first sentence states the defect of an unscored forecast; the second explains why confidence survives unchecked; the third gives the mechanism; the fourth draws the organisational consequence; the fifth names why that consequence is unwelcome; the sixth restates the resistance in structural terms.\nExam Trap: Starting at the second sentence reads well but leaves the mechanism with nothing to explain.",
  };

  BANK["vx1-j2"] = {
    id: "vx1-j2", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as six letters, for example A B C D E F.\n\nA. The view survives because the failures of unenforced rules are dispersed, and each is attributed to a person rather than to the rule.\nB. This is why an unenforced rule does more harm than no rule at all: it teaches that rules are negotiable.\nC. Drafters treat the text of a rule as its substance and its enforcement as a matter of will.\nD. Enforcement is therefore not a supplement to a rule but part of what the rule means.\nE. On this view the text is complete before anyone decides whether to act on it.\nF. A law that is enforced only against the careless is obeyed by the careful and ignored by everyone else.",
    answerText: "EABFDC",
    traps: ["EABDFC", "EABFCD", "EBAFDC"],
    explanation: "Key Concept: The assumption and its mechanism must precede the conclusion about what a rule is.\nStep-by-Step Solution: the first states the drafting assumption; the second spells out what the assumption says about the text; the third explains why the assumption survives; the fourth describes what enforcement actually does; the fifth draws the conclusion about meaning; the sixth states the consequence.\nExam Trap: Putting the consequence before the conclusion about meaning makes the final claim appear without support.",
  };

  BANK["vx1-j3"] = {
    id: "vx1-j3", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as six letters, for example A B C D E F.\n\nA. The incentive operates on the cautious and the careless alike, and it operates earliest on the young.\nB. Without that change, the caution is rational, and blaming the cautious is a way of avoiding the question.\nC. The remedy is not to ask reviewers to be braver, since courage is not what the reward structure pays for.\nD. It is to change what counts as a contribution, so that a sharp negative result is worth publishing.\nE. Reviewers reward conclusions that cannot be attacked, and a conclusion that cannot be attacked is usually one that says very little.\nF. A field that rewards caution in this way will produce a literature in which every claim is defensible and none is useful.",
    answerText: "ECAFDB",
    traps: ["CEAFDB", "EACFDB", "ECABDF"],
    explanation: "Key Concept: The incentive must be named before its beneficiaries and its remedy.\nStep-by-Step Solution: the first states the incentive; the second names who it operates on; the third gives the field-level result; the fourth rules out the moralising remedy; the fifth supplies the structural one; the sixth draws the consequence for blame.\nExam Trap: Beginning with the remedy loses the diagnosis that makes it necessary.",
  };

  BANK["vx1-j4"] = {
    id: "vx1-j4", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as six letters, for example A B C D E F.\n\nA. The claim that a thing is natural is doing two jobs at once, and separating them leaves the argument much weaker.\nB. The second is evaluative: this is how it ought to be, and altering it is therefore suspect.\nC. A baseline is not a standard, which is why the descriptive claim, even when true, settles nothing about what should be preserved.\nD. The first job is descriptive: this is how the thing is found before intervention.\nE. Arguments that rely on the move survive by keeping it invisible, and become circular the moment it is named.\nF. Moving from the first to the second requires a step that is almost never made explicit, and cannot be defended when it is.",
    answerText: "DAFBCE",
    traps: ["ADFBCE", "DFACBE", "DAFBEC"],
    explanation: "Key Concept: A two-part distinction must be complete before its significance is drawn.\nStep-by-Step Solution: the first announces the distinction; the second and third give its two halves in the order promised; the fourth identifies the illegitimate step; the fifth says why the step fails; the sixth describes how the argument survives without being examined.\nExam Trap: Stating the failure before identifying the step leaves the reader without the thing that failed.",
  };

  BANK["vx1-j5"] = {
    id: "vx1-j5", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as six letters, for example A B C D E F.\n\nA. That framing invites the reply that individuals differ in a thousand ways no policy can equalise, and the reply is good enough to make the argument circular.\nB. This is why the two arguments recommend different remedies, and why the weaker one so often produces measures that do not work.\nC. An institution that has filled its places by quota and still cannot say what the places are for has corrected a comparison and left a defect intact.\nD. The institutional argument avoids this by asking what happens to the stock of reasons available to the institution.\nE. A position filled without a reason is a position for which nobody can say what it is for, and that loss accumulates.\nF. The fairness argument locates the objection in a comparison between two people, one of whom began with more.",
    answerText: "ECFDAB",
    traps: ["CEFDAB", "ECDFAB", "ECFADB"],
    explanation: "Key Concept: The contrast between the two arguments has to be set out before the remedies can be distinguished.\nStep-by-Step Solution: the first states the concluding claim about quota; the second gives the fairness argument; the third gives the reply that defeats it; the fourth introduces the institutional alternative; the fifth states its mechanism; the sixth returns to remedies.\nExam Trap: Opening with the fairness argument is the natural choice and is wrong, because the paragraph begins by asserting the conclusion it will earn.",
  };

  BANK["vx2-a1"] = {
    id: "vx2-a1", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author’s main purpose in comparing the present arrangement with the cathedral and the newspaper is to:",
    options: [
      "concede that earlier institutions were also commercial in character, which the passage grants",
      "show that earlier institutions held attention for much longer periods than digital platforms do",
      "separate the holding of attention from the obligation to answer for it, and locate the defect in the second",
      "argue that attention was better spent before it became measurable, which the author regrets"
    ],
    answer: 2,
    explanation: "Key Concept: The comparison exists to move the objection off quantity and on to accountability: the cathedral was answerable, the platform has arranged that nobody is.\nStep-by-Step Solution: the passage distinguishes them by what happened after capture (\"… what distinguished them was not the quantity of attention they held but their accountability\"), then names the present defect as the absence of anyone to answer.\nExam Trap: Option 2 is the reading the passage explicitly refuses: \"capture is not the interesting part\", and it says the difference is not that more attention is held.",
    passage: "The attention economy is usually described by its critics as a machine for capturing time, and the description is accurate as far as it goes. But it misplaces the argument, because capture is not the interesting part. Plenty of institutions have captured attention — the cathedral, the newspaper, the broadcast network — and what distinguished them was not the quantity of attention they held but their accountability for what they did with it. A cathedral that held a town's attention for two hours a week was answerable to the town. The distinguishing feature of the present arrangement is not that it holds more attention but that it has arranged for nobody to be answerable for the holding.\n\nThe mechanism is worth stating precisely, because it is usually described as a matter of design when it is better understood as a matter of measurement. A system that optimises for time-on-site is not indifferent to what the time is spent on; it is actively hostile to anything that ends the session. Content that satisfies a reader and sends her away is, in the terms the system is scored by, a failure. This is not a secret and it is not an accident: it follows from choosing engagement as the objective, and the choice was made for a reason that was perfectly respectable at the time, which is that engagement can be measured and satisfaction cannot.\n\nThe usual reply is that this describes a technical constraint rather than a moral failing, and that a firm which did otherwise would be displaced by one that did not. There is something in this, but it proves less than it appears to. The argument from competitive pressure establishes that no single firm can depart from the objective unilaterally; it does not establish that the objective is fixed, since objectives are set by the same institutions that set the terms of competition. What it does establish is that criticism directed at individual designers is misdirected, and this is the one conclusion the critics of the industry have been slowest to accept.\n\nIf that is right, the interesting question is not how to make the machine less addictive but how to make it answerable. Answerability requires a party who can be asked why, and the present arrangement has been carefully built so that no such party exists: the algorithm is defended as a neutral reflection of user preference, the preference is defended as the user's own, and the user is the one party with no standing to demand an account. Each of these defences is individually plausible, and together they form a closed loop in which responsibility circulates and never lands.\n\nThe proposals that follow from this are unglamorous for exactly that reason. A duty to explain a recommendation to the person who received it does not make the recommendation better, and it will strike anyone who wants the industry reformed as a weak instrument. But it does something the stronger instruments do not: it creates a party who can ask, and it makes the answer part of the record. Whether that improves what people read is an open question. Whether it makes the arrangement one in which a question can be asked at all is not."
  };

  BANK["vx2-a2"] = {
    id: "vx2-a2", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "According to the passage, a system scored on time-on-site treats content that satisfies a reader and ends the session as:",
    options: ["a success, provided the reader returns the following day", "an acceptable cost, since satisfaction cannot be measured at all", "a neutral outcome, since the reader’s judgement is not part of the objective", "a failure, because the measure the system is optimised against has fallen"],
    answer: 3,
    explanation: "Key Concept: The passage says such content is \"in the terms the system is scored by, a failure\", and that the system is not indifferent but \"actively hostile\" to it.\nStep-by-Step Solution: the sentence sets the satisfaction of the reader against the scoring, and the scoring is what decides. Nothing in the passage makes the return visit the criterion.\nExam Trap: Option 2 borrows the passage’s own claim that satisfaction cannot be measured, but uses it to soften the outcome into a cost; the passage says failure.",
    passage: "The attention economy is usually described by its critics as a machine for capturing time, and the description is accurate as far as it goes. But it misplaces the argument, because capture is not the interesting part. Plenty of institutions have captured attention — the cathedral, the newspaper, the broadcast network — and what distinguished them was not the quantity of attention they held but their accountability for what they did with it. A cathedral that held a town's attention for two hours a week was answerable to the town. The distinguishing feature of the present arrangement is not that it holds more attention but that it has arranged for nobody to be answerable for the holding.\n\nThe mechanism is worth stating precisely, because it is usually described as a matter of design when it is better understood as a matter of measurement. A system that optimises for time-on-site is not indifferent to what the time is spent on; it is actively hostile to anything that ends the session. Content that satisfies a reader and sends her away is, in the terms the system is scored by, a failure. This is not a secret and it is not an accident: it follows from choosing engagement as the objective, and the choice was made for a reason that was perfectly respectable at the time, which is that engagement can be measured and satisfaction cannot.\n\nThe usual reply is that this describes a technical constraint rather than a moral failing, and that a firm which did otherwise would be displaced by one that did not. There is something in this, but it proves less than it appears to. The argument from competitive pressure establishes that no single firm can depart from the objective unilaterally; it does not establish that the objective is fixed, since objectives are set by the same institutions that set the terms of competition. What it does establish is that criticism directed at individual designers is misdirected, and this is the one conclusion the critics of the industry have been slowest to accept.\n\nIf that is right, the interesting question is not how to make the machine less addictive but how to make it answerable. Answerability requires a party who can be asked why, and the present arrangement has been carefully built so that no such party exists: the algorithm is defended as a neutral reflection of user preference, the preference is defended as the user's own, and the user is the one party with no standing to demand an account. Each of these defences is individually plausible, and together they form a closed loop in which responsibility circulates and never lands.\n\nThe proposals that follow from this are unglamorous for exactly that reason. A duty to explain a recommendation to the person who received it does not make the recommendation better, and it will strike anyone who wants the industry reformed as a weak instrument. But it does something the stronger instruments do not: it creates a party who can ask, and it makes the answer part of the record. Whether that improves what people read is an open question. Whether it makes the arrangement one in which a question can be asked at all is not."
  };

  BANK["vx2-a3"] = {
    id: "vx2-a3", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which of the following best states the author’s attitude to the argument from competitive pressure?",
    options: [
      "It is the strongest argument in the passage, and the author endorses it without qualification anywhere",
      "It is false, because firms set the terms of competition rather than being constrained by them in practice",
      "It is partly sound, and it supports a conclusion about where criticism should be aimed rather than about what cannot be changed",
      "It is irrelevant, since the passage is concerned with morality rather than with markets and their structure"
    ],
    answer: 2,
    explanation: "Key Concept: The author grants the argument a limited force (\"something in this\") and then splits what it proves from what it appears to prove.\nStep-by-Step Solution: competitive pressure shows \"no single firm can depart from the objective unilaterally\"; it does not show the objective is fixed; and what it does establish is that criticism of individual designers is misdirected.\nExam Trap: Option 2 overstates the concession into a refutation. The author says the objective is set by institutions that also set the terms of competition, not that competition does nothing.",
    passage: "The attention economy is usually described by its critics as a machine for capturing time, and the description is accurate as far as it goes. But it misplaces the argument, because capture is not the interesting part. Plenty of institutions have captured attention — the cathedral, the newspaper, the broadcast network — and what distinguished them was not the quantity of attention they held but their accountability for what they did with it. A cathedral that held a town's attention for two hours a week was answerable to the town. The distinguishing feature of the present arrangement is not that it holds more attention but that it has arranged for nobody to be answerable for the holding.\n\nThe mechanism is worth stating precisely, because it is usually described as a matter of design when it is better understood as a matter of measurement. A system that optimises for time-on-site is not indifferent to what the time is spent on; it is actively hostile to anything that ends the session. Content that satisfies a reader and sends her away is, in the terms the system is scored by, a failure. This is not a secret and it is not an accident: it follows from choosing engagement as the objective, and the choice was made for a reason that was perfectly respectable at the time, which is that engagement can be measured and satisfaction cannot.\n\nThe usual reply is that this describes a technical constraint rather than a moral failing, and that a firm which did otherwise would be displaced by one that did not. There is something in this, but it proves less than it appears to. The argument from competitive pressure establishes that no single firm can depart from the objective unilaterally; it does not establish that the objective is fixed, since objectives are set by the same institutions that set the terms of competition. What it does establish is that criticism directed at individual designers is misdirected, and this is the one conclusion the critics of the industry have been slowest to accept.\n\nIf that is right, the interesting question is not how to make the machine less addictive but how to make it answerable. Answerability requires a party who can be asked why, and the present arrangement has been carefully built so that no such party exists: the algorithm is defended as a neutral reflection of user preference, the preference is defended as the user's own, and the user is the one party with no standing to demand an account. Each of these defences is individually plausible, and together they form a closed loop in which responsibility circulates and never lands.\n\nThe proposals that follow from this are unglamorous for exactly that reason. A duty to explain a recommendation to the person who received it does not make the recommendation better, and it will strike anyone who wants the industry reformed as a weak instrument. But it does something the stronger instruments do not: it creates a party who can ask, and it makes the answer part of the record. Whether that improves what people read is an open question. Whether it makes the arrangement one in which a question can be asked at all is not."
  };

  BANK["vx2-a4"] = {
    id: "vx2-a4", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The \"closed loop\" described in the fourth paragraph is closed because:",
    options: [
      "each defence is individually implausible, so only their combination can sustain the arrangement as a whole",
      "the algorithm, the preference and the user are each explained by another of the three, leaving no point at which an account can be demanded",
      "the user is prevented from seeing the algorithm that shapes her preference, so she has no basis on which to question it",
      "the three defences contradict one another openly, and it is the contradiction itself that stabilises the system"
    ],
    answer: 1,
    explanation: "Key Concept: A loop is closed when the parties account for one another in a circle, so that responsibility \"circulates and never lands\".\nStep-by-Step Solution: the algorithm defers to preference, preference is attributed to the user, and the user has no standing to demand an account — the last link returns the demand to where it started.\nExam Trap: Option 1 inverts the passage, which calls each defence \"individually plausible\"; it is their plausibility, not their weakness, that makes the loop hold.",
    passage: "The attention economy is usually described by its critics as a machine for capturing time, and the description is accurate as far as it goes. But it misplaces the argument, because capture is not the interesting part. Plenty of institutions have captured attention — the cathedral, the newspaper, the broadcast network — and what distinguished them was not the quantity of attention they held but their accountability for what they did with it. A cathedral that held a town's attention for two hours a week was answerable to the town. The distinguishing feature of the present arrangement is not that it holds more attention but that it has arranged for nobody to be answerable for the holding.\n\nThe mechanism is worth stating precisely, because it is usually described as a matter of design when it is better understood as a matter of measurement. A system that optimises for time-on-site is not indifferent to what the time is spent on; it is actively hostile to anything that ends the session. Content that satisfies a reader and sends her away is, in the terms the system is scored by, a failure. This is not a secret and it is not an accident: it follows from choosing engagement as the objective, and the choice was made for a reason that was perfectly respectable at the time, which is that engagement can be measured and satisfaction cannot.\n\nThe usual reply is that this describes a technical constraint rather than a moral failing, and that a firm which did otherwise would be displaced by one that did not. There is something in this, but it proves less than it appears to. The argument from competitive pressure establishes that no single firm can depart from the objective unilaterally; it does not establish that the objective is fixed, since objectives are set by the same institutions that set the terms of competition. What it does establish is that criticism directed at individual designers is misdirected, and this is the one conclusion the critics of the industry have been slowest to accept.\n\nIf that is right, the interesting question is not how to make the machine less addictive but how to make it answerable. Answerability requires a party who can be asked why, and the present arrangement has been carefully built so that no such party exists: the algorithm is defended as a neutral reflection of user preference, the preference is defended as the user's own, and the user is the one party with no standing to demand an account. Each of these defences is individually plausible, and together they form a closed loop in which responsibility circulates and never lands.\n\nThe proposals that follow from this are unglamorous for exactly that reason. A duty to explain a recommendation to the person who received it does not make the recommendation better, and it will strike anyone who wants the industry reformed as a weak instrument. But it does something the stronger instruments do not: it creates a party who can ask, and it makes the answer part of the record. Whether that improves what people read is an open question. Whether it makes the arrangement one in which a question can be asked at all is not."
  };

  BANK["vx2-a5"] = {
    id: "vx2-a5", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author would most likely regard a proposal to make platforms less addictive by limiting session length as:",
    options: ["aimed at the symptom the analysis sets aside, and likely to leave the question of who must answer unaffected", "objectionable, because it would displace firms rather than reform them", "sufficient, provided the limit is set by an institution rather than by the firm", "the remedy that follows most directly from the analysis, since it attacks the objective rather than the design"],
    answer: 0,
    explanation: "Key Concept: The passage turns from capture to answerability and says the interesting question is not how to make the machine less addictive.\nStep-by-Step Solution: \"the interesting question is not how to make the machine less addictive but how to make it answerable\", and the instrument the author does defend is a duty to explain, which creates a party who can ask.\nExam Trap: Option 4 sounds like the author’s own language about objectives, but changing the objective is not what the author asks for; answerability is.",
    passage: "The attention economy is usually described by its critics as a machine for capturing time, and the description is accurate as far as it goes. But it misplaces the argument, because capture is not the interesting part. Plenty of institutions have captured attention — the cathedral, the newspaper, the broadcast network — and what distinguished them was not the quantity of attention they held but their accountability for what they did with it. A cathedral that held a town's attention for two hours a week was answerable to the town. The distinguishing feature of the present arrangement is not that it holds more attention but that it has arranged for nobody to be answerable for the holding.\n\nThe mechanism is worth stating precisely, because it is usually described as a matter of design when it is better understood as a matter of measurement. A system that optimises for time-on-site is not indifferent to what the time is spent on; it is actively hostile to anything that ends the session. Content that satisfies a reader and sends her away is, in the terms the system is scored by, a failure. This is not a secret and it is not an accident: it follows from choosing engagement as the objective, and the choice was made for a reason that was perfectly respectable at the time, which is that engagement can be measured and satisfaction cannot.\n\nThe usual reply is that this describes a technical constraint rather than a moral failing, and that a firm which did otherwise would be displaced by one that did not. There is something in this, but it proves less than it appears to. The argument from competitive pressure establishes that no single firm can depart from the objective unilaterally; it does not establish that the objective is fixed, since objectives are set by the same institutions that set the terms of competition. What it does establish is that criticism directed at individual designers is misdirected, and this is the one conclusion the critics of the industry have been slowest to accept.\n\nIf that is right, the interesting question is not how to make the machine less addictive but how to make it answerable. Answerability requires a party who can be asked why, and the present arrangement has been carefully built so that no such party exists: the algorithm is defended as a neutral reflection of user preference, the preference is defended as the user's own, and the user is the one party with no standing to demand an account. Each of these defences is individually plausible, and together they form a closed loop in which responsibility circulates and never lands.\n\nThe proposals that follow from this are unglamorous for exactly that reason. A duty to explain a recommendation to the person who received it does not make the recommendation better, and it will strike anyone who wants the industry reformed as a weak instrument. But it does something the stronger instruments do not: it creates a party who can ask, and it makes the answer part of the record. Whether that improves what people read is an open question. Whether it makes the arrangement one in which a question can be asked at all is not."
  };

  BANK["vx2-a6"] = {
    id: "vx2-a6", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which of the following is an assumption the author makes but does not defend?",
    options: ["that a duty to explain a recommendation would leave the recommendation itself unchanged", "that the cathedral and the newspaper were answerable to the communities that attended them", "that engagement is easier to measure than satisfaction", "that a duty to explain would be sufficient to make a recommendation answerable in substance"],
    answer: 1,
    explanation: "Key Concept: An undefended assumption is one the argument needs and does not argue for. The comparison with earlier institutions carries weight only if those institutions were in fact answerable.\nStep-by-Step Solution: the whole contrast rests on the cathedral being \"answerable to the town\", which is asserted in passing and never supported; the other options are either argued in the text or are conclusions rather than premises.\nExam Trap: Option 4 is refused by the passage in as many words: the author says a duty to explain \"does not make the recommendation better\", so it is an assumption the argument explicitly declines to make rather than one it needs. Option 3 is argued in the second paragraph, which is what distinguishes an assumption from a premise the text supplies.",
    passage: "The attention economy is usually described by its critics as a machine for capturing time, and the description is accurate as far as it goes. But it misplaces the argument, because capture is not the interesting part. Plenty of institutions have captured attention — the cathedral, the newspaper, the broadcast network — and what distinguished them was not the quantity of attention they held but their accountability for what they did with it. A cathedral that held a town's attention for two hours a week was answerable to the town. The distinguishing feature of the present arrangement is not that it holds more attention but that it has arranged for nobody to be answerable for the holding.\n\nThe mechanism is worth stating precisely, because it is usually described as a matter of design when it is better understood as a matter of measurement. A system that optimises for time-on-site is not indifferent to what the time is spent on; it is actively hostile to anything that ends the session. Content that satisfies a reader and sends her away is, in the terms the system is scored by, a failure. This is not a secret and it is not an accident: it follows from choosing engagement as the objective, and the choice was made for a reason that was perfectly respectable at the time, which is that engagement can be measured and satisfaction cannot.\n\nThe usual reply is that this describes a technical constraint rather than a moral failing, and that a firm which did otherwise would be displaced by one that did not. There is something in this, but it proves less than it appears to. The argument from competitive pressure establishes that no single firm can depart from the objective unilaterally; it does not establish that the objective is fixed, since objectives are set by the same institutions that set the terms of competition. What it does establish is that criticism directed at individual designers is misdirected, and this is the one conclusion the critics of the industry have been slowest to accept.\n\nIf that is right, the interesting question is not how to make the machine less addictive but how to make it answerable. Answerability requires a party who can be asked why, and the present arrangement has been carefully built so that no such party exists: the algorithm is defended as a neutral reflection of user preference, the preference is defended as the user's own, and the user is the one party with no standing to demand an account. Each of these defences is individually plausible, and together they form a closed loop in which responsibility circulates and never lands.\n\nThe proposals that follow from this are unglamorous for exactly that reason. A duty to explain a recommendation to the person who received it does not make the recommendation better, and it will strike anyone who wants the industry reformed as a weak instrument. But it does something the stronger instruments do not: it creates a party who can ask, and it makes the answer part of the record. Whether that improves what people read is an open question. Whether it makes the arrangement one in which a question can be asked at all is not."
  };

  BANK["vx2-b1"] = {
    id: "vx2-b1", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author describes the choice of a basket as \"a claim about what matters that the index then presents as a measurement\" in order to:",
    options: [
      "argue that the choice of basket should be made by those who are measured rather than by statisticians",
      "distinguish a judgement embedded in the instrument from the figure it reports, which is what makes its authority misleading",
      "show that any index is far too biased to be useful for policy purposes of any kind, and should be abandoned",
      "criticise the indices that leave housing out of the basket in particular, since housing is the largest cost"
    ],
    answer: 1,
    explanation: "Key Concept: The sentence’s work is to separate two things the reader has been treating as one: a judgement about relevance, and a number.\nStep-by-Step Solution: the following sentence makes the point concrete — a CPI without housing \"is a statistic about the prices of the things it counted, offered as though it were the first\".\nExam Trap: Option 3 is the position the third paragraph explicitly refuses: \"None of this is an argument against indices\".",
    passage: "An index is a claim that a complicated thing can be compared to itself over time, and every such claim is a small act of violence against the thing being compared. The difficulty is not that indices are biased; it is that they must choose a basket, and the choice of basket is a claim about what matters that the index then presents as a measurement. A consumer price index that leaves out housing is not a statistic about prices. It is a statistic about the prices of the things it counted, offered as though it were the first.\n\nThis is well understood by statisticians and almost never communicated to the public, and the gap between the two is where most of the political argument about indices takes place. A government that revises a basket is accused of manipulating the figure. It is usually doing something less sinister and more damaging: it is updating an answer to a question nobody restated, so that the number continues to be published in the same units while meaning something slightly different each year. The accusation of manipulation is comforting because manipulation can be stopped. The real problem is that the number is honest, comparable to itself, and about a moving target.\n\nNone of this is an argument against indices, which have no serious rival for the job they do. It is an argument about what kind of thing they are, and the practical consequence is narrower than the critique suggests. An index used to compare a country to itself across five years is doing what it was built to do. An index used to compare two countries, or one country across twenty years, is being asked to perform a comparison its basket was never designed to survive, and the comparison will be made in units that quietly change meaning along the way. The error is not in the number but in the confidence with which it is carried beyond its range.\n\nThe most common defence is that the alternatives are worse: judgement without a number is unaccountable, and a rough number that everyone can inspect is better than a refined judgement that nobody can. This is true and it is not decisive, because it treats the choice as between a number and no number, when the real choice is between a number with its basket attached and a number without one. Publishing the basket does not make the index more accurate. It makes the claim inspectable, and an inspectable claim about a moving target is worth more than a precise one about a target that has been quietly redefined.\n\nWhat follows is a small discipline rather than a reform. An index should be published with the question it answers, and the question should be restated whenever the basket changes. The cost is that the series will appear to break, which is precisely why it is not done: a broken series is politically awkward in a way that a silently revised one is not. The awkwardness is the point. A number that cannot be broken is not a number that has been measured carefully; it is a number whose definition has been allowed to drift in order to keep it continuous."
  };

  BANK["vx2-b2"] = {
    id: "vx2-b2", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The accusation of manipulation is described as \"comforting\" because:",
    options: [
      "it identifies a remedy, whereas the real difficulty admits of none that would restore comparability",
      "governments do in fact manipulate baskets, and the accusation is therefore true as stated",
      "it shifts blame from the statisticians to the politicians who appoint them",
      "manipulation is easier to prove than a slow drift in what a basket contains"
    ],
    answer: 0,
    explanation: "Key Concept: The passage contrasts an accusation that can be stopped with a problem that cannot be, and the comfort lies in the first half of that contrast.\nStep-by-Step Solution: \"The accusation of manipulation is comforting because manipulation can be stopped. The real problem is that the number is honest, comparable to itself, and about a moving target.\"\nExam Trap: Option 2 takes the passage’s word for the accusation’s content and misses that the passage says the opposite is usually true: the government is \"doing something less sinister and more damaging\".",
    passage: "An index is a claim that a complicated thing can be compared to itself over time, and every such claim is a small act of violence against the thing being compared. The difficulty is not that indices are biased; it is that they must choose a basket, and the choice of basket is a claim about what matters that the index then presents as a measurement. A consumer price index that leaves out housing is not a statistic about prices. It is a statistic about the prices of the things it counted, offered as though it were the first.\n\nThis is well understood by statisticians and almost never communicated to the public, and the gap between the two is where most of the political argument about indices takes place. A government that revises a basket is accused of manipulating the figure. It is usually doing something less sinister and more damaging: it is updating an answer to a question nobody restated, so that the number continues to be published in the same units while meaning something slightly different each year. The accusation of manipulation is comforting because manipulation can be stopped. The real problem is that the number is honest, comparable to itself, and about a moving target.\n\nNone of this is an argument against indices, which have no serious rival for the job they do. It is an argument about what kind of thing they are, and the practical consequence is narrower than the critique suggests. An index used to compare a country to itself across five years is doing what it was built to do. An index used to compare two countries, or one country across twenty years, is being asked to perform a comparison its basket was never designed to survive, and the comparison will be made in units that quietly change meaning along the way. The error is not in the number but in the confidence with which it is carried beyond its range.\n\nThe most common defence is that the alternatives are worse: judgement without a number is unaccountable, and a rough number that everyone can inspect is better than a refined judgement that nobody can. This is true and it is not decisive, because it treats the choice as between a number and no number, when the real choice is between a number with its basket attached and a number without one. Publishing the basket does not make the index more accurate. It makes the claim inspectable, and an inspectable claim about a moving target is worth more than a precise one about a target that has been quietly redefined.\n\nWhat follows is a small discipline rather than a reform. An index should be published with the question it answers, and the question should be restated whenever the basket changes. The cost is that the series will appear to break, which is precisely why it is not done: a broken series is politically awkward in a way that a silently revised one is not. The awkwardness is the point. A number that cannot be broken is not a number that has been measured carefully; it is a number whose definition has been allowed to drift in order to keep it continuous."
  };

  BANK["vx2-b3"] = {
    id: "vx2-b3", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "It can be inferred that the author would consider a comparison of two countries’ inflation using national indices to be:",
    options: [
      "sound, since each index is honest about the basket that it uses in its own country",
      "a use beyond the range the instrument was designed for, in units whose meaning shifts across the comparison",
      "invalid only if one of the two baskets was revised during the period under comparison",
      "acceptable if the same basket is used by both countries throughout the whole period"
    ],
    answer: 1,
    explanation: "Key Concept: The third paragraph sorts legitimate from illegitimate uses by range: an index against itself over five years is what it was built for, and cross-country or long-run comparison is not.\nStep-by-Step Solution: \"an index used to compare two countries … is being asked to perform a comparison its basket was never designed to survive\", and the error is \"in the confidence with which it is carried beyond its range\".\nExam Trap: Option 3 narrows the objection to revision, but the passage’s point is that drift in meaning happens without any revision that anyone would notice.",
    passage: "An index is a claim that a complicated thing can be compared to itself over time, and every such claim is a small act of violence against the thing being compared. The difficulty is not that indices are biased; it is that they must choose a basket, and the choice of basket is a claim about what matters that the index then presents as a measurement. A consumer price index that leaves out housing is not a statistic about prices. It is a statistic about the prices of the things it counted, offered as though it were the first.\n\nThis is well understood by statisticians and almost never communicated to the public, and the gap between the two is where most of the political argument about indices takes place. A government that revises a basket is accused of manipulating the figure. It is usually doing something less sinister and more damaging: it is updating an answer to a question nobody restated, so that the number continues to be published in the same units while meaning something slightly different each year. The accusation of manipulation is comforting because manipulation can be stopped. The real problem is that the number is honest, comparable to itself, and about a moving target.\n\nNone of this is an argument against indices, which have no serious rival for the job they do. It is an argument about what kind of thing they are, and the practical consequence is narrower than the critique suggests. An index used to compare a country to itself across five years is doing what it was built to do. An index used to compare two countries, or one country across twenty years, is being asked to perform a comparison its basket was never designed to survive, and the comparison will be made in units that quietly change meaning along the way. The error is not in the number but in the confidence with which it is carried beyond its range.\n\nThe most common defence is that the alternatives are worse: judgement without a number is unaccountable, and a rough number that everyone can inspect is better than a refined judgement that nobody can. This is true and it is not decisive, because it treats the choice as between a number and no number, when the real choice is between a number with its basket attached and a number without one. Publishing the basket does not make the index more accurate. It makes the claim inspectable, and an inspectable claim about a moving target is worth more than a precise one about a target that has been quietly redefined.\n\nWhat follows is a small discipline rather than a reform. An index should be published with the question it answers, and the question should be restated whenever the basket changes. The cost is that the series will appear to break, which is precisely why it is not done: a broken series is politically awkward in a way that a silently revised one is not. The awkwardness is the point. A number that cannot be broken is not a number that has been measured carefully; it is a number whose definition has been allowed to drift in order to keep it continuous."
  };

  BANK["vx2-b4"] = {
    id: "vx2-b4", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author’s response to the defence that \"the alternatives are worse\" is that the defence:",
    options: [
      "confuses the accuracy of a number with the ease with which that number can be inspected by a reader",
      "is correct, and the passage’s proposal is therefore a counsel of perfection that no agency could meet",
      "sets up a choice between a number and no number, when the choice is between a number with its basket and one without",
      "understates the accuracy that a well-constructed index can achieve in practice, and so is too harsh"
    ],
    answer: 2,
    explanation: "Key Concept: The defence is granted and then shown to answer the wrong question, because it misdescribes the alternatives.\nStep-by-Step Solution: \"it treats the choice as between a number and no number, when the real choice is between a number with its basket attached and a number without one\".\nExam Trap: Option 2 accepts half the sentence. The author calls the defence \"true and it is not decisive\", which is the opposite of a counsel of perfection.",
    passage: "An index is a claim that a complicated thing can be compared to itself over time, and every such claim is a small act of violence against the thing being compared. The difficulty is not that indices are biased; it is that they must choose a basket, and the choice of basket is a claim about what matters that the index then presents as a measurement. A consumer price index that leaves out housing is not a statistic about prices. It is a statistic about the prices of the things it counted, offered as though it were the first.\n\nThis is well understood by statisticians and almost never communicated to the public, and the gap between the two is where most of the political argument about indices takes place. A government that revises a basket is accused of manipulating the figure. It is usually doing something less sinister and more damaging: it is updating an answer to a question nobody restated, so that the number continues to be published in the same units while meaning something slightly different each year. The accusation of manipulation is comforting because manipulation can be stopped. The real problem is that the number is honest, comparable to itself, and about a moving target.\n\nNone of this is an argument against indices, which have no serious rival for the job they do. It is an argument about what kind of thing they are, and the practical consequence is narrower than the critique suggests. An index used to compare a country to itself across five years is doing what it was built to do. An index used to compare two countries, or one country across twenty years, is being asked to perform a comparison its basket was never designed to survive, and the comparison will be made in units that quietly change meaning along the way. The error is not in the number but in the confidence with which it is carried beyond its range.\n\nThe most common defence is that the alternatives are worse: judgement without a number is unaccountable, and a rough number that everyone can inspect is better than a refined judgement that nobody can. This is true and it is not decisive, because it treats the choice as between a number and no number, when the real choice is between a number with its basket attached and a number without one. Publishing the basket does not make the index more accurate. It makes the claim inspectable, and an inspectable claim about a moving target is worth more than a precise one about a target that has been quietly redefined.\n\nWhat follows is a small discipline rather than a reform. An index should be published with the question it answers, and the question should be restated whenever the basket changes. The cost is that the series will appear to break, which is precisely why it is not done: a broken series is politically awkward in a way that a silently revised one is not. The awkwardness is the point. A number that cannot be broken is not a number that has been measured carefully; it is a number whose definition has been allowed to drift in order to keep it continuous."
  };

  BANK["vx2-b5"] = {
    id: "vx2-b5", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The claim that \"the awkwardness is the point\" depends on which of the following?",
    options: [
      "that a broken series is more accurate than a continuous one would have been",
      "that politicians are indifferent to how a statistical series appears in public",
      "that statisticians would prefer to break a series but are prevented from doing so",
      "that a series which appears to break will be less widely used, and that this is a price worth paying"
    ],
    answer: 3,
    explanation: "Key Concept: A cost is being defended as a benefit, which only works if the cost is real and the benefit is larger.\nStep-by-Step Solution: the passage calls the broken series \"politically awkward\" and says this is why the practice is not adopted; the awkwardness is then said to be the point, because it registers that the definition changed.\nExam Trap: Option 1 overstates the proposal into a claim about accuracy, which the author explicitly denies: publishing the basket does not make the index more accurate.",
    passage: "An index is a claim that a complicated thing can be compared to itself over time, and every such claim is a small act of violence against the thing being compared. The difficulty is not that indices are biased; it is that they must choose a basket, and the choice of basket is a claim about what matters that the index then presents as a measurement. A consumer price index that leaves out housing is not a statistic about prices. It is a statistic about the prices of the things it counted, offered as though it were the first.\n\nThis is well understood by statisticians and almost never communicated to the public, and the gap between the two is where most of the political argument about indices takes place. A government that revises a basket is accused of manipulating the figure. It is usually doing something less sinister and more damaging: it is updating an answer to a question nobody restated, so that the number continues to be published in the same units while meaning something slightly different each year. The accusation of manipulation is comforting because manipulation can be stopped. The real problem is that the number is honest, comparable to itself, and about a moving target.\n\nNone of this is an argument against indices, which have no serious rival for the job they do. It is an argument about what kind of thing they are, and the practical consequence is narrower than the critique suggests. An index used to compare a country to itself across five years is doing what it was built to do. An index used to compare two countries, or one country across twenty years, is being asked to perform a comparison its basket was never designed to survive, and the comparison will be made in units that quietly change meaning along the way. The error is not in the number but in the confidence with which it is carried beyond its range.\n\nThe most common defence is that the alternatives are worse: judgement without a number is unaccountable, and a rough number that everyone can inspect is better than a refined judgement that nobody can. This is true and it is not decisive, because it treats the choice as between a number and no number, when the real choice is between a number with its basket attached and a number without one. Publishing the basket does not make the index more accurate. It makes the claim inspectable, and an inspectable claim about a moving target is worth more than a precise one about a target that has been quietly redefined.\n\nWhat follows is a small discipline rather than a reform. An index should be published with the question it answers, and the question should be restated whenever the basket changes. The cost is that the series will appear to break, which is precisely why it is not done: a broken series is politically awkward in a way that a silently revised one is not. The awkwardness is the point. A number that cannot be broken is not a number that has been measured carefully; it is a number whose definition has been allowed to drift in order to keep it continuous."
  };

  BANK["vx2-b6"] = {
    id: "vx2-b6", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which of the following, if true, would most weaken the passage’s argument?",
    options: [
      "Long-run comparisons are rarely relied on by policymakers in practice, who prefer recent figures.",
      "Baskets are revised frequently, and the revisions are published in full at the time they are made.",
      "Indices whose definitions were allowed to drift for continuity were understood by their users to be approximate.",
      "Some indices are published with the question they answer restated at the start of each year, in a note."
    ],
    answer: 2,
    explanation: "Key Concept: The argument’s force rests on a silently drifted number being mistaken for a continuous measurement; if users already treat it as approximate, the harm named does not follow.\nStep-by-Step Solution: the remedy is defended on the ground that an inspectable claim is worth more than a precise one about a redefined target, and the harm is that the redefinition is invisible. Users who already discount the number dissolve that harm.\nExam Trap: Option 2 strengthens the passage rather than weakening it — full publication of revisions is close to the author’s own remedy.",
    passage: "An index is a claim that a complicated thing can be compared to itself over time, and every such claim is a small act of violence against the thing being compared. The difficulty is not that indices are biased; it is that they must choose a basket, and the choice of basket is a claim about what matters that the index then presents as a measurement. A consumer price index that leaves out housing is not a statistic about prices. It is a statistic about the prices of the things it counted, offered as though it were the first.\n\nThis is well understood by statisticians and almost never communicated to the public, and the gap between the two is where most of the political argument about indices takes place. A government that revises a basket is accused of manipulating the figure. It is usually doing something less sinister and more damaging: it is updating an answer to a question nobody restated, so that the number continues to be published in the same units while meaning something slightly different each year. The accusation of manipulation is comforting because manipulation can be stopped. The real problem is that the number is honest, comparable to itself, and about a moving target.\n\nNone of this is an argument against indices, which have no serious rival for the job they do. It is an argument about what kind of thing they are, and the practical consequence is narrower than the critique suggests. An index used to compare a country to itself across five years is doing what it was built to do. An index used to compare two countries, or one country across twenty years, is being asked to perform a comparison its basket was never designed to survive, and the comparison will be made in units that quietly change meaning along the way. The error is not in the number but in the confidence with which it is carried beyond its range.\n\nThe most common defence is that the alternatives are worse: judgement without a number is unaccountable, and a rough number that everyone can inspect is better than a refined judgement that nobody can. This is true and it is not decisive, because it treats the choice as between a number and no number, when the real choice is between a number with its basket attached and a number without one. Publishing the basket does not make the index more accurate. It makes the claim inspectable, and an inspectable claim about a moving target is worth more than a precise one about a target that has been quietly redefined.\n\nWhat follows is a small discipline rather than a reform. An index should be published with the question it answers, and the question should be restated whenever the basket changes. The cost is that the series will appear to break, which is precisely why it is not done: a broken series is politically awkward in a way that a silently revised one is not. The awkwardness is the point. A number that cannot be broken is not a number that has been measured carefully; it is a number whose definition has been allowed to drift in order to keep it continuous."
  };

  BANK["vx2-c01"] = {
    id: "vx2-c01", topic: "Confusing Words", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Four sentences follow. In three of them the italicised word is used correctly. Identify the sentence in which it is used INCORRECTLY.\n(1) The committee chose to *flout* the ruling and publish anyway.\n(2) He wore a *discreet* grey suit to the interview.\n(3) The clerk was dismissed for accepting *venial* gifts from contractors.\n(4) Her *pragmatic* response was to accept the smaller offer.",
    options: ["Sentence 4", "Sentence 1", "Sentence 2", "Sentence 3"],
    answer: 3,
    explanation: "Key Concept: Venal means open to bribery; venial means forgivable or slight. A clerk who takes gifts from contractors has done something venal, not venial, so sentence 3 uses the wrong member of the pair.\nStep-by-Step Solution: the sentence describes dismissal for accepting gifts, which is corruption and therefore venal. Sentences 1, 2 and 4 are standard: flout a ruling, a discreet suit, a pragmatic response.\nExam Trap: Sentence 1 attracts readers who believe flout needs an object like rules rather than a ruling, and sentence 2 attracts those who expect discrete. Both are correct as written, which is what makes the block a usage test rather than a spelling test.",
  };

  BANK["vx2-c02"] = {
    id: "vx2-c02", topic: "Confusing Words", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the pair that best completes the sentence.\nThe report was __________ in its detail but __________ in its conclusions: every figure was supplied, and none of them was allowed to disturb the recommendation.",
    options: ["exhaustive / equivocal", "exhausting / equivocal", "exhaustive / circumspect", "exhausting / circumspect"],
    answer: 2,
    explanation: "Key Concept: Exhaustive means covering everything and is the word for detail that is complete; exhausting means tiring. Circumspect means cautious about consequences, which is what a recommendation that survives every figure would have to be.\nStep-by-Step Solution: the second clause explains the first half — \"every figure was supplied\" — so the word is about coverage, not effort. The colon then opposes detail to conclusion: full on one side, careful on the other.\nExam Trap: Equivocal means ambiguous, and the sentence describes conclusions that are anything but: they are firm in a way the author finds suspicious.",
  };

  BANK["vx2-c03"] = {
    id: "vx2-c03", topic: "Confusing Words", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which sentence uses the italicised word correctly?",
    options: ["The tribunal declined to *mitigate* for the defendant’s age when fixing the penalty.", "The report was *mitigated* by the discovery of an audit trail.", "The new evidence served to *mitigate* against the earlier finding.", "The judge was asked to *mitigate* the sentence in view of the defendant’s age."],
    answer: 3,
    explanation: "Key Concept: Mitigate takes a direct object and means to make less severe; the intransitive construction is militate against, meaning to argue against.\nStep-by-Step Solution: sentence 2 has the correct transitive use with a penalty as its object. Sentence 1 uses mitigate where militate is required, since the intransitive verb is militate against. Sentence 3 gives mitigate a preposition instead of an object. Sentence 4 treats the report as something made less severe, when the audit trail changes its standing rather than its severity.\nExam Trap: Sentence 1 is the commonest error in Indian entrance papers precisely because it sounds formal. Milite is not a word, and mitigate never takes against.",
  };

  BANK["vx2-c04"] = {
    id: "vx2-c04", topic: "Confusing Words", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Select the option that fills both gaps correctly.\nThe two committees reached __________ conclusions on the same evidence, and their reports are so __________ that a reader can compare them clause by clause.",
    options: ["disparate / discrete", "disparate / discreet", "discreet / discrete", "discrete / discrete"],
    answer: 0,
    explanation: "Key Concept: Disparate means fundamentally different; discrete means separate and individually distinct; discreet means tactful. The first gap needs difference, the second needs separateness.\nStep-by-Step Solution: \"on the same evidence\" signals that the difference is the point, so the first blank is disparate. \"Compare them clause by clause\" requires that the reports be cleanly separated items, which is discrete.\nExam Trap: Option 3 uses discreet, whose meaning, tact, cannot attach to conclusions reached on evidence. The pair is chosen for its sound, and only one reading survives the second half of the sentence.",
  };

  BANK["vx2-c05"] = {
    id: "vx2-c05", topic: "Confusing Words", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "In which sentence is the italicised word used INCORRECTLY?",
    options: ["The *principal* reason for the delay was the absence of the auditor.", "The new policy will *affect* a change in the way applications are processed.", "The chairman was *loath* to commit the company to a date.", "Her *continual* interruptions made the hearing impossible to conduct."],
    answer: 1,
    explanation: "Key Concept: Affect as a verb means to influence; the change itself is what the policy effects. Effect as a verb means to bring about, and this sentence needs it.\nStep-by-Step Solution: sentence 4 says the policy will influence a change, when the intended meaning is that the policy will bring the change about. Sentences 1 to 3 are correct: loath to do something, continual for repeated interruptions, principal for chief.\nExam Trap: Continual and continuous are the usual pair tested in this family, and sentence 2 uses continual correctly for something that recurs with gaps — readers trained to hunt that pair strike it and miss the real error.",
  };

  BANK["vx2-p01"] = {
    id: "vx2-p01",
    topic: "Phrasal Verbs",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The committee ______ the list of candidates to three before the interviews, having begun with more than forty applications to consider.",
    options: [
      "narrowed the list down to three before the interviews began",
      "opened the list out to three before the interviews began",
      "stood the list down to three before the interviews began",
      "ruled the list in to three before the interviews began"
    ],
    answer: 0,
    explanation: "Key Concept: The blank describes reducing a number, and the clause supplies the direction — from more than forty down to three.\nStep-by-Step Solution: To narrow down is to reduce a set of options to a smaller one, which is what the committee did between applications and interviews.\nExam Trap: “Ruled in” also sounds like selection and tempts anyone matching the context of choosing rather than the direction: to rule in is to include something that had been excluded, which is not a reduction."
  };

  BANK["vx2-p02"] = {
    id: "vx2-p02", topic: "Phrasal Verbs", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the most appropriate phrase.\nThe two accounts of the transaction simply do not __________ one another: one records a loan and the other a payment.",
    options: ["square with", "put up with", "take after", "add up"],
    answer: 0,
    explanation: "Key Concept: Two accounts that are consistent square with each other. The other three phrases have objects of a different kind: figures add up, a person puts up with something, a child takes after a parent.\nStep-by-Step Solution: \"one records a loan and the other a payment\" supplies the contradiction, so the blank needs consistency, and square with is the only phrase here that means agreement between two records.\nExam Trap: Add up is the plausible wrong answer for anyone reading \"accounts\" as \"numbers\", since figures add up when they cohere. But add up is intransitive in that sense and cannot take a direct object, so it cannot govern the \"one another\" the sentence supplies.",
  };

  BANK["vx2-p03"] = {
    id: "vx2-p03", topic: "Phrasal Verbs", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the most appropriate phrase.\nThe committee was asked to __________ the earlier recommendation before the deadline, rather than to defend it.",
    options: ["stand by", "look into", "make up for", "come down on"],
    answer: 1,
    explanation: "Key Concept: Look into means to examine. The structure \"asked to X rather than to defend\" sets X against defending a decision already taken, so X must be an act of fresh enquiry.\nStep-by-Step Solution: standing by a recommendation is a way of defending it, which the sentence rules out; make up for compensates; come down on someone punishes or rebukes. Only look into reopens the question.\nExam Trap: Stand by is the choice of a reader who takes \"rather than to defend it\" as a contrast with abandoning the recommendation. The sentence’s contrast is between examining it and defending it, and standing by is a defence.",
  };

  BANK["vx2-p04"] = {
    id: "vx2-p04", topic: "Phrasal Verbs", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the most appropriate phrase.\nThe shortfall in revenue will have to be __________ by cuts in the capital budget.",
    options: ["made out", "made off with", "made up for", "made over to"],
    answer: 2,
    explanation: "Key Concept: Make up for means to compensate for a deficiency. The other three are unrelated: make off with is to steal, make over to is to transfer, make out is to discern or to claim falsely.\nStep-by-Step Solution: a shortfall is a deficiency and the cuts are the compensation, so the relation is one of offsetting. The passive \"will have to be ___ by\" requires a phrase whose object is the thing doing the compensating.\nExam Trap: Make out invites the reader who supplies \"by\" as an agent phrase. But the sentence’s \"by\" introduces the means of compensation, not a person doing the making out.",
  };

  BANK["vx2-i01"] = {
    id: "vx2-i01",
    topic: "Idioms",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Asked whether the minister had known about the transfer before it was announced, the official said that the minister “had not been briefed on the timing”, which was true and left the impression that she had been briefed on everything else. The official was being ______.",
    options: [
      "economical with the truth, telling it in a way that misleads",
      "a shot in the dark, guessing at an answer without evidence",
      "a red herring, raising a point that was irrelevant to the question",
      "a flash in the pan, succeeding once without any lasting effect"
    ],
    answer: 0,
    explanation: "Key Concept: The blank must describe a statement that is literally accurate and deliberately misleading, which is what the sentence spells out.\nStep-by-Step Solution: To be economical with the truth is to say what is true while leaving a false impression, which is exactly the effect described.\nExam Trap: “A red herring” is the strongest distractor, since the answer does divert attention — but a red herring is an irrelevant point, and this answer is relevant and carefully incomplete."
  };

  BANK["vx2-i02"] = {
    id: "vx2-i02", topic: "Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the most appropriate phrase.\nFor three years the department had been __________ over the question of the new intake, and no decision had emerged.",
    options: ["cutting corners", "at daggers drawn", "at sixes and sevens", "going round in circles"],
    answer: 3,
    explanation: "Key Concept: Going round in circles is repeated discussion that returns to its starting point without progress, and the second clause — no decision had emerged — is exactly that.\nStep-by-Step Solution: the blank is governed by \"over the question\" and the duration, which together imply a recurring debate. At daggers drawn is active hostility; at sixes and sevens is confusion; cutting corners is doing something cheaply.\nExam Trap: At daggers drawn fits the length of the dispute and is the answer of a reader who takes quarrelling as the point. The sentence reports no decision, which is stalemate rather than conflict.",
  };

  BANK["vx2-i03"] = {
    id: "vx2-i03", topic: "Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the most appropriate phrase.\nHer concession on the timetable was __________: it secured the votes she needed and cost her nothing she valued.",
    options: ["a shot across the bows", "a sop to Cerberus", "a blessing in disguise", "a bitter pill to swallow"],
    answer: 2,
    explanation: "Key Concept: A blessing in disguise is a benefit that initially appeared to be a loss. The sentence says the concession looked like a retreat and turned out to secure the votes.\nStep-by-Step Solution: the colon gives the outcome, which is advantageous, while the word \"concession\" frames it as a yielding. Only a blessing in disguise carries that reversal.\nExam Trap: A sop to Cerberus is the dangerous wrong answer, because it describes a concession given to buy peace and it fits the negotiator’s motive. What it misses is that a sop is a payment made to someone who has to be placated, whereas the sentence describes a trade the author of the concession profited from. A shot across the bows is a warning and there is no warning in the sentence.",
  };

  BANK["vx2-i04"] = {
    id: "vx2-i04", topic: "Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the most appropriate phrase.\nThe auditors’ power to compel documents was __________: the clause creating it was never brought into force.",
    options: ["a nod and a wink", "a dead letter", "a mare’s nest", "a tempest in a teacup"],
    answer: 1,
    explanation: "Key Concept: A dead letter is a provision that exists on paper and has no force in practice. A power created by a clause that was never brought into force is exactly that.\nStep-by-Step Solution: the sentence contrasts the creation of the power with its never having been activated, so the idiom must describe formal existence without effect. A mare’s nest is a discovery that proves false; a tempest in a teacup is disproportionate fuss; a nod and a wink is a covert arrangement.\nExam Trap: A tempest in a teacup attracts readers who take \"never brought into force\" as an outcome that came to nothing. The sentence describes a legal status rather than an episode of fuss, and a dead letter is the idiom for that status.",
  };

  BANK["vx2-g01"] = {
    id: "vx2-g01", topic: "Grammar", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Identify the grammatically correct sentence.",
    options: ["Having completed the audit in record time, submission of the report was made to the board.", "Having completed the audit in record time, the board received the report.", "Having completed the audit in record time, the report was submitted to the board.", "Having completed the audit in record time, the team submitted its report to the board."],
    answer: 3,
    explanation: "Key Concept: An opening participial phrase modifies the subject of the main clause, so the subject must be the party that did the completing.\nStep-by-Step Solution: only option 4 makes the team the subject, and the team is what completes an audit. In option 3 and option 1 the report and the submission are said to have completed the audit; in option 2 it is the board, which is the body that receives it.\nExam Trap: Option 3 is the commonest form of the error in the section because it is the order in which a writer naturally thinks: the action, then the document. Grammar requires the doer to follow the phrase.",
  };

  BANK["vx2-g02"] = {
    id: "vx2-g02", topic: "Grammar", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the option that corrects the error in the sentence.\nThe collection of manuscripts, together with the letters and the early notebooks, have been transferred to the archive.",
    options: ["were transferred to the archive", "have been transferred to the archive", "has been transferred to the archive", "have been transferring to the archive"],
    answer: 2,
    explanation: "Key Concept: The subject is the collection, which is singular. A phrase introduced by \"together with\" is parenthetical and does not create a compound subject.\nStep-by-Step Solution: strip the parenthetical — \"the collection … have been transferred\" — and the agreement error is visible. The collection is one thing, so the verb is has.\nExam Trap: Option 1 is the trap for a reader who treats the plural nearest noun as the subject and reaches for a plural past tense. It is also the only option that changes the tense of a sentence whose tense is not in question.",
  };

  BANK["vx2-g03"] = {
    id: "vx2-g03", topic: "Grammar", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the best version of the underlined part.\nThe proportion of graduates entering public service in the northern states is higher than *the southern states*.",
    options: ["those of the southern states", "the southern states", "in the southern states", "that of the southern states"],
    answer: 3,
    explanation: "Key Concept: A comparison must be between like and like. The subject is a proportion, so the second term must be a proportion, not a set of states.\nStep-by-Step Solution: the sentence compares the proportion in one group of states with something in another group, so the placeholder for proportion is required. Option 2 compares a proportion to states; option 3 compares a proportion in the north to a place in the south; option 1 uses a plural for a singular antecedent.\nExam Trap: Option 3 reads correctly aloud and is the commonest error in the block, because the missing word is the one the reader supplies silently. Written out, it compares a quantity with a location.",
  };

  BANK["vx2-g04"] = {
    id: "vx2-g04", topic: "Grammar", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Identify the sentence that is grammatically correct.",
    options: ["Neither the auditors nor the finance director was willing to sign the statement.", "Neither the auditors nor the finance director were willing to sign the statement.", "Neither the auditors or the finance director was willing to sign the statement.", "Neither the auditors nor the finance director been willing to sign the statement."],
    answer: 0,
    explanation: "Key Concept: With neither … nor, the verb agrees with the nearer subject. Here the nearer subject is the singular finance director, so the verb is was. Nor, not or, follows neither in this construction.\nStep-by-Step Solution: option 2 fails agreement with the nearer subject, option 3 pairs neither with or, and option 4 has no auxiliary at all.\nExam Trap: Option 2 is chosen by readers who apply the proximity rule in the wrong direction and agree with the first subject, the plural auditors. The rule is proximity, and proximity is to the director.",
  };

  BANK["vx2-f01"] = {
    id: "vx2-f01", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the pair of words that best fills the two gaps.\nThe scheme’s benefits were immediate and its costs were ____, which is why the objection was not that it had failed but that it had succeeded at a ____ price.",
    options: ["deferred / extortionate", "diffuse / modest", "negligible / nominal", "marginal / considerable"],
    answer: 0,
    explanation: "Key Concept: The two gaps must be in tension and must agree with the concession in the final clause. A benefit that is immediate and a cost that is deferred is the contrast the sentence needs, and a cost that is extreme is what makes success objectionable.\nStep-by-Step Solution: \"not that it had failed but that it had succeeded\" is only coherent if the success was bought dearly, so the second gap needs a word for an excessive price and the first must set cost against an immediate benefit.\nExam Trap: Option 2 is grammatical and even plausible until the last clause: a modest price would make the objection unintelligible, since nobody objects to succeeding cheaply.",
  };

  BANK["vx2-f02"] = {
    id: "vx2-f02", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the pair of words that best fills the two gaps.\nThe historian’s method is ____ rather than analytical: she assembles every document that survives and leaves the ____ to the reader.",
    options: ["tendentious / evidence", "eclectic / inference", "archival / arrangement", "exhaustive / conclusions"],
    answer: 1,
    explanation: "Key Concept: The colon after \"analytical\" promises a contrast, and the second clause describes the consequence of the first — the reader is left to draw what the historian does not argue.\nStep-by-Step Solution: assembling everything available and drawing nothing is the contrast between gathering and concluding, so the second gap must name what the author withholds. Eclectic does not mean exhaustive, so option 2 needs the reader to see eclectic as \"drawn from everywhere\", which the sentence then explains.\nExam Trap: Option 4 puts conclusions in the second gap and seems to fit, but \"exhaustive rather than analytical\" is not a contrast: a method can be both. Option 2 contrasts a way of gathering with a way of arguing.",
  };

  BANK["vx2-f03"] = {
    id: "vx2-f03", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the pair of words that best fills the two gaps.\nSo long as the committee’s terms of reference remain ____, every recommendation it makes can be ____ by the simple expedient of saying that it exceeded them.",
    options: ["narrow / dismissed", "vague / predicted", "contested / implemented", "published / reviewed"],
    answer: 0,
    explanation: "Key Concept: The second gap must be filled by something the clause then explains — saying a body exceeded its terms is a way of refusing its conclusions — and narrow terms are what make exceeding them easy.\nStep-by-Step Solution: \"by the simple expedient of saying that it exceeded them\" describes a dismissal, and the narrowness of the terms is what supplies the opportunity.\nExam Trap: Option 3 uses contested, which is plausible until the second gap: a contested term would make every recommendation uncertain, whereas the sentence describes a settled and easy way of disposing of them.",
  };

  BANK["vx2-f04"] = {
    id: "vx2-f04", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the word that best completes the sentence.\nFar from being a ____ measure, the new levy proved so easily avoided that it functioned as a ____ one.",
    options: ["modest / provisional", "revenue-raising / progressive", "temporary / permanent", "punitive / voluntary"],
    answer: 3,
    explanation: "Key Concept: \"Far from being X\" requires that the second half contradict X. A measure intended to punish, which can be avoided by anyone who tries, has become optional.\nStep-by-Step Solution: the first gap needs what the levy was meant to be, and the second what it turned out to be. Punitive against voluntary is a genuine contradiction; the other pairs are contrasts but not contradictions, and none of them follows from being avoidable.\nExam Trap: Option 1 offers a contrast in strength and duration, neither of which is what avoidability produces. The sentence’s evidence is compliance, not severity.",
  };

  BANK["vx2-pc1"] = {
    id: "vx2-pc1", topic: "Paragraph Cloze", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the sentence that best fills the gap in the paragraph.\n\nPublic consultations are usually defended on the ground that they improve decisions, and this is the weakest argument available for them. Most consultations cannot improve a decision, because the decision has been shaped by information the consultees do not have and cannot obtain in the time allowed. The argument that does hold is different. A consultation creates a record of who was asked, what they said, and what was done about it, and that record outlasts the officials who made the decision. __________. What the record does is make the decision revisable, and a decision that can be revisited is one that had to be argued for.",
    options: [
      "Officials therefore have an interest in keeping the record incomplete, and they act on it.",
      "Its purpose, then, is to slow the process down, which is a cost worth bearing only when the decision is a large one.",
      "This is a modest defence, and a stronger one than the claim to improve decisions, because it does not depend on the consultees being right.",
      "Consultees, for their part, tend to value the opportunity to be heard regardless of whether they are heeded."
    ],
    answer: 2,
    explanation: "Key Concept: The gap follows the claim that the record outlasts the officials and precedes the explanation of what the record does. The sentence in the gap must therefore both accept that the defence is modest and connect the two.\nStep-by-Step Solution: the paragraph opens by rejecting the strong argument, so a sentence conceding that the surviving argument is modest is exactly the turn the paragraph needs; \"because it does not depend on the consultees being right\" also explains why the strong argument failed.\nExam Trap: Option 2 continues the same vocabulary of cost and benefit and reads fluently, but it introduces a new claim about size that the paragraph never takes up, and it leaves \"What the record does is …\" without the antecedent it needs.",
  };

  BANK["vx2-pc2"] = {
    id: "vx2-pc2", topic: "Paragraph Cloze", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the sentence that best fills the gap in the paragraph.\n\nThe case for publishing research data is usually put in terms of trust, and trust is a poor reason to do it. A reader who would not believe a finding on the authors’ word will not believe it because a spreadsheet has been uploaded; the gesture reassures the already persuaded. The better reason is that publishing data changes what a researcher can attempt. An analyst who knows that her tables will be read by strangers builds them differently from one who does not, and __________. The gain is in the building, not in the publication.",
    options: ["publication therefore improves the standing of the authors more than the record", "the difference is visible in the number of tables a paper contains", "strangers are, on the whole, less forgiving readers than referees", "that difference is made before anyone decides whether to trust the result"],
    answer: 3,
    explanation: "Key Concept: The gap sits between the claim that the tables would be built differently and the conclusion that the gain is in the building rather than the publication. The sentence must locate the benefit before the moment of publication.\nStep-by-Step Solution: \"the gain is in the building, not in the publication\" is a conclusion about timing, so the gap needs the timing: the difference is produced upstream of any question of trust.\nExam Trap: Option 3 supplies a reason rather than a consequence and ends the sentence on a comparison between strangers and referees that the paragraph then drops. It is plausible, and it does not carry the argument forward.",
  };

  BANK["vx2-mx1"] = {
    id: "vx2-mx1", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Four numbered gaps appear in the paragraph. Choose the option whose four words fill the gaps in order.\n\nThe committee’s report is best read as an exercise in (1) ____ rather than in explanation. It catalogues the failures in meticulous order, and it (2) ____ any account of how they came about, on the ground that establishing causes was outside its remit. (3) ____, the committee was not asked to explain, only to record. The effect is to leave the reader with a (4) ____ of detail and no understanding of the sequence that produced it.",
    options: ["description / avoids / properly / surfeit", "prescription / forbears / reluctantly / dearth", "prescription / forgoes / necessarily / surplus", "depiction / eschews / arguably / surfeit"],
    answer: 0,
    explanation: "Key Concept: Each gap is decided by a different constraint. Gap 1 contrasts with \"explanation\"; gap 2 must mean to refrain from, and must take \"any account\" as its object; gap 3 must fit \"not ___ to establish causes\"; gap 4 is the noun of which the reader has too much.\nStep-by-Step Solution: \"catalogues the failures\" settles gap 1 as description. Gap 2 requires a verb of withholding, and avoids takes the object directly. Gap 3 is the passive \"was not ___ to establish\", which needs a word about being empowered or instructed, and \"constituted\" fits that sense. Gap 4 is a quantity of detail that overwhelms, which is a surfeit.\nExam Trap: Option 4 is the near-miss: depiction, eschews and abundance are all defensible, and only the third word ruins it, because a body is not \"commissioned to establish\" a cause in the sense of being the thing constituted for it. One word is enough to fail a four-word option, which is the whole point of the format.",
  };

  BANK["vx2-q01"] = {
    id: "vx2-q01", topic: "Paragraph Completion", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Complete the paragraph by choosing the sentence that best follows.\nCities have spent two decades making themselves legible to visitors: wayfinding, signage, timed entry, apps that tell you which gate to use. The gains are real and they accrue to people who arrive with a plan. The cost is less often noticed. __________",
    options: [
      "Visitors rarely notice the systems that have been designed for them, which is a measure of their success.",
      "Tourism in such cities has grown faster than the infrastructure that supports it, and the gap is widening.",
      "A city made easy for a first-time visitor is made harder to use for those who know it, because legibility removes the informal shortcuts.",
      "Wayfinding systems are expensive to install and to maintain over time, and few cities can afford them."
    ],
    answer: 2,
    explanation: "Key Concept: The paragraph sets a real gain against an unnoted cost and ends on the cost, so the completion must name a cost that falls on a party other than the visitor.\nStep-by-Step Solution: the opposition in the paragraph is between those who arrive with a plan and those who do not need one, so the cost is borne by residents and their local knowledge.\nExam Trap: Option 2 is true of many cities and is the wrong scale: it is a claim about capacity rather than the cost the paragraph has just said is overlooked. Option 4 is a cost but a financial one, and \"less often noticed\" points at something other than money.",
  };

  BANK["vx2-q02"] = {
    id: "vx2-q02", topic: "Paragraph Completion", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Complete the paragraph by choosing the sentence that best fills the gap in the middle.\nThe strongest objection to performance-related pay is not that it rewards the wrong people but that it changes what the job is. A teacher whose pay depends on a test score has been given a different job from the one she was trained for, and she will do the new one well. __________. The remedy is not to measure more carefully, since a more careful measure produces the same substitution with a better instrument.",
    options: [
      "Test scores are an unreliable indicator of a teacher’s contribution to a school and to its pupils.",
      "Teachers are, on the whole, opposed to being paid according to their results, and have said so.",
      "Schools in some countries have abandoned the practice after sustained opposition.",
      "It is not that she will cheat, though some will: she teaches to the measure, and competence hides the substitution."
    ],
    answer: 3,
    explanation: "Key Concept: The gap follows an assertion that the new job will be done well and precedes the claim that better measurement does not help. The sentence must explain why doing it well is the problem.\nStep-by-Step Solution: if the substitution were performed badly it would be visible and correctable; what makes it durable is that it is performed competently and therefore not noticed. That is exactly what the final sentence depends on.\nExam Trap: Option 1 is a version of the paragraph’s own subject and is too weak: the paragraph is not arguing that test scores are unreliable but that measuring the job changes it. Option 1 could be deleted without damaging the argument.",
  };

  BANK["vx2-q03"] = {
    id: "vx2-q03", topic: "Paragraph Summary", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which option best summarises the paragraph?\nEvery organisation has two kinds of rule: the ones it writes down and the ones it enforces. Where the two sets are the same, the organisation is legible and slow, because every exception must be drafted before it can be granted. Where they diverge, the organisation is quick and unpredictable: managers grant what the written rules forbid, and the practice is defensible only because everyone senior knows which way the divergence runs. The divergence is therefore not a failure of discipline. It is the mechanism by which the organisation buys speed, and it is bought with the inability to explain its own decisions to anyone newly arrived.",
    options: [
      "Every organisation is divided between those who know its practices and those who have just arrived.",
      "Written rules are less important than the informal practices that grow up around them in practice.",
      "An organisation buys speed by letting enforcement depart from its written rules, at the cost of explaining its decisions.",
      "Organisations should reduce the number of written rules in order to move faster than they do now."
    ],
    answer: 2,
    explanation: "Key Concept: A summary must carry the paragraph’s whole movement, which is from two sets of rules to a trade-off: speed in exchange for explainability.\nStep-by-Step Solution: the paragraph calls the divergence a mechanism for buying speed and names its price, and option 3 states both halves in the paragraph’s own terms.\nExam Trap: Option 2 is narrower: the paragraph is not making a general claim about the importance of informal practice but about a specific exchange. Option 4 is a recommendation the paragraph does not make, and option 1 is a consequence stated as though it were the subject.",
  };

  BANK["vx2-q04"] = {
    id: "vx2-q04", topic: "Paragraph Summary", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which option best summarises the paragraph?\nReviews are usually defended as filters, and as filters they are unreliable: two readers given the same paper often disagree, and the disagreement predicts little about the paper’s later standing. The defence that survives is not about selection but about manufacture. A paper that must be explained to two sceptical strangers is written differently from one that will not be, and the difference shows up in the claims the authors are willing to make. Judged as a filter, review is a poor instrument. Judged as a stage in production, it is the only thing standing between a draft and a press release.",
    options: ["Research would be better if authors wrote as though every paper would be read by sceptical strangers.", "Peer review is unreliable as a filter but valuable because the expectation of scrutiny changes how research is written.", "Peer review should be judged by the quality of the papers it rejects rather than by the papers it accepts.", "Two reviewers rarely agree, which shows that the process cannot be defended on grounds of selection."],
    answer: 1,
    explanation: "Key Concept: The paragraph explicitly moves its ground from selection to manufacture, and a summary must report both the concession and the shift.\nStep-by-Step Solution: the concession is that review is a poor filter; the surviving defence is that the expectation of being read closely changes what authors write, which the paragraph calls a stage in production.\nExam Trap: Option 4 makes only the concession, which the paragraph grants in order to move past it; a summary that stops there reports the half of the paragraph it was written to qualify. Option 1 turns the mechanism into advice.",
  };

  BANK["vx2-j1"] = {
    id: "vx2-j1", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as five letters, for example A B C D E.\n\nA. It settles the meaning of the rule for the case in hand.\nB. It also tells everyone affected which of the many things the sentence could have meant was in fact meant.\nC. This is why an institution that enforces sparingly ends up with rules nobody can state, even though every rule has been published.\nD. The first enforcement therefore does two things at once, and the second is rarely noticed.\nE. A rule that is never tested is not known to be a rule; it is known only to be a sentence.",
    answerText: "EDABC",
    traps: ["EADBC", "EDBCA", "DEABC"],
    explanation: "Key Concept: The paragraph moves from a claim about untested rules, to the double effect of a first enforcement, to the consequence for sparing enforcers.\nStep-by-Step Solution: A states the defect of an untested rule. B announces two effects and explicitly ranks them, which commits the paragraph to giving the first next and the second after. C and D supply those two in that order, D signalled by \"It also\". E then draws the consequence.\nExam Trap: This paragraph will not yield to the usual trick of finding the topic sentence. C is a complete sentence about enforcement and reads like an opening, but placing it first leaves \"the first enforcement\" in B with nothing to refer to.",
  };

  BANK["vx2-j2"] = {
    id: "vx2-j2", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as five letters, for example A B C D E.\n\nA. A hospital that is judged on waiting times will reduce waiting times, and it will do so by the cheapest means available, which is rarely the means that improves care.\nB. The divergence is not a sign of bad faith among those being measured.\nC. Where the two coincide, the target is a convenience; where they diverge, it becomes an instruction to produce the count.\nD. It is what any competent person does when told that one number will be used to judge her.\nE. Measured targets work on the assumption that the thing counted is the thing wanted.",
    answerText: "ECBDA",
    traps: ["CEBAD", "ECBAD", "ECDBA"],
    explanation: "Key Concept: The paragraph states an assumption, splits it into two cases, denies the obvious explanation of the bad case, replaces it with a better one, and then illustrates.\nStep-by-Step Solution: A gives the assumption. B splits it. C rules out bad faith, and D must follow C because \"It\" refers to the behaviour just denied to be bad faith. E is an illustration and can only come once the mechanism has been named.\nExam Trap: Putting E earlier, after B, is tempting because it illustrates the divergence directly. It also arrives before the paragraph has said why the divergence occurs, so C and D have nothing left to explain.",
  };

  BANK["vx2-j3"] = {
    id: "vx2-j3", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as five letters, for example A B C D E.\n\nA. The argument for transparency in public bodies rests on a claim about what citizens can do with information.\nB. It is easier to demand that a document be released than to build the capacity to read it, and the first demand can be won.\nC. Publication is therefore necessary and insufficient, which is an awkward position for a campaign to hold.\nD. If the information arrives in a form that no one has the time or the skill to process, the claim is not met.\nE. The awkwardness explains why the campaign so often settles for publication alone.",
    answerText: "ADCEB",
    traps: ["ACDEB", "ADEBC", "DACEB"],
    explanation: "Key Concept: A conditional argument, then its consequence, then an explanation of why the consequence is not acted on.\nStep-by-Step Solution: A states the claim. B states the condition under which it fails. C draws the conclusion signalled by \"therefore\". D explains the reaction to that conclusion, and E elaborates D with \"It is easier …\".\nExam Trap: D and E are the pair most often inverted. E explains why the easier demand is preferred; D names the preference. Reversing them makes the paragraph explain a fact it has not yet stated.",
  };

  BANK["vx2-j4"] = {
    id: "vx2-j4", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as five letters, for example A B C D E.\n\nA. The argument about deference therefore has no solution in the terms in which it is usually conducted.\nB. Expertise is usually treated as a stock of knowledge, and the treatment is what makes the question of deference so difficult.\nC. A capacity of that kind cannot be weighed against a quantity of knowledge, because the two are not measured in the same units.\nD. The difficulty is that expertise is better understood as a capacity to notice what is wrong with a question.\nE. On that view, deference is a decision about how much weight to give one person’s stock relative to another’s.",
    answerText: "BEDCA",
    traps: ["BDECA", "EBDCA", "BEDAC"],
    explanation: "Key Concept: A definition is offered, its consequence drawn, then replaced by a better definition whose consequence is drawn in turn, and a conclusion follows from the replacement.\nStep-by-Step Solution: A gives the received view. B draws what follows from it. C replaces it, and \"The difficulty is that\" is the pivot. D draws the consequence of the replacement, and E concludes from D, not from B.\nExam Trap: E can be read as following B, since B also describes a difficulty. But B’s difficulty has just been displaced by C, and a conclusion drawn from a view the paragraph has abandoned is the error this jumble is built to catch.",
  };

  BANK["vx2-j5"] = {
    id: "vx2-j5", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as five letters, for example A B C D E.\n\nA. The gap is invisible while the environment is stable, because a description is enough to operate by.\nB. It becomes decisive when the environment changes and the institution must choose what to stop doing.\nC. This is why institutions under pressure so often cut what is cheapest rather than what is least important.\nD. Most institutions can describe what they do; far fewer can say what they are for.\nE. A description cannot order its own priorities, since everything it lists is equally described.",
    answerText: "DABEC",
    traps: ["ADBEC", "DBAEC", "DAEBC"],
    explanation: "Key Concept: A static claim, the condition under which it does no harm, the condition under which it does, the reason, and the observed consequence.\nStep-by-Step Solution: A states the gap. B gives the stable case. C names the moment the gap matters, and the pronouns chain: \"The gap\" in B, \"It\" in C, \"A description\" in D, \"This\" in E. D must precede E because E reports the effect of the defect D describes.\nExam Trap: C is a strong candidate for the opening because it reads like a thesis. Put it first and \"It\" has no antecedent, and the paragraph loses the stable case that makes the defect worth remarking on.",
  };

  BANK["vx3-a1"] = {
    id: "vx3-a1", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author’s distinction between forecasts that are scored and forecasts that are not is drawn in order to:",
    options: [
      "separate a claim about improving decisions from a claim about authorising them",
      "argue that forecasting should be abandoned in favour of expert judgement about the future of an institution",
      "explain why institutions prefer the forecasts that are the cheapest to produce in-house",
      "show that unscored forecasts are usually produced by analysts acting in bad faith"
    ],
    answer: 0,
    explanation: "Key Concept: The passage does not attack forecasts. It splits one word into two functions and shows the institutional consequences diverge.\nStep-by-Step Solution: \"the two functions recommend opposite institutional arrangements\" — test and publish in one case, protect from audit in the other.\nExam Trap: Option 4 is explicitly refused in the third paragraph, and option 2 is refused in the fourth (\"it should be resisted\"). Both are positions the passage raises in order to reject.",
    passage: "Forecasting is usually defended on the ground that it improves decisions, and the defence survives only in the cases where the forecast is scored. A prediction that nobody records cannot be wrong, and a prediction that cannot be wrong is not doing the work a prediction does. It is doing something else instead: it is supplying the confidence that a decision needs in order to be taken, and it is supplying it at a price that nobody has to pay until much later, if at all.\n\nThe distinction matters because the two functions recommend opposite institutional arrangements. If forecasts are instruments for deciding, the sensible arrangement is to test them, publish the record, and let the poor performers be ignored. If forecasts are instruments for authorising, the sensible arrangement is the opposite: a forecaster who is audited becomes a forecaster who is careful, and a careful forecaster is one whose range of estimates narrows towards the safe. The institution gets the authorisation it wanted and loses the information it thought it was buying.\n\nThis is not a story about dishonest forecasters, and reading it as one is the commonest mistake made about it. A forecaster whose survival depends on being believed will produce believable numbers without ever deciding to mislead anybody, because the pressure operates on what gets said first and what gets said loudly, not on what gets said at all. The unbelievable estimate is not suppressed. It is offered once, hedged, in a meeting that nobody minutes.\n\nThere is a version of this argument that recommends abolishing the forecasts, and it should be resisted. A number that is known to be an authorisation device can still be read as evidence, provided the reader knows which device it is; the damage comes from the misreading, not from the number. What is required is not fewer forecasts but a second record, kept by someone whose interests are not served by the first one, of what was said before the decision and by whom.\n\nThe cost of that arrangement is real and worth stating plainly. A second record makes disagreement permanent and inspectable, which is uncomfortable for the people who have to work together afterwards. Institutions have repeatedly chosen the comfort over the record, and they have usually described the choice as a decision to trust their experts."
  };

  BANK["vx3-a2"] = {
    id: "vx3-a2", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "According to the passage, an audited forecaster whose range of estimates narrows towards the safe is:",
    options: [
      "evidence that the audit improves the quality of the forecasts that are published",
      "a predictable response that leaves the institution with less information than it had bought",
      "behaving dishonestly, since a careful forecaster would know better than to do it",
      "the intended outcome of any arrangement that publishes a record of past forecasts"
    ],
    answer: 1,
    explanation: "Key Concept: Narrowing is the cost of audit when the forecast is an authorisation device, not evidence of improvement.\nStep-by-Step Solution: \"The institution gets the authorisation it wanted and loses the information it thought it was buying\" states both halves; the sentence immediately before gives the mechanism, which is care.\nExam Trap: Option 3 imports the moral reading the third paragraph spends its length refusing: the pressure is said to operate without anyone deciding to mislead.",
    passage: "Forecasting is usually defended on the ground that it improves decisions, and the defence survives only in the cases where the forecast is scored. A prediction that nobody records cannot be wrong, and a prediction that cannot be wrong is not doing the work a prediction does. It is doing something else instead: it is supplying the confidence that a decision needs in order to be taken, and it is supplying it at a price that nobody has to pay until much later, if at all.\n\nThe distinction matters because the two functions recommend opposite institutional arrangements. If forecasts are instruments for deciding, the sensible arrangement is to test them, publish the record, and let the poor performers be ignored. If forecasts are instruments for authorising, the sensible arrangement is the opposite: a forecaster who is audited becomes a forecaster who is careful, and a careful forecaster is one whose range of estimates narrows towards the safe. The institution gets the authorisation it wanted and loses the information it thought it was buying.\n\nThis is not a story about dishonest forecasters, and reading it as one is the commonest mistake made about it. A forecaster whose survival depends on being believed will produce believable numbers without ever deciding to mislead anybody, because the pressure operates on what gets said first and what gets said loudly, not on what gets said at all. The unbelievable estimate is not suppressed. It is offered once, hedged, in a meeting that nobody minutes.\n\nThere is a version of this argument that recommends abolishing the forecasts, and it should be resisted. A number that is known to be an authorisation device can still be read as evidence, provided the reader knows which device it is; the damage comes from the misreading, not from the number. What is required is not fewer forecasts but a second record, kept by someone whose interests are not served by the first one, of what was said before the decision and by whom.\n\nThe cost of that arrangement is real and worth stating plainly. A second record makes disagreement permanent and inspectable, which is uncomfortable for the people who have to work together afterwards. Institutions have repeatedly chosen the comfort over the record, and they have usually described the choice as a decision to trust their experts."
  };

  BANK["vx3-a3"] = {
    id: "vx3-a3", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The example of the \"unbelievable estimate\" offered once, hedged, in a meeting nobody minutes is used to show that:",
    options: [
      "the distortion can occur through emphasis and timing rather than through suppression",
      "minutes of meetings are an unreliable record of what was said in the meetings themselves",
      "hedged estimates are the only ones that survive an audit of a forecaster’s record",
      "institutions suppress the estimates they do not like before anyone can read them"
    ],
    answer: 0,
    explanation: "Key Concept: The example is constructed to defeat the suppression explanation, because the third paragraph denies that anything is suppressed.\nStep-by-Step Solution: \"The unbelievable estimate is not suppressed\" is followed by the three ways it is nevertheless demoted: once, hedged, unminuted.\nExam Trap: Option 4 states the mechanism the paragraph exists to rule out. Option 2 is a true observation about minutes that the passage never uses.",
    passage: "Forecasting is usually defended on the ground that it improves decisions, and the defence survives only in the cases where the forecast is scored. A prediction that nobody records cannot be wrong, and a prediction that cannot be wrong is not doing the work a prediction does. It is doing something else instead: it is supplying the confidence that a decision needs in order to be taken, and it is supplying it at a price that nobody has to pay until much later, if at all.\n\nThe distinction matters because the two functions recommend opposite institutional arrangements. If forecasts are instruments for deciding, the sensible arrangement is to test them, publish the record, and let the poor performers be ignored. If forecasts are instruments for authorising, the sensible arrangement is the opposite: a forecaster who is audited becomes a forecaster who is careful, and a careful forecaster is one whose range of estimates narrows towards the safe. The institution gets the authorisation it wanted and loses the information it thought it was buying.\n\nThis is not a story about dishonest forecasters, and reading it as one is the commonest mistake made about it. A forecaster whose survival depends on being believed will produce believable numbers without ever deciding to mislead anybody, because the pressure operates on what gets said first and what gets said loudly, not on what gets said at all. The unbelievable estimate is not suppressed. It is offered once, hedged, in a meeting that nobody minutes.\n\nThere is a version of this argument that recommends abolishing the forecasts, and it should be resisted. A number that is known to be an authorisation device can still be read as evidence, provided the reader knows which device it is; the damage comes from the misreading, not from the number. What is required is not fewer forecasts but a second record, kept by someone whose interests are not served by the first one, of what was said before the decision and by whom.\n\nThe cost of that arrangement is real and worth stating plainly. A second record makes disagreement permanent and inspectable, which is uncomfortable for the people who have to work together afterwards. Institutions have repeatedly chosen the comfort over the record, and they have usually described the choice as a decision to trust their experts."
  };

  BANK["vx3-a4"] = {
    id: "vx3-a4", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "It can be inferred that the author would regard a regulator who responded to the argument by banning institutional forecasting as:",
    options: [
      "irrelevant, because regulators cannot influence how a forecast is produced in practice",
      "insufficient, because only a second record of the estimates can address the problem",
      "correct, since the passage identifies the misuse and banning it would remove the misuse",
      "overcorrecting: the number is usable as evidence once its function is known, and the damage lies in the misreading"
    ],
    answer: 3,
    explanation: "Key Concept: The fourth paragraph separates the misreading from the number and says the damage comes from the first.\nStep-by-Step Solution: \"A number that is known to be an authorisation device can still be read as evidence, provided the reader knows which device it is.\"\nExam Trap: Option 2 borrows the author’s own remedy and applies it to the wrong proposal. A second record is what the author wants *instead of* abolition, not in addition to it.",
    passage: "Forecasting is usually defended on the ground that it improves decisions, and the defence survives only in the cases where the forecast is scored. A prediction that nobody records cannot be wrong, and a prediction that cannot be wrong is not doing the work a prediction does. It is doing something else instead: it is supplying the confidence that a decision needs in order to be taken, and it is supplying it at a price that nobody has to pay until much later, if at all.\n\nThe distinction matters because the two functions recommend opposite institutional arrangements. If forecasts are instruments for deciding, the sensible arrangement is to test them, publish the record, and let the poor performers be ignored. If forecasts are instruments for authorising, the sensible arrangement is the opposite: a forecaster who is audited becomes a forecaster who is careful, and a careful forecaster is one whose range of estimates narrows towards the safe. The institution gets the authorisation it wanted and loses the information it thought it was buying.\n\nThis is not a story about dishonest forecasters, and reading it as one is the commonest mistake made about it. A forecaster whose survival depends on being believed will produce believable numbers without ever deciding to mislead anybody, because the pressure operates on what gets said first and what gets said loudly, not on what gets said at all. The unbelievable estimate is not suppressed. It is offered once, hedged, in a meeting that nobody minutes.\n\nThere is a version of this argument that recommends abolishing the forecasts, and it should be resisted. A number that is known to be an authorisation device can still be read as evidence, provided the reader knows which device it is; the damage comes from the misreading, not from the number. What is required is not fewer forecasts but a second record, kept by someone whose interests are not served by the first one, of what was said before the decision and by whom.\n\nThe cost of that arrangement is real and worth stating plainly. A second record makes disagreement permanent and inspectable, which is uncomfortable for the people who have to work together afterwards. Institutions have repeatedly chosen the comfort over the record, and they have usually described the choice as a decision to trust their experts."
  };

  BANK["vx3-a5"] = {
    id: "vx3-a5", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author says the cost of a second record \"is real and worth stating plainly\" because:",
    options: [
      "experts resent being audited by people who are not experts in their own field",
      "the arrangement is expensive to administer, and the passage concedes the point early on",
      "making disagreement permanent and inspectable damages the working relationships institutions value",
      "the second record will contain errors that a single record would never have contained"
    ],
    answer: 2,
    explanation: "Key Concept: The concession is about a social cost, and the next sentence supplies the evidence that institutions weigh it.\nStep-by-Step Solution: \"uncomfortable for the people who have to work together afterwards\", followed by \"Institutions have repeatedly chosen the comfort over the record\".\nExam Trap: Option 1 is a plausible objection the passage never makes; the cost named is to relationships, not to professional pride.",
    passage: "Forecasting is usually defended on the ground that it improves decisions, and the defence survives only in the cases where the forecast is scored. A prediction that nobody records cannot be wrong, and a prediction that cannot be wrong is not doing the work a prediction does. It is doing something else instead: it is supplying the confidence that a decision needs in order to be taken, and it is supplying it at a price that nobody has to pay until much later, if at all.\n\nThe distinction matters because the two functions recommend opposite institutional arrangements. If forecasts are instruments for deciding, the sensible arrangement is to test them, publish the record, and let the poor performers be ignored. If forecasts are instruments for authorising, the sensible arrangement is the opposite: a forecaster who is audited becomes a forecaster who is careful, and a careful forecaster is one whose range of estimates narrows towards the safe. The institution gets the authorisation it wanted and loses the information it thought it was buying.\n\nThis is not a story about dishonest forecasters, and reading it as one is the commonest mistake made about it. A forecaster whose survival depends on being believed will produce believable numbers without ever deciding to mislead anybody, because the pressure operates on what gets said first and what gets said loudly, not on what gets said at all. The unbelievable estimate is not suppressed. It is offered once, hedged, in a meeting that nobody minutes.\n\nThere is a version of this argument that recommends abolishing the forecasts, and it should be resisted. A number that is known to be an authorisation device can still be read as evidence, provided the reader knows which device it is; the damage comes from the misreading, not from the number. What is required is not fewer forecasts but a second record, kept by someone whose interests are not served by the first one, of what was said before the decision and by whom.\n\nThe cost of that arrangement is real and worth stating plainly. A second record makes disagreement permanent and inspectable, which is uncomfortable for the people who have to work together afterwards. Institutions have repeatedly chosen the comfort over the record, and they have usually described the choice as a decision to trust their experts."
  };

  BANK["vx3-a6"] = {
    id: "vx3-a6", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which of the following is an assumption of the passage’s argument rather than a claim it establishes?",
    options: ["a careful forecaster produces a narrower range of estimates", "institutions sometimes describe a choice for comfort as a decision to trust experts", "a forecaster whose predictions are recorded can be shown to have been wrong", "a second record kept by an uninterested party would be more accurate than the first"],
    answer: 3,
    explanation: "Key Concept: The proposal needs the second record to be *independent*, and independence is asserted as a condition rather than argued for; the other options are steps the text either argues or states as findings.\nStep-by-Step Solution: the remedy is \"kept by someone whose interests are not served by the first one\" — the reader is asked to accept that such a party exists and would record honestly.\nExam Trap: Option 1 looks like an assumption and is stated outright in the second paragraph, which makes it a premise the text supplies rather than one it leaves undefended.",
    passage: "Forecasting is usually defended on the ground that it improves decisions, and the defence survives only in the cases where the forecast is scored. A prediction that nobody records cannot be wrong, and a prediction that cannot be wrong is not doing the work a prediction does. It is doing something else instead: it is supplying the confidence that a decision needs in order to be taken, and it is supplying it at a price that nobody has to pay until much later, if at all.\n\nThe distinction matters because the two functions recommend opposite institutional arrangements. If forecasts are instruments for deciding, the sensible arrangement is to test them, publish the record, and let the poor performers be ignored. If forecasts are instruments for authorising, the sensible arrangement is the opposite: a forecaster who is audited becomes a forecaster who is careful, and a careful forecaster is one whose range of estimates narrows towards the safe. The institution gets the authorisation it wanted and loses the information it thought it was buying.\n\nThis is not a story about dishonest forecasters, and reading it as one is the commonest mistake made about it. A forecaster whose survival depends on being believed will produce believable numbers without ever deciding to mislead anybody, because the pressure operates on what gets said first and what gets said loudly, not on what gets said at all. The unbelievable estimate is not suppressed. It is offered once, hedged, in a meeting that nobody minutes.\n\nThere is a version of this argument that recommends abolishing the forecasts, and it should be resisted. A number that is known to be an authorisation device can still be read as evidence, provided the reader knows which device it is; the damage comes from the misreading, not from the number. What is required is not fewer forecasts but a second record, kept by someone whose interests are not served by the first one, of what was said before the decision and by whom.\n\nThe cost of that arrangement is real and worth stating plainly. A second record makes disagreement permanent and inspectable, which is uncomfortable for the people who have to work together afterwards. Institutions have repeatedly chosen the comfort over the record, and they have usually described the choice as a decision to trust their experts."
  };

  BANK["vx3-b1"] = {
    id: "vx3-b1", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author calls the waiting list \"the most convenient measure ever devised\" in a tone that is:",
    options: ["neutral, because the passage goes on to defend the measure", "dismissive, because the paragraph calls for the measure to be withdrawn", "admiring, because convenience is what makes comparison across regions possible", "ironic, because the convenience is offered as the reason for distrust rather than praise"],
    answer: 3,
    explanation: "Key Concept: The clause that follows — \"which is precisely what should make us suspicious\" — reverses the compliment.\nStep-by-Step Solution: the sentence lists three properties that are all advantages and then says a measure with those properties will be adopted whatever it measures.\nExam Trap: Option 2 overreads the irony into a proposal. The passage asks for the ordering rule to be published, not for the list to be withdrawn.",
    passage: "Waiting lists are the most convenient measure of a public service ever devised, which is precisely what should make us suspicious of them. They are cheap to collect, they move quickly in response to effort, and they can be compared across regions without anyone having to agree on what the service is for. A measure with those properties will be adopted whatever it measures, and what this one measures is the time between a request and an appointment.\n\nThe distortion that follows is not a failure of professional ethics. It is what happens when a single number becomes the description of a job. Two patients arrive on the same day, one with a condition that will worsen if it is left for a month and one with a condition that will not. The waiting list is indifferent between them. A clinician who is judged on the list is therefore being asked to treat the two as equivalent, and the request is not absurd: it is the only request that the measure can register.\n\nThe usual correction is to add a second measure, for severity, and this helps less than it appears to. Two measures can be traded against each other by anyone who controls the recording, and the trading is invisible in both figures. The problem is not the number of measures but their relation to the judgement they are standing in for, and no set of numbers can be in the right relation to a judgement that has not been written down.\n\nWhat does help is narrower and less satisfying. A service that publishes its waiting list alongside the rule it uses for ordering the list is auditable in a way that a service publishing the list alone is not, because the rule can be argued with and the list cannot. The gain is not accuracy. It is that a patient who is placed tenth can discover why she is tenth, and discover it without having to be a clinician.\n\nIt is worth being clear about what this proposal does not do. It does not shorten a single waiting list, and it will strike anyone responsible for a service as a demand for paperwork at the expense of the work. The reply is that the paperwork is already being done: every service that orders a list is applying a rule, and the only question is whether the rule is visible to the people it ranks."
  };

  BANK["vx3-b2"] = {
    id: "vx3-b2", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The passage describes the treatment of two patients on the same day in order to argue that:",
    options: [
      "waiting lists should be replaced by a measure of clinical outcome rather than delay",
      "clinicians should be trusted to rank patients without any rule being published at all",
      "a clinician judged on the list is asked to ignore a difference the measure cannot register",
      "severity cannot be recorded in a way that any two clinicians would ever agree on"
    ],
    answer: 2,
    explanation: "Key Concept: The passage locates the fault in the measure’s indifference, not in the clinician.\nStep-by-Step Solution: \"The waiting list is indifferent between them\" and \"it is the only request that the measure can register\".\nExam Trap: Option 2 inverts the passage: the author wants the rule written down, which is the opposite of leaving ranking to unrecorded judgement.",
    passage: "Waiting lists are the most convenient measure of a public service ever devised, which is precisely what should make us suspicious of them. They are cheap to collect, they move quickly in response to effort, and they can be compared across regions without anyone having to agree on what the service is for. A measure with those properties will be adopted whatever it measures, and what this one measures is the time between a request and an appointment.\n\nThe distortion that follows is not a failure of professional ethics. It is what happens when a single number becomes the description of a job. Two patients arrive on the same day, one with a condition that will worsen if it is left for a month and one with a condition that will not. The waiting list is indifferent between them. A clinician who is judged on the list is therefore being asked to treat the two as equivalent, and the request is not absurd: it is the only request that the measure can register.\n\nThe usual correction is to add a second measure, for severity, and this helps less than it appears to. Two measures can be traded against each other by anyone who controls the recording, and the trading is invisible in both figures. The problem is not the number of measures but their relation to the judgement they are standing in for, and no set of numbers can be in the right relation to a judgement that has not been written down.\n\nWhat does help is narrower and less satisfying. A service that publishes its waiting list alongside the rule it uses for ordering the list is auditable in a way that a service publishing the list alone is not, because the rule can be argued with and the list cannot. The gain is not accuracy. It is that a patient who is placed tenth can discover why she is tenth, and discover it without having to be a clinician.\n\nIt is worth being clear about what this proposal does not do. It does not shorten a single waiting list, and it will strike anyone responsible for a service as a demand for paperwork at the expense of the work. The reply is that the paperwork is already being done: every service that orders a list is applying a rule, and the only question is whether the rule is visible to the people it ranks."
  };

  BANK["vx3-b3"] = {
    id: "vx3-b3", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Why does the author say that adding a severity measure \"helps less than it appears to\"?",
    options: [
      "because clinicians will ignore any measure that is not tied to the funding of their service",
      "because a second measure makes the two figures harder to compare across regions of the country",
      "because severity cannot be measured at all in a way that survives an audit",
      "because two measures can be traded against each other by whoever controls the recording, and the trade is invisible"
    ],
    answer: 3,
    explanation: "Key Concept: The objection is to the number of measures as a solution, and the reason given is that their relation can be manipulated invisibly.\nStep-by-Step Solution: the sentence names the trading and then the reason it cannot be seen: \"the trading is invisible in both figures\".\nExam Trap: Option 3 overstates. The passage says no set of numbers can stand in the right relation to an unwritten judgement, not that severity cannot be measured.",
    passage: "Waiting lists are the most convenient measure of a public service ever devised, which is precisely what should make us suspicious of them. They are cheap to collect, they move quickly in response to effort, and they can be compared across regions without anyone having to agree on what the service is for. A measure with those properties will be adopted whatever it measures, and what this one measures is the time between a request and an appointment.\n\nThe distortion that follows is not a failure of professional ethics. It is what happens when a single number becomes the description of a job. Two patients arrive on the same day, one with a condition that will worsen if it is left for a month and one with a condition that will not. The waiting list is indifferent between them. A clinician who is judged on the list is therefore being asked to treat the two as equivalent, and the request is not absurd: it is the only request that the measure can register.\n\nThe usual correction is to add a second measure, for severity, and this helps less than it appears to. Two measures can be traded against each other by anyone who controls the recording, and the trading is invisible in both figures. The problem is not the number of measures but their relation to the judgement they are standing in for, and no set of numbers can be in the right relation to a judgement that has not been written down.\n\nWhat does help is narrower and less satisfying. A service that publishes its waiting list alongside the rule it uses for ordering the list is auditable in a way that a service publishing the list alone is not, because the rule can be argued with and the list cannot. The gain is not accuracy. It is that a patient who is placed tenth can discover why she is tenth, and discover it without having to be a clinician.\n\nIt is worth being clear about what this proposal does not do. It does not shorten a single waiting list, and it will strike anyone responsible for a service as a demand for paperwork at the expense of the work. The reply is that the paperwork is already being done: every service that orders a list is applying a rule, and the only question is whether the rule is visible to the people it ranks."
  };

  BANK["vx3-b4"] = {
    id: "vx3-b4", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The proposal in the fourth paragraph is that a service should:",
    options: [
      "publish the rule it uses for ordering alongside the list itself, so that the ordering can be argued with",
      "submit its ordering decisions to an independent clinician for review before publication",
      "report the clinical outcomes of patients rather than the waiting times they experienced",
      "publish a shorter waiting list, and explain how the list was shortened"
    ],
    answer: 0,
    explanation: "Key Concept: The remedy is a publication requirement about the rule, and the gain claimed is auditability rather than accuracy.\nStep-by-Step Solution: \"publishes its waiting list alongside the rule it uses for ordering the list\", and the reason: \"the rule can be argued with and the list cannot\".\nExam Trap: Option 2 sounds like the \"second record\" of a different paper. Here the point is that the patient can discover her position herself, \"without having to be a clinician\".",
    passage: "Waiting lists are the most convenient measure of a public service ever devised, which is precisely what should make us suspicious of them. They are cheap to collect, they move quickly in response to effort, and they can be compared across regions without anyone having to agree on what the service is for. A measure with those properties will be adopted whatever it measures, and what this one measures is the time between a request and an appointment.\n\nThe distortion that follows is not a failure of professional ethics. It is what happens when a single number becomes the description of a job. Two patients arrive on the same day, one with a condition that will worsen if it is left for a month and one with a condition that will not. The waiting list is indifferent between them. A clinician who is judged on the list is therefore being asked to treat the two as equivalent, and the request is not absurd: it is the only request that the measure can register.\n\nThe usual correction is to add a second measure, for severity, and this helps less than it appears to. Two measures can be traded against each other by anyone who controls the recording, and the trading is invisible in both figures. The problem is not the number of measures but their relation to the judgement they are standing in for, and no set of numbers can be in the right relation to a judgement that has not been written down.\n\nWhat does help is narrower and less satisfying. A service that publishes its waiting list alongside the rule it uses for ordering the list is auditable in a way that a service publishing the list alone is not, because the rule can be argued with and the list cannot. The gain is not accuracy. It is that a patient who is placed tenth can discover why she is tenth, and discover it without having to be a clinician.\n\nIt is worth being clear about what this proposal does not do. It does not shorten a single waiting list, and it will strike anyone responsible for a service as a demand for paperwork at the expense of the work. The reply is that the paperwork is already being done: every service that orders a list is applying a rule, and the only question is whether the rule is visible to the people it ranks."
  };

  BANK["vx3-b5"] = {
    id: "vx3-b5", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The final paragraph concedes that the proposal will not shorten any waiting list. The concession functions to:",
    options: [
      "undermine the proposal, since a measure that changes nothing is not worth adopting at all",
      "separate the proposal’s value from its efficiency, so that it is judged on whether rankings can be contested",
      "show that the author has no interest in the practical problems that public services face",
      "suggest that shorter waiting lists are an unworthy goal for a public service to pursue"
    ],
    answer: 1,
    explanation: "Key Concept: A concession is used to fix the terms on which the proposal should be assessed.\nStep-by-Step Solution: the author concedes the inefficiency and then answers the paperwork objection by pointing out that the rule is already being applied, so the only question is its visibility.\nExam Trap: Option 4 reads the concession as a value judgement about waiting times; the author calls the criticism from responsible managers understandable, not wrong.",
    passage: "Waiting lists are the most convenient measure of a public service ever devised, which is precisely what should make us suspicious of them. They are cheap to collect, they move quickly in response to effort, and they can be compared across regions without anyone having to agree on what the service is for. A measure with those properties will be adopted whatever it measures, and what this one measures is the time between a request and an appointment.\n\nThe distortion that follows is not a failure of professional ethics. It is what happens when a single number becomes the description of a job. Two patients arrive on the same day, one with a condition that will worsen if it is left for a month and one with a condition that will not. The waiting list is indifferent between them. A clinician who is judged on the list is therefore being asked to treat the two as equivalent, and the request is not absurd: it is the only request that the measure can register.\n\nThe usual correction is to add a second measure, for severity, and this helps less than it appears to. Two measures can be traded against each other by anyone who controls the recording, and the trading is invisible in both figures. The problem is not the number of measures but their relation to the judgement they are standing in for, and no set of numbers can be in the right relation to a judgement that has not been written down.\n\nWhat does help is narrower and less satisfying. A service that publishes its waiting list alongside the rule it uses for ordering the list is auditable in a way that a service publishing the list alone is not, because the rule can be argued with and the list cannot. The gain is not accuracy. It is that a patient who is placed tenth can discover why she is tenth, and discover it without having to be a clinician.\n\nIt is worth being clear about what this proposal does not do. It does not shorten a single waiting list, and it will strike anyone responsible for a service as a demand for paperwork at the expense of the work. The reply is that the paperwork is already being done: every service that orders a list is applying a rule, and the only question is whether the rule is visible to the people it ranks."
  };

  BANK["vx3-b6"] = {
    id: "vx3-b6", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The passage’s argument would be weakened if it were shown that:",
    options: [
      "patients routinely discover the reason for their position through channels that do not require the rule to be published",
      "severity measures are more expensive to collect than waiting times and are therefore avoided",
      "some services already publish the ordering rules they apply to their waiting lists",
      "waiting lists are collected more cheaply in some regions than in others, which distorts comparison"
    ],
    answer: 0,
    explanation: "Key Concept: The claimed gain is that publication lets a ranked patient understand her ranking; if that already happens without publication, the gain does not follow from the proposal.\nStep-by-Step Solution: the fourth paragraph rests entirely on \"a patient who is placed tenth can discover why she is tenth\".\nExam Trap: Option 3 strengthens the argument by showing the practice is feasible. Option 2 is a cost the passage does not dispute and does not depend on.",
    passage: "Waiting lists are the most convenient measure of a public service ever devised, which is precisely what should make us suspicious of them. They are cheap to collect, they move quickly in response to effort, and they can be compared across regions without anyone having to agree on what the service is for. A measure with those properties will be adopted whatever it measures, and what this one measures is the time between a request and an appointment.\n\nThe distortion that follows is not a failure of professional ethics. It is what happens when a single number becomes the description of a job. Two patients arrive on the same day, one with a condition that will worsen if it is left for a month and one with a condition that will not. The waiting list is indifferent between them. A clinician who is judged on the list is therefore being asked to treat the two as equivalent, and the request is not absurd: it is the only request that the measure can register.\n\nThe usual correction is to add a second measure, for severity, and this helps less than it appears to. Two measures can be traded against each other by anyone who controls the recording, and the trading is invisible in both figures. The problem is not the number of measures but their relation to the judgement they are standing in for, and no set of numbers can be in the right relation to a judgement that has not been written down.\n\nWhat does help is narrower and less satisfying. A service that publishes its waiting list alongside the rule it uses for ordering the list is auditable in a way that a service publishing the list alone is not, because the rule can be argued with and the list cannot. The gain is not accuracy. It is that a patient who is placed tenth can discover why she is tenth, and discover it without having to be a clinician.\n\nIt is worth being clear about what this proposal does not do. It does not shorten a single waiting list, and it will strike anyone responsible for a service as a demand for paperwork at the expense of the work. The reply is that the paperwork is already being done: every service that orders a list is applying a rule, and the only question is whether the rule is visible to the people it ranks."
  };

  BANK["vx3-c01"] = {
    id: "vx3-c01", topic: "Confusing Words", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Four sentences follow. In three of them the italicised word is used correctly. Identify the sentence in which it is used INCORRECTLY.\n(1) The committee’s decision was based on *principle* rather than on expediency.\n(2) The *principal* of the college addressed the gathering.\n(3) He refused on *principal*, which his colleagues found admirable.\n(4) The *principal* reason for the delay was a shortage of inspectors.",
    options: ["Sentence 4", "Sentence 1", "Sentence 2", "Sentence 3"],
    answer: 3,
    explanation: "Key Concept: Principal as a noun is a person in charge or a sum of money; the fixed belief is a principle. \"On principle\" is the idiom, and it needs the -ple spelling.\nStep-by-Step Solution: sentence 3 uses the head-of-institution noun where the abstract noun is required. Sentences 1, 2 and 4 are standard.\nExam Trap: Sentence 1 contains \"principle\" correctly, so a reader hunting the common principal/principle error may strike it as the answer and stop before reaching the real one.",
  };

  BANK["vx3-c02"] = {
    id: "vx3-c02", topic: "Confusing Words", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the pair that best completes the sentence.\nThe two reports are __________ in substance but differ in __________: one runs to forty pages and the other to four.",
    options: ["similar / discretion", "discreet / length", "discrete / length", "identical / scope"],
    answer: 2,
    explanation: "Key Concept: Discrete means separate and individually distinct, and it is the word for two reports that are distinct items. Discreet means tactful and cannot describe a report’s substance.\nStep-by-Step Solution: the second half gives the difference — forty pages against four — so the gaps must concede difference of form while claiming sameness of content, and discrete carries the separation without implying tact or vagueness.\nExam Trap: Option 1 uses \"discretion\", which is a faculty rather than a property, and cannot be differ-in-ed. The pair is chosen for its sound, as the exam usually does.",
  };

  BANK["vx3-c03"] = {
    id: "vx3-c03", topic: "Confusing Words", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which sentence uses the italicised word INCORRECTLY?",
    options: ["The *continuous* noise of the machinery made conversation impossible.", "The committee made *continual* requests for the missing files.", "The new evidence served to *militate* against the earlier finding.", "The court was asked to *militate* the sentence in view of the defendant’s age."],
    answer: 3,
    explanation: "Key Concept: Militate is intransitive and takes against; mitigate is transitive and takes an object. A sentence cannot militate a sentence.\nStep-by-Step Solution: sentence 2 needs mitigate, which means to make less severe. The other three are standard: militate against, continuous for unbroken noise, continual for requests that recur.\nExam Trap: Sentence 1 is the pairing the paper usually tests, and readers who have drilled militate/mitigate often pass over it and choose sentence 3, which is correct as written.",
  };

  BANK["vx3-c04"] = {
    id: "vx3-c04", topic: "Confusing Words", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the word that best completes the sentence.\nThe minister’s statement was deliberately __________, allowing both sides to claim that he had supported them.",
    options: ["equivocal", "ambiguous", "ambivalent", "tentative"],
    answer: 0,
    explanation: "Key Concept: Equivocal means open to more than one interpretation in a way that is intended to mislead; ambivalent describes a person holding two feelings at once.\nStep-by-Step Solution: \"deliberately\" rules out mere ambiguity and selects the word that carries the intention to be read two ways, and the clause that follows gives the two readings.\nExam Trap: Option 2 is the closest rival and is a defensible description of the statement, except that deliberately ambiguous is close to a tautology and the sentence needs the word that names the tactic. Ambivalent cannot describe a statement at all, since it needs a person who holds both feelings.",
  };

  BANK["vx3-c05"] = {
    id: "vx3-c05", topic: "Confusing Words", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "In which sentence is the italicised word used INCORRECTLY?\n1. The tribunal’s ruling was *judicial* in form, though it carried no power to punish.\n2. The committee took the *judicious* course of waiting for the audit.\n3. It was not *judicious* of the editor to print the letter without checking it.\n4. The minister offered a *judicial* opinion on the merits of the case.",
    options: ["Sentence 1", "Sentence 3", "Sentence 2", "Sentence 4"],
    answer: 3,
    explanation: "Key Concept: Judicial means belonging to a court or a judge; judicious means showing good judgement.\nStep-by-Step Solution: sentence 4 gives a minister an opinion that belongs to a court, and the merits of a case are for a judge to weigh; the minister may offer a considered opinion, but not a judicial one.\nExam Trap: Sentence 1 survives because \"judicial in form\" describes the shape of a proceeding, which a tribunal can have without the power to punish.",
  };

  BANK["vx3-p01"] = {
    id: "vx3-p01", topic: "Phrasal Verbs", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the most appropriate phrase.\nThe two ministers were asked to __________ their differences before the summit opened.",
    options: ["patch up on", "iron out", "iron up", "smooth over with"],
    answer: 1,
    explanation: "Key Concept: To iron out differences is to remove the difficulties in them. Iron up is not an idiom; smooth over takes the thing smoothed as its object without a preposition; patch up takes a quarrel or a marriage.\nStep-by-Step Solution: the object is \"differences\", and only iron out collocates with it in the sense of resolving them.\nExam Trap: \"Patch up\" is the strong distractor, because ministers do patch things up. But the idiom takes the relationship, not the differences, and the inserted prepositions in the other options are what a candidate is meant to notice.",
  };

  BANK["vx3-p02"] = {
    id: "vx3-p02", topic: "Phrasal Verbs", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the most appropriate phrase.\nThe scheme was quietly __________ after the first audit found that half its assumptions did not hold.",
    options: ["wound up", "put off", "held over", "done away with"],
    answer: 0,
    explanation: "Key Concept: To wind up a scheme is to bring it to an end. Done away with means abolished and usually attaches to practices rather than to schemes; put off is postponed; held over is deferred to a later occasion.\nStep-by-Step Solution: the audit removed the scheme’s basis, so the sentence reports termination rather than delay, which excludes two options, and it reports the end of an undertaking rather than the abolition of a practice, which selects wind up.\nExam Trap: Put off and held over are both plausible if a reader takes \"quietly\" to mean \"without announcement\" rather than \"without ceremony\". The audit finding is what forecloses postponement: an assumption that does not hold does not become true later.",
  };

  BANK["vx3-p03"] = {
    id: "vx3-p03", topic: "Phrasal Verbs", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the most appropriate phrase.\nHer account of the meeting __________ his in every particular, which is why the inquiry treated the two as one source.",
    options: ["reckoned with", "tallied with", "tallied up", "counted on"],
    answer: 1,
    explanation: "Key Concept: To tally with is to agree with. Tally up is to add a total; count on is to rely; reckon with is to take account of something difficult.\nStep-by-Step Solution: the clause that follows — the inquiry treated two accounts as one source — reports agreement between them, which only tally with expresses.\nExam Trap: Tally up is separated from the right answer by a single particle, and it reads naturally after \"account\", which is what the item is built to exploit.",
  };

  BANK["vx3-p04"] = {
    id: "vx3-p04", topic: "Phrasal Verbs", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the most appropriate phrase.\nThe chair tried to __________ the question of funding by proposing a sub-committee.",
    options: ["set about", "shelve", "sidestep", "stand for"],
    answer: 2,
    explanation: "Key Concept: To sidestep a question is to avoid answering it while appearing to address it. Shelving is postponing a plan rather than evading a question; standing for office is unrelated; setting about something is beginning it.\nStep-by-Step Solution: the sub-committee is a device for not answering, so the verb must describe avoidance that is disguised as action.\nExam Trap: Shelve is the near-miss and is what the chair actually does to the funding. The object decides it: a proposal is shelved, a question is sidestepped.",
  };

  BANK["vx3-i01"] = {
    id: "vx3-i01",
    topic: "Idioms",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The rule requiring two signatures on every payment is ______: it has been waived for four consecutive quarterly audits, and nobody has been able to say why it was introduced.",
    options: [
      "more honoured in the breach than in the observance, being broken more often than kept",
      "a rod for the department’s own back, creating work that it then has to do",
      "a licence to print money for the auditors who are paid to apply it",
      "a hostage to fortune, exposing the department to a risk it cannot control"
    ],
    answer: 0,
    explanation: "Key Concept: The colon gives the evidence — waived four times running, origin forgotten — which describes a rule that is not kept, not one that is burdensome or profitable.\nStep-by-Step Solution: A rule more honoured in the breach than the observance is one that is broken more often than it is followed, which is what four consecutive waivers establish.\nExam Trap: “A rod for its own back” also criticises a rule and tempts anyone who reads “department” and infers burden — but it means self-inflicted work, and the complaint here is that the rule is being ignored, not that it is being obeyed."
  };

  BANK["vx3-i02"] = {
    id: "vx3-i02", topic: "Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the most appropriate phrase.\nFor a decade the two departments had been ____, and the merger was the first thing either had agreed to in years.",
    options: ["at a loose end", "at the eleventh hour", "at cross purposes", "at daggers drawn"],
    answer: 3,
    explanation: "Key Concept: To be at daggers drawn is to be in open, lasting hostility.\nStep-by-Step Solution: the second clause measures the rarity of agreement, which presupposes a standing quarrel rather than a misunderstanding.\nExam Trap: At cross purposes describes people working to different ends in the belief that they share one; it does not explain why agreement was rare.",
  };

  BANK["vx3-i03"] = {
    id: "vx3-i03", topic: "Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the most appropriate phrase.\nThe auditors’ warning was __________: it was circulated to four people, none of whom had the authority to act on it.",
    options: ["a voice in the dark", "whistling in the dark", "crying in the wilderness", "preaching to the converted"],
    answer: 2,
    explanation: "Key Concept: Crying in the wilderness is raising a warning that nobody heeds. Preaching to the converted is addressing people who already agree; whistling in the dark is pretending confidence to keep fear away.\nStep-by-Step Solution: the colon supplies the reason nobody acted, which is the absence of anyone able to act, and the idiom must describe unheeded warning rather than misdirected persuasion.\nExam Trap: Preaching to the converted is the closest rival and fails on the second clause: there is no suggestion that the four recipients already agreed, only that they were powerless.",
  };

  BANK["vx3-i04"] = {
    id: "vx3-i04", topic: "Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the most appropriate phrase.\nThe committee’s report was __________, naming no official and recommending no change, which is exactly what the ministry had asked for.",
    options: ["damning with faint praise", "a whitewash", "a storm in a teacup", "much ado about nothing"],
    answer: 1,
    explanation: "Key Concept: A whitewash is an inquiry that clears the parties it examines while appearing to investigate. The colon gives the two things a whitewash does: name nobody and recommend nothing.\nStep-by-Step Solution: \"exactly what the ministry had asked for\" supplies the intent, which a whitewash carries and a storm in a teacup does not, since a storm is genuine fuss about a small matter.\nExam Trap: Damning with faint praise is the near-miss because it also involves a mild verdict. It describes praising too weakly to count as praise, whereas the report praises nobody at all.",
  };

  BANK["vx3-g01"] = {
    id: "vx3-g01", topic: "Grammar", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the option that corrects the error.\nNo sooner had the auditor left the building when the files were moved to the basement.",
    options: ["then the files were moved", "but the files were moved", "when the files were moved", "than the files were moved"],
    answer: 3,
    explanation: "Key Concept: No sooner is a comparative and pairs with than.\nStep-by-Step Solution: the correlative is no sooner … than, and the inversion \"had the auditor left\" is already correct, so the only error is the conjunction.\nExam Trap: \"When\" is what the ear expects after a temporal clause, and the sentence supplies a past event, which makes \"when\" sound right. The comparative in \"no sooner\" is what decides it, and the same item appears with \"hardly … when\" to catch readers who have learned the pair by sound.",
  };

  BANK["vx3-g02"] = {
    id: "vx3-g02", topic: "Grammar", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Identify the grammatically correct sentence.",
    options: ["The number of applications have been rising sharply since the fee was abolished.", "The number of applications have risen sharply since the fee was abolished.", "The number of applications has risen sharply since the fee was abolished.", "A number of applications has risen sharply since the fee was abolished."],
    answer: 2,
    explanation: "Key Concept: \"The number of\" takes a singular verb, because the subject is the number. \"A number of\" takes a plural, because the subject is the applications.\nStep-by-Step Solution: the subject here is the number, so the verb is has. Option 4 is the mirror error, and option 1 repeats the agreement error in a different tense.\nExam Trap: Option 4 shows that the rule runs both ways, and a candidate who has learned only \"the number of takes has\" will mark it correct. The pair is tested as a pair.",
  };

  BANK["vx3-g03"] = {
    id: "vx3-g03", topic: "Grammar", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the best version of the underlined part.\nThe committee considered the proposal carefully, and *neither the chair nor the members was willing to fund it* in the current year.",
    options: ["neither the chair or the members was willing to fund it", "neither the chair nor the members being willing to fund it", "neither the chair nor the members was willing to fund it", "neither the chair nor the members were willing to fund it"],
    answer: 3,
    explanation: "Key Concept: With neither … nor, the verb agrees with the nearer subject, which here is the plural members.\nStep-by-Step Solution: proximity governs, so the verb is were. Option 1 pairs neither with or, and option 2 leaves the clause without a finite verb.\nExam Trap: Option 3 is right by the rule most candidates remember — neither takes a singular — and wrong by proximity, which is the rule that applies when the two subjects differ in number. The previous paper tested the same point in the opposite direction, which is how the section uses it.",
  };

  BANK["vx3-g04"] = {
    id: "vx3-g04", topic: "Grammar", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Identify the sentence that is grammatically correct.",
    options: ["The report having been circulated to members, they were asked to comment within a week.", "Having circulated to members, the report asked them to comment within a week.", "The report having circulated the members, they were asked to comment within a week.", "The report, having been circulated to members, they were asked to comment within a week."],
    answer: 0,
    explanation: "Key Concept: An absolute construction — noun plus participle — can stand in front of a main clause provided it has no competing subject and no finite verb of its own. Option 1 is that construction.\nStep-by-Step Solution: option 4 doubles the subject; option 2 makes the report the agent of circulating and of asking; option 3 makes the report circulate the members.\nExam Trap: Option 4 is the commonest written form of the error, and it reads smoothly because the comma hides the second subject. This is the one item in the block where the correct sentence is the one that sounds slightly wrong.",
  };

  BANK["vx3-f01"] = {
    id: "vx3-f01", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the pair of words that best fills the two gaps.\nThe proposal was ____ in its ambition and ____ in its detail, which is why it survived scrutiny for a week and then collapsed.",
    options: ["grandiose / meticulous", "broad / negligible", "narrow / exhaustive", "expansive / fastidious"],
    answer: 0,
    explanation: "Key Concept: The two gaps must describe ambition and detail in the same register, and the colon-like clause that follows reports a delayed collapse, which suits a proposal that looked impressive and was over-specified.\nStep-by-Step Solution: grandiose names ambition that overreaches and meticulous names detail that is excessive, and the pair explains a week of scrutiny followed by failure.\nExam Trap: Option 4 is the tempting pair because fastidious also means careful. But it describes a person’s habits rather than a document’s detail, and expansive ambition carries no hint of overreach, which the collapse requires.",
  };

  BANK["vx3-f02"] = {
    id: "vx3-f02", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the pair of words that best fills the two gaps.\nThe evidence was ____ but not ____: it established that the funds had moved, and settled nothing about who had authorised the movement.",
    options: ["tenuous / material", "circumstantial / conclusive", "hearsay / admissible", "documentary / relevant"],
    answer: 1,
    explanation: "Key Concept: The colon gives the limitation, which is that the evidence settled one question and not the other, so the second gap must name the property it lacks.\nStep-by-Step Solution: evidence that establishes a fact without establishing responsibility is circumstantial rather than conclusive, and both words attach to evidence in ordinary legal use.\nExam Trap: Option 3 uses a real distinction and the wrong one: hearsay and admissible are a pair about how evidence may be used, not about what it proves. The sentence supplies proof, not procedure.",
  };

  BANK["vx3-f03"] = {
    id: "vx3-f03", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the pair of words that best fills the two gaps.\nSo ____ was the committee’s remit that its recommendations were necessarily ____: it could not examine the cause without examining the ministry.",
    options: [
      "narrowly drawn / constrained",
      "vague in its aims / over-ambitious",
      "broad / deliberately anodyne",
      "circumscribed / anodyne in substance"
    ],
    answer: 0,
    explanation: "Key Concept: The second clause gives the reason, which is a limitation on what could be examined, so both gaps must describe restriction, and the word \"so … that\" makes the second a consequence of the first.\nStep-by-Step Solution: a remit that could not reach the ministry is circumscribed, and the recommendations that follow from it are constrained in the same way.\nExam Trap: Option 3 uses broad, which contradicts the second clause: a broad remit would have permitted the examination that the sentence says was impossible. Option 2 fails the same way and adds an unsupported judgement.",
  };

  BANK["vx3-f04"] = {
    id: "vx3-f04", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the pair of words that best fills the two gaps.\nThe scheme was ____ from the outset, and its ____ was visible to the auditors long before it was visible to the ministers who had sponsored it.",
    options: ["ambitious / success", "underfunded / popularity", "controversial / legality", "flawed / failure"],
    answer: 3,
    explanation: "Key Concept: The second clause contrasts two audiences, so the noun must be a property that could be seen early by one and late by the other, and it must follow from the adjective.\nStep-by-Step Solution: a scheme flawed from the outset has a failure that follows from the flaw, and the sentence is about who noticed it first.\nExam Trap: Option 3 tempts a reader who takes \"visible to the auditors\" as a legal finding. But a legality is either present or not, and cannot be \"visible\" to one party earlier in the way the sentence describes.",
  };

  BANK["vx3-pc1"] = {
    id: "vx3-pc1", topic: "Paragraph Cloze", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the sentence that best fills the gap in the paragraph.\n\nA university that measures its teaching by student satisfaction is not being cynical; it is being consistent. Satisfaction is the only feature of teaching that can be collected from every student, every term, without anyone having to agree on what good teaching is. The difficulty is that the measure rewards the lecturer who is agreeable rather than the one who is demanding, and the two are not the same person. __________. A department that has optimised for satisfaction for a decade has not corrupted its teachers; it has selected for a different set of them.",
    options: [
      "Lecturers who are demanding often receive poor ratings in their first year and better ones later.",
      "Students are able to distinguish a demanding lecturer from an agreeable one, provided the survey is well designed.",
      "This is not a failure of the survey instrument, and better instruments will not fix it, because it measures what it was built for.",
      "Satisfaction surveys are used in almost every university in the country, and are widely trusted."
    ],
    answer: 2,
    explanation: "Key Concept: The paragraph argues that the measure is doing exactly what it was designed to do. The gap sits between the statement of the difficulty and the conclusion about selection, so the missing sentence must deny that the instrument is at fault.\nStep-by-Step Solution: \"not being cynical; it is being consistent\" sets up the pattern, and the sentence after the gap draws the consequence about selecting teachers. A sentence denying instrument failure connects them and preserves the paragraph’s refusal to blame anyone.\nExam Trap: Option 1 is about the same subject and even supports the conclusion, but it introduces a longitudinal claim the paragraph never makes and would need evidence for. Option 2 contradicts the paragraph’s premise.",
  };

  BANK["vx3-pc2"] = {
    id: "vx3-pc2", topic: "Paragraph Cloze", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the sentence that best fills the gap in the paragraph.\n\nMost arguments about remote work turn on productivity, and the productivity evidence is weaker than either side admits: the studies measure different tasks, over different periods, with different definitions of output. The argument that can be settled is a narrower one. Remote work changes who is available to answer an unexpected question, and the value of that availability is concentrated in a small number of moments. __________. An organisation that has optimised for the average day has made a decision about the extraordinary one, whether or not it has noticed.",
    options: [
      "Productivity, by contrast, can be measured over a quarter and compared across teams.",
      "Managers who oppose remote work usually do so because they cannot see what their teams are doing.",
      "Surveys of remote workers consistently report high levels of satisfaction with the arrangement.",
      "A firm with no one in the building on a Friday has decided no question needs an answer that day."
    ],
    answer: 3,
    explanation: "Key Concept: The gap sits between the claim that the value of availability is concentrated in a few moments and a conclusion about optimising for the average day. The missing sentence must be a concrete instance of that trade.\nStep-by-Step Solution: the Friday example is exactly a decision taken about an extraordinary moment in the course of optimising an ordinary one, and it sets up the final sentence, which generalises from it.\nExam Trap: Option 2 is about opposition to remote work and belongs to the productivity argument the paragraph has just set aside. Option 1 continues the same dismissal and leaves the final sentence without the instance it generalises.",
  };

  BANK["vx3-mx1"] = {
    id: "vx3-mx1", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Four numbered gaps appear in the paragraph. Choose the option whose four words fill the gaps in order.\n\nThe inquiry’s findings are best described as (1) ____ rather than decisive. It establishes the sequence of events with (2) ____ care, and then declines to say what follows from them, on the ground that causation was outside its (3) ____. The effect is a document that is (4) ____ and unhelpful in equal measure.",
    options: ["provisional / scrupulous / remit / authoritative", "conclusive / cursory / ambit / superficial", "provisional / cursory / remit / superficial", "tentative / scrupulous / ambit / provisional"],
    answer: 0,
    explanation: "Key Concept: Four separate constraints. Gap 1 contrasts with \"decisive\"; gap 2 must praise the care taken; gap 3 must name the limit on what the inquiry could consider; gap 4 must be a virtue that sits oddly beside \"unhelpful\".\nStep-by-Step Solution: \"rather than decisive\" excludes conclusive and selects provisional. \"with ____ care\" requires a word of approval, so scrupulous. \"outside its ____\" needs the scope of a body’s authority, and remit is the standard word for it. \"____ and unhelpful in equal measure\" needs something normally welcome, and authoritative supplies the tension.\nExam Trap: Option 3 is the near-miss and fails twice: cursory is a criticism where the sentence is praising care, and superficial cannot be a fault placed in \"equal measure\" with unhelpful, since the two would then be the same fault. Option 4 fails on remit, since ambit is a real word of the same shape but is not used for the scope of an inquiry.",
  };

  BANK["vx3-q01"] = {
    id: "vx3-q01", topic: "Paragraph Completion", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Complete the paragraph by choosing the sentence that best follows.\nApprenticeships were redesigned so that a qualification could be earned without a classroom, and the reform worked: enrolments rose, employers signed up, and completion rates improved. What the reform could not do was create the thing an apprenticeship depends on, which is a senior person with the time to teach. __________",
    options: [
      "Apprenticeships are now more popular than university degrees in some regions of the country.",
      "Employers have complained that the qualification is not recognised by other firms in the sector at all.",
      "The consequence is a qualification whose holders can describe a trade and cannot yet practise it.",
      "Classroom teaching has been in decline for twenty years, for reasons that are not clear."
    ],
    answer: 2,
    explanation: "Key Concept: The paragraph grants the reform its successes and then names a missing condition, so the completion must draw out the consequence of that absence.\nStep-by-Step Solution: the missing condition is teaching time, and the sentence must say what happens when assessment replaces it — which is what option 3 does, and it does so with the contrast between describing and practising that fits the passage’s register.\nExam Trap: Option 2 is a real complaint about qualifications and is the wrong subject: it is about recognition between firms, not about the missing hours. Option 1 reports growth, which is the success the paragraph has already conceded.",
  };

  BANK["vx3-q02"] = {
    id: "vx3-q02", topic: "Paragraph Completion", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Complete the paragraph by choosing the sentence that best fills the gap in the middle.\nA city’s night-time economy is usually discussed in terms of noise, and the discussion is conducted as though the two sides were residents and venues. The parties with the strongest interest are neither. The landlord who converts a flat above a bar into two flats has an interest in the bar’s licence, and no one asks him. __________. The complaint that reaches the council is therefore a complaint from the party with the least ability to leave, and the decision that follows rewards the party with the most.",
    options: [
      "Residents are usually represented by a tenants’ association, which may or may not attend.",
      "Licensing committees are required to consider the interests of the wider community in the area affected.",
      "Noise complaints have risen in every city that has liberalised its licensing arrangements since.",
      "The insurer who prices the block and the employer who needs staff until two are both absent from the hearing."
    ],
    answer: 3,
    explanation: "Key Concept: The gap follows a claim that the strongest interests are unrepresented and precedes a conclusion about who ends up being heard. The missing sentence must extend the list of absent parties.\nStep-by-Step Solution: the landlord has been named, and option 4 adds two more in the same structure, which lets the final sentence draw its conclusion about the party with the least ability to leave.\nExam Trap: Option 2 sounds like the point, since it invokes the wider community. But it is about what committees are required to consider, which is a rule rather than an absent interest, and it breaks the list the paragraph is building.",
  };

  BANK["vx3-q03"] = {
    id: "vx3-q03", topic: "Paragraph Summary", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which option best summarises the paragraph?\nStandards are usually written as ceilings: a minimum wage, a maximum waiting time, a minimum ratio of staff to patients. A ceiling is enforceable because it names a number that can be checked. The difficulty is that a ceiling becomes a floor in practice, not through anyone’s bad faith but because the number is the only thing that can be defended in public. A service that meets the standard has met the conversation it must have, and the part of the work that has no number is left to whoever cares most about it.",
    options: [
      "Numbers cannot capture what matters in a public service, and should not be used at all.",
      "Minimum standards are set too low in most public services, and should be raised to a higher level.",
      "A standard expressed as a floor is enforceable and becomes a target, so the unmeasured part is left to conscience.",
      "Public services should measure outcomes rather than inputs, whatever the political cost."
    ],
    answer: 2,
    explanation: "Key Concept: The paragraph’s movement is from enforceability to an unintended substitution, and a summary must carry both.\nStep-by-Step Solution: the ceiling becomes a floor, the reason is that the number is the defensible part, and the consequence is that unmeasured work is left to whoever cares. Option 3 states each of those.\nExam Trap: Option 1 is the paragraph’s conclusion stated as a general scepticism about numbers, which is broader than the claim. The paragraph is specific about what numbers do to priorities, not that they fail to capture what matters. Option 2 is a judgement about the level of standards that the paragraph does not make.",
  };

  BANK["vx3-q04"] = {
    id: "vx3-q04", topic: "Paragraph Summary", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which option best summarises the paragraph?\nThe case for open data is usually made in the language of accountability, and the language is accurate but incomplete. Publication does make institutions answerable, and it makes them answerable to whoever is equipped to read what is published. Between an institution and a citizen there now stands a specialist, and the specialist is not accountable to anyone. The remedy is not less publication but an intermediary who is funded to be adversarial, and such intermediaries are expensive and unpopular with the institutions that would pay for them.",
    options: [
      "Open data has failed to increase the accountability of public institutions in any respect.",
      "Publishing data makes institutions answerable only to those able to interpret it",
      "Journalists should be subsidised by the state so that they can hold institutions to account",
      "The language of accountability is used dishonestly by those who promote open data."
    ],
    answer: 1,
    explanation: "Key Concept: a summary has to carry the paragraph's qualification, not just its topic. The paragraph grants that publication makes institutions answerable, then narrows that to the readers who can interpret the data, then places the remedy in a funded intermediary and names its cost.\nStep-by-Step Solution: the key sentence tracks all three moves in the paragraph's own terms: answerable to those able to interpret, dependent on funded intermediaries, costly and resisted.\nExam Trap: denying that open data improved accountability contradicts the first sentence, which concedes it. Calling the language dishonest is an accusation the paragraph explicitly declines to make, since it calls the language accurate but incomplete.",
  };

  BANK["vx3-j1"] = {
    id: "vx3-j1", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as four letters, for example A B C D.\n\nA. It is an argument about what a met target can be read as, and the answer is: very little, on its own.\nB. This is not an argument against targets, which remain the cheapest way to make an organisation move in a direction somebody chose.\nC. A target that is met every year is not evidence of good management; it is evidence that the target was set at a level that could be met.\nD. What a met target tells you is that one number moved, and nothing about what moved with it or what was left behind.",
    answerText: "CBAD",
    traps: ["CABD", "CBDA", "BCAD"],
    explanation: "Key Concept: A claim, a concession, a narrowing of the claim, and a statement of what follows.\nStep-by-Step Solution: the first sentence states the deflationary claim. The second concedes the case for targets. The third narrows what the first meant, signalled by \"It is an argument about\", and the fourth fills in that argument with \"What a met target tells you\".\nExam Trap: The concession reads like an opening, since it is the most moderate sentence in the paragraph. Put it first and the deflationary claim arrives as a correction of something that was never asserted.",
  };

  BANK["vx3-j2"] = {
    id: "vx3-j2", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as five letters, for example A B C D E.\n\nA. A description cannot rank its own items, since everything it contains is equally described.\nB. So the choice made under pressure falls on what is cheapest to cut rather than on what matters least.\nC. The difference does not matter while the environment is stable, because a description is sufficient to operate by.\nD. It matters when the environment changes and something must be given up.\nE. Most organisations can say what they do, and very few can say what they are for.",
    answerText: "ECDAB",
    traps: ["CEDAB", "EDCAB", "ECADB"],
    explanation: "Key Concept: A contrast, the condition under which it is harmless, the condition under which it is not, the reason, and the outcome.\nStep-by-Step Solution: the pronouns chain the order. \"The difference\" in the second refers to the contrast in the first; \"It\" in the third refers to the fact that the difference matters; \"A description\" in the fourth names the defect; \"the choice\" in the fifth follows from the fourth.\nExam Trap: The third sentence reads like a thesis and is the commonest wrong opening. Placed first, its \"It\" has nothing to refer to, and the paragraph loses the stable case that gives the point its force.",
  };

  BANK["vx3-j3"] = {
    id: "vx3-j3", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as four letters, for example A B C D.\n\nA. This is a stronger lesson than the rule intended to teach, and it is learned faster.\nB. The lesson generalises, because staff who watch one rule go unenforced reasonably infer that the others may be tested too.\nC. The cost is not the unenforced rule itself but the credibility of the code it belongs to.\nD. A rule that is written down and never enforced teaches one thing reliably: that rules are negotiable.",
    answerText: "DABC",
    traps: ["DBAC", "ADBC", "DACB"],
    explanation: "Key Concept: A claim, a comparison, a generalisation, and a cost.\nStep-by-Step Solution: the first sentence states what an unenforced rule teaches. The second compares that lesson with the intended one. The third explains why it spreads, signalled by \"generalises\". The fourth names the cost, which depends on the spreading having been established.\nExam Trap: Putting the cost second is tempting because it is the conclusion. It arrives before the generalisation that makes it large, and the paragraph then explains a cost it has already stated.",
  };

  BANK["vx3-j4"] = {
    id: "vx3-j4", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as five letters, for example A B C D E.\n\nA. Consultation exercises are defended as a way of improving decisions, and most of them cannot improve a decision.\nB. It makes the decision revisable, and a revisable decision had to be argued for.\nC. What a consultation can still do is create a record of who objected and on what ground.\nD. That record is worth having, and it is worth having for a reason that has nothing to do with the quality of the decision.\nE. The reason is structural: by the time a proposal is consultable it has usually acquired the features that its authors are not able to change.",
    answerText: "AECDB",
    traps: ["ACEDB", "EACDB", "AEDCB"],
    explanation: "Key Concept: A deflationary claim, its cause, a surviving function, its worth, and the mechanism of that worth.\nStep-by-Step Solution: \"The reason\" in the second sentence has to follow the claim it explains. \"What a consultation can still do\" pivots from the deflation to the surviving function. The fourth praises the record and the fifth supplies the mechanism, which is signalled by \"It makes\".\nExam Trap: The last two sentences look interchangeable because both praise the record. Reversed, the paragraph praises a mechanism before it has said the mechanism is worth anything, and \"It\" in the final sentence points at nothing.",
  };

  BANK["vx3-j5"] = {
    id: "vx3-j5", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as four letters, for example A B C D.\n\nA. It is that secrecy about pay is only stable while nobody can check it.\nB. Once a single band becomes public, every other band is a question rather than a fact.\nC. The objections to publication are therefore not objections to fairness; they are objections to being asked.\nD. The strongest argument for publishing salaries is not fairness, which invites a comparison between people that no employer can win.",
    answerText: "DABC",
    traps: ["DBAC", "ADBC", "DACB"],
    explanation: "Key Concept: A rejected argument, the replacement, its consequence, and a redescription of the opposition.\nStep-by-Step Solution: \"It is\" in the second sentence must follow the thing it replaces, which is fairness. The third gives the consequence of publication, and \"therefore\" in the fourth draws on all three.\nExam Trap: Sentence four is short and confident and reads like a thesis to open with. Put it first and \"therefore\" has nothing behind it, and the paragraph becomes an assertion rather than an argument.",
  };

  BANK["vx4-a1"] = {
    id: "vx4-a1", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author distinguishes between a citation count and a measure of influence in order to:",
    options: [
      "explain why some academic fields cite far more heavily than other fields do",
      "argue that citation counts are fabricated by researchers who learn to game them",
      "show that a proxy measure, once used to decide something, becomes the object of the work",
      "propose that citation counts should be replaced by peer review of the underlying work"
    ],
    answer: 2,
    explanation: "Key Concept: The distinction is the first step of a claim about what happens when a proxy is used to decide, which the second paragraph then traces.\nStep-by-Step Solution: \"when a measure of a proxy is used to decide something, the proxy becomes the object of the work\" is the thesis, and everything after it is mechanism.\nExam Trap: Option 2 is the moralising reading the second paragraph refuses: \"does not require anyone to be cynical\". Option 4 is a remedy the passage considers and sets aside.",
    passage: "A citation count is not a measure of influence. It is a measure of the number of times a later paper referred to an earlier one, which is a different quantity and one that can be produced without influence of any kind. This would be a harmless pedantry if the count were used as a hint. It is not used as a hint. It is used to decide who is hired, and when a measure of a proxy is used to decide something, the proxy becomes the object of the work.\n\nThe mechanism does not require anyone to be cynical, and it is worth being exact about how it operates. A researcher who wants to be hired must publish, and a researcher who wants to publish must write papers that other researchers will cite. A paper that is precise, narrowly framed and negative in its finding is hard to cite, because citing it requires explaining what it showed. A paper that is broad, methodologically fashionable and indeterminate in its finding is easy to cite, because citing it can be done without commitment. The incentive is therefore not towards fraud but towards a particular shape, and the shape is legible in any field that has used the count for a decade.\n\nThe usual defence is that the alternative is worse: a hiring committee that ignores the count must rely on reading the work, and reading the work does not scale. This is true and it is not an answer, because it treats scaling as a constraint of nature rather than a constraint of budget. A committee that cannot read two hundred files can read twenty, and the twenty it reads would be the twenty where the count is least informative. The count is being used to do something no one has asked it to do, which is to replace a judgement rather than to direct attention.\n\nThere is a version of this argument that recommends abolishing the count, and it is worth separating from the one being made here. Abolition would remove a signal that is genuinely useful at the coarse end, where the question is whether a body of work exists at all. What is objectionable is not the count but its use as a decision rule, and the distinction matters because the two call for different remedies. One remedy abolishes the number. The other keeps the number and forbids it from being the last word.\n\nThe second remedy is harder to enforce, which is why it is rarely adopted. A rule that says \"consider the count, then read the work\" cannot be audited, because no record shows whether the reading happened. A rule that says \"count only\" can be audited in an afternoon."
  };

  BANK["vx4-a2"] = {
    id: "vx4-a2", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "According to the passage, a broad and indeterminate paper is easier to cite than a precise negative one because:",
    options: [
      "journals prefer papers that are methodologically fashionable when they choose what to publish",
      "negative findings are rarely published at all, and so are rarely cited by anyone",
      "indeterminate findings are more likely than determinate ones to be true",
      "citing it commits the author to no specific claim, whereas the precise paper must be explained"
    ],
    answer: 3,
    explanation: "Key Concept: The advantage is about the cost of citing, not about the quality of the finding.\nStep-by-Step Solution: \"citing it can be done without commitment\", set against \"citing it requires explaining what it showed\" for the narrow negative paper.\nExam Trap: Option 1 borrows the passage’s word \"fashionable\" and attaches it to journals, which the passage never mentions. The mechanism is in the citer, not the editor.",
    passage: "A citation count is not a measure of influence. It is a measure of the number of times a later paper referred to an earlier one, which is a different quantity and one that can be produced without influence of any kind. This would be a harmless pedantry if the count were used as a hint. It is not used as a hint. It is used to decide who is hired, and when a measure of a proxy is used to decide something, the proxy becomes the object of the work.\n\nThe mechanism does not require anyone to be cynical, and it is worth being exact about how it operates. A researcher who wants to be hired must publish, and a researcher who wants to publish must write papers that other researchers will cite. A paper that is precise, narrowly framed and negative in its finding is hard to cite, because citing it requires explaining what it showed. A paper that is broad, methodologically fashionable and indeterminate in its finding is easy to cite, because citing it can be done without commitment. The incentive is therefore not towards fraud but towards a particular shape, and the shape is legible in any field that has used the count for a decade.\n\nThe usual defence is that the alternative is worse: a hiring committee that ignores the count must rely on reading the work, and reading the work does not scale. This is true and it is not an answer, because it treats scaling as a constraint of nature rather than a constraint of budget. A committee that cannot read two hundred files can read twenty, and the twenty it reads would be the twenty where the count is least informative. The count is being used to do something no one has asked it to do, which is to replace a judgement rather than to direct attention.\n\nThere is a version of this argument that recommends abolishing the count, and it is worth separating from the one being made here. Abolition would remove a signal that is genuinely useful at the coarse end, where the question is whether a body of work exists at all. What is objectionable is not the count but its use as a decision rule, and the distinction matters because the two call for different remedies. One remedy abolishes the number. The other keeps the number and forbids it from being the last word.\n\nThe second remedy is harder to enforce, which is why it is rarely adopted. A rule that says \"consider the count, then read the work\" cannot be audited, because no record shows whether the reading happened. A rule that says \"count only\" can be audited in an afternoon."
  };

  BANK["vx4-a3"] = {
    id: "vx4-a3", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author’s treatment of the \"reading the work does not scale\" defence is best described as:",
    options: [
      "accepting it only for the largest fields, where the numbers are more reliable",
      "accepting it as decisive and proposing no remedy of any kind",
      "accepting the premise and denying that it reflects a constraint of budget rather than of nature",
      "rejecting it as an excuse offered by committees that cannot be bothered to read"
    ],
    answer: 2,
    explanation: "Key Concept: The concession is real and immediately re-described: scaling is a budget problem, and budgets can be spent differently.\nStep-by-Step Solution: \"This is true and it is not an answer\" is followed by the budget-versus-nature distinction and by \"A committee that cannot read two hundred files can read twenty\".\nExam Trap: Option 4 is the tone the author avoids throughout; the defence is called true, not an excuse. Option 2 misses the twenty-files proposal that follows the concession.",
    passage: "A citation count is not a measure of influence. It is a measure of the number of times a later paper referred to an earlier one, which is a different quantity and one that can be produced without influence of any kind. This would be a harmless pedantry if the count were used as a hint. It is not used as a hint. It is used to decide who is hired, and when a measure of a proxy is used to decide something, the proxy becomes the object of the work.\n\nThe mechanism does not require anyone to be cynical, and it is worth being exact about how it operates. A researcher who wants to be hired must publish, and a researcher who wants to publish must write papers that other researchers will cite. A paper that is precise, narrowly framed and negative in its finding is hard to cite, because citing it requires explaining what it showed. A paper that is broad, methodologically fashionable and indeterminate in its finding is easy to cite, because citing it can be done without commitment. The incentive is therefore not towards fraud but towards a particular shape, and the shape is legible in any field that has used the count for a decade.\n\nThe usual defence is that the alternative is worse: a hiring committee that ignores the count must rely on reading the work, and reading the work does not scale. This is true and it is not an answer, because it treats scaling as a constraint of nature rather than a constraint of budget. A committee that cannot read two hundred files can read twenty, and the twenty it reads would be the twenty where the count is least informative. The count is being used to do something no one has asked it to do, which is to replace a judgement rather than to direct attention.\n\nThere is a version of this argument that recommends abolishing the count, and it is worth separating from the one being made here. Abolition would remove a signal that is genuinely useful at the coarse end, where the question is whether a body of work exists at all. What is objectionable is not the count but its use as a decision rule, and the distinction matters because the two call for different remedies. One remedy abolishes the number. The other keeps the number and forbids it from being the last word.\n\nThe second remedy is harder to enforce, which is why it is rarely adopted. A rule that says \"consider the count, then read the work\" cannot be audited, because no record shows whether the reading happened. A rule that says \"count only\" can be audited in an afternoon."
  };

  BANK["vx4-a4"] = {
    id: "vx4-a4", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "It can be inferred that the author would regard a hiring committee that reads every file and ignores the count as:",
    options: [
      "the arrangement the passage recommends, since the count cannot be trusted by anyone",
      "defensible but not what the passage asks for, since the count is useful at the coarse end",
      "impossible in practice, since reading two hundred files cannot be done within a budget",
      "objectionable, since it wastes the committee’s budget on work that changes no decision"
    ],
    answer: 1,
    explanation: "Key Concept: The passage separates abolition from restraint and keeps the count for coarse questions.\nStep-by-Step Solution: \"Abolition would remove a signal that is genuinely useful at the coarse end\" and \"What is objectionable is not the count but its use as a decision rule\".\nExam Trap: Option 1 collapses the passage’s careful position into the position it explicitly separates itself from.",
    passage: "A citation count is not a measure of influence. It is a measure of the number of times a later paper referred to an earlier one, which is a different quantity and one that can be produced without influence of any kind. This would be a harmless pedantry if the count were used as a hint. It is not used as a hint. It is used to decide who is hired, and when a measure of a proxy is used to decide something, the proxy becomes the object of the work.\n\nThe mechanism does not require anyone to be cynical, and it is worth being exact about how it operates. A researcher who wants to be hired must publish, and a researcher who wants to publish must write papers that other researchers will cite. A paper that is precise, narrowly framed and negative in its finding is hard to cite, because citing it requires explaining what it showed. A paper that is broad, methodologically fashionable and indeterminate in its finding is easy to cite, because citing it can be done without commitment. The incentive is therefore not towards fraud but towards a particular shape, and the shape is legible in any field that has used the count for a decade.\n\nThe usual defence is that the alternative is worse: a hiring committee that ignores the count must rely on reading the work, and reading the work does not scale. This is true and it is not an answer, because it treats scaling as a constraint of nature rather than a constraint of budget. A committee that cannot read two hundred files can read twenty, and the twenty it reads would be the twenty where the count is least informative. The count is being used to do something no one has asked it to do, which is to replace a judgement rather than to direct attention.\n\nThere is a version of this argument that recommends abolishing the count, and it is worth separating from the one being made here. Abolition would remove a signal that is genuinely useful at the coarse end, where the question is whether a body of work exists at all. What is objectionable is not the count but its use as a decision rule, and the distinction matters because the two call for different remedies. One remedy abolishes the number. The other keeps the number and forbids it from being the last word.\n\nThe second remedy is harder to enforce, which is why it is rarely adopted. A rule that says \"consider the count, then read the work\" cannot be audited, because no record shows whether the reading happened. A rule that says \"count only\" can be audited in an afternoon."
  };

  BANK["vx4-a5"] = {
    id: "vx4-a5", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The final paragraph’s claim about the two remedies turns on the observation that:",
    options: [
      "the remedy that keeps the count cannot be audited, so institutions adopt the one that can be audited",
      "abolishing a number is harder than regulating the uses to which the number is put",
      "reading the work is far more expensive than counting citations and nobody will pay",
      "committees prefer rules that they can enforce quickly rather than rules that work"
    ],
    answer: 0,
    explanation: "Key Concept: The explanation offered is about auditability, not about merit or cost.\nStep-by-Step Solution: \"cannot be audited, because no record shows whether the reading happened\" against \"can be audited in an afternoon\", followed by \"which is why it is rarely adopted\".\nExam Trap: Option 4 is close but names a preference instead of a mechanism; the passage says the better remedy is rarely adopted, not that committees like fast rules.",
    passage: "A citation count is not a measure of influence. It is a measure of the number of times a later paper referred to an earlier one, which is a different quantity and one that can be produced without influence of any kind. This would be a harmless pedantry if the count were used as a hint. It is not used as a hint. It is used to decide who is hired, and when a measure of a proxy is used to decide something, the proxy becomes the object of the work.\n\nThe mechanism does not require anyone to be cynical, and it is worth being exact about how it operates. A researcher who wants to be hired must publish, and a researcher who wants to publish must write papers that other researchers will cite. A paper that is precise, narrowly framed and negative in its finding is hard to cite, because citing it requires explaining what it showed. A paper that is broad, methodologically fashionable and indeterminate in its finding is easy to cite, because citing it can be done without commitment. The incentive is therefore not towards fraud but towards a particular shape, and the shape is legible in any field that has used the count for a decade.\n\nThe usual defence is that the alternative is worse: a hiring committee that ignores the count must rely on reading the work, and reading the work does not scale. This is true and it is not an answer, because it treats scaling as a constraint of nature rather than a constraint of budget. A committee that cannot read two hundred files can read twenty, and the twenty it reads would be the twenty where the count is least informative. The count is being used to do something no one has asked it to do, which is to replace a judgement rather than to direct attention.\n\nThere is a version of this argument that recommends abolishing the count, and it is worth separating from the one being made here. Abolition would remove a signal that is genuinely useful at the coarse end, where the question is whether a body of work exists at all. What is objectionable is not the count but its use as a decision rule, and the distinction matters because the two call for different remedies. One remedy abolishes the number. The other keeps the number and forbids it from being the last word.\n\nThe second remedy is harder to enforce, which is why it is rarely adopted. A rule that says \"consider the count, then read the work\" cannot be audited, because no record shows whether the reading happened. A rule that says \"count only\" can be audited in an afternoon."
  };

  BANK["vx4-a6"] = {
    id: "vx4-a6", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which of the following would most weaken the passage’s central claim?",
    options: ["Negative findings are easier to publish now than they were a decade ago.", "Some fields have abandoned citation counts and report no change in the shape of published work.", "Hiring committees that use citation counts also interview every shortlisted candidate at length.", "Citation counts vary widely between disciplines."],
    answer: 1,
    explanation: "Key Concept: The central claim is that using the proxy reforms the work towards a shape. A field that abandoned the proxy and saw no change in shape is a direct counterexample.\nStep-by-Step Solution: the mechanism predicts \"a particular shape\" wherever the count has been used for a decade; removing the count should alter it.\nExam Trap: Option 3 looks like a weakening because it shows the count is not the last word, and the passage already allows that counts are used alongside judgement. Option 4 is compatible with the argument, which is about within-field incentives.",
    passage: "A citation count is not a measure of influence. It is a measure of the number of times a later paper referred to an earlier one, which is a different quantity and one that can be produced without influence of any kind. This would be a harmless pedantry if the count were used as a hint. It is not used as a hint. It is used to decide who is hired, and when a measure of a proxy is used to decide something, the proxy becomes the object of the work.\n\nThe mechanism does not require anyone to be cynical, and it is worth being exact about how it operates. A researcher who wants to be hired must publish, and a researcher who wants to publish must write papers that other researchers will cite. A paper that is precise, narrowly framed and negative in its finding is hard to cite, because citing it requires explaining what it showed. A paper that is broad, methodologically fashionable and indeterminate in its finding is easy to cite, because citing it can be done without commitment. The incentive is therefore not towards fraud but towards a particular shape, and the shape is legible in any field that has used the count for a decade.\n\nThe usual defence is that the alternative is worse: a hiring committee that ignores the count must rely on reading the work, and reading the work does not scale. This is true and it is not an answer, because it treats scaling as a constraint of nature rather than a constraint of budget. A committee that cannot read two hundred files can read twenty, and the twenty it reads would be the twenty where the count is least informative. The count is being used to do something no one has asked it to do, which is to replace a judgement rather than to direct attention.\n\nThere is a version of this argument that recommends abolishing the count, and it is worth separating from the one being made here. Abolition would remove a signal that is genuinely useful at the coarse end, where the question is whether a body of work exists at all. What is objectionable is not the count but its use as a decision rule, and the distinction matters because the two call for different remedies. One remedy abolishes the number. The other keeps the number and forbids it from being the last word.\n\nThe second remedy is harder to enforce, which is why it is rarely adopted. A rule that says \"consider the count, then read the work\" cannot be audited, because no record shows whether the reading happened. A rule that says \"count only\" can be audited in an afternoon."
  };

  BANK["vx4-b1"] = {
    id: "vx4-b1", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author describes \"mandate\" as the most reliable sign that a policy has not been argued for. The claim depends on:",
    options: [
      "the assumption that governments rarely argue in public for the policies they pursue",
      "a distinction between a claim about authority and a claim about the argument for a policy",
      "the view that winning an election does not confer authority on the winner",
      "evidence that voters do not read manifestos before they cast their ballots"
    ],
    answer: 1,
    explanation: "Key Concept: The word is doing work in place of an argument, and the passage separates authorisation from justification.\nStep-by-Step Solution: \"a mandate is a claim about authorisation, and authorisation is not an argument about the policy\", then the distinction restated in the fourth paragraph between \"elected to do this\" and \"elected, so this needs no defence\".\nExam Trap: Option 3 is explicitly denied: \"Elections do confer authority\". The passage never suggests elections are powerless, only that authority is not an argument.",
    passage: "The language of mandate is the most reliable sign that a policy has not been argued for. A government that has won an election describes its programme as mandated, and the description is meant to end a discussion rather than to contribute to one. This is not dishonest. Elections do confer authority, and a party that has promised something and won has a better claim to do it than a party that has promised nothing.\n\nThe difficulty is that a mandate is a claim about authorisation, and authorisation is not an argument about the policy. A voter who chose a party for its position on one question has not thereby endorsed its position on every other, and no ballot paper has ever allowed her to say which of the party's positions she was voting for. The mandate therefore always carries more weight than the evidence supporting it, and it carries that weight because it cannot be inspected: there is no record of what each voter intended.\n\nTwo replies are available and only one of them is good. The first is that the mandate is a convention, and conventions do not need to be accurate to be useful; on this view the mandate is a device for ending argument at a point, and every political system needs such a device. The second is that the mandate is a summary of a decision the electorate actually made, and this is the reply that fails, because the summary is not of anything that was recorded.\n\nWhat survives is a weaker and more useful claim. A government has authority to act, and that authority is real; what it does not have is a warrant to stop explaining. The distinction sounds like a distinction without a difference, and it is not: a government that says \"we were elected to do this\" is making a claim about its authority, while a government that says \"we were elected, so this needs no defence\" is making a claim about the argument, and the second claim is always false.\n\nThe practical consequence is that the word should be watched rather than banned. Every use of it is a place where an argument has been compressed, and the compression is legitimate only when the argument has already been made somewhere the listener could reach. Where it has not been made, the word is doing the work that the argument should be doing, and the work is invisible because the word is familiar."
  };

  BANK["vx4-b2"] = {
    id: "vx4-b2", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Why does the author say the mandate \"cannot be inspected\"?",
    options: [
      "because there is no record of what each voter intended when she cast her ballot",
      "because parliamentary procedure does not permit scrutiny of a claimed mandate",
      "because voters forget what they voted for within a year of the election",
      "because governments do not publish their manifestos in full before a vote"
    ],
    answer: 0,
    explanation: "Key Concept: The un-inspectability is a fact about the ballot, and it is what allows the claim to carry more weight than its evidence.\nStep-by-Step Solution: \"no ballot paper has ever allowed her to say which of the party’s positions she was voting for\" and \"there is no record of what each voter intended\".\nExam Trap: Option 3 sounds like the same point and is about memory rather than record. The argument needs the absence of a record, not the unreliability of recall.",
    passage: "The language of mandate is the most reliable sign that a policy has not been argued for. A government that has won an election describes its programme as mandated, and the description is meant to end a discussion rather than to contribute to one. This is not dishonest. Elections do confer authority, and a party that has promised something and won has a better claim to do it than a party that has promised nothing.\n\nThe difficulty is that a mandate is a claim about authorisation, and authorisation is not an argument about the policy. A voter who chose a party for its position on one question has not thereby endorsed its position on every other, and no ballot paper has ever allowed her to say which of the party's positions she was voting for. The mandate therefore always carries more weight than the evidence supporting it, and it carries that weight because it cannot be inspected: there is no record of what each voter intended.\n\nTwo replies are available and only one of them is good. The first is that the mandate is a convention, and conventions do not need to be accurate to be useful; on this view the mandate is a device for ending argument at a point, and every political system needs such a device. The second is that the mandate is a summary of a decision the electorate actually made, and this is the reply that fails, because the summary is not of anything that was recorded.\n\nWhat survives is a weaker and more useful claim. A government has authority to act, and that authority is real; what it does not have is a warrant to stop explaining. The distinction sounds like a distinction without a difference, and it is not: a government that says \"we were elected to do this\" is making a claim about its authority, while a government that says \"we were elected, so this needs no defence\" is making a claim about the argument, and the second claim is always false.\n\nThe practical consequence is that the word should be watched rather than banned. Every use of it is a place where an argument has been compressed, and the compression is legitimate only when the argument has already been made somewhere the listener could reach. Where it has not been made, the word is doing the work that the argument should be doing, and the work is invisible because the word is familiar."
  };

  BANK["vx4-b3"] = {
    id: "vx4-b3", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author says only one of the two replies \"is good\". The reply rejected is the one that treats the mandate as:",
    options: ["a convention whose usefulness does not depend on its accuracy", "a summary of a decision the electorate actually made", "a claim that parliaments should scrutinise", "a device that no political system can do without"],
    answer: 1,
    explanation: "Key Concept: The rejected reply asserts that the mandate summarises something recorded. The accepted reply treats it as a convention.\nStep-by-Step Solution: \"the mandate is a summary of a decision the electorate actually made, and this is the reply that fails, because the summary is not of anything that was recorded\".\nExam Trap: Option 1 is the reply the author accepts, and option 4 restates part of it. The question asks which is rejected, so reading the paragraph as an endorsement of conventions produces the wrong answer.",
    passage: "The language of mandate is the most reliable sign that a policy has not been argued for. A government that has won an election describes its programme as mandated, and the description is meant to end a discussion rather than to contribute to one. This is not dishonest. Elections do confer authority, and a party that has promised something and won has a better claim to do it than a party that has promised nothing.\n\nThe difficulty is that a mandate is a claim about authorisation, and authorisation is not an argument about the policy. A voter who chose a party for its position on one question has not thereby endorsed its position on every other, and no ballot paper has ever allowed her to say which of the party's positions she was voting for. The mandate therefore always carries more weight than the evidence supporting it, and it carries that weight because it cannot be inspected: there is no record of what each voter intended.\n\nTwo replies are available and only one of them is good. The first is that the mandate is a convention, and conventions do not need to be accurate to be useful; on this view the mandate is a device for ending argument at a point, and every political system needs such a device. The second is that the mandate is a summary of a decision the electorate actually made, and this is the reply that fails, because the summary is not of anything that was recorded.\n\nWhat survives is a weaker and more useful claim. A government has authority to act, and that authority is real; what it does not have is a warrant to stop explaining. The distinction sounds like a distinction without a difference, and it is not: a government that says \"we were elected to do this\" is making a claim about its authority, while a government that says \"we were elected, so this needs no defence\" is making a claim about the argument, and the second claim is always false.\n\nThe practical consequence is that the word should be watched rather than banned. Every use of it is a place where an argument has been compressed, and the compression is legitimate only when the argument has already been made somewhere the listener could reach. Where it has not been made, the word is doing the work that the argument should be doing, and the work is invisible because the word is familiar."
  };

  BANK["vx4-b4"] = {
    id: "vx4-b4", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The distinction the author draws in the fourth paragraph is between:",
    options: [
      "claims that are true and claims that are useful in an argument",
      "convention and law, which are frequently confused in argument",
      "authority to act and a warrant to stop explaining what one is doing",
      "elected governments and unelected ones, which differ in legitimacy"
    ],
    answer: 2,
    explanation: "Key Concept: The distinction is between two things a government may claim: permission to act, and permission to stop justifying.\nStep-by-Step Solution: \"A government has authority to act... what it does not have is a warrant to stop explaining\", and the two example sentences that follow restate it.\nExam Trap: Option 4 is a distinction the passage does not draw; it is about what any elected government may claim, not about which governments are elected.",
    passage: "The language of mandate is the most reliable sign that a policy has not been argued for. A government that has won an election describes its programme as mandated, and the description is meant to end a discussion rather than to contribute to one. This is not dishonest. Elections do confer authority, and a party that has promised something and won has a better claim to do it than a party that has promised nothing.\n\nThe difficulty is that a mandate is a claim about authorisation, and authorisation is not an argument about the policy. A voter who chose a party for its position on one question has not thereby endorsed its position on every other, and no ballot paper has ever allowed her to say which of the party's positions she was voting for. The mandate therefore always carries more weight than the evidence supporting it, and it carries that weight because it cannot be inspected: there is no record of what each voter intended.\n\nTwo replies are available and only one of them is good. The first is that the mandate is a convention, and conventions do not need to be accurate to be useful; on this view the mandate is a device for ending argument at a point, and every political system needs such a device. The second is that the mandate is a summary of a decision the electorate actually made, and this is the reply that fails, because the summary is not of anything that was recorded.\n\nWhat survives is a weaker and more useful claim. A government has authority to act, and that authority is real; what it does not have is a warrant to stop explaining. The distinction sounds like a distinction without a difference, and it is not: a government that says \"we were elected to do this\" is making a claim about its authority, while a government that says \"we were elected, so this needs no defence\" is making a claim about the argument, and the second claim is always false.\n\nThe practical consequence is that the word should be watched rather than banned. Every use of it is a place where an argument has been compressed, and the compression is legitimate only when the argument has already been made somewhere the listener could reach. Where it has not been made, the word is doing the work that the argument should be doing, and the work is invisible because the word is familiar."
  };

  BANK["vx4-b5"] = {
    id: "vx4-b5", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The recommendation that the word be \"watched rather than banned\" follows from the view that:",
    options: [
      "banning words is ineffective because usage is not controlled by anybody who could enforce it",
      "the word is accurate in most of the uses to which it is actually put by speakers",
      "the word is harmless in itself, and only its overuse is a problem",
      "each use marks a compressed argument, which is legitimate only where the argument is available elsewhere"
    ],
    answer: 3,
    explanation: "Key Concept: The test proposed is whether the compressed argument is reachable by the listener, which is a condition rather than a prohibition.\nStep-by-Step Solution: \"the compression is legitimate only when the argument has already been made somewhere the listener could reach\".\nExam Trap: Option 3 says the word is harmless, and the passage says the opposite: where the argument has not been made, the word is doing work that should be visible.",
    passage: "The language of mandate is the most reliable sign that a policy has not been argued for. A government that has won an election describes its programme as mandated, and the description is meant to end a discussion rather than to contribute to one. This is not dishonest. Elections do confer authority, and a party that has promised something and won has a better claim to do it than a party that has promised nothing.\n\nThe difficulty is that a mandate is a claim about authorisation, and authorisation is not an argument about the policy. A voter who chose a party for its position on one question has not thereby endorsed its position on every other, and no ballot paper has ever allowed her to say which of the party's positions she was voting for. The mandate therefore always carries more weight than the evidence supporting it, and it carries that weight because it cannot be inspected: there is no record of what each voter intended.\n\nTwo replies are available and only one of them is good. The first is that the mandate is a convention, and conventions do not need to be accurate to be useful; on this view the mandate is a device for ending argument at a point, and every political system needs such a device. The second is that the mandate is a summary of a decision the electorate actually made, and this is the reply that fails, because the summary is not of anything that was recorded.\n\nWhat survives is a weaker and more useful claim. A government has authority to act, and that authority is real; what it does not have is a warrant to stop explaining. The distinction sounds like a distinction without a difference, and it is not: a government that says \"we were elected to do this\" is making a claim about its authority, while a government that says \"we were elected, so this needs no defence\" is making a claim about the argument, and the second claim is always false.\n\nThe practical consequence is that the word should be watched rather than banned. Every use of it is a place where an argument has been compressed, and the compression is legitimate only when the argument has already been made somewhere the listener could reach. Where it has not been made, the word is doing the work that the argument should be doing, and the work is invisible because the word is familiar."
  };

  BANK["vx4-b6"] = {
    id: "vx4-b6", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The tone of the passage towards governments that use the language of mandate is best described as:",
    options: [
      "neutral, since the passage offers no judgement about the practice or its users at all",
      "contemptuous, since the usage is a deliberate evasion of the argument that is being made",
      "critical but concessive, granting that elections confer authority while denying that it settles things",
      "sympathetic, since no government can govern without language of this kind"
    ],
    answer: 2,
    explanation: "Key Concept: The passage repeatedly grants what it then narrows: \"This is not dishonest\", \"Elections do confer authority\", \"authority is real\".\nStep-by-Step Solution: every concession is followed by a restriction, which is the shape of critical-but-concessive prose.\nExam Trap: Option 2 is contradicted outright by \"This is not dishonest\". Option 1 ignores the final paragraph’s judgement that the second claim is \"always false\".",
    passage: "The language of mandate is the most reliable sign that a policy has not been argued for. A government that has won an election describes its programme as mandated, and the description is meant to end a discussion rather than to contribute to one. This is not dishonest. Elections do confer authority, and a party that has promised something and won has a better claim to do it than a party that has promised nothing.\n\nThe difficulty is that a mandate is a claim about authorisation, and authorisation is not an argument about the policy. A voter who chose a party for its position on one question has not thereby endorsed its position on every other, and no ballot paper has ever allowed her to say which of the party's positions she was voting for. The mandate therefore always carries more weight than the evidence supporting it, and it carries that weight because it cannot be inspected: there is no record of what each voter intended.\n\nTwo replies are available and only one of them is good. The first is that the mandate is a convention, and conventions do not need to be accurate to be useful; on this view the mandate is a device for ending argument at a point, and every political system needs such a device. The second is that the mandate is a summary of a decision the electorate actually made, and this is the reply that fails, because the summary is not of anything that was recorded.\n\nWhat survives is a weaker and more useful claim. A government has authority to act, and that authority is real; what it does not have is a warrant to stop explaining. The distinction sounds like a distinction without a difference, and it is not: a government that says \"we were elected to do this\" is making a claim about its authority, while a government that says \"we were elected, so this needs no defence\" is making a claim about the argument, and the second claim is always false.\n\nThe practical consequence is that the word should be watched rather than banned. Every use of it is a place where an argument has been compressed, and the compression is legitimate only when the argument has already been made somewhere the listener could reach. Where it has not been made, the word is doing the work that the argument should be doing, and the work is invisible because the word is familiar."
  };

  BANK["vx4-c01"] = {
    id: "vx4-c01", topic: "Confusing Words", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Four sentences follow. In three of them the italicised word is used correctly. Identify the sentence in which it is used INCORRECTLY.\n(1) The two approaches are not *mutually* exclusive.\n(2) The committee was *reticent* to publish the figures before the audit.\n(3) She was *reluctant* to sign the statement.\n(4) He was *reticent* about his role in the negotiations.",
    options: ["Sentence 3", "Sentence 4", "Sentence 1", "Sentence 2"],
    answer: 3,
    explanation: "Key Concept: Reticent means unwilling to speak, not unwilling to act. Reluctant is the general unwillingness.\nStep-by-Step Solution: sentence 2 describes an unwillingness to publish, which is an action and takes reluctant. Sentence 4 is the correct use, since it is about speech.\nExam Trap: Reticent is now widely used for reluctant, so sentence 2 will look acceptable to many readers. The exam tests the distinction because careful usage still observes it, and sentence 4 is placed last so that the correct use is available for comparison.",
  };

  BANK["vx4-c02"] = {
    id: "vx4-c02", topic: "Confusing Words", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the pair that best completes the sentence.\nThe judge was asked to ____ the earlier ruling, and the court agreed that the point had never been properly ____.",
    options: ["review / revised", "revise / reviewed", "revise / canvassed", "review / canvassed"],
    answer: 2,
    explanation: "Key Concept: Review is to examine again; revise is to change. The court agreed the point had never been properly examined, so the first gap needs the word about examination and the second needs a word about discussion.\nStep-by-Step Solution: \"the judge was asked to ____ the earlier ruling\" can take either, and the second clause decides it: a point that was never properly canvassed was never argued, which is a ground for review rather than for revision. On that reading the first gap is review.\nExam Trap: This item is built so that the two gaps look interchangeable. Option 3 puts revise first, which asserts that the ruling was changed before the point was argued, and nothing in the sentence supports that. The pairing is what makes it hard, not the words.",
  };

  BANK["vx4-c03"] = {
    id: "vx4-c03", topic: "Confusing Words", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which sentence uses the italicised word INCORRECTLY?",
    options: ["The two theories are not *comparable*, since they explain different phenomena.", "Her performance was *comparatively* better than last year’s.", "The report draws a *comparison* between the two schemes.", "The new system is *comparably* cheaper than the old one."],
    answer: 3,
    explanation: "Key Concept: Comparably means to a similar degree; it pairs two things as equal. A comparative degree is expressed by the comparative form or by \"relatively\", not by \"comparably\" plus a comparative adjective.\nStep-by-Step Solution: \"comparably cheaper\" compares a comparison, which is incoherent. Sentence 2 uses comparatively correctly to modify a comparative, and sentences 1 and 3 are standard.\nExam Trap: Sentence 2 and sentence 4 differ by one letter and both look like the same construction. The distinction is that comparatively means \"by comparison\" and can modify a comparative, while comparably means \"equally\" and cannot.",
  };

  BANK["vx4-c04"] = {
    id: "vx4-c04", topic: "Confusing Words", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the word that best completes the sentence.\nThe outcome was ____: the more rigorously the inspectors applied the safety rules, the fewer violations they were able to record.",
    options: ["counterintuitive", "unfortunate", "counterproductive", "superfluous"],
    answer: 0,
    explanation: "Key Concept: Counterintuitive describes a result that runs against the expectation a sensible observer would form; counterproductive describes an effort that defeats its own purpose. Here the effort worked and the measurement moved the wrong way, so it is the expectation that failed, not the effort.\nStep-by-Step Solution: strictly applied rules should reveal more violations; they reveal fewer, which is the definition of a counterintuitive result.\nExam Trap: Counterproductive is the strong distractor, but nothing in the sentence says the inspections hindered their own goal — only that they measured the opposite of what was predicted.",
  };

  BANK["vx4-c05"] = {
    id: "vx4-c05", topic: "Confusing Words", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "In which sentence is the italicised word used INCORRECTLY?",
    options: ["The *historical* records of the town were destroyed in the flood.", "The signing of the treaty was a *historical* occasion.", "The *historic* meeting between the two leaders lasted four hours.", "The decision was *momentous* for the region."],
    answer: 1,
    explanation: "Key Concept: Historic means important in history; historical means relating to history or based on it. An occasion of importance is historic.\nStep-by-Step Solution: sentence 4 calls the signing a historical occasion, which describes an occasion studied by historians rather than one that made history. Sentence 1 uses historic correctly for a meeting of importance, and sentence 3 uses historical correctly for records.\nExam Trap: Sentence 1 is the item candidates strike, because \"historic meeting\" is so common in newspapers that it looks like the error. The word is right there and wrong in sentence 4, which is the trap the block uses repeatedly.",
  };

  BANK["vx4-p01"] = {
    id: "vx4-p01", topic: "Phrasal Verbs", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the most appropriate phrase.\nThe delegation was asked to ____ its objections in writing before the vote.",
    options: ["set upon", "set out", "set off", "set by"],
    answer: 1,
    explanation: "Key Concept: To set out an argument is to present it in order. Set off is to begin a journey or trigger something; set by is to save; set upon is to attack.\nStep-by-Step Solution: the object is objections, and the phrase must mean to present them, which only set out does.\nExam Trap: Set off reads naturally after \"asked to\" and is chosen by candidates who know the phrase in its journey sense. The object \"objections in writing\" excludes it: one does not set off an objection.",
  };

  BANK["vx4-p02"] = {
    id: "vx4-p02", topic: "Phrasal Verbs", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the most appropriate phrase.\nThe minister refused to ____ on the details of the agreement until the cabinet had met.",
    options: ["be drawn", "draw up", "draw out", "draw down"],
    answer: 0,
    explanation: "Key Concept: To be drawn on a subject is to be induced to say something about it, and it is used almost always in the negative.\nStep-by-Step Solution: \"refused to ____ on the details\" needs a passive phrase taking \"on\", which only be drawn supplies. Draw up drafts a document; draw out elicits; draw down withdraws.\nExam Trap: Draw out is tempting because it also means to elicit, and a minister can be drawn out. But draw out takes a person as its object and not \"on the details\", and the fixed phrase for declining to comment is be drawn on.",
  };

  BANK["vx4-p03"] = {
    id: "vx4-p03", topic: "Phrasal Verbs", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the most appropriate phrase.\nThe committee agreed to __________ the question of costs until the technical report had been received.",
    options: ["defer to", "hold over", "rule out", "put by with"],
    answer: 1,
    explanation: "Key Concept: To hold a matter over is to postpone its consideration to a later occasion; to defer to someone is to yield to their judgement, which needs a person, not a question.\nStep-by-Step Solution: the second clause fixes a future point at which the matter will be taken up, which is postponement.\nExam Trap: Defer to is the trap, because the sentence is about deferral; the preposition changes the object from a matter to a person.",
  };

  BANK["vx4-p04"] = {
    id: "vx4-p04", topic: "Phrasal Verbs", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the most appropriate phrase.\nThe old machinery was ____ for parts before the factory closed.",
    options: ["broken in", "broken off", "broken up", "broken down"],
    answer: 2,
    explanation: "Key Concept: To break up a machine is to dismantle it. Break down is to stop working; break in is to interrupt or to train; break off is to end abruptly.\nStep-by-Step Solution: \"for parts\" supplies the purpose, which is dismantling, and only break up takes a machine as its object in that sense.\nExam Trap: Break down is the answer of anyone who associates old machinery with failure, and it is excluded by \"for parts\": a machine that has broken down has not been dismantled for its components.",
  };

  BANK["vx4-i01"] = {
    id: "vx4-i01", topic: "Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the most appropriate phrase.\nThe department’s promise to consult was ____: the policy had already been notified in the gazette.",
    options: ["a bolt from the blue", "all things to all men", "too little, too late", "a case of shutting the stable door"],
    answer: 2,
    explanation: "Key Concept: Too little, too late describes an action that is both insufficient and mistimed. A promise to consult made after notification is exactly that.\nStep-by-Step Solution: the colon supplies the timing, which makes the promise late, and consultation after a decision cannot change it, which makes it little.\nExam Trap: Shutting the stable door is also about lateness and is the near-miss. It describes preventing a recurrence rather than the futility of a late remedy, and the sentence is about a remedy offered too late rather than a precaution taken too late.",
  };

  BANK["vx4-i02"] = {
    id: "vx4-i02", topic: "Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the most appropriate phrase.\nThe two inspectors were ____ over the same file for a month, each supposing that the other had closed it.",
    options: ["at sixes and sevens", "at cross purposes", "in the same boat", "on an even keel"],
    answer: 1,
    explanation: "Key Concept: To be at cross purposes is to work towards different ends while believing the ends are the same — a misunderstanding rather than a quarrel.\nStep-by-Step Solution: each supposes the other has finished, so both are working on a false picture of the other's task, which is exactly cross purposes rather than conflict.\nExam Trap: At sixes and sevens means confused or disordered, and the file may well be in that state; the sentence describes the inspectors' relation to each other, not the state of the file.",
  };

  BANK["vx4-i03"] = {
    id: "vx4-i03", topic: "Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the most appropriate phrase.\nThe auditors were given ____: the accounts were nine months overdue and the ledger had never been reconciled.",
    options: ["a free hand", "a going-over", "short shrift", "a clean bill of health"],
    answer: 2,
    explanation: "Key Concept: Short shrift is the brief, dismissive treatment given to a complaint or a request that nobody wants to hear.\nStep-by-Step Solution: the colon supplies an unanswered record-keeping failure, so the auditors who raised it were heard impatiently rather than given latitude; short shrift names that reception.\nExam Trap: A going-over is a scolding and would fit a bad reception, but the sentence describes how their request was received, not a reprimand they were given.",
  };

  BANK["vx4-i04"] = {
    id: "vx4-i04",
    topic: "Idioms",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The review called the book “ambitious”, “wide-ranging” and “brave in its choice of subject”, said nothing whatever about its argument, and concluded that it would be “of interest to specialists”. The review was ______.",
    options: [
      "damning the book with faint praise, its compliments implying criticism",
      "beside the point, since it addressed a question nobody had asked",
      "wide of the mark, since it misdescribed what the book was about",
      "neither here nor there, since it took no position on the book at all"
    ],
    answer: 0,
    explanation: "Key Concept: The blank must name the technique, and the sentence shows compliments that avoid the argument and end in a limiting verdict.\nStep-by-Step Solution: To damn with faint praise is to compliment in a way that implies disapproval, which is what three adjectives about ambition and no word about the argument achieve.\nExam Trap: “Neither here nor there” is the strongest distractor — the review does avoid the argument — but it means irrelevant, whereas this review is pointed: its omissions are doing the work."
  };

  BANK["vx4-g01"] = {
    id: "vx4-g01", topic: "Grammar", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the option that corrects the error.\nUnless the committee does not object, the report will be published in its present form.",
    options: ["Unless the committee will object", "Unless the committee does not object", "Unless the committee objects", "If the committee does not object"],
    answer: 3,
    explanation: "Key Concept: Unless already contains the negative, so \"unless ... does not object\" carries a double negative and says the opposite of what is meant. The correction is to remove the negative, which means either dropping \"unless\" for \"if\" or dropping \"not\".\nStep-by-Step Solution: the intended meaning is that publication happens if there is no objection. Option 3, \"unless the committee objects\", gives that meaning and is the shorter correction.\nExam Trap: This item has two forms of the right fix. Option 3 resolves the double negative by dropping \"not\", and option 4 does the same by replacing \"unless\" with \"if\". Both are grammatical and mean the same thing, which makes the item a test of whether the candidate notices that the original error is a double negative rather than a wrong conjunction.",
  };

  BANK["vx4-g02"] = {
    id: "vx4-g02", topic: "Grammar", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Identify the grammatically correct sentence.",
    options: ["One of the reasons cited for the delay were shortages of inspectors.", "One of the reasons cited for the delay were the shortage of inspectors.", "One of the reasons cited for the delay was the shortage of inspectors.", "One of the reason cited for the delay was the shortage of inspectors."],
    answer: 2,
    explanation: "Key Concept: \"One of the\" takes a singular verb, because the subject is one. The plural noun that follows is inside a prepositional phrase.\nStep-by-Step Solution: strip the phrase — one was the shortage — and only option 3 is grammatical. Option 4 fails inside the phrase and option 1 repeats the agreement error.\nExam Trap: Options 2 and 4 both place a plural noun immediately before the verb, which is the commonest cause of the error in speech. Option 4 is the trap for candidates who correct the agreement and then look for a second fault.",
  };

  BANK["vx4-g03"] = {
    id: "vx4-g03", topic: "Grammar", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the best version of the underlined part.\nThe number of candidates sitting the test *have risen steadily since the fee was abolished, and neither the board nor the coaching centres have explained why*.",
    options: ["have risen steadily since the fee was abolished, and neither the board nor the coaching centres have explained why", "has risen steadily since the fee was abolished, and neither the board nor the coaching centres have explained why", "has risen steadily since the fee was abolished, and neither the board nor the coaching centres has explained why", "have risen steadily since the fee was abolished, and neither the board nor the coaching centres has explained why"],
    answer: 1,
    explanation: "Key Concept: \"The number of\" is singular, whatever follows it, so it takes a singular verb. \"Neither … nor\" takes the number of the nearer subject, which here is the plural \"centres\".\nStep-by-Step Solution: has for the number, have for the centres, which is the second option and the only one that gets both rules right.\nExam Trap: A number of candidates would be plural, and candidates who confuse the two will reject the first \"has\".",
  };

  BANK["vx4-g04"] = {
    id: "vx4-g04", topic: "Grammar", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Identify the sentence that is grammatically correct.",
    options: ["It being a public holiday, the office was closed and no one was available.", "Being a public holiday, no one was available at the office.", "The office being closed, it was a public holiday and no one was available.", "Being a public holiday, the office was closed and no one was available."],
    answer: 0,
    explanation: "Key Concept: A participial phrase modifies the subject of its clause. \"Being a public holiday\" cannot modify \"the office\", since the office is not a public holiday. The absolute construction \"it being\" supplies its own subject and is correct.\nStep-by-Step Solution: option 1 gives the participle a subject of its own, so nothing is misattributed. Option 4 makes the office a holiday; option 2 makes no one a holiday; option 3 reverses the causation.\nExam Trap: Option 1 is the least natural-sounding of the four and the only correct one. Candidates who apply the dangling-modifier rule usually know it well enough to reject options 4 and 3, and then choose option 3, which reverses what caused what.",
  };

  BANK["vx4-f01"] = {
    id: "vx4-f01", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the pair of words that best fills the two gaps.\nThe report is ____ rather than ____: it lists every complaint it received and offers no view about which of them are justified.",
    options: ["exhaustive / evaluative", "cursory / thorough", "tentative / conclusive", "partisan / balanced"],
    answer: 0,
    explanation: "Key Concept: The colon describes what the report does, which is to list without judging, so the first gap must be about completeness and the second about assessment.\nStep-by-Step Solution: listing every complaint is exhaustive; offering no view is the absence of evaluation, so the contrast runs from complete to non-judgemental.\nExam Trap: Option 2 offers a genuine contrast of the wrong kind, since a cursory report would not have collected every complaint. Option 4 is a contrast about bias, which the sentence never raises.",
  };

  BANK["vx4-f02"] = {
    id: "vx4-f02", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the pair of words that best fills the two gaps.\nHer objection was ____ and not ____: she did not dispute the finding, only the confidence with which it was stated.",
    options: ["categorical / partial", "technical / fundamental", "vehement / mild", "substantive / procedural"],
    answer: 1,
    explanation: "Key Concept: The colon gives the content, which is a complaint about the strength of a claim rather than about the claim, so the pair must separate a small correction from a large one.\nStep-by-Step Solution: an objection about the confidence of a statement rather than its content is technical, and its opposite would be an objection that goes to the foundations.\nExam Trap: Option 4 offers the procedural/substantive pair, which is a real distinction and the wrong one: the objection is about how a claim is stated, not about how a hearing was conducted. Option 3 reverses the sentence’s own \"not\", since she was evidently not vehement.",
  };

  BANK["vx4-f03"] = {
    id: "vx4-f03", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the pair of words that best fills the two gaps.\nThe two explanations are not ____: the first is about incentives and the second about information, and both can be ____ at once.",
    options: ["exclusive / true", "plausible / dismissed", "comparable / measured", "consistent / rejected"],
    answer: 0,
    explanation: "Key Concept: The colon supplies two different mechanisms, and the second clause says both can hold, so the first gap must deny mutual exclusion.\nStep-by-Step Solution: explanations that can both be true are not exclusive, which is the standard way of putting it.\nExam Trap: Option 4 uses \"consistent\", which is nearly the opposite: two explanations that are consistent can certainly both be true, and the sentence needs a word whose denial permits that. The item turns on the direction of the negation rather than on vocabulary.",
  };

  BANK["vx4-f04"] = {
    id: "vx4-f04", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the pair of words that best fills the two gaps.\nThe reforms were ____ in intention and ____ in effect, which is why both their authors and their critics can claim vindication.",
    options: ["modest / ambitious", "sweeping / sweeping", "prudent / reckless", "radical / negligible"],
    answer: 3,
    explanation: "Key Concept: The second clause requires that the intention and the effect differ, so that each side can point to one of them.\nStep-by-Step Solution: authors claim the intention and critics claim the effect, so the pair must be a contrast in which one half is impressive and the other slight.\nExam Trap: Option 3 offers a strong contrast that does not fit the clause: a reckless effect is not something a critic claims as vindication of a warning about prudence. Option 1 has the halves the wrong way round for the sentence’s point.",
  };

  BANK["vx4-pc1"] = {
    id: "vx4-pc1", topic: "Paragraph Cloze", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the sentence that best fills the gap in the paragraph.\n\nCommittees are usually designed to be slow, and the design is deliberate. A decision that must pass through several hands acquires reasons along the way, and the reasons are the record of what was considered. Speed, by contrast, is achieved by removing hands, and every hand removed is a reason not recorded. __________. The problem is that the record is not the purpose anyone is pursuing, so its erosion is nobody’s failure and everybody’s loss.",
    options: [
      "Removing a hand from a process is usually described as cutting red tape.",
      "Committees are therefore inefficient, and their inefficiency should be reduced by reform.",
      "This is why an institution that reformed its procedures for speed can no longer explain a decision.",
      "Most committees keep minutes, which are the formal record of what was considered."
    ],
    answer: 2,
    explanation: "Key Concept: The gap sits between the mechanism, which is that removed hands mean unrecorded reasons, and a conclusion about erosion being nobody’s failure. The missing sentence must show the mechanism producing its result.\nStep-by-Step Solution: option 3 traces the mechanism to its delayed consequence, and its \"some years later\" sets up the last sentence’s claim that the loss is nobody’s failure.\nExam Trap: Option 1 uses the paragraph’s own vocabulary of removing hands and reads like a continuation, but it introduces an outside label, red tape, that the paragraph does not use and that would take the argument in a different direction. Option 2 contradicts the paragraph’s opening defence of slowness.",
  };

  BANK["vx4-pc2"] = {
    id: "vx4-pc2", topic: "Paragraph Cloze", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the sentence that best fills the gap in the paragraph.\n\nMost institutions that fail, fail slowly. The failure is rarely a single decision; it is a sequence of decisions, each of which was defensible on the information available when it was taken. This is why post-mortems are so often unsatisfying: the account they produce is an account of people behaving reasonably. __________. What is missing is not an error but a view of the whole, and no participant in a sequence of defensible decisions is in a position to hold that view.",
    options: [
      "Post-mortems are usually conducted by people who were not involved in the decisions.",
      "Every institution believes that its own procedures are sound and needs no review.",
      "Failures are therefore usually caused by a small number of incompetent managers.",
      "The remedy that follows is not better decisions but a party whose job is to watch the sequence."
    ],
    answer: 3,
    explanation: "Key Concept: The gap sits between the diagnosis, which is that every step was defensible, and the statement of what is missing, which is a view of the whole. The missing sentence must convert the diagnosis into a remedy.\nStep-by-Step Solution: if no participant can hold the whole view, the remedy is a party whose job is to hold it, which is what option 4 proposes and what the final sentence implies is absent.\nExam Trap: Option 1 is true of practice and is beside the point: it is about who conducts post-mortems, not about what they cannot see. Option 3 contradicts the paragraph’s central claim that the decisions were defensible.",
  };

  BANK["vx4-mx1"] = {
    id: "vx4-mx1", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Four numbered gaps appear in the paragraph. Choose the option whose four words fill the gaps in order.\n\nThe scheme was defended as (1) ____ and criticised as (2) ____, and both descriptions were accurate. Its designers had (3) ____ the scale of the problem and (4) ____ the cost of addressing it, and either error alone would have been survivable.",
    options: ["ambitious / reckless / underestimated / overestimated", "ambitious / reckless / overestimated / underestimated", "cautious / timid / underestimated / underestimated", "prudent / reckless / overestimated / overestimated"],
    answer: 0,
    explanation: "Key Concept: Three constraints. Gaps 1 and 2 must be a contrast that can both be accurate of the same scheme. Gaps 3 and 4 must be errors in opposite directions, because \"either error alone would have been survivable\" implies there are two errors and that together they were not.\nStep-by-Step Solution: ambitious and reckless describe the same undertaking from inside and outside. Then the two errors: a scale underestimated makes the problem larger than expected, and a cost overestimated makes the remedy look affordable, and the combination is what would not have been survivable.\nExam Trap: Option 2 has the adjectives right and the errors in the wrong order, which makes the scheme over-prepared for a smaller problem than it faced. Option 4 fails on both pairs: prudent is not a description of a scheme called reckless, and two overestimates are directions of error, not \"either error\" plus another.",
  };

  BANK["vx4-q01"] = {
    id: "vx4-q01", topic: "Paragraph Completion", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Complete the paragraph by choosing the sentence that best follows.\nThe city replaced its bus fleet with electric vehicles and reported a fall in roadside nitrogen dioxide. The report is accurate and its conclusion is not. The vehicles were replaced in the same year that two arterial roads were closed for reconstruction, and the monitoring stations nearest those roads were relocated. __________",
    options: [
      "Other cities have reported similar falls in nitrogen dioxide after electrifying their bus fleets.",
      "Electric buses are more expensive to buy than diesel buses and cost more to maintain.",
      "The fall is therefore as consistent with the road closures as with the fleet, and the report cannot distinguish them.",
      "Nitrogen dioxide is linked to asthma in children, which is why the fall matters."
    ],
    answer: 2,
    explanation: "Key Concept: The paragraph establishes a confound and must end by stating what the confound does to the conclusion.\nStep-by-Step Solution: two changes happened at once and the monitors moved, so the finding supports two explanations equally and the report cannot separate them.\nExam Trap: Option 1 sounds like corroboration and is irrelevant to the argument, which is about this report’s ability to attribute the fall. Option 2 is a cost the passage never raises.",
  };

  BANK["vx4-q02"] = {
    id: "vx4-q02", topic: "Paragraph Completion", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Complete the paragraph by choosing the sentence that best fills the gap in the middle.\nThe state’s new procurement rules were meant to prevent favouritism, and they do: every contract above a threshold must be advertised and evaluated against published criteria. The rules have also made the state slower to buy anything at all, and slowness has its own distributive effect. __________. The rule that was written to protect the weakest bidder has ended up protecting the incumbent, who is the only party able to wait.",
    options: [
      "Procurement rules vary between departments of the same state administration.",
      "Transparency in procurement is a requirement of most international lending institutions.",
      "Small firms often lack the staff needed to complete the documentation for a tender.",
      "A department that must wait eight months will sign a framework agreement with whoever already supplies it."
    ],
    answer: 3,
    explanation: "Key Concept: The gap must supply the mechanism by which slowness becomes a distributive effect, because the final sentence draws the conclusion from it.\nStep-by-Step Solution: the framework agreement is the specific device by which a slow department buys from the incumbent, and it is what makes the final sentence follow.\nExam Trap: Option 3 is a real difficulty for small firms and does not explain the incumbent’s advantage; the paragraph’s conclusion is about who can wait, not who can complete forms.",
  };

  BANK["vx4-q03"] = {
    id: "vx4-q03", topic: "Paragraph Summary", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which option best summarises the paragraph?\nStatistical agencies are criticised for the models they use to fill gaps in their surveys, and the criticism usually assumes that the alternative is the raw count. There is no raw count. A survey that did not reach a household has no observation for it, and every published figure for that household is a model, whether or not the agency calls it one. The honest dispute is therefore not between modelling and counting but between models that are published and models that are not, and the second is the only one that cannot be argued with.",
    options: [
      "Criticism of statistical agencies is usually politically motivated rather than technical.",
      "Statistical agencies should stop modelling survey data and publish the raw responses instead.",
      "Every published figure rests on a model, so the question is whether the model is disclosed, not whether modelling occurs.",
      "Surveys that fail to reach households should be repeated until every household has been reached."
    ],
    answer: 2,
    explanation: "Key Concept: The paragraph’s move is to deny the premise of the familiar criticism and relocate it.\nStep-by-Step Solution: \"There is no raw count\" is the pivot, and the conclusion is that the dispute is between disclosed and undisclosed models.\nExam Trap: Option 4 is the implicit position of the criticism the passage is correcting, and the passage shows it cannot be done. Option 2 states the criticism rather than the correction.",
  };

  BANK["vx4-q04"] = {
    id: "vx4-q04", topic: "Paragraph Summary", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which option best summarises the paragraph?\nUniversities justify charging fees by pointing to the earnings premium their graduates enjoy. The premium is real and it is not evidence of what the university did. Students who attend selective universities differ from those who do not in ways that predict earnings before they arrive, and the premium measures the difference between two groups who were already different. This does not settle whether the teaching is worth the fee. It settles what the fee cannot be justified by.",
    options: [
      "University fees are too high for most students to afford without taking on debt.",
      "The graduate earnings premium cannot justify fees, because it reflects differences that predate university.",
      "Selective universities should admit students by lottery in order to remove the advantage.",
      "Teaching at selective universities is no better than at institutions that do not select."
    ],
    answer: 1,
    explanation: "Key Concept: The paragraph separates what the premium can and cannot establish, and the final two sentences state the limit precisely.\nStep-by-Step Solution: the premium reflects pre-existing differences, and the conclusion is that it \"settles what the fee cannot be justified by\".\nExam Trap: Option 4 is the conclusion the paragraph explicitly declines to draw: \"This does not settle whether the teaching is worth the fee\". The distinction between what a number shows and what it does not is the whole point.",
  };

  BANK["vx4-j1"] = {
    id: "vx4-j1", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as four letters, for example A B C D.\n\nA. A purpose of that kind cannot rank anything, since it includes everything.\nB. This is why reform in such institutions takes the form of addition, and why every proposal to subtract is met with a history.\nC. The discovery is unwelcome, because the purpose that emerges from the attempt is usually the accumulation of everything it has ever done.\nD. An institution that has never written down its purpose will discover that it has one whenever it tries to stop doing something.",
    answerText: "DCAB",
    traps: ["DACB", "CDAB", "DCBA"],
    explanation: "Key Concept: A claim, its unwelcome consequence, the reason the consequence is disabling, and the observed result.\nStep-by-Step Solution: \"The discovery\" in the second sentence refers to discovering a purpose. \"A purpose of that kind\" in the third refers to the accumulated one. \"This is why\" in the fourth draws the institutional result.\nExam Trap: The fourth sentence is the memorable one and reads like an opening thesis. Placed first, it reports a symptom whose cause the paragraph then has to explain backwards.",
  };

  BANK["vx4-j2"] = {
    id: "vx4-j2", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as four letters, for example A B C D.\n\nA. It is a stronger defence, and a different one, that review is a stage in production: a paper that must be explained to two sceptical readers is written differently from one that is not.\nB. Judged on production, it is the only thing between a draft and a press release.\nC. Peer review is defended as a filter, and the defence is weak.\nD. Judged on selection, review is unreliable; two readers often disagree, and the disagreement predicts little.",
    answerText: "CADB",
    traps: ["CDAB", "ACDB", "CABD"],
    explanation: "Key Concept: A rejected defence, the replacement, then the two judgements the replacement rests on, in the order the replacement announced.\nStep-by-Step Solution: the second sentence announces a different defence. The third and fourth supply the two judgements, selection first and production second, which is the order the second sentence set up.\nExam Trap: The third sentence reads like the opening of an argument, since it states a concession. Put it first and the paragraph makes the concession before it has said what is being conceded.",
  };

  BANK["vx4-j3"] = {
    id: "vx4-j3", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as five letters, for example A B C D E.\n\nA. The word \"reform\" is used to cover two operations that have nothing in common.\nB. Confusion between the two explains most of the disappointment that follows a reform, since a repair cannot deliver a redesign and a redesign is never understood as a repair.\nC. The second is redesign: the thing is working, and the change alters what it is for.\nD. It also explains why the same word can be claimed by people who want opposite things.\nE. The first is repair: something has broken, and the fix restores the state it was in before.",
    answerText: "AECBD",
    traps: ["EACBD", "ACEBD", "AEBCD"],
    explanation: "Key Concept: A distinction, its two halves in the order announced, the consequence of confusing them, and a further consequence.\nStep-by-Step Solution: the first sentence announces two operations, so the second and third must give them in that order. \"Confusion between the two\" then requires both to have been stated, and \"It also explains\" chains a second consequence to the first.\nExam Trap: The fourth sentence is the longest and most explanatory, and it attracts readers as an opening. It depends on both halves having been given, and on the word \"confusion\" having something to refer to.",
  };

  BANK["vx4-j4"] = {
    id: "vx4-j4", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as four letters, for example A B C D.\n\nA. The consequence is a service that is fast where it is measured and unchanged where it is not.\nB. The remedy that follows is not to measure more, since a second number produces the same displacement with a better instrument.\nC. A hospital that is judged on ambulance response times will meet them, and it will meet them at the margin where the measurement is easiest.\nD. This is not gaming. It is what any competent manager does when told that one number will be used to judge her.",
    answerText: "CDAB",
    traps: ["CADB", "DCAB", "CDBA"],
    explanation: "Key Concept: A prediction, a refusal of the moralising explanation, the consequence, and the rejection of the obvious remedy.\nStep-by-Step Solution: \"This\" in the second sentence refers to the behaviour described in the first. \"The consequence\" in the third follows from the manager’s competence rather than from bad faith. The fourth rejects the remedy that the third invites.\nExam Trap: The second sentence is short, concessive and reads like a thesis. Put it first and \"This\" has no antecedent, and the paragraph opens by defending something it has not described.",
  };

  BANK["vx4-j5"] = {
    id: "vx4-j5", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as four letters, for example A B C D.\n\nA. The argument for publishing inspection reports is that disclosure creates pressure to improve.\nB. Where neither condition holds, publication produces a report and no pressure, and the absence of pressure is read as evidence that the report was adequate.\nC. The pressure is real where the inspected party has something to lose and the reader has something to choose.\nD. That inference is the real cost of publishing everywhere: it converts silence into a clean bill of health.",
    answerText: "ACBD",
    traps: ["ABCD", "CABD", "ACDB"],
    explanation: "Key Concept: A claim, its conditions, the failure when the conditions are absent, and the cost of that failure.\nStep-by-Step Solution: \"The pressure is real where\" states the conditions, which the third sentence then negates. \"That inference\" in the fourth refers to reading the absence of pressure as adequacy.\nExam Trap: The fourth sentence names the cost and reads as a conclusion to open with. It depends on the inference having been described in the third, and on \"that\" having something to point at.",
  };

  BANK["vx5-a1"] = {
    id: "vx5-a1", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author says that a benchmark measures \"a skill distinct from doing well at the thing it is supposed to measure\". The claim rests on:",
    options: [
      "the view that comparisons across groups are impossible without some common benchmark",
      "the fact that a benchmark’s contents are known in advance, so preparation for it is a separable skill",
      "the evidence that fields disagree about what they are trying to measure when they test",
      "the observation that benchmarks are kept secret until the day of the test itself"
    ],
    answer: 1,
    explanation: "Key Concept: The chain is explicit: agreed test, known contents, therefore a separable skill.\nStep-by-Step Solution: \"a test whose contents are known in advance, which means that doing well on it is a skill distinct from doing well at the thing\".\nExam Trap: Option 3 is close to something the passage says — fields do not share a standard — but that is the reason benchmarks exist, not the reason they measure a separate skill. Option 4 inverts the passage, which assumes the contents are known.",
    passage: "A benchmark is a strange kind of achievement. It is a test that everyone in a field agrees to take, which means it is a test whose contents are known in advance, which means that doing well on it is a skill distinct from doing well at the thing it is supposed to measure. None of this is a secret, and none of it is anybody’s fault. It is what happens when a field needs to compare work across groups that do not share a standard.\n\nThe consequence is not that benchmarks are useless. It is that a benchmark has a life cycle, and the life cycle is predictable. In the first years the test rewards the ability it was designed to detect, because the ability and the familiarity with the test are the same thing. In the middle years the test rewards familiarity with the test, because the ability is now widespread and the familiarity is not. In the late years the test is saturated: everyone scores well, the differences it reports are noise, and the field continues to report them anyway because the alternative is to agree on a new benchmark.\n\nThe interesting question is why a saturated benchmark survives, and the answer is not inertia. A saturated benchmark is useful to almost everyone who is required to use it. It is useful to the group that is ahead, because a comparison that cannot be lost is a comparison worth continuing. It is useful to the group that is behind, because a difference within the noise is not a defeat. And it is useful to the funder, because a number that moves slowly requires no decision.\n\nA new benchmark is therefore not adopted because it is better. It is adopted when the cost of the old one becomes visible to a party with the power to change it, and the cost becomes visible when somebody publishes the saturation. The publishing is the whole of the reform, and it is done by people who have nothing to gain from it.\n\nThis suggests a modest design rule, which is that every benchmark should be published with an estimate of its own expected life. A test that declares it will be retired after five years cannot be sat for eight, and the declaration costs nothing to make. The rule will not be adopted, for the reason the third paragraph gives, and stating it is still worth doing: it makes the choice visible as a choice."
  };

  BANK["vx5-a2"] = {
    id: "vx5-a2", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "According to the passage, in the middle years of a benchmark’s life the test rewards:",
    options: [
      "the underlying ability, because it has become widespread across the field",
      "familiarity with the test, because the ability is widespread and the familiarity is not",
      "neither ability nor familiarity, because the test has already saturated the field",
      "the willingness of the field to adopt a new standard in place of the old one"
    ],
    answer: 1,
    explanation: "Key Concept: The three stages are separated by what is scarce at each point.\nStep-by-Step Solution: \"In the middle years the test rewards familiarity with the test, because the ability is now widespread and the familiarity is not.\"\nExam Trap: Option 1 is the first stage, and option 3 is the third, so the item distinguishes a candidate who has read the passage from one who has recognised the topic.",
    passage: "A benchmark is a strange kind of achievement. It is a test that everyone in a field agrees to take, which means it is a test whose contents are known in advance, which means that doing well on it is a skill distinct from doing well at the thing it is supposed to measure. None of this is a secret, and none of it is anybody’s fault. It is what happens when a field needs to compare work across groups that do not share a standard.\n\nThe consequence is not that benchmarks are useless. It is that a benchmark has a life cycle, and the life cycle is predictable. In the first years the test rewards the ability it was designed to detect, because the ability and the familiarity with the test are the same thing. In the middle years the test rewards familiarity with the test, because the ability is now widespread and the familiarity is not. In the late years the test is saturated: everyone scores well, the differences it reports are noise, and the field continues to report them anyway because the alternative is to agree on a new benchmark.\n\nThe interesting question is why a saturated benchmark survives, and the answer is not inertia. A saturated benchmark is useful to almost everyone who is required to use it. It is useful to the group that is ahead, because a comparison that cannot be lost is a comparison worth continuing. It is useful to the group that is behind, because a difference within the noise is not a defeat. And it is useful to the funder, because a number that moves slowly requires no decision.\n\nA new benchmark is therefore not adopted because it is better. It is adopted when the cost of the old one becomes visible to a party with the power to change it, and the cost becomes visible when somebody publishes the saturation. The publishing is the whole of the reform, and it is done by people who have nothing to gain from it.\n\nThis suggests a modest design rule, which is that every benchmark should be published with an estimate of its own expected life. A test that declares it will be retired after five years cannot be sat for eight, and the declaration costs nothing to make. The rule will not be adopted, for the reason the third paragraph gives, and stating it is still worth doing: it makes the choice visible as a choice."
  };

  BANK["vx5-a3"] = {
    id: "vx5-a3", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Why does the author say a saturated benchmark is useful to \"the group that is behind\"?",
    options: ["because a difference within the noise cannot be read as a defeat", "because it conceals the group’s weaker performance from funders", "because it allows the group to claim that the benchmark is invalid", "because it gives that group a target to aim at"],
    answer: 0,
    explanation: "Key Concept: The benefit is protection from a finding, not an opportunity.\nStep-by-Step Solution: \"a difference within the noise is not a defeat\", which mirrors the advantage given to the leading group, \"a comparison that cannot be lost\".\nExam Trap: Option 2 is the cynical reading the paragraph is careful not to invite; the usefulness is to everybody who must use the number, and it is described in neutral terms. Option 4 is the ordinary view of a benchmark and is not what saturation provides.",
    passage: "A benchmark is a strange kind of achievement. It is a test that everyone in a field agrees to take, which means it is a test whose contents are known in advance, which means that doing well on it is a skill distinct from doing well at the thing it is supposed to measure. None of this is a secret, and none of it is anybody’s fault. It is what happens when a field needs to compare work across groups that do not share a standard.\n\nThe consequence is not that benchmarks are useless. It is that a benchmark has a life cycle, and the life cycle is predictable. In the first years the test rewards the ability it was designed to detect, because the ability and the familiarity with the test are the same thing. In the middle years the test rewards familiarity with the test, because the ability is now widespread and the familiarity is not. In the late years the test is saturated: everyone scores well, the differences it reports are noise, and the field continues to report them anyway because the alternative is to agree on a new benchmark.\n\nThe interesting question is why a saturated benchmark survives, and the answer is not inertia. A saturated benchmark is useful to almost everyone who is required to use it. It is useful to the group that is ahead, because a comparison that cannot be lost is a comparison worth continuing. It is useful to the group that is behind, because a difference within the noise is not a defeat. And it is useful to the funder, because a number that moves slowly requires no decision.\n\nA new benchmark is therefore not adopted because it is better. It is adopted when the cost of the old one becomes visible to a party with the power to change it, and the cost becomes visible when somebody publishes the saturation. The publishing is the whole of the reform, and it is done by people who have nothing to gain from it.\n\nThis suggests a modest design rule, which is that every benchmark should be published with an estimate of its own expected life. A test that declares it will be retired after five years cannot be sat for eight, and the declaration costs nothing to make. The rule will not be adopted, for the reason the third paragraph gives, and stating it is still worth doing: it makes the choice visible as a choice."
  };

  BANK["vx5-a4"] = {
    id: "vx5-a4", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author’s claim that \"the publishing is the whole of the reform\" implies that:",
    options: [
      "publishing a saturation is by itself sufficient to replace the benchmark in use",
      "funders are the only parties with the authority to change what is benchmarked",
      "reform requires no institutional authority at all, only better information",
      "the obstacle to replacing a benchmark is not ignorance but the invisibility of the old one’s cost"
    ],
    answer: 3,
    explanation: "Key Concept: The reform described is the making-visible, because the paragraph before has shown that a better benchmark is not sufficient.\nStep-by-Step Solution: \"A new benchmark is therefore not adopted because it is better\", and the cost becomes visible when saturation is published.\nExam Trap: Option 1 overstates the claim into a sufficiency the author does not assert; the next paragraph says the change happens when a party with power sees the cost. Option 3 removes the power the passage insists on.",
    passage: "A benchmark is a strange kind of achievement. It is a test that everyone in a field agrees to take, which means it is a test whose contents are known in advance, which means that doing well on it is a skill distinct from doing well at the thing it is supposed to measure. None of this is a secret, and none of it is anybody’s fault. It is what happens when a field needs to compare work across groups that do not share a standard.\n\nThe consequence is not that benchmarks are useless. It is that a benchmark has a life cycle, and the life cycle is predictable. In the first years the test rewards the ability it was designed to detect, because the ability and the familiarity with the test are the same thing. In the middle years the test rewards familiarity with the test, because the ability is now widespread and the familiarity is not. In the late years the test is saturated: everyone scores well, the differences it reports are noise, and the field continues to report them anyway because the alternative is to agree on a new benchmark.\n\nThe interesting question is why a saturated benchmark survives, and the answer is not inertia. A saturated benchmark is useful to almost everyone who is required to use it. It is useful to the group that is ahead, because a comparison that cannot be lost is a comparison worth continuing. It is useful to the group that is behind, because a difference within the noise is not a defeat. And it is useful to the funder, because a number that moves slowly requires no decision.\n\nA new benchmark is therefore not adopted because it is better. It is adopted when the cost of the old one becomes visible to a party with the power to change it, and the cost becomes visible when somebody publishes the saturation. The publishing is the whole of the reform, and it is done by people who have nothing to gain from it.\n\nThis suggests a modest design rule, which is that every benchmark should be published with an estimate of its own expected life. A test that declares it will be retired after five years cannot be sat for eight, and the declaration costs nothing to make. The rule will not be adopted, for the reason the third paragraph gives, and stating it is still worth doing: it makes the choice visible as a choice."
  };

  BANK["vx5-a5"] = {
    id: "vx5-a5", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The \"modest design rule\" the author proposes is best understood as:",
    options: [
      "a proposal to abolish all benchmarks within five years of its announcement",
      "a practical measure the author expects to be adopted because it is cheap to apply",
      "a declaration whose value lies in framing retention as a decision rather than a default",
      "a rule that would make existing benchmarks more accurate over their working lifetime"
    ],
    answer: 2,
    explanation: "Key Concept: The author says the rule will not be adopted and gives the reason, so its value has to be something other than adoption.\nStep-by-Step Solution: \"The rule will not be adopted... and stating it is still worth doing: it makes the choice visible as a choice\".\nExam Trap: Option 2 contradicts the sentence that follows the proposal. Option 4 is a benefit the author never claims, and which the argument does not support, since the rule changes nothing about the test itself.",
    passage: "A benchmark is a strange kind of achievement. It is a test that everyone in a field agrees to take, which means it is a test whose contents are known in advance, which means that doing well on it is a skill distinct from doing well at the thing it is supposed to measure. None of this is a secret, and none of it is anybody’s fault. It is what happens when a field needs to compare work across groups that do not share a standard.\n\nThe consequence is not that benchmarks are useless. It is that a benchmark has a life cycle, and the life cycle is predictable. In the first years the test rewards the ability it was designed to detect, because the ability and the familiarity with the test are the same thing. In the middle years the test rewards familiarity with the test, because the ability is now widespread and the familiarity is not. In the late years the test is saturated: everyone scores well, the differences it reports are noise, and the field continues to report them anyway because the alternative is to agree on a new benchmark.\n\nThe interesting question is why a saturated benchmark survives, and the answer is not inertia. A saturated benchmark is useful to almost everyone who is required to use it. It is useful to the group that is ahead, because a comparison that cannot be lost is a comparison worth continuing. It is useful to the group that is behind, because a difference within the noise is not a defeat. And it is useful to the funder, because a number that moves slowly requires no decision.\n\nA new benchmark is therefore not adopted because it is better. It is adopted when the cost of the old one becomes visible to a party with the power to change it, and the cost becomes visible when somebody publishes the saturation. The publishing is the whole of the reform, and it is done by people who have nothing to gain from it.\n\nThis suggests a modest design rule, which is that every benchmark should be published with an estimate of its own expected life. A test that declares it will be retired after five years cannot be sat for eight, and the declaration costs nothing to make. The rule will not be adopted, for the reason the third paragraph gives, and stating it is still worth doing: it makes the choice visible as a choice."
  };

  BANK["vx5-a6"] = {
    id: "vx5-a6", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which of the following best describes the structure of the passage as a whole?",
    options: [
      "a history of benchmarking as a practice, followed by a prediction about its likely future",
      "a comparison of well designed and badly designed benchmarks, with an example of each kind",
      "a defence of benchmarks, followed by a concession that they are imperfect",
      "a description of what a benchmark is, a life cycle, why the late stage persists, and a small proposal"
    ],
    answer: 3,
    explanation: "Key Concept: The passage is diagnostic and then deliberately self-limiting.\nStep-by-Step Solution: paragraph one defines, two gives the cycle, three explains persistence, four explains adoption, five makes a proposal and predicts its rejection.\nExam Trap: Option 3 is tempting because the passage opens by denying that benchmarks are useless, which sounds like a defence. It is a rider, not the argument. Option 1 misreads the stages of a benchmark’s life as a history of benchmarking.",
    passage: "A benchmark is a strange kind of achievement. It is a test that everyone in a field agrees to take, which means it is a test whose contents are known in advance, which means that doing well on it is a skill distinct from doing well at the thing it is supposed to measure. None of this is a secret, and none of it is anybody’s fault. It is what happens when a field needs to compare work across groups that do not share a standard.\n\nThe consequence is not that benchmarks are useless. It is that a benchmark has a life cycle, and the life cycle is predictable. In the first years the test rewards the ability it was designed to detect, because the ability and the familiarity with the test are the same thing. In the middle years the test rewards familiarity with the test, because the ability is now widespread and the familiarity is not. In the late years the test is saturated: everyone scores well, the differences it reports are noise, and the field continues to report them anyway because the alternative is to agree on a new benchmark.\n\nThe interesting question is why a saturated benchmark survives, and the answer is not inertia. A saturated benchmark is useful to almost everyone who is required to use it. It is useful to the group that is ahead, because a comparison that cannot be lost is a comparison worth continuing. It is useful to the group that is behind, because a difference within the noise is not a defeat. And it is useful to the funder, because a number that moves slowly requires no decision.\n\nA new benchmark is therefore not adopted because it is better. It is adopted when the cost of the old one becomes visible to a party with the power to change it, and the cost becomes visible when somebody publishes the saturation. The publishing is the whole of the reform, and it is done by people who have nothing to gain from it.\n\nThis suggests a modest design rule, which is that every benchmark should be published with an estimate of its own expected life. A test that declares it will be retired after five years cannot be sat for eight, and the declaration costs nothing to make. The rule will not be adopted, for the reason the third paragraph gives, and stating it is still worth doing: it makes the choice visible as a choice."
  };

  BANK["vx5-b1"] = {
    id: "vx5-b1", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author’s central claim is that:",
    options: [
      "digitisation has made archives less accurate as records than paper archives were",
      "archivists are unable to agree among themselves on what a retention policy should be",
      "institutions should destroy most of their records rather than keeping them all",
      "retrieval, not storage, is what memory consists in, and retrieval depends on what was discarded"
    ],
    answer: 3,
    explanation: "Key Concept: The opening three sentences define memory against storage and locate the mechanism in discarding.\nStep-by-Step Solution: \"Memory is the capacity to retrieve the right thing, which requires that most things have been allowed to go\".\nExam Trap: Option 3 is a recommendation the passage explicitly disclaims: \"None of this recommends destruction for its own sake\". Option 1 substitutes a medium for the argument, which is about volume rather than paper.",
    passage: "An archive that keeps everything is not a memory, and the confusion between the two is the characteristic error of institutions that have recently digitised. Memory is not storage. Memory is the capacity to retrieve the right thing, which requires that most things have been allowed to go, and the discarding is not a limitation of the mechanism but the mechanism itself.\n\nThis is easiest to see in what happens when nothing is discarded. An institution with a complete record of every meeting finds that it cannot answer questions about its own past, because the answer requires knowing which of forty thousand documents is the one that settled the matter, and nothing in the archive records precedence. A smaller archive with a narrower remit answers faster, not because it holds less but because what it holds has been chosen.\n\nThe usual reply is that choosing is dangerous, because the chooser may be wrong, and that keeping everything delegates the choice to the future. The reply has force and it misdescribes what happens. Storing everything does not avoid a choice; it postpones it, and postponing it transfers the choice to whoever next uses the archive, who has less context than the person who made the record and no reason to know that a choice was made.\n\nThe practical consequence is that an archive needs a policy about what it is for, and the policy must be written down where the person filing can see it. An archive whose policy is to keep everything has a policy; it is simply one that has been left implicit, which means the choice is made by whoever is filing at the moment, one document at a time, without knowing that a choice is being made.\n\nNone of this recommends destruction for its own sake. It recommends that the decision to keep a document be a decision, with a reason attached, rather than a default that feels like caution. The cost of the default is not storage. It is the slow disappearance of the ability to find anything, in an institution that believes it has kept everything and therefore believes it has lost nothing."
  };

  BANK["vx5-b2"] = {
    id: "vx5-b2", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The example of the institution that cannot answer questions about its own past is used to show that:",
    options: [
      "meetings should be minuted more carefully than they are in most institutions",
      "large archives are more expensive to maintain than small ones are to build",
      "a complete archive fails not by holding too little but by recording nothing about precedence",
      "institutions ask the wrong questions of the archives that they keep"
    ],
    answer: 2,
    explanation: "Key Concept: The failure described is a failure of findability caused by the absence of a record of what mattered.\nStep-by-Step Solution: \"the answer requires knowing which of forty thousand documents is the one that settled the matter, and nothing in the archive records precedence\".\nExam Trap: Option 1 is a plausible remedy that the passage never proposes; the problem is not the quality of individual records but the absence of any ranking among them.",
    passage: "An archive that keeps everything is not a memory, and the confusion between the two is the characteristic error of institutions that have recently digitised. Memory is not storage. Memory is the capacity to retrieve the right thing, which requires that most things have been allowed to go, and the discarding is not a limitation of the mechanism but the mechanism itself.\n\nThis is easiest to see in what happens when nothing is discarded. An institution with a complete record of every meeting finds that it cannot answer questions about its own past, because the answer requires knowing which of forty thousand documents is the one that settled the matter, and nothing in the archive records precedence. A smaller archive with a narrower remit answers faster, not because it holds less but because what it holds has been chosen.\n\nThe usual reply is that choosing is dangerous, because the chooser may be wrong, and that keeping everything delegates the choice to the future. The reply has force and it misdescribes what happens. Storing everything does not avoid a choice; it postpones it, and postponing it transfers the choice to whoever next uses the archive, who has less context than the person who made the record and no reason to know that a choice was made.\n\nThe practical consequence is that an archive needs a policy about what it is for, and the policy must be written down where the person filing can see it. An archive whose policy is to keep everything has a policy; it is simply one that has been left implicit, which means the choice is made by whoever is filing at the moment, one document at a time, without knowing that a choice is being made.\n\nNone of this recommends destruction for its own sake. It recommends that the decision to keep a document be a decision, with a reason attached, rather than a default that feels like caution. The cost of the default is not storage. It is the slow disappearance of the ability to find anything, in an institution that believes it has kept everything and therefore believes it has lost nothing."
  };

  BANK["vx5-b3"] = {
    id: "vx5-b3", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The reply that \"keeping everything delegates the choice to the future\" is said to \"misdescribe what happens\" because:",
    options: [
      "delegation is impossible in an institution that has never written a retention policy",
      "the choice is in fact made by the person who built the archive, not by the future",
      "the future is unlikely to consult the archive at all, so the choice never reaches it",
      "postponing the choice transfers it to a later user with less context and no awareness of it"
    ],
    answer: 3,
    explanation: "Key Concept: The misdescription is that postponement is not a neutral act; it relocates the decision to a worse-informed party.\nStep-by-Step Solution: \"it postpones it, and postponing it transfers the choice to whoever next uses the archive, who has less context than the person who made the record and no reason to know that a choice was made\".\nExam Trap: Option 2 is close and wrong in its timing: the choice is made by whoever is filing, which the next paragraph says explicitly, not by whoever built the archive.",
    passage: "An archive that keeps everything is not a memory, and the confusion between the two is the characteristic error of institutions that have recently digitised. Memory is not storage. Memory is the capacity to retrieve the right thing, which requires that most things have been allowed to go, and the discarding is not a limitation of the mechanism but the mechanism itself.\n\nThis is easiest to see in what happens when nothing is discarded. An institution with a complete record of every meeting finds that it cannot answer questions about its own past, because the answer requires knowing which of forty thousand documents is the one that settled the matter, and nothing in the archive records precedence. A smaller archive with a narrower remit answers faster, not because it holds less but because what it holds has been chosen.\n\nThe usual reply is that choosing is dangerous, because the chooser may be wrong, and that keeping everything delegates the choice to the future. The reply has force and it misdescribes what happens. Storing everything does not avoid a choice; it postpones it, and postponing it transfers the choice to whoever next uses the archive, who has less context than the person who made the record and no reason to know that a choice was made.\n\nThe practical consequence is that an archive needs a policy about what it is for, and the policy must be written down where the person filing can see it. An archive whose policy is to keep everything has a policy; it is simply one that has been left implicit, which means the choice is made by whoever is filing at the moment, one document at a time, without knowing that a choice is being made.\n\nNone of this recommends destruction for its own sake. It recommends that the decision to keep a document be a decision, with a reason attached, rather than a default that feels like caution. The cost of the default is not storage. It is the slow disappearance of the ability to find anything, in an institution that believes it has kept everything and therefore believes it has lost nothing."
  };

  BANK["vx5-b4"] = {
    id: "vx5-b4", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "It can be inferred that the author would regard an archive whose policy is never written down as:",
    options: [
      "having a policy, made implicitly by whoever files each document, without their knowing it",
      "safer than a written policy, since it preserves flexibility for the archive as it grows",
      "unusual, since most archives publish the retention rules they apply to their holdings",
      "having no policy at all, since nothing has been decided in writing about retention"
    ],
    answer: 0,
    explanation: "Key Concept: The passage refuses the \"no policy\" description and replaces it with an implicit one.\nStep-by-Step Solution: \"An archive whose policy is to keep everything has a policy; it is simply one that has been left implicit... the choice is made by whoever is filing at the moment\".\nExam Trap: Option 4 is the natural reading and is the one the paragraph exists to correct. The whole force of the argument is that there is no neutral option.",
    passage: "An archive that keeps everything is not a memory, and the confusion between the two is the characteristic error of institutions that have recently digitised. Memory is not storage. Memory is the capacity to retrieve the right thing, which requires that most things have been allowed to go, and the discarding is not a limitation of the mechanism but the mechanism itself.\n\nThis is easiest to see in what happens when nothing is discarded. An institution with a complete record of every meeting finds that it cannot answer questions about its own past, because the answer requires knowing which of forty thousand documents is the one that settled the matter, and nothing in the archive records precedence. A smaller archive with a narrower remit answers faster, not because it holds less but because what it holds has been chosen.\n\nThe usual reply is that choosing is dangerous, because the chooser may be wrong, and that keeping everything delegates the choice to the future. The reply has force and it misdescribes what happens. Storing everything does not avoid a choice; it postpones it, and postponing it transfers the choice to whoever next uses the archive, who has less context than the person who made the record and no reason to know that a choice was made.\n\nThe practical consequence is that an archive needs a policy about what it is for, and the policy must be written down where the person filing can see it. An archive whose policy is to keep everything has a policy; it is simply one that has been left implicit, which means the choice is made by whoever is filing at the moment, one document at a time, without knowing that a choice is being made.\n\nNone of this recommends destruction for its own sake. It recommends that the decision to keep a document be a decision, with a reason attached, rather than a default that feels like caution. The cost of the default is not storage. It is the slow disappearance of the ability to find anything, in an institution that believes it has kept everything and therefore believes it has lost nothing."
  };

  BANK["vx5-b5"] = {
    id: "vx5-b5", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The final sentence claims that the cost of the default is \"the slow disappearance of the ability to find anything\". The paradox it relies on is that:",
    options: [
      "storage costs rise faster than retrieval costs as an institution’s holdings grow",
      "an institution that keeps everything believes it has lost nothing, and is right about storage while wrong about retrieval",
      "institutions that destroy records deliberately find them again more easily than those that do not",
      "the ability to find things depends on the number of documents rather than on how they were selected"
    ],
    answer: 1,
    explanation: "Key Concept: The institution’s belief is true of one thing and false of another, and the sentence names both.\nStep-by-Step Solution: \"believes it has kept everything and therefore believes it has lost nothing\" — the loss is of retrieval, which is not measured by what is held.\nExam Trap: Option 4 states the mechanism backwards. The passage says retrieval depends on selection, not on volume, which is why more documents make finding harder.",
    passage: "An archive that keeps everything is not a memory, and the confusion between the two is the characteristic error of institutions that have recently digitised. Memory is not storage. Memory is the capacity to retrieve the right thing, which requires that most things have been allowed to go, and the discarding is not a limitation of the mechanism but the mechanism itself.\n\nThis is easiest to see in what happens when nothing is discarded. An institution with a complete record of every meeting finds that it cannot answer questions about its own past, because the answer requires knowing which of forty thousand documents is the one that settled the matter, and nothing in the archive records precedence. A smaller archive with a narrower remit answers faster, not because it holds less but because what it holds has been chosen.\n\nThe usual reply is that choosing is dangerous, because the chooser may be wrong, and that keeping everything delegates the choice to the future. The reply has force and it misdescribes what happens. Storing everything does not avoid a choice; it postpones it, and postponing it transfers the choice to whoever next uses the archive, who has less context than the person who made the record and no reason to know that a choice was made.\n\nThe practical consequence is that an archive needs a policy about what it is for, and the policy must be written down where the person filing can see it. An archive whose policy is to keep everything has a policy; it is simply one that has been left implicit, which means the choice is made by whoever is filing at the moment, one document at a time, without knowing that a choice is being made.\n\nNone of this recommends destruction for its own sake. It recommends that the decision to keep a document be a decision, with a reason attached, rather than a default that feels like caution. The cost of the default is not storage. It is the slow disappearance of the ability to find anything, in an institution that believes it has kept everything and therefore believes it has lost nothing."
  };

  BANK["vx5-b6"] = {
    id: "vx5-b6", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which of the following would the author be most likely to accept?",
    options: [
      "A retention decision is legitimate when it carries a stated reason, whatever the reason is.",
      "Only archivists with professional training should decide what an institution keeps.",
      "Records should be kept for a fixed period and then destroyed automatically, by rule.",
      "A smaller archive is always better than a larger one, since retrieval is what matters."
    ],
    answer: 0,
    explanation: "Key Concept: The recommendation is procedural rather than substantive: a decision with a reason, not a particular rule.\nStep-by-Step Solution: \"It recommends that the decision to keep a document be a decision, with a reason attached, rather than a default that feels like caution.\"\nExam Trap: Option 3 is a policy the passage would probably welcome and which it does not recommend; it is a substantive rule, and the author’s point is that any rule must be a visible choice. Option 1 keeps the procedural form, which is what the text argues for.",
    passage: "An archive that keeps everything is not a memory, and the confusion between the two is the characteristic error of institutions that have recently digitised. Memory is not storage. Memory is the capacity to retrieve the right thing, which requires that most things have been allowed to go, and the discarding is not a limitation of the mechanism but the mechanism itself.\n\nThis is easiest to see in what happens when nothing is discarded. An institution with a complete record of every meeting finds that it cannot answer questions about its own past, because the answer requires knowing which of forty thousand documents is the one that settled the matter, and nothing in the archive records precedence. A smaller archive with a narrower remit answers faster, not because it holds less but because what it holds has been chosen.\n\nThe usual reply is that choosing is dangerous, because the chooser may be wrong, and that keeping everything delegates the choice to the future. The reply has force and it misdescribes what happens. Storing everything does not avoid a choice; it postpones it, and postponing it transfers the choice to whoever next uses the archive, who has less context than the person who made the record and no reason to know that a choice was made.\n\nThe practical consequence is that an archive needs a policy about what it is for, and the policy must be written down where the person filing can see it. An archive whose policy is to keep everything has a policy; it is simply one that has been left implicit, which means the choice is made by whoever is filing at the moment, one document at a time, without knowing that a choice is being made.\n\nNone of this recommends destruction for its own sake. It recommends that the decision to keep a document be a decision, with a reason attached, rather than a default that feels like caution. The cost of the default is not storage. It is the slow disappearance of the ability to find anything, in an institution that believes it has kept everything and therefore believes it has lost nothing."
  };

  BANK["vx5-c01"] = {
    id: "vx5-c01", topic: "Confusing Words", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Four sentences follow. In three of them the italicised word is used correctly. Identify the sentence in which it is used INCORRECTLY.\n(1) The two accounts of the event are *mutually* contradictory.\n(2) The chairman gave a *verbal* assurance that the funds would be released.\n(3) Her *verbal* skills are much stronger than her written ones.\n(4) The agreement was never *verbalised*, which is why the auditors missed it.",
    options: ["Sentence 1", "Sentence 2", "Sentence 3", "Sentence 4"],
    answer: 3,
    explanation: "Key Concept: Verbal means in words, spoken or written, and is often used loosely for spoken. Verbalise means to put into words, and an agreement that was made orally was not verbalised — it was spoken, which is not the same act.\nStep-by-Step Solution: sentence 4 uses the word as though it meant committed to speech. Sentences 1 to 3 are standard, and sentence 3 correctly uses verbal for linguistic rather than spoken.\nExam Trap: Sentence 2 is the item candidates strike, because verbal assurance is often criticised as imprecise for oral assurance. It remains standard usage, and the block expects the candidate to know that and move on.",
  };

  BANK["vx5-c02"] = {
    id: "vx5-c02", topic: "Confusing Words", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the pair that best completes the sentence.\nThe findings were ____ but not ____: the study was sound and nobody doubted it, yet the same result could not be produced a second time.",
    options: ["valid / reliable", "reliable / valid", "robust / applicable", "applicable / robust"],
    answer: 0,
    explanation: "Key Concept: a study is valid when it measures what it claims to measure, and reliable when a repetition gives the same result.\nStep-by-Step Solution: 'nobody doubted it' removes any objection to validity, so the first gap is valid. The second clause reports that the result could not be produced a second time, which is a failure of reliability, so the second gap is reliable.\nExam Trap: 'reliable / valid' puts the pair the wrong way round and reads the colon backwards, treating the doubt-free first clause as a claim about consistency. 'robust / applicable' and 'applicable / robust' name properties the sentence never discusses, so they can be struck without weighing the two definitions.",
  };

  BANK["vx5-c03"] = {
    id: "vx5-c03", topic: "Confusing Words", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which sentence uses the italicised word INCORRECTLY?",
    options: ["The wine is a good *complement* to the meal.", "The new staff *complement* the existing team rather than duplicating it.", "The two proposals are *complementary*, and neither would work alone.", "The professor was asked to *complement* the student on her dissertation."],
    answer: 3,
    explanation: "Key Concept: Complement means to complete or go well with; compliment means to praise. To compliment a student is to praise her.\nStep-by-Step Solution: sentence 2 needs compliment, since praise is what a professor offers a dissertation. The other three use complement correctly for completing.\nExam Trap: Sentence 1 and sentence 4 both use complement in its abstract sense, which makes the set look uniform and pushes the candidate towards the rarer verb in sentence 2, which is in fact the error.",
  };

  BANK["vx5-c04"] = {
    id: "vx5-c04", topic: "Confusing Words", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the word that best completes the sentence.\nThe two inspectors wrote ____ reports of the same visit, one describing a routine inspection and the other a crisis narrowly averted.",
    options: ["disparate", "discreet", "disinterested", "divisive"],
    answer: 0,
    explanation: "Key Concept: An equivocal statement is deliberately open to two readings, so that the speaker can claim either later; ambiguous describes a text that can be read two ways without anyone intending it.\nStep-by-Step Solution: the minister chose a formula that \"neither confirmed nor ruled out\", which is avoidance by design, so the word must carry intention — equivocal.\nExam Trap: Ambiguous is defensible of the sentence itself; equivocal is required of the minister, because the colon charges him with having arranged the double reading.",
  };

  BANK["vx5-c05"] = {
    id: "vx5-c05", topic: "Confusing Words", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "In which sentence is the italicised word used INCORRECTLY?\n1. The *continual* interruptions made the hearing impossible to conduct.\n2. The *continuous* rainfall over three days flooded the lower fields.\n3. The *continuous* humming of the pump could be heard from the road.\n4. The *continuous* objections from residents were dealt with one by one.",
    options: ["Sentence 4", "Sentence 1", "Sentence 2", "Sentence 3"],
    answer: 0,
    explanation: "Key Concept: Continuous means unbroken in time; continual means recurring with gaps between the instances.\nStep-by-Step Solution: objections that were \"dealt with one by one\" came in separate instalments, which is continual, not continuous.\nExam Trap: Sentence 1 is the item candidates strike, because an irritating noise feels continuous; \"interruptions\" are by definition discontinuous, and continual is correct there.",
  };

  BANK["vx5-p01"] = {
    id: "vx5-p01", topic: "Phrasal Verbs", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the most appropriate phrase.\nThe board was asked to ____ the decision until the new auditor had reported.",
    options: ["hold forth", "hold over", "hold out", "hold down"],
    answer: 1,
    explanation: "Key Concept: To hold over a decision is to defer it. Hold out is to resist or to offer; hold down is to keep a job or suppress; hold forth is to talk at length.\nStep-by-Step Solution: \"until the new auditor had reported\" gives the deferral, so the phrase must mean postpone.\nExam Trap: Hold out is the answer of a candidate who reads the board as resisting pressure to decide. The sentence gives no pressure and a clear future event, which is the shape of deferral.",
  };

  BANK["vx5-p02"] = {
    id: "vx5-p02", topic: "Phrasal Verbs", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the most appropriate phrase.\nThe inquiry was set up to ____ the circumstances in which the records had been destroyed.",
    options: ["look into", "look after", "look over", "look up"],
    answer: 0,
    explanation: "Key Concept: To look into something is to investigate it. Look after is to care for; look over is to examine briefly; look up is to search for a fact.\nStep-by-Step Solution: an inquiry is constituted to investigate, and its object is circumstances, which only look into takes in that sense.\nExam Trap: Look over also means examine, and the difference is depth. The object decides: one looks over a document and looks into circumstances.",
  };

  BANK["vx5-p03"] = {
    id: "vx5-p03", topic: "Phrasal Verbs", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the most appropriate phrase.\nThe ministry tried to ____ the criticism by releasing the report on a Friday afternoon.",
    options: ["play along", "play down", "play up", "play out"],
    answer: 1,
    explanation: "Key Concept: To play down something is to make it seem less important. Play up is to emphasise or to malfunction; play out is to unfold; play along is to cooperate with a pretence.\nStep-by-Step Solution: releasing a report when nobody is watching is a way of reducing its prominence, which is the meaning of play down.\nExam Trap: Play along is tempting because the ministry is behaving strategically, and it requires another party to cooperate with. The sentence has no second party.",
  };

  BANK["vx5-p04"] = {
    id: "vx5-p04", topic: "Phrasal Verbs", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the most appropriate phrase.\nThe two departments were asked to ____ a joint protocol before the inspection.",
    options: ["draw in", "draw off", "draw up", "draw on"],
    answer: 2,
    explanation: "Key Concept: To draw up a document is to compose it. Draw on is to use as a resource; draw in is to involve; draw off is to remove liquid.\nStep-by-Step Solution: the object is a protocol, which is a document to be composed, so draw up is the only phrase that fits.\nExam Trap: Draw on is the nearest rival and reads well after \"asked to\". It requires an existing resource, and a protocol that does not yet exist cannot be drawn on.",
  };

  BANK["vx5-i01"] = {
    id: "vx5-i01", topic: "Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the most appropriate phrase.\nThe regulator’s warning was ____: the practice it described had been legal for fifteen years and was about to be prohibited.",
    options: ["a blessing in disguise", "beside the point", "a shot across the bows", "water under the bridge"],
    answer: 2,
    explanation: "Key Concept: A shot across the bows is a warning that something will follow. A regulator warning about a practice that is about to be prohibited is warning of the prohibition.\nStep-by-Step Solution: \"was about to be prohibited\" supplies the future action that makes the warning a warning rather than a comment.\nExam Trap: Beside the point is chosen by readers who take the fifteen years of legality as making the warning irrelevant. The clause that follows is precisely what makes it relevant.",
  };

  BANK["vx5-i02"] = {
    id: "vx5-i02", topic: "Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the most appropriate phrase.\nThe two regulators had been ____ for years, and the memorandum they signed was the first document either had put its name to since the dispute began.",
    options: ["in the same boat", "at sixes and sevens", "at daggers drawn", "on an even keel"],
    answer: 2,
    explanation: "Key Concept: At daggers drawn describes two parties in open, settled hostility.\nStep-by-Step Solution: that a joint document is the first in years measures a standing quarrel, which is what the idiom must name.\nExam Trap: In the same boat describes a shared predicament, the opposite of two parties who cannot agree.",
  };

  BANK["vx5-i03"] = {
    id: "vx5-i03",
    topic: "Idioms",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The committee’s report was a ______: it was asked to examine whether the arrangement should be replaced, and it recommended in a single paragraph that the arrangement continue, citing the department’s own evidence for it.",
    options: [
      "a rubber stamp on the arrangement, confirming what the department wanted confirmed",
      "a whitewash of the department, clearing it of the allegations made against it",
      "a straw man of the alternative, setting up an argument nobody had made",
      "a U-turn by the committee, reversing the position it had taken a year earlier"
    ],
    answer: 0,
    explanation: "Key Concept: The colon supplies the pattern — asked to consider replacing the arrangement, it recommended keeping it on the department’s own evidence — which describes an endorsement, not an inquiry.\nStep-by-Step Solution: A rubber stamp is an approval given without real examination, which is what a single paragraph citing the requester’s evidence amounts to.\nExam Trap: “A whitewash” is the strongest distractor and the nearest idiom — but a whitewash clears someone of an allegation, and no allegation is being examined here."
  };

  BANK["vx5-i04"] = {
    id: "vx5-i04", topic: "Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the most appropriate phrase.\nThe tribunal’s finding was ____: the practice it condemned had been lawful and universally followed for fifteen years.",
    options: ["a shot across the bows", "a blessing in disguise", "water under the bridge", "a straw in the wind"],
    answer: 0,
    explanation: "Key Concept: A shot across the bows is a warning that stops short of direct action, intended to make the other party change course.\nStep-by-Step Solution: a finding against a fifteen-year practice that nobody had questioned is a signal about future conduct rather than a penalty for past conduct, which is what the idiom names.\nExam Trap: A straw in the wind is a small sign of a coming change; it fits the situation but not the finding, which is the warning itself rather than the indication of one.",
  };

  BANK["vx5-g01"] = {
    id: "vx5-g01", topic: "Grammar", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the option that corrects the error.\nHardly had the announcement been made than the shares began to fall.",
    options: ["then the shares began to fall", "that the shares began to fall", "than the shares began to fall", "when the shares began to fall"],
    answer: 3,
    explanation: "Key Concept: Hardly is followed by when, not than. The reverse pairing, no sooner … than, is correct, and the two are the commonest source of error in this construction.\nStep-by-Step Solution: the adverbial here is hardly, so the conjunction is when. The inversion \"had the announcement been made\" is already correct.\nExam Trap: This sentence is designed to catch the candidate who has learned \"no sooner ... than\" and applies it to every inverted comparative. The pair matters, not the inversion.",
  };

  BANK["vx5-g02"] = {
    id: "vx5-g02", topic: "Grammar", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Identify the grammatically correct sentence.",
    options: ["Neither of the two proposals has costed.", "Neither of the two proposals have been costed.", "Neither of the two proposals has been costed.", "Neither of the two proposals have costed."],
    answer: 2,
    explanation: "Key Concept: Neither of takes a singular verb, because neither is the subject and is singular. Costed is a transitive verb and cannot be used without an object.\nStep-by-Step Solution: option 3 has the singular verb, and the passive \"has been costed\" supplies the missing agent. Options 4 and 4 use costed intransitively.\nExam Trap: Options 4 and 4 are traps for candidates who correct the agreement and then overlook the voice. A passive verb with no object is the error, and it appears in both numbers so that agreement alone cannot solve the item.",
  };

  BANK["vx5-g03"] = {
    id: "vx5-g03", topic: "Grammar", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the best version of the underlined part.\nThe scheme was intended to help *those who the officials had identified as the most vulnerable, but many of whom were never contacted*.",
    options: ["those who the officials had identified as the most vulnerable, many of whom were never contacted", "those whom the officials identified as most vulnerable, but many of who were never contacted", "those who the officials had identified as the most vulnerable, but many of whom were never contacted", "those whom the officials had identified as the most vulnerable, but many of whom were never contacted"],
    answer: 3,
    explanation: "Key Concept: The pronoun is the object of identified, so it is whom, not who. The conjunction but is doing no work between two clauses that are not in contrast, and its removal is a second correction the best option makes.\nStep-by-Step Solution: option 4 fixes the case and drops the redundant but. Option 1 fixes the conjunction and not the case; option 2 fixes the case and then breaks the second pronoun.\nExam Trap: Option 1 sounds better than the original and is still wrong, which is how the item separates a candidate who reads for fluency from one who checks each error.",
  };

  BANK["vx5-g04"] = {
    id: "vx5-g04", topic: "Grammar", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Identify the sentence that is grammatically correct.",
    options: ["The results of the survey, published last month, suggest that demand is falling.", "The results of the survey, published last month, suggest that demand are falling.", "The result of the survey, published last month, suggest that demand is falling.", "The results of the survey, published last month, suggests that demand is falling."],
    answer: 0,
    explanation: "Key Concept: The subject is results, which is plural, and the intervening participial phrase does not change it. Demand is singular, so its verb is is.\nStep-by-Step Solution: only option 1 has both verbs right. Option 3 changes the subject to the singular result and keeps the plural verb, which is the same error reversed.\nExam Trap: Option 3 is the trap for candidates who spot the agreement problem and repair it in the wrong place. Two agreements are being tested in one sentence, and correcting one of them produces a sentence that is still wrong.",
  };

  BANK["vx5-f01"] = {
    id: "vx5-f01", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the pair of words that best fills the two gaps.\nThe findings are ____ in the narrow sense and ____ in the wide one: what holds for manufacturing does not necessarily hold for services.",
    options: ["robust / generalisable", "reliable / plausible", "robust / applicable", "applicable / robust"],
    answer: 0,
    explanation: "Key Concept: The colon gives the domain contrast, so the pair must separate holding within a domain from holding beyond it.\nStep-by-Step Solution: findings that hold for manufacturing are robust there, and they are not generalisable to services. The two gaps are the inside and the outside of the same question.\nExam Trap: Option 4 reverses the pair, which would say the findings apply narrowly and hold up widely. Option 3 uses applicable, which belongs to the wide gap and is placed in the narrow one.",
  };

  BANK["vx5-f02"] = {
    id: "vx5-f02", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the pair of words that best fills the two gaps.\nHer account was ____ without being ____: every fact she gave was correct, and the impression the account left was false.",
    options: ["accurate / complete", "truthful / misleading", "detailed / accurate", "selective / partial"],
    answer: 1,
    explanation: "Key Concept: The colon gives the structure of the paradox, which is that correct facts produced a false impression, so the pair must separate truth from effect.\nStep-by-Step Solution: an account whose facts are correct is truthful, and one whose impression is false is misleading, and the two can hold together.\nExam Trap: Option 2 requires \"selective\" for the first gap, which the sentence rules out by saying every fact was given. Option 1 offers a real distinction and the wrong one: the sentence is about truth and impression, not about truth and completeness.",
  };

  BANK["vx5-f03"] = {
    id: "vx5-f03", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the pair of words that best fills the two gaps.\nThe committee’s terms were ____ enough to permit the enquiry and ____ enough to exclude the ministry, which is a narrower gap than it sounds.",
    options: ["broad / narrow", "vague / precise", "wide / specific", "general / particular"],
    answer: 0,
    explanation: "Key Concept: The sentence reports a narrow band that admits one thing and excludes another close to it, so the pair must describe a range rather than a level of clarity.\nStep-by-Step Solution: terms broad enough to allow the enquiry and narrow enough to keep out the ministry describe the width of a remit, and the last clause says the difference between the two is smaller than it appears.\nExam Trap: Options 2, 3 and 4 all describe precision rather than extent. A vague term does not exclude anything reliably, which is the opposite of what the sentence reports.",
  };

  BANK["vx5-f04"] = {
    id: "vx5-f04", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the pair of words that best fills the two gaps.\nThe proposal was ____ rather than ____: it asked for a change of practice and left the governing statute untouched.",
    options: ["substantive / procedural", "moderate / radical", "radical / moderate", "procedural / substantive"],
    answer: 3,
    explanation: "Key Concept: The colon defines the pair by naming what was changed and what was not, so the gaps must be ordered to match: practice first, statute second.\nStep-by-Step Solution: practice is procedure and the governing statute is substance, so the proposal is procedural rather than substantive.\nExam Trap: Option 1 inverts the pair, which is the whole difficulty of the item: a candidate who knows both words still has to map them onto the two halves of the sentence in the right order.",
  };

  BANK["vx5-pc1"] = {
    id: "vx5-pc1", topic: "Paragraph Cloze", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the sentence that best fills the gap in the paragraph.\n\nEvery organisation has a story about the decision that nearly went the other way, and the story is told more often than the decision itself. The story does work: it teaches newcomers what the organisation values, and it does so without requiring anyone to state a rule. __________. A rule that is taught by anecdote is a rule that can be varied by anecdote, and the variation is invisible while the stories are told by the people who were there.",
    options: [
      "Newcomers prefer stories to written guidance, according to surveys of induction programmes.",
      "Anecdotes are therefore an unreliable source of institutional history and should be checked.",
      "The cost is that the rule it teaches has no text, and a rule with no text is settled by whoever is telling the story.",
      "Most organisations have more stories than rules, and the stories are more often repeated."
    ],
    answer: 2,
    explanation: "Key Concept: The paragraph grants the story its function and then names a cost, and the sentence after the gap elaborates that cost. The gap must therefore state the cost.\nStep-by-Step Solution: option 3 supplies the cost, which is the absence of a text, and the following sentence explains what follows from the absence.\nExam Trap: Option 2 is a general judgement about anecdotes and is too broad: the paragraph is not saying stories are unreliable history but that they make rules revisable by narration. Option 4 is a remark about quantity that the argument does not use.",
  };

  BANK["vx5-pc2"] = {
    id: "vx5-pc2", topic: "Paragraph Cloze", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the sentence that best fills the gap in the paragraph.\n\nJournalists are often criticised for reporting what is new rather than what is important, and the criticism is unfair to the extent that it treats the two as alternatives. News is not a claim about importance. It is a claim about change, and a thing that has not changed is not news however important it is. __________. The consequence is a systematic bias in what gets covered, and the bias is in the definition rather than in the reporter.",
    options: [
      "Importance is a matter of judgement and news is a matter of verifiable fact.",
      "Readers say they want more coverage of long-term issues than they currently receive.",
      "Editors decide what counts as change, and their decisions are influenced by commercial pressure.",
      "A slow deterioration that is never quite a change will never be reported, however large it becomes."
    ],
    answer: 3,
    explanation: "Key Concept: The gap sits between the definition of news as change and a conclusion about systematic bias. The missing sentence must be the instance that makes the bias systematic.\nStep-by-Step Solution: a deterioration that never crosses the threshold of change is exactly what the definition excludes, and the final sentence calls that exclusion a bias in the definition.\nExam Trap: Option 3 locates the bias in editors, which the final sentence explicitly contradicts: \"the bias is in the definition rather than in the reporter\". Option 1 restates the distinction the paragraph is dismantling.",
  };

  BANK["vx5-mx1"] = {
    id: "vx5-mx1", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Four numbered gaps appear in the paragraph. Choose the option whose four words fill the gaps in order.\n\nThe review was (1) ____ in scope and (2) ____ in judgement, which made it useless to everyone. Ministers wanted a verdict and were given a survey; officials wanted guidance and were given a (3) ____ of practice. The only party satisfied by the document was the one that had (4) ____ it in the first place.",
    options: ["enormous / cautious / catalogue / commissioned", "narrow / cautious / catalogue / commissioned", "enormous / decisive / verdict / opposed", "narrow / decisive / catalogue / commissioned"],
    answer: 0,
    explanation: "Key Concept: The paragraph needs scope that is too wide and judgement that is too weak, because ministers wanted a verdict and officials wanted guidance and neither got what it wanted. Gap 3 needs the noun for what officials were given instead of guidance, and gap 4 the verb for the party that asked for the review.\nStep-by-Step Solution: a survey given where a verdict was wanted and a catalogue given where guidance was wanted both require wide scope and non-committal judgement, so enormous and cautious. A catalogue of practice is what a survey of practice amounts to, and the party satisfied is the one that commissioned the document.\nExam Trap: Option 4 is the near-miss and fails twice. Narrow scope could not produce a survey of anything, and decisive judgement would have satisfied the ministers, so the document would not have been useless to everyone. Two of the four words are enough to rule it out, which is the point of the format.",
  };

  BANK["vx5-q01"] = {
    id: "vx5-q01", topic: "Paragraph Completion", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Complete the paragraph by choosing the sentence that best follows.\nThe agency published its model alongside its forecast, which critics had demanded for years. Within a month two economists had shown that one of the assumptions was wrong in a way that changed the result substantially. The agency revised the assumption and published again, and the criticism did not diminish. __________",
    options: [
      "The agency has since published three further revisions of the model, each correcting an assumption the critics had identified",
      "The model was too complex for most readers of the forecast to follow, so the publication changed nothing in practice",
      "What the critics wanted was not a model to inspect but a forecast to trust, and inspection had made the forecast less trustworthy without making it better.",
      "Economists disagree about most assumptions of this kind, and the disagreement is not one that publication can settle"
    ],
    answer: 2,
    explanation: "Key Concept: The paragraph reports that transparency produced more criticism rather than less, and the completion must explain why.\nStep-by-Step Solution: the revision addressed the specific error and the criticism continued, so the criticism cannot have been about the error; option 3 supplies the alternative object of the demand.\nExam Trap: Option 1 continues the narrative and supplies no explanation. Option 2 is a plausible obstacle to transparency and does not account for criticism increasing after a correction was made.",
  };

  BANK["vx5-q02"] = {
    id: "vx5-q02", topic: "Paragraph Completion", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Complete the paragraph by choosing the sentence that best fills the gap in the middle.\nThe inquiry was asked to establish what happened, and it did so with unusual care: the chronology is complete to the hour and every document is accounted for. __________. The report is therefore a success at the task it was given and a failure at the task everyone wanted, and the gap between the two is the reason it was given the first.",
    options: ["Several of the documents it relied on were disputed at the time.", "The inquiry heard from sixty witnesses over eight months.", "The report runs to four hundred pages and costs forty pounds.", "It was not asked to say whether anyone was at fault, and it does not."],
    answer: 3,
    explanation: "Key Concept: The gap must supply the contrast that the final sentence turns on: success at the given task, failure at the wanted one.\nStep-by-Step Solution: the given task was to establish what happened; the wanted task was to allocate fault. Option 4 supplies exactly that, and in the negative form the final sentence needs.\nExam Trap: Option 1 is about the reliability of evidence and would undermine the report rather than complete the contrast. Option 3 and option 2 are details of scale that the argument does not use.",
  };

  BANK["vx5-q03"] = {
    id: "vx5-q03", topic: "Paragraph Summary", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which option best summarises the paragraph?\nAppeals against planning decisions are usually defended as a check on arbitrary power, and as a check they are expensive and rarely successful. Their real function is different and easier to defend. An appeal forces the decision-maker to write down the reasons for a decision before it is challenged, and the writing is where most of the value lies, since a reason that has been written down is a reason that can be checked by the person who will lose. The check is therefore not the appeal but the anticipation of it.",
    options: [
      "Most planning appeals fail, which shows that the original decisions were sound in fact and were rightly made",
      "Planning appeals are too expensive, and too rarely successful, to be justified as a check on power.",
      "The value of an appeal lies less in the cases it overturns than in the reasons a decision must be written down in advance.",
      "Planning decisions should be made by an independent body rather than by the planning authority that made them."
    ],
    answer: 2,
    explanation: "Key Concept: The paragraph relocates the value from the outcome of appeals to their effect on the reasons given beforehand.\nStep-by-Step Solution: \"the writing is where most of the value lies\" and \"the check is therefore not the appeal but the anticipation of it\" state the relocation.\nExam Trap: Option 1 uses the low success rate to draw the opposite conclusion, and the paragraph uses it as a reason to look elsewhere for the function.",
  };

  BANK["vx5-q04"] = {
    id: "vx5-q04", topic: "Paragraph Summary", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which option best summarises the paragraph?\nThe case for randomised trials in policy is that they are the only method that can establish what caused what. The case is sound and it is narrower than its advocates claim. A trial establishes the effect of an intervention in the population that received it, under the conditions in which it was delivered, and the conditions are usually the interesting part. A programme that worked because a particular official drove it will be reported as having worked, and the report will be accurate and useless to anyone who does not have that official.",
    options: [
      "Randomised trials are the only reliable method of evaluation available in policy.",
      "Trials establish causation within the conditions they ran under, so their findings are often accurate and not transferable.",
      "Policy evaluation should abandon randomised trials in favour of detailed case studies of how delivery works",
      "Officials are the most important single factor in whether a programme succeeds in practice."
    ],
    answer: 1,
    explanation: "Key Concept: The paragraph grants the causal claim and adds a limitation about conditions.\nStep-by-Step Solution: \"establishes the effect... under the conditions in which it was delivered, and the conditions are usually the interesting part\", then the official who drove it.\nExam Trap: Option 1 is the claim the paragraph grants and then narrows, so a summary that stops there reports half the paragraph. Option 3 is the overcorrection the passage avoids by calling the case sound.",
  };

  BANK["vx5-j1"] = {
    id: "vx5-j1", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as four letters, for example A B C D.\n\nA. The remedy usually proposed is a second measure, and it fails for the same reason as the first.\nB. This is not because anyone is dishonest; it is because the measure is the only part of the process that is visible.\nC. A measure that is used to allocate money will be improved at the point where the money is allocated and not at the point the measure describes.\nD. Two visible numbers can be traded against each other, and the trade is invisible in both.",
    answerText: "CBAD",
    traps: ["CABD", "BCAD", "CBDA"],
    explanation: "Key Concept: A claim about incentives, a refusal of the moral reading, the obvious remedy, and why the remedy fails.\nStep-by-Step Solution: the second sentence explains the first, signalled by \"This is not because\". The third names the proposed remedy and the fourth gives the reason it fails, which depends on there being two numbers.\nExam Trap: The third sentence reads like a conclusion to open with. Placed first, it proposes a remedy before the problem has been described, and \"the first\" has nothing to refer to.",
  };

  BANK["vx5-j2"] = {
    id: "vx5-j2", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as four letters, for example A B C D.\n\nA. What makes it a constraint is a party who can demand that its findings be answered, and that party is usually constituted by the audit itself.\nB. This is why the design of an audit matters more than its frequency: what is being designed is the audience for it.\nC. The most effective form of accountability is not the audit but the question that the audit makes possible.\nD. An audit that nobody can act on is a document, and a document is not a constraint.",
    answerText: "CDAB",
    traps: ["CADB", "DCAB", "CDBA"],
    explanation: "Key Concept: A claim, a contrast, the mechanism that makes the contrast real, and the design consequence.\nStep-by-Step Solution: \"An audit\" in the second refers to the audit in the first. \"What makes it a constraint\" refers back to the constraint that a document is not. \"This is why\" draws the design point from the mechanism.\nExam Trap: The final sentence is the most quotable and reads like an opening. First, it concludes from a mechanism the paragraph has not yet described.",
  };

  BANK["vx5-j3"] = {
    id: "vx5-j3", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as four letters, for example A B C D.\n\nA. The second instance is where the cost appears, because the person who raised the problem is now the person associated with it.\nB. The first instance is safe: a person who raises a problem is thanked, and the thanks are sincere.\nC. Every organisation claims to value candour, and most of them punish it at the second instance.\nD. Organisations therefore get a steady supply of first instances and almost no second ones.",
    answerText: "CBAD",
    traps: ["CABD", "BCAD", "CBDA"],
    explanation: "Key Concept: A claim, the exception that makes it look false, the point where it becomes true, and the aggregate result.\nStep-by-Step Solution: the second sentence explains the first instance, and the third explains the second. The fourth draws the aggregate from both, which is why it must come last.\nExam Trap: The fourth sentence is the punchline and attracts readers as an opening. First, it summarises a distinction between instances that has not been drawn.",
  };

  BANK["vx5-j4"] = {
    id: "vx5-j4", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as four letters, for example A B C D.\n\nA. Neither account is wrong; they are answers to different questions, and only one of them was written down.\nB. A policy that is evaluated only by its stated objective will be judged on that objective and on nothing else.\nC. The objective was chosen because it could be measured, which means the parts of the policy that could not be measured were never part of its definition of success.\nD. This is why a programme can be reported as a success while the people it was meant to help describe it as a failure.",
    answerText: "BCDA",
    traps: ["BDCA", "CBDA", "BCAD"],
    explanation: "Key Concept: A consequence, its cause, an apparent contradiction, and a resolution of the contradiction.\nStep-by-Step Solution: \"The objective was chosen because it could be measured\" explains the first sentence. \"This is why\" introduces the contradiction that the explanation produces, and the fourth resolves it.\nExam Trap: The third sentence reads as a thesis and is the commonest wrong opening. It reports a contradiction whose explanation the paragraph has not yet supplied.",
  };

  BANK["vx5-j5"] = {
    id: "vx5-j5", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as four letters, for example A B C D.\n\nA. The argument is sound and it collides with a fact about negotiation, which is that a concession made in public cannot be withdrawn without a loss of face.\nB. The choice is not between transparency and secrecy but between two kinds of cost, and the cost that is invisible is the concession that was never offered.\nC. Transparency therefore makes concessions more expensive to make and, by making them more expensive, fewer.\nD. The argument for transparency in negotiations is that the public has a right to know what is being conceded in its name.",
    answerText: "DACB",
    traps: ["DCAB", "ADCB", "DABC"],
    explanation: "Key Concept: A claim, its collision with a mechanism, the consequence of the mechanism, and a redescription of the choice.\nStep-by-Step Solution: \"The argument is sound and it collides\" requires the argument to have been stated. \"Therefore\" in the third follows from the collision, and the fourth redescribes the choice that the third has made visible.\nExam Trap: The last sentence is the most striking and reads like an opening thesis. Placed first, \"two kinds of cost\" has no referents and the paragraph asserts a conclusion it has not earned.",
  };

  BANK["vx6-a1"] = {
    id: "vx6-a1", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author says the usual case against experts \"has never been strong\" because:",
    options: [
      "experts are in fact rarely wrong when they stay inside their own domains",
      "the errors of experts are more visible and easier to count than those of non-experts",
      "expertise cannot be measured, and so it cannot be criticised from outside",
      "committees are not competent to evaluate the errors that experts make"
    ],
    answer: 1,
    explanation: "Key Concept: The weakness is a selection effect in what gets counted.\nStep-by-Step Solution: \"the errors of experts are easier to count than the errors of everyone else\", which the author offers as the reason the usual case looks stronger than it is.\nExam Trap: Option 1 overstates the passage, which never says experts are rarely wrong; it says their errors are visible. Option 4 is a point the passage makes about committees later and about a different question.",
    passage: "The case against experts is usually made by pointing at their errors, and the case has never been strong, because the errors of experts are easier to count than the errors of everyone else. A better case is available and it is about scope. Expertise is a capacity to notice what is wrong with a question, and that capacity is developed inside a domain by working on its problems. It follows that an expert is reliable about the questions her domain has already posed, and unreliable about the ones it has not.\n\nThe difficulty is that the second category is where most decisions are made. A committee faced with a new kind of risk will ask the person who understands the nearest old kind, and the answer she gives will be as good as the analogy and no better. Nobody in the room is in a position to say how good the analogy is, because saying so is the expertise that is being borrowed. The borrowing is therefore circular in exactly the way that is hardest to notice.\n\nThis is not an argument against consulting experts, and it is worth separating from the argument that is usually made. The usual argument says that experts are biased or captured, and it recommends substituting another interest. The argument here says that expertise is domain-shaped, and it recommends something narrower: that the analogy be named. An expert who says \"this is like the collapse of X\" has given the committee something it can inspect, and an expert who says \"this will not happen\" has not.\n\nThe recommendation is cheap and it is resisted, for a reason that has nothing to do with humility. Naming an analogy exposes the expert to being argued with by people who are not competent to argue with the conclusion, and the exposure is real: the committee will now debate the analogy, which it is not able to assess, instead of the conclusion, which it appointed her to provide. The expert who declines to name the analogy is therefore being reasonable, and the reasonableness is what makes the arrangement difficult to reform.\n\nWhat follows is a small procedural point rather than a proposal about expertise. A committee can ask for the analogy in writing and can decline to debate it, which separates the thing it can inspect from the thing it cannot. This is a poor substitute for judgement and it is better than the alternative, which is a decision that records a conclusion and no reasoning at all."
  };

  BANK["vx6-a2"] = {
    id: "vx6-a2", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The borrowing described in the second paragraph is \"circular\" because:",
    options: [
      "the committee cannot assess how good the analogy is, since assessing it is the expertise being borrowed",
      "the expert’s answer depends on how the committee has chosen to frame the question",
      "new kinds of risk are usually versions of risks that the domain has seen before",
      "the committee goes on consulting the same expert rather than looking further"
    ],
    answer: 0,
    explanation: "Key Concept: The circularity is epistemic: the test of the answer is the same capacity as the answer.\nStep-by-Step Solution: \"Nobody in the room is in a position to say how good the analogy is, because saying so is the expertise that is being borrowed.\"\nExam Trap: Option 2 is a different circularity, about framing, which the passage does not describe. Option 3 contradicts the premise that the new risk is of a new kind.",
    passage: "The case against experts is usually made by pointing at their errors, and the case has never been strong, because the errors of experts are easier to count than the errors of everyone else. A better case is available and it is about scope. Expertise is a capacity to notice what is wrong with a question, and that capacity is developed inside a domain by working on its problems. It follows that an expert is reliable about the questions her domain has already posed, and unreliable about the ones it has not.\n\nThe difficulty is that the second category is where most decisions are made. A committee faced with a new kind of risk will ask the person who understands the nearest old kind, and the answer she gives will be as good as the analogy and no better. Nobody in the room is in a position to say how good the analogy is, because saying so is the expertise that is being borrowed. The borrowing is therefore circular in exactly the way that is hardest to notice.\n\nThis is not an argument against consulting experts, and it is worth separating from the argument that is usually made. The usual argument says that experts are biased or captured, and it recommends substituting another interest. The argument here says that expertise is domain-shaped, and it recommends something narrower: that the analogy be named. An expert who says \"this is like the collapse of X\" has given the committee something it can inspect, and an expert who says \"this will not happen\" has not.\n\nThe recommendation is cheap and it is resisted, for a reason that has nothing to do with humility. Naming an analogy exposes the expert to being argued with by people who are not competent to argue with the conclusion, and the exposure is real: the committee will now debate the analogy, which it is not able to assess, instead of the conclusion, which it appointed her to provide. The expert who declines to name the analogy is therefore being reasonable, and the reasonableness is what makes the arrangement difficult to reform.\n\nWhat follows is a small procedural point rather than a proposal about expertise. A committee can ask for the analogy in writing and can decline to debate it, which separates the thing it can inspect from the thing it cannot. This is a poor substitute for judgement and it is better than the alternative, which is a decision that records a conclusion and no reasoning at all."
  };

  BANK["vx6-a3"] = {
    id: "vx6-a3", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author distinguishes the argument of the passage from \"the usual argument\" in order to:",
    options: [
      "show that bias among experts is a more serious problem than has generally been thought",
      "replace a claim about the interests of experts with a claim about the shape of expertise",
      "argue that committees should consult a wider range of people before they decide anything",
      "concede that the usual argument is correct in substance but impractical to apply"
    ],
    answer: 1,
    explanation: "Key Concept: The distinction is between diagnosing motive and diagnosing structure, and the remedies differ accordingly.\nStep-by-Step Solution: \"The usual argument says that experts are biased or captured... The argument here says that expertise is domain-shaped, and it recommends something narrower: that the analogy be named.\"\nExam Trap: Option 1 inverts the passage, which is replacing the bias argument rather than endorsing it. Option 4 calls the usual argument correct, and the passage treats it as the wrong diagnosis.",
    passage: "The case against experts is usually made by pointing at their errors, and the case has never been strong, because the errors of experts are easier to count than the errors of everyone else. A better case is available and it is about scope. Expertise is a capacity to notice what is wrong with a question, and that capacity is developed inside a domain by working on its problems. It follows that an expert is reliable about the questions her domain has already posed, and unreliable about the ones it has not.\n\nThe difficulty is that the second category is where most decisions are made. A committee faced with a new kind of risk will ask the person who understands the nearest old kind, and the answer she gives will be as good as the analogy and no better. Nobody in the room is in a position to say how good the analogy is, because saying so is the expertise that is being borrowed. The borrowing is therefore circular in exactly the way that is hardest to notice.\n\nThis is not an argument against consulting experts, and it is worth separating from the argument that is usually made. The usual argument says that experts are biased or captured, and it recommends substituting another interest. The argument here says that expertise is domain-shaped, and it recommends something narrower: that the analogy be named. An expert who says \"this is like the collapse of X\" has given the committee something it can inspect, and an expert who says \"this will not happen\" has not.\n\nThe recommendation is cheap and it is resisted, for a reason that has nothing to do with humility. Naming an analogy exposes the expert to being argued with by people who are not competent to argue with the conclusion, and the exposure is real: the committee will now debate the analogy, which it is not able to assess, instead of the conclusion, which it appointed her to provide. The expert who declines to name the analogy is therefore being reasonable, and the reasonableness is what makes the arrangement difficult to reform.\n\nWhat follows is a small procedural point rather than a proposal about expertise. A committee can ask for the analogy in writing and can decline to debate it, which separates the thing it can inspect from the thing it cannot. This is a poor substitute for judgement and it is better than the alternative, which is a decision that records a conclusion and no reasoning at all."
  };

  BANK["vx6-a4"] = {
    id: "vx6-a4", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Why is the recommendation to name the analogy \"resisted\"?",
    options: [
      "naming an analogy weakens the expert’s authority in the decisions that follow it",
      "experts are usually unable to state the analogies on which they have relied",
      "naming the analogy invites a debate the committee cannot conduct, displacing the conclusion it sought",
      "committees have no time in their schedule to consider analogies at any length"
    ],
    answer: 2,
    explanation: "Key Concept: The resistance is reasonable, which is what makes the arrangement hard to reform.\nStep-by-Step Solution: \"the committee will now debate the analogy, which it is not able to assess, instead of the conclusion\", and the expert who declines is \"being reasonable\".\nExam Trap: Option 1 sounds plausible and is not claimed: the passage talks about what the committee does with the analogy, not about the expert’s standing afterwards.",
    passage: "The case against experts is usually made by pointing at their errors, and the case has never been strong, because the errors of experts are easier to count than the errors of everyone else. A better case is available and it is about scope. Expertise is a capacity to notice what is wrong with a question, and that capacity is developed inside a domain by working on its problems. It follows that an expert is reliable about the questions her domain has already posed, and unreliable about the ones it has not.\n\nThe difficulty is that the second category is where most decisions are made. A committee faced with a new kind of risk will ask the person who understands the nearest old kind, and the answer she gives will be as good as the analogy and no better. Nobody in the room is in a position to say how good the analogy is, because saying so is the expertise that is being borrowed. The borrowing is therefore circular in exactly the way that is hardest to notice.\n\nThis is not an argument against consulting experts, and it is worth separating from the argument that is usually made. The usual argument says that experts are biased or captured, and it recommends substituting another interest. The argument here says that expertise is domain-shaped, and it recommends something narrower: that the analogy be named. An expert who says \"this is like the collapse of X\" has given the committee something it can inspect, and an expert who says \"this will not happen\" has not.\n\nThe recommendation is cheap and it is resisted, for a reason that has nothing to do with humility. Naming an analogy exposes the expert to being argued with by people who are not competent to argue with the conclusion, and the exposure is real: the committee will now debate the analogy, which it is not able to assess, instead of the conclusion, which it appointed her to provide. The expert who declines to name the analogy is therefore being reasonable, and the reasonableness is what makes the arrangement difficult to reform.\n\nWhat follows is a small procedural point rather than a proposal about expertise. A committee can ask for the analogy in writing and can decline to debate it, which separates the thing it can inspect from the thing it cannot. This is a poor substitute for judgement and it is better than the alternative, which is a decision that records a conclusion and no reasoning at all."
  };

  BANK["vx6-a5"] = {
    id: "vx6-a5", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The procedural proposal in the final paragraph asks a committee to:",
    options: [
      "appoint a second expert to assess the judgement of the first one independently",
      "record its decisions without recording the reasoning that lay behind them",
      "require experts to justify their conclusions in writing before a decision is taken",
      "request the analogy in writing while declining to debate it, separating the inspectable from the rest"
    ],
    answer: 3,
    explanation: "Key Concept: The proposal is about what is recorded and what is debated, and the separation is the whole of it.\nStep-by-Step Solution: \"can ask for the analogy in writing and can decline to debate it, which separates the thing it can inspect from the thing it cannot\".\nExam Trap: Option 2 is the alternative the author calls worse, \"a decision that records a conclusion and no reasoning at all\". Option 3 is close and omits the second half, which is the declining to debate.",
    passage: "The case against experts is usually made by pointing at their errors, and the case has never been strong, because the errors of experts are easier to count than the errors of everyone else. A better case is available and it is about scope. Expertise is a capacity to notice what is wrong with a question, and that capacity is developed inside a domain by working on its problems. It follows that an expert is reliable about the questions her domain has already posed, and unreliable about the ones it has not.\n\nThe difficulty is that the second category is where most decisions are made. A committee faced with a new kind of risk will ask the person who understands the nearest old kind, and the answer she gives will be as good as the analogy and no better. Nobody in the room is in a position to say how good the analogy is, because saying so is the expertise that is being borrowed. The borrowing is therefore circular in exactly the way that is hardest to notice.\n\nThis is not an argument against consulting experts, and it is worth separating from the argument that is usually made. The usual argument says that experts are biased or captured, and it recommends substituting another interest. The argument here says that expertise is domain-shaped, and it recommends something narrower: that the analogy be named. An expert who says \"this is like the collapse of X\" has given the committee something it can inspect, and an expert who says \"this will not happen\" has not.\n\nThe recommendation is cheap and it is resisted, for a reason that has nothing to do with humility. Naming an analogy exposes the expert to being argued with by people who are not competent to argue with the conclusion, and the exposure is real: the committee will now debate the analogy, which it is not able to assess, instead of the conclusion, which it appointed her to provide. The expert who declines to name the analogy is therefore being reasonable, and the reasonableness is what makes the arrangement difficult to reform.\n\nWhat follows is a small procedural point rather than a proposal about expertise. A committee can ask for the analogy in writing and can decline to debate it, which separates the thing it can inspect from the thing it cannot. This is a poor substitute for judgement and it is better than the alternative, which is a decision that records a conclusion and no reasoning at all."
  };

  BANK["vx6-a6"] = {
    id: "vx6-a6", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The passage’s argument depends on the claim that:",
    options: [
      "naming an analogy is a skill that can be taught to experts in any field whatsoever",
      "experts are usually unaware of the analogies on which they are actually relying",
      "a capacity developed within a domain is reliable about that domain’s own questions",
      "committees are less competent than the experts whose judgement they are borrowing"
    ],
    answer: 2,
    explanation: "Key Concept: The scope claim is the premise that drives everything, including the reason the analogy matters.\nStep-by-Step Solution: \"an expert is reliable about the questions her domain has already posed, and unreliable about the ones it has not\", from which the committee’s circular borrowing follows.\nExam Trap: Option 4 is a claim the passage makes in a narrower form, about assessing analogies, and which it would not endorse as a general comparison of competence. Option 2 contradicts the fourth paragraph, where the expert knows the analogy well enough to decline to name it.",
    passage: "The case against experts is usually made by pointing at their errors, and the case has never been strong, because the errors of experts are easier to count than the errors of everyone else. A better case is available and it is about scope. Expertise is a capacity to notice what is wrong with a question, and that capacity is developed inside a domain by working on its problems. It follows that an expert is reliable about the questions her domain has already posed, and unreliable about the ones it has not.\n\nThe difficulty is that the second category is where most decisions are made. A committee faced with a new kind of risk will ask the person who understands the nearest old kind, and the answer she gives will be as good as the analogy and no better. Nobody in the room is in a position to say how good the analogy is, because saying so is the expertise that is being borrowed. The borrowing is therefore circular in exactly the way that is hardest to notice.\n\nThis is not an argument against consulting experts, and it is worth separating from the argument that is usually made. The usual argument says that experts are biased or captured, and it recommends substituting another interest. The argument here says that expertise is domain-shaped, and it recommends something narrower: that the analogy be named. An expert who says \"this is like the collapse of X\" has given the committee something it can inspect, and an expert who says \"this will not happen\" has not.\n\nThe recommendation is cheap and it is resisted, for a reason that has nothing to do with humility. Naming an analogy exposes the expert to being argued with by people who are not competent to argue with the conclusion, and the exposure is real: the committee will now debate the analogy, which it is not able to assess, instead of the conclusion, which it appointed her to provide. The expert who declines to name the analogy is therefore being reasonable, and the reasonableness is what makes the arrangement difficult to reform.\n\nWhat follows is a small procedural point rather than a proposal about expertise. A committee can ask for the analogy in writing and can decline to debate it, which separates the thing it can inspect from the thing it cannot. This is a poor substitute for judgement and it is better than the alternative, which is a decision that records a conclusion and no reasoning at all."
  };

  BANK["vx6-b1"] = {
    id: "vx6-b1", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author says that describing the gap between written and applied rules as a failure of enforcement is misleading because:",
    options: [
      "the applied rule is invariably the better of the two in practice, which is why it governs in fact",
      "enforcement is rarely attempted in organisations of any size or age at all",
      "the gap is where the rule is adapted to cases the drafters did not foresee, by those who hold the information",
      "written rules are drafted by people who do not understand the work being done"
    ],
    answer: 2,
    explanation: "Key Concept: The gap is functional, not a defect, and the passage relocates its meaning.\nStep-by-Step Solution: \"The gap is where a rule is adjusted to the cases its drafters did not imagine, and the adjustment is done by the people who apply it\".\nExam Trap: Option 1 is a judgement the passage does not make; it says the adjustment requires local information, not that the result is superior. Option 4 is a drafting failure that would not explain why the gap is useful.",
    passage: "A rule that is written down is not the same rule as the one that is applied, and the gap between them is usually described as a failure of enforcement. The description is misleading. The gap is where a rule is adjusted to the cases its drafters did not imagine, and the adjustment is done by the people who apply it, who are the only people in the system with the information needed to do it.\n\nThis is easiest to see where the adjustment stops. An organisation in which the written rule and the applied rule have drifted far apart becomes unable to induct anyone, because induction is the transfer of the applied rule and the applied rule has no text. The new arrival is given the written rule and told to watch, and what she learns by watching is not recorded anywhere, so the organisation has made its most important knowledge depend on continuity of employment.\n\nThe usual remedy is to write the applied rule down, and it fails in a way that is worth understanding. Writing it down converts a practice that adjusts to circumstances into a rule that must be either followed or broken, and the people who were adjusting it stop, because they are now accountable for departures from a text rather than for the outcome. The organisation gains a document and loses the adjustment that made the document unnecessary.\n\nThere is a version of this argument that recommends leaving the gap alone, and it is worth rejecting explicitly. Leaving it alone is what organisations do by default, and the default produces the induction failure described above. The gap is not a problem to be closed; it is a problem to be staffed, and staffing it means treating the people who hold the applied rule as carriers of something the organisation needs rather than as obstacles to compliance.\n\nThe practical consequence is uncomfortable for anyone who manages by document. It is that the most valuable thing in the organisation is the person who can tell you which rule actually governs, and the second most valuable thing is a reason for that person to stay."
  };

  BANK["vx6-b2"] = {
    id: "vx6-b2", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The \"induction failure\" described in the second paragraph occurs because:",
    options: [
      "written rules are too complex to be learned quickly by a new arrival to the organisation",
      "organisations do not invest enough in the training of their new staff when they arrive",
      "new arrivals are not given the written rule when they first join the organisation",
      "what must be transferred has no text, so it is learned only by watching, which ties it to continuity of employment"
    ],
    answer: 3,
    explanation: "Key Concept: The failure is a consequence of the applied rule being unrecorded.\nStep-by-Step Solution: \"the applied rule has no text... what she learns by watching is not recorded anywhere, so the organisation has made its most important knowledge depend on continuity of employment\".\nExam Trap: Option 3 inverts the passage, which says the new arrival is given the written rule. Option 2 is a general complaint that would not explain why this organisation specifically cannot induct.",
    passage: "A rule that is written down is not the same rule as the one that is applied, and the gap between them is usually described as a failure of enforcement. The description is misleading. The gap is where a rule is adjusted to the cases its drafters did not imagine, and the adjustment is done by the people who apply it, who are the only people in the system with the information needed to do it.\n\nThis is easiest to see where the adjustment stops. An organisation in which the written rule and the applied rule have drifted far apart becomes unable to induct anyone, because induction is the transfer of the applied rule and the applied rule has no text. The new arrival is given the written rule and told to watch, and what she learns by watching is not recorded anywhere, so the organisation has made its most important knowledge depend on continuity of employment.\n\nThe usual remedy is to write the applied rule down, and it fails in a way that is worth understanding. Writing it down converts a practice that adjusts to circumstances into a rule that must be either followed or broken, and the people who were adjusting it stop, because they are now accountable for departures from a text rather than for the outcome. The organisation gains a document and loses the adjustment that made the document unnecessary.\n\nThere is a version of this argument that recommends leaving the gap alone, and it is worth rejecting explicitly. Leaving it alone is what organisations do by default, and the default produces the induction failure described above. The gap is not a problem to be closed; it is a problem to be staffed, and staffing it means treating the people who hold the applied rule as carriers of something the organisation needs rather than as obstacles to compliance.\n\nThe practical consequence is uncomfortable for anyone who manages by document. It is that the most valuable thing in the organisation is the person who can tell you which rule actually governs, and the second most valuable thing is a reason for that person to stay."
  };

  BANK["vx6-b3"] = {
    id: "vx6-b3", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Why does writing the applied rule down fail?",
    options: [
      "because documents are expensive to maintain and revise once they have been written",
      "because written rules are ignored in practice by the people they are meant to govern",
      "because it turns an adjustable practice into a text that must be followed or broken",
      "because the people who hold the applied rule are often unable to write it down"
    ],
    answer: 2,
    explanation: "Key Concept: The failure is a change in what people are accountable for.\nStep-by-Step Solution: \"the people who were adjusting it stop, because they are now accountable for departures from a text rather than for the outcome\".\nExam Trap: Option 2 is the enforcement picture the passage has already rejected. Option 1 is a cost the passage never mentions; its point is behavioural, not financial.",
    passage: "A rule that is written down is not the same rule as the one that is applied, and the gap between them is usually described as a failure of enforcement. The description is misleading. The gap is where a rule is adjusted to the cases its drafters did not imagine, and the adjustment is done by the people who apply it, who are the only people in the system with the information needed to do it.\n\nThis is easiest to see where the adjustment stops. An organisation in which the written rule and the applied rule have drifted far apart becomes unable to induct anyone, because induction is the transfer of the applied rule and the applied rule has no text. The new arrival is given the written rule and told to watch, and what she learns by watching is not recorded anywhere, so the organisation has made its most important knowledge depend on continuity of employment.\n\nThe usual remedy is to write the applied rule down, and it fails in a way that is worth understanding. Writing it down converts a practice that adjusts to circumstances into a rule that must be either followed or broken, and the people who were adjusting it stop, because they are now accountable for departures from a text rather than for the outcome. The organisation gains a document and loses the adjustment that made the document unnecessary.\n\nThere is a version of this argument that recommends leaving the gap alone, and it is worth rejecting explicitly. Leaving it alone is what organisations do by default, and the default produces the induction failure described above. The gap is not a problem to be closed; it is a problem to be staffed, and staffing it means treating the people who hold the applied rule as carriers of something the organisation needs rather than as obstacles to compliance.\n\nThe practical consequence is uncomfortable for anyone who manages by document. It is that the most valuable thing in the organisation is the person who can tell you which rule actually governs, and the second most valuable thing is a reason for that person to stay."
  };

  BANK["vx6-b4"] = {
    id: "vx6-b4", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author rejects the view that the gap should be left alone on the ground that:",
    options: [
      "regulators require the applied rule to be documented by the organisation",
      "leaving it alone is the default, and the default produces the induction failure",
      "the gap will widen over time if it is not actively managed by somebody",
      "organisations cannot function without written rules to hold them together"
    ],
    answer: 1,
    explanation: "Key Concept: The rejection rests on what the default already produces, not on a new harm.\nStep-by-Step Solution: \"Leaving it alone is what organisations do by default, and the default produces the induction failure described above.\"\nExam Trap: Option 3 is an intuition about drift that the passage does not argue for. The passage treats the gap as stable and staffing-dependent, not as widening.",
    passage: "A rule that is written down is not the same rule as the one that is applied, and the gap between them is usually described as a failure of enforcement. The description is misleading. The gap is where a rule is adjusted to the cases its drafters did not imagine, and the adjustment is done by the people who apply it, who are the only people in the system with the information needed to do it.\n\nThis is easiest to see where the adjustment stops. An organisation in which the written rule and the applied rule have drifted far apart becomes unable to induct anyone, because induction is the transfer of the applied rule and the applied rule has no text. The new arrival is given the written rule and told to watch, and what she learns by watching is not recorded anywhere, so the organisation has made its most important knowledge depend on continuity of employment.\n\nThe usual remedy is to write the applied rule down, and it fails in a way that is worth understanding. Writing it down converts a practice that adjusts to circumstances into a rule that must be either followed or broken, and the people who were adjusting it stop, because they are now accountable for departures from a text rather than for the outcome. The organisation gains a document and loses the adjustment that made the document unnecessary.\n\nThere is a version of this argument that recommends leaving the gap alone, and it is worth rejecting explicitly. Leaving it alone is what organisations do by default, and the default produces the induction failure described above. The gap is not a problem to be closed; it is a problem to be staffed, and staffing it means treating the people who hold the applied rule as carriers of something the organisation needs rather than as obstacles to compliance.\n\nThe practical consequence is uncomfortable for anyone who manages by document. It is that the most valuable thing in the organisation is the person who can tell you which rule actually governs, and the second most valuable thing is a reason for that person to stay."
  };

  BANK["vx6-b5"] = {
    id: "vx6-b5", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The claim that the gap is \"a problem to be staffed\" implies that:",
    options: [
      "the people who hold the applied rule carry knowledge the organisation needs, not obstacles to compliance",
      "the gap should be closed by writing the applied rule down in full and circulating it",
      "staffing levels in an organisation determine how closely the written rules are followed",
      "more people should be employed to enforce the written rules on the rest of the organisation"
    ],
    answer: 0,
    explanation: "Key Concept: Staffing here means treating holders of the applied rule as assets, which the next clause states explicitly.\nStep-by-Step Solution: \"staffing it means treating the people who hold the applied rule as carriers of something the organisation needs rather than as obstacles to compliance\".\nExam Trap: Option 4 reads staffing as enforcement headcount, which is the compliance picture the whole passage is arguing against. Option 2 is the remedy the passage has just shown fails.",
    passage: "A rule that is written down is not the same rule as the one that is applied, and the gap between them is usually described as a failure of enforcement. The description is misleading. The gap is where a rule is adjusted to the cases its drafters did not imagine, and the adjustment is done by the people who apply it, who are the only people in the system with the information needed to do it.\n\nThis is easiest to see where the adjustment stops. An organisation in which the written rule and the applied rule have drifted far apart becomes unable to induct anyone, because induction is the transfer of the applied rule and the applied rule has no text. The new arrival is given the written rule and told to watch, and what she learns by watching is not recorded anywhere, so the organisation has made its most important knowledge depend on continuity of employment.\n\nThe usual remedy is to write the applied rule down, and it fails in a way that is worth understanding. Writing it down converts a practice that adjusts to circumstances into a rule that must be either followed or broken, and the people who were adjusting it stop, because they are now accountable for departures from a text rather than for the outcome. The organisation gains a document and loses the adjustment that made the document unnecessary.\n\nThere is a version of this argument that recommends leaving the gap alone, and it is worth rejecting explicitly. Leaving it alone is what organisations do by default, and the default produces the induction failure described above. The gap is not a problem to be closed; it is a problem to be staffed, and staffing it means treating the people who hold the applied rule as carriers of something the organisation needs rather than as obstacles to compliance.\n\nThe practical consequence is uncomfortable for anyone who manages by document. It is that the most valuable thing in the organisation is the person who can tell you which rule actually governs, and the second most valuable thing is a reason for that person to stay."
  };

  BANK["vx6-b6"] = {
    id: "vx6-b6", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The final paragraph is best described as:",
    options: [
      "a summary of the argument that adds no new content to it at all",
      "a restatement of the conclusion in managerial terms, with an implication about retention",
      "a concession that the argument has no practical consequences for managers",
      "a recommendation to replace documents with people wherever that is possible"
    ],
    answer: 1,
    explanation: "Key Concept: The paragraph restates the value of the rule-holder and adds a consequence about why that person stays.\nStep-by-Step Solution: \"the most valuable thing... is the person who can tell you which rule actually governs, and the second most valuable thing is a reason for that person to stay\".\nExam Trap: Option 4 overstates the conclusion into a replacement, and the passage has spent a paragraph explaining why documents fail rather than calling for their removal.",
    passage: "A rule that is written down is not the same rule as the one that is applied, and the gap between them is usually described as a failure of enforcement. The description is misleading. The gap is where a rule is adjusted to the cases its drafters did not imagine, and the adjustment is done by the people who apply it, who are the only people in the system with the information needed to do it.\n\nThis is easiest to see where the adjustment stops. An organisation in which the written rule and the applied rule have drifted far apart becomes unable to induct anyone, because induction is the transfer of the applied rule and the applied rule has no text. The new arrival is given the written rule and told to watch, and what she learns by watching is not recorded anywhere, so the organisation has made its most important knowledge depend on continuity of employment.\n\nThe usual remedy is to write the applied rule down, and it fails in a way that is worth understanding. Writing it down converts a practice that adjusts to circumstances into a rule that must be either followed or broken, and the people who were adjusting it stop, because they are now accountable for departures from a text rather than for the outcome. The organisation gains a document and loses the adjustment that made the document unnecessary.\n\nThere is a version of this argument that recommends leaving the gap alone, and it is worth rejecting explicitly. Leaving it alone is what organisations do by default, and the default produces the induction failure described above. The gap is not a problem to be closed; it is a problem to be staffed, and staffing it means treating the people who hold the applied rule as carriers of something the organisation needs rather than as obstacles to compliance.\n\nThe practical consequence is uncomfortable for anyone who manages by document. It is that the most valuable thing in the organisation is the person who can tell you which rule actually governs, and the second most valuable thing is a reason for that person to stay."
  };

  BANK["vx6-c01"] = {
    id: "vx6-c01", topic: "Confusing Words", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Four sentences follow. In three of them the italicised word is used correctly. Identify the sentence in which it is used INCORRECTLY.\n(1) The two reports *differ* on a single material point.\n(2) The committee was asked to *diffuse* the tension before the vote.\n(3) The *diffuse* structure of the organisation made accountability unclear.\n(4) The new lamp *diffuses* light evenly across the desk.",
    options: ["Sentence 3", "Sentence 4", "Sentence 1", "Sentence 2"],
    answer: 3,
    explanation: "Key Concept: Diffuse means to spread out or widely distributed; defuse means to remove the trigger from a bomb and, figuratively, to reduce tension.\nStep-by-Step Solution: sentence 2 needs defuse, since tension is reduced rather than spread. Sentences 3 and 4 are standard uses of diffuse, one adjectival and one verbal.\nExam Trap: Diffuse light, in sentence 4, is the familiar use that makes the wrong word feel right in sentence 2 as well. The pair diverges only in the figurative sense, which is exactly what the block tests.",
  };

  BANK["vx6-c02"] = {
    id: "vx6-c02", topic: "Confusing Words", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the pair that best completes the sentence.\nThe two arguments are not ____: the first concerns what is ____ and the second what is possible.",
    options: ["compatible / available", "equivalent / desirable", "comparable / desirable", "compatible / desirable"],
    answer: 2,
    explanation: "Key Concept: Arguments about what should be done and arguments about what can be done are not comparable, because they answer different questions; equivalence is a false relation between them.\nStep-by-Step Solution: the colon names the two subjects, what is wanted and what is possible, which is the standard fact-value division, and the first gap must deny that they can be weighed against each other. Comparable does that; compatible does not, since two arguments about different things are perfectly compatible.\nExam Trap: Option 4 uses compatible, which is the answer of a reader who takes \"not compatible\" as the standard way of saying two things conflict. Arguments about different questions do not conflict; they fail to be comparable. Option 2 uses equivalent, which is a stronger claim than the sentence needs.",
  };

  BANK["vx6-c03"] = {
    id: "vx6-c03", topic: "Confusing Words", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which sentence uses the italicised word INCORRECTLY?",
    options: ["The report was written by an *eminent* authority on the subject.", "The *eminent* historian was asked to open the conference.", "The *imminent* arrival of the auditors forced a hurried reconciliation.", "The lawyer raised an *eminent* objection to the line of questioning."],
    answer: 3,
    explanation: "Key Concept: Eminent means distinguished; imminent means about to happen. An objection that carries weight is a weighty or strong objection, not an eminent one.\nStep-by-Step Solution: sentence 3 uses the word of distinction where a word of strength is required. Sentences 1 and 4 are standard, and sentence 2 correctly uses imminent for something about to occur.\nExam Trap: Imminent and eminent are the pair candidates are trained to separate, and sentence 2 is placed early so that it can be struck. The error is in a third word that belongs to neither spelling pair, which is the kind of trap the block uses in later papers.",
  };

  BANK["vx6-c04"] = {
    id: "vx6-c04", topic: "Confusing Words", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the pair that best completes the sentence.\nThe committee’s finding was ____ of the sample, but it was ____ in the press release, which presented it as a rule for every institution of that kind.",
    options: ["representative / overstated", "typical / understated", "descriptive / qualified", "indicative / provisional"],
    answer: 0,
    explanation: "Key Concept: representative describes a finding that fairly stands for the sample it came from; overstated describes a claim put more strongly or more widely than the evidence allows.\nStep-by-Step Solution: the contrast runs between the sample and 'every institution of that kind', so the first gap must describe the finding's relation to its own sample and the second must name the widening. Representative and overstated are the only pair that does both.\nExam Trap: 'typical / understated' inverts the second half, since the press release widened the claim rather than narrowing it. 'descriptive / qualified' and 'indicative / provisional' both describe a properly cautious finding, which is the opposite of what the press release did.",
  };

  BANK["vx6-c05"] = {
    id: "vx6-c05", topic: "Confusing Words", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "In which sentence is the italicised word used INCORRECTLY?",
    options: ["The *alternative* proposal was cheaper and slower.", "She had no *alternate* but to accept the smaller offer.", "The committee meets on *alternate* Tuesdays, which is not every week.", "We have two *alternatives*, and neither is attractive."],
    answer: 1,
    explanation: "Key Concept: Alternative as a noun means one of two or more possibilities; alternate as a noun means a substitute, and as an adjective means every other. \"No alternate but to accept\" needs alternative.\nStep-by-Step Solution: sentence 2 uses the substitute noun where a possibility is required. Sentences 3 and 4 use alternate as an adjective and alternative as a noun, both correctly.\nExam Trap: Alternate as a noun is rare and looks wrong everywhere, so candidates often strike sentence 3, which is correct. The words are distinguished by grammatical position as much as by meaning, which is what the item is built to show.",
  };

  BANK["vx6-p01"] = {
    id: "vx6-p01", topic: "Phrasal Verbs", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the most appropriate phrase.\nThe two independent surveys ____ on almost every point, which is why the ministry treated their agreement as significant.",
    options: ["tallied", "tallied up", "counted for", "added up"],
    answer: 0,
    explanation: "Key Concept: To tally with something is to agree with it; to tally up is to add a column of figures.\nStep-by-Step Solution: the sentence needs the verb of agreement, and \"on almost every point\" is the complement that the agreement verb takes.\nExam Trap: Tallied up looks like the fuller form and is the commonest error, but there is nothing here to be counted.",
  };

  BANK["vx6-p02"] = {
    id: "vx6-p02", topic: "Phrasal Verbs", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the most appropriate phrase.\nThe delay in the audit was ____ by the loss of two key files.",
    options: ["compounded", "compounded with", "added onto", "built up"],
    answer: 0,
    explanation: "Key Concept: To compound a problem is to increase it. Compounded is transitive and takes the harm directly; \"compounded with\" is not the construction, though \"compounded by\" is.\nStep-by-Step Solution: the sentence is passive, so the subject is the harm and the agent is the cause, which makes a single transitive verb the right form.\nExam Trap: Option 2 reads like a prepositional construction and is included because \"compounded by\" would make the sentence synonymous with the correct answer. Candidates who remember the preposition rather than the construction choose it.",
  };

  BANK["vx6-p03"] = {
    id: "vx6-p03", topic: "Phrasal Verbs", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the most appropriate phrase.\nThe board refused to __________ on the appointment until the references had been taken up.",
    options: ["pronounce against", "pronounce", "pronounce upon", "pronounce for"],
    answer: 1,
    explanation: "Key Concept: To pronounce on a matter is to declare a judgement about it, and the preposition the idiom takes is \"on\".\nStep-by-Step Solution: the sentence already supplies \"on\", so the verb must be the one that takes it, which is the bare verb. Pronounce upon, pronounce for and pronounce against are all real constructions and none of them takes \"on\".\nExam Trap: The three prepositional options are included because they are genuine idioms, so the item cannot be answered by knowing that pronounce takes a preposition. It is answered by noticing which preposition the sentence has already supplied.",
  };

  BANK["vx6-p04"] = {
    id: "vx6-p04", topic: "Phrasal Verbs", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the most appropriate phrase.\nThe two units had duplicated each other for years, and the review was asked to ____ which of the overlapping functions each should keep.",
    options: ["work out", "do away with", "cut back", "break down"],
    answer: 0,
    explanation: "Key Concept: To work out which of several things applies is to settle the question by reasoning; to do away with something is to abolish it.\nStep-by-Step Solution: the review must decide an allocation between two units, and the object is a choice, so the verb must be one of settling a question.\nExam Trap: Break down invites the sense of dividing a whole into parts, but the sentence asks for a decision between functions, not a partition of them.",
  };

  BANK["vx6-i01"] = {
    id: "vx6-i01", topic: "Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the most appropriate phrase.\nThe council’s promise to review the decision was ____: the decision had already been implemented and could not be reversed.",
    options: ["a tall order", "a hard sell", "an empty gesture", "a mixed blessing"],
    answer: 2,
    explanation: "Key Concept: An empty gesture is a symbolic act with no practical effect. A promise to review something that can no longer be changed is exactly that.\nStep-by-Step Solution: the colon gives the reason the promise cannot matter, which is that the decision is irreversible.\nExam Trap: A mixed blessing has good and bad aspects and says nothing about futility. A hard sell is about difficulty in persuading, and a tall order is a hard task; neither names an act without effect.",
  };

  BANK["vx6-i02"] = {
    id: "vx6-i02", topic: "Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the most appropriate phrase.\nThe two sides were ____ for eighteen months, with neither willing to concede the point of principle.",
    options: ["at a standstill", "at the crossroads", "at daggers drawn", "at loggerheads"],
    answer: 3,
    explanation: "Key Concept: At loggerheads describes parties in persistent disagreement. At daggers drawn implies active hostility; a standstill is a state of a process rather than a relation between two sides.\nStep-by-Step Solution: \"neither willing to concede\" describes disagreement held over time, which is loggerheads.\nExam Trap: At daggers drawn is the near-miss and would fit if the sentence reported hostility. It reports an unresolved dispute, and the standing idiom for that between institutions is loggerheads.",
  };

  BANK["vx6-i03"] = {
    id: "vx6-i03", topic: "Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the most appropriate phrase.\nThe chief executive’s reply was ____: three pages that answered none of the four questions put to her.",
    options: ["a stonewall", "wide of the mark", "a case of special pleading", "double Dutch"],
    answer: 1,
    explanation: "Key Concept: A reply wide of the mark fails to address what was asked.\nStep-by-Step Solution: the colon counts four questions and no answers, so the phrase must describe a failure to engage with the questions themselves.\nExam Trap: Special pleading is argument that makes an exception of one's own case; nothing in the reply is said to argue anything at all.",
  };

  BANK["vx6-i04"] = {
    id: "vx6-i04", topic: "Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the most appropriate phrase.\nThe new evidence was ____: it had been available to the inquiry for two years and nobody had looked for it.",
    options: ["an open secret", "hiding in plain sight", "a storm in a teacup", "a bolt from the blue"],
    answer: 1,
    explanation: "Key Concept: Something hiding in plain sight is fully visible and nevertheless overlooked. An open secret is known to many and not acknowledged; a bolt from the blue is sudden and unexpected.\nStep-by-Step Solution: the colon says the evidence was available and unlooked for, which is availability without discovery, exactly the idiom.\nExam Trap: An open secret implies that people knew and did not say, which introduces concealment the sentence rules out with \"nobody had looked for it\". Bolt from the blue is the opposite of what the colon describes.",
  };

  BANK["vx6-g01"] = {
    id: "vx6-g01", topic: "Grammar", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the option that corrects the error.\nThe report recommends that the committee reviews its procedures, and that it reports back in six months.",
    options: ["recommends that the committee reviews its procedures, and that it reports back", "recommends that the committee review its procedures, and that it report back", "recommends that the committee review its procedures, and that it reports back", "recommends that the committee reviews its procedures, and that it report back"],
    answer: 1,
    explanation: "Key Concept: After a verb of recommending, the clause takes the subjunctive — the base form of the verb — in both halves of a coordinated pair.\nStep-by-Step Solution: review and report are the base forms, and the sentence has two of these clauses joined by \"and that\", so both need the subjunctive.\nExam Trap: The third option repairs the first clause and leaves the second in the indicative, which is the commonest half-correction.",
  };

  BANK["vx6-g02"] = {
    id: "vx6-g02", topic: "Grammar", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Identify the grammatically correct sentence.",
    options: ["Either the auditors or the finance director being responsible for the omission.", "Either the auditors or the finance director were responsible for the omission.", "Either the auditors or the finance director was responsible for the omission.", "Either the auditors nor the finance director was responsible for the omission."],
    answer: 2,
    explanation: "Key Concept: With either … or, the verb agrees with the nearer subject, which here is the singular director.\nStep-by-Step Solution: proximity governs, so the verb is was. Option 4 mismatches either with nor, and option 1 has no finite verb.\nExam Trap: Option 2 applies the plural auditors, which is the first subject. The previous paper tested the same rule with neither … nor and the opposite agreement, so the two items together force the candidate to use proximity rather than a memorised pattern.",
  };

  BANK["vx6-g03"] = {
    id: "vx6-g03", topic: "Grammar", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the best version of the underlined part.\nThe scheme was designed *to reduce waiting times, and having succeeded in that, it has increased the administrative burden considerably.*",
    options: ["to reduce waiting times, and having succeeded in that, it has increased the administrative burden considerably", "to reduce waiting times, and having succeeded in that, the administrative burden has increased considerably", "to reduce waiting times, and having succeeded in that, it has increased the administrative burden considerable", "to reduce waiting times, and it having succeeded in that, it has increased the administrative burden considerably"],
    answer: 0,
    explanation: "Key Concept: A participial phrase at the head of a clause must share its subject with that clause, and an adverb modifying a verb cannot be an adjective.\nStep-by-Step Solution: \"having succeeded\" describes the scheme, and the main clause that follows also has the scheme as its subject, so the first option is the only one with a referable subject and a well-formed modifier.\nExam Trap: The second option dangles the participle: it is the scheme, not the burden, that succeeded.",
  };

  BANK["vx6-g04"] = {
    id: "vx6-g04", topic: "Grammar", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Identify the sentence that is grammatically correct.",
    options: ["The committee, having considered the evidence, decided to adjourn.", "Having considered the evidence, the decision was to adjourn.", "The committee having considered the evidence, it decided to adjourn the decision.", "The committee, having considered the evidence, their decision was to adjourn."],
    answer: 0,
    explanation: "Key Concept: A participial phrase must attach to the subject of the main clause, and the main clause must have a subject of its own. Option 1 satisfies both.\nStep-by-Step Solution: in option 4 the committee is left without a verb; in option 2 the decision is said to have considered the evidence; option 3 makes \"decided to adjourn the decision\" incoherent.\nExam Trap: Option 4 is the commonest written error of the four because the comma makes the sentence look complete. Option 2 is the standard dangling modifier that candidates are trained to spot, which is why it is not the answer.",
  };

  BANK["vx6-f01"] = {
    id: "vx6-f01", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the pair of words that best fills the two gaps.\nThe account is ____ without being ____: it reports what was said in the room and omits everything that was said in the corridor.",
    options: ["accurate / complete", "complete / accurate", "detailed / honest", "truthful / selective"],
    answer: 0,
    explanation: "Key Concept: The colon contrasts what is included with what is left out, so the pair must separate correctness from coverage, and the first gap must be the one the account satisfies.\nStep-by-Step Solution: what was said in the room is reported faithfully, which makes the account accurate, and the corridor is missing, which makes it incomplete.\nExam Trap: Option 4 inverts the pair and would describe an account that is truthful while being selective, which the sentence then contradicts by calling the selection the thing it is not. The order of the two criticisms is the whole item.",
  };

  BANK["vx6-f02"] = {
    id: "vx6-f02", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the pair of words that best fills the two gaps.\nThe committee’s report is ____ and ____: it says what should happen and gives no indication of who should do it.",
    options: ["tentative / vague", "prescriptive / vague", "descriptive / precise", "prescriptive / precise"],
    answer: 1,
    explanation: "Key Concept: A report that says what should happen is prescriptive, and one that does not say who should act is vague about the agent, so the pair must combine a strong verb with a weak allocation.\nStep-by-Step Solution: the colon gives both halves in order, the recommendation and the missing allocation.\nExam Trap: Option 4 is chosen by candidates who read \"and\" as requiring two similar words. The second clause is a criticism, and precise cannot be the criticism. Option 2 traps those who take prescriptive as a compliment and then expect its opposite.",
  };

  BANK["vx6-f03"] = {
    id: "vx6-f03", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the pair of words that best fills the two gaps.\nThe changes were ____ in themselves and ____ in combination: none of them would have mattered alone, and together they altered the whole procedure.",
    options: ["trivial / significant", "modest / modest", "radical / negligible", "significant / trivial"],
    answer: 0,
    explanation: "Key Concept: The colon supplies both halves: \"none of them would have mattered alone\" and \"together they altered the whole procedure\".\nStep-by-Step Solution: the first gap must be the small one and the second the large one, in that order, which only option 1 gives.\nExam Trap: Option 4 reverses the pair, which is the item’s whole difficulty. A candidate who knows both words still has to map them onto the clause order, which is what the section tests in every pairing item.",
  };

  BANK["vx6-f04"] = {
    id: "vx6-f04", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the pair of words that best fills the two gaps.\nThe objection was ____ rather than ____: it accepted that the scheme was sound and asked only that the start be moved back a year.",
    options: ["substantive / procedural", "procedural / substantive", "principled / practical", "tentative / considered"],
    answer: 1,
    explanation: "Key Concept: A procedural objection concerns how something is done; a substantive one concerns whether it should be done at all.\nStep-by-Step Solution: the scheme is conceded to be sound and only the timing is disputed, so the objection goes to process, not to substance.\nExam Trap: Substantive is the tempting first word for any serious objection, and it puts the pair the wrong way round.",
  };

  BANK["vx6-pc1"] = {
    id: "vx6-pc1", topic: "Paragraph Cloze", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the sentence that best fills the gap in the paragraph.\n\nEvery large organisation contains a group whose job is to say no, and the group is usually described as an obstacle by the people it refuses. The description is unfair and it is accurate about the effect. A function that exists to prevent error will prevent some things that would not have been errors, and it has no way of knowing which those were. __________. The cost is invisible in the same way, and for the same reason: nothing happened.",
    options: [
      "The people who work in these groups are usually experienced and well regarded.",
      "The group is therefore badly designed and should be replaced by an advisory function.",
      "What it prevents is counted only when prevention fails, so it appears to cost and never to save.",
      "Most organisations have more than one such group, and they rarely coordinate."
    ],
    answer: 2,
    explanation: "Key Concept: The gap must supply the mechanism behind the final sentence, which says the cost is invisible because nothing happened.\nStep-by-Step Solution: option 3 gives the asymmetry in what can be counted, which is why the saving is never observed, and it sets up \"nothing happened\" exactly.\nExam Trap: Option 2 draws a conclusion and the paragraph does not recommend anything; it explains a perception. Option 4 is an organisational detail that the argument does not use.",
  };

  BANK["vx6-pc2"] = {
    id: "vx6-pc2", topic: "Paragraph Cloze", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the sentence that best fills the gap in the paragraph.\n\nThe value of a second opinion is usually described in terms of accuracy, and accuracy is the smaller part of it. A second reader who agrees adds confirmation that the first reader was not idiosyncratic, which is worth having and is not the main benefit. The main benefit appears when the second reader disagrees, because a disagreement tells the organisation where its own judgement is uncertain. __________. An organisation that treats agreement as the purpose of review has bought the smaller benefit and paid for the larger one.",
    options: [
      "Reviewers should be chosen for their independence from the author of the original work.",
      "Most disagreements between two reviewers are resolved by discussion between them.",
      "Second opinions are expensive and slow, and most decisions do not need one at all.",
      "A review process that measures its success by how often reviewers agree has measured the wrong thing."
    ],
    answer: 3,
    explanation: "Key Concept: The gap sits between the claim that disagreement is the benefit and the conclusion about organisations that treat agreement as the purpose. The missing sentence must name the error in measuring agreement.\nStep-by-Step Solution: if disagreement is where the value is, then a process that rewards agreement is measuring the opposite, and the final sentence follows from that.\nExam Trap: Option 1 is a reasonable recommendation and belongs to a different argument about who reviews. Option 3 is a cost the paragraph never weighs.",
  };

  BANK["vx6-mx1"] = {
    id: "vx6-mx1", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Four numbered gaps appear in the paragraph. Choose the option whose four words fill the gaps in order.\n\nThe guidance is (1) ____ where it needs to be firm and (2) ____ where it could safely be silent. It specifies in detail what must be recorded, and (3) ____ entirely on the question of what the record is for. The result is a document that is (4) ____ to comply with and impossible to use.",
    options: ["vague / prescriptive / silent / easy", "prescriptive / vague / silent / easy", "vague / silent / prescriptive / easy", "prescriptive / silent / vague / easy"],
    answer: 0,
    explanation: "Key Concept: The two halves of the first sentence are named by the two clauses that follow: the guidance specifies in detail what must be recorded, and says nothing about purpose. So gap 1 must be weak because the sentence says firm was needed, and gap 3 must be the silence. Gap 4 is set by \"impossible to use\", which implies the opposite of impossible in the other half.\nStep-by-Step Solution: the guidance is vague where firmness was needed, prescriptive where silence would have been safe, silent on purpose, and easy to comply with.\nExam Trap: Options 2, 3 and 4 are all sequences of the same three words, so only the gap each one is assigned to separates them. Option 2 makes the guidance prescriptive where it needs to be firm, which agrees with itself and leaves the sentence without its contrast. The item is insoluble without reading all four clauses, which is what a four-word option is for.",
  };

  BANK["vx6-q01"] = {
    id: "vx6-q01", topic: "Paragraph Completion", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Complete the paragraph by choosing the sentence that best follows.\nThe regulator fined the firm for a disclosure failure and published the decision in full. The publication was welcomed by campaigners and it changed nothing. The firm’s competitors read the decision, adjusted their own disclaimers to match it exactly, and continued the practice the decision had criticised. __________",
    options: [
      "The firm has since appealed against the decision and the appeal is still pending.",
      "Fines of this size are too small to deter firms of this size from repeating the practice.",
      "What was published was a boundary, and a published boundary can be walked up to without being crossed.",
      "Campaigners have called for larger fines in similar cases since the decision was published."
    ],
    answer: 2,
    explanation: "Key Concept: The paragraph reports that publication enabled precise avoidance, and the completion must name that consequence.\nStep-by-Step Solution: competitors adjusting disclaimers to match the decision exactly is walking up to a published boundary, and option 3 states it.\nExam Trap: Option 2 is the standard complaint and does not explain why competitors changed their disclaimers. The paragraph is about information, not deterrence.",
  };

  BANK["vx6-q02"] = {
    id: "vx6-q02", topic: "Paragraph Completion", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Complete the paragraph by choosing the sentence that best fills the gap in the middle.\nThe inquiry was given eighteen months and finished in fourteen, which was widely reported as efficiency. __________. The report had examined the documents that were easiest to obtain and had not sought the ones held by the two parties who refused to cooperate, and the refusal was noted in a footnote.",
    options: [
      "The two parties who refused to cooperate have been criticised by campaigners since.",
      "The report runs to three hundred pages, is publicly available and has been widely read.",
      "Inquiries rarely finish ahead of the schedule they were given at the outset.",
      "Speed in an inquiry is a decision about what not to examine, and that decision is invisible in the report."
    ],
    answer: 3,
    explanation: "Key Concept: The gap must convert the reported efficiency into a cost, so that the following sentences read as evidence for it.\nStep-by-Step Solution: option 4 supplies the general claim, and the next two sentences give the specific decision about what was not examined.\nExam Trap: Option 1 is a fact from the same story and is about blame rather than about the inquiry’s scope. Option 3 is a generalisation that would not connect the efficiency to the missing documents.",
  };

  BANK["vx6-q03"] = {
    id: "vx6-q03", topic: "Paragraph Summary", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which option best summarises the paragraph?\nInternal audits are usually justified as a check on management, and as a check they are compromised from the start, since the auditor is paid by the organisation she audits and reports to the people she examines. The defence that survives is not independence but memory. An audit creates a record of what was true on a date, and the record outlasts everyone who signed it. A management that knows a record exists behaves differently from one that does not, and the difference does not depend on the auditor being independent.",
    options: [
      "Auditors should report to the board of directors rather than to the management they examine.",
      "Internal audits are worthless, since the auditors are not independent of the management.",
      "The value of an internal audit lies less in independent checking than in the durable record.",
      "External audits should replace internal ones wherever a company can afford to commission them."
    ],
    answer: 2,
    explanation: "Key Concept: The paragraph grants the independence problem and relocates the value in the record.\nStep-by-Step Solution: \"The defence that survives is not independence but memory\" is the thesis, and the closing clause says the difference does not depend on independence.\nExam Trap: Option 2 makes only the concession, which the paragraph grants in order to move past it. Option 1 is a structural remedy the passage does not propose.",
  };

  BANK["vx6-q04"] = {
    id: "vx6-q04", topic: "Paragraph Summary", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which option best summarises the paragraph?\nPilot programmes are recommended because they test a policy at small scale before it is adopted everywhere, and the recommendation misunderstands what a pilot tests. A pilot tests whether a policy can be delivered by an organisation that knows it is being watched. The watching is not incidental: a programme under observation attracts attention, its problems are escalated faster, and the people running it are the ones who volunteered. A successful pilot therefore establishes the best case, and the best case is not the question a national rollout needs answered.",
    options: [
      "Pilot programmes are too expensive to be worth running before a national rollout is attempted.",
      "A pilot tests delivery under conditions of scrutiny and self-selection, so its success does not predict a rollout.",
      "Pilots should be run without publicity, so that they reflect the conditions of an ordinary programme.",
      "National rollouts should always begin with a pilot programme, whatever the design of that pilot."
    ],
    answer: 1,
    explanation: "Key Concept: The paragraph identifies two ways a pilot is unrepresentative and draws the conclusion about prediction.\nStep-by-Step Solution: being watched and being run by volunteers are the two conditions, and \"establishes the best case\" is the conclusion.\nExam Trap: Option 3 is a remedy that would only remove one of the two conditions, and the author does not propose it. Option 4 restates the recommendation the passage is qualifying.",
  };

  BANK["vx6-j1"] = {
    id: "vx6-j1", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as four letters, for example A B C D.\n\nA. An expert who is asked a question outside her domain will answer it, and the answer will be as confident as the ones inside it.\nB. The distinction is invisible to the expert herself, which is what makes the question worth asking.\nC. This is why committees should ask not whether an expert is confident but which of her answers rest on cases she has seen.\nD. The confidence is not dishonesty: it is the same disposition that makes her useful inside the domain, applied where it has no basis.",
    answerText: "ADCB",
    traps: ["ACDB", "DACB", "ADBC"],
    explanation: "Key Concept: A claim about transfer of confidence, its explanation, the procedural consequence, and the reason the consequence is necessary.\nStep-by-Step Solution: \"The confidence\" in the second refers to the answer in the first. \"This is why\" in the third draws the procedural point, and the fourth explains why the procedure is not redundant.\nExam Trap: The third sentence reads as a conclusion to open with. First, it recommends a practice whose justification the paragraph has not yet given.",
  };

  BANK["vx6-j2"] = {
    id: "vx6-j2", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as four letters, for example A B C D.\n\nA. Organisations learn from mistakes only when the mistake is attributed to a process rather than to a person.\nB. Attribution to a process is slow, and it requires someone to accept that the fault was designed in.\nC. Attribution to a person is faster and more satisfying, and it closes the question.\nD. This is why the organisations that learn well are usually the ones that have made accepting that conclusion a condition of seniority.",
    answerText: "ACBD",
    traps: ["ABCD", "CABD", "ACDB"],
    explanation: "Key Concept: A condition, the attractive alternative, the cost of the condition, and the institutional consequence.\nStep-by-Step Solution: the second and third sentences give the two attributions in the order the first announced them. \"This is why\" in the fourth draws on the third, which is the difficult one.\nExam Trap: The fourth sentence is the generalisation and reads like an opening. First, it refers to a conclusion that has not been stated, and \"accepting that conclusion\" has no antecedent.",
  };

  BANK["vx6-j3"] = {
    id: "vx6-j3", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as four letters, for example A B C D.\n\nA. The remedy is not clearer language, since clearer language does not supply the reason that was never established.\nB. It is to require the decision-maker to give the account, which changes what gets decided.\nC. A policy that cannot be explained to the people it affects has usually been designed by people who did not have to explain it.\nD. This is not a failure of drafting. It is a predictable result of a division of labour in which the people who decide and the people who answer for the decision are different people.",
    answerText: "CDAB",
    traps: ["CADB", "DCAB", "CDBA"],
    explanation: "Key Concept: A diagnosis, its structural cause, the rejection of the obvious remedy, and the remedy that follows.\nStep-by-Step Solution: \"This is not a failure of drafting\" refers back to the diagnosis. The third rejects clearer language, and \"It is to require\" in the fourth supplies the alternative.\nExam Trap: The third sentence is a clean, quotable rejection and attracts readers as an opening. First, it rejects a remedy for a problem the paragraph has not yet described.",
  };

  BANK["vx6-j4"] = {
    id: "vx6-j4", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as four letters, for example A B C D.\n\nA. The inaccuracy objection is weaker than it looks, because a number that is known to be approximate can still be used approximately.\nB. So the objection that matters is about what publication does to the service, not about what the number says about it.\nC. It is that a published number becomes the description of the service, and a description is what the service will be managed to become.\nD. The strongest argument against publishing performance data is not that it is inaccurate.",
    answerText: "DCAB",
    traps: ["DACB", "CDAB", "DCBA"],
    explanation: "Key Concept: A rejected objection, the objection that replaces it, an explanation of why the first is weak, and a summary of the difference.\nStep-by-Step Solution: \"It is\" in the second supplies the stronger objection to the one rejected in the first. The third explains the rejection, and the fourth marks the contrast with \"So\".\nExam Trap: The third sentence is a self-contained argument and reads like an opening. First, it defends a position before the paragraph has said what position is being defended.",
  };

  BANK["vx6-j5"] = {
    id: "vx6-j5", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as four letters, for example A B C D.\n\nA. An organisation that wants better decisions can therefore get them by asking for the reason, and it will pay for them in the number of decisions it makes.\nB. A requirement that a decision be justified in writing changes the decision, and it changes it before the writing begins.\nC. This is the reason such requirements are resisted by people who have nothing to hide.\nD. The resistance is not to the paperwork; it is to the discovery, at the moment of deciding, that the reason is insufficient.",
    answerText: "BCDA",
    traps: ["BDCA", "CBDA", "BCAD"],
    explanation: "Key Concept: A claim, its explanation of resistance, a correction of the obvious reading of that resistance, and the institutional consequence.\nStep-by-Step Solution: \"This is the reason\" in the second refers to the change described in the first. The third corrects what the resistance is about, and the fourth draws the trade-off from it.\nExam Trap: The second sentence is short and reads like an opening thesis. First, its \"This\" has no antecedent, and the paragraph opens by explaining a resistance it has not described.",
  };

  BANK["va1-a1"] = {
    id: "va1-a1", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author’s description of a price as a “compressed report” is used to make the point that:",
    options: ["a price transmits dispersed knowledge without requiring anyone to reconstruct it", "prices are unreliable because compression loses detail", "markets cannot function without a central authority to interpret prices", "prices are accurate because they are based on complete information"],
    answer: 0,
    explanation: "Key Concept: The phrase describes a mechanism, and the sentence after it states the mechanism’s virtue.\nStep-by-Step Solution: “its virtue is precisely that no single mind needs to reconstruct them”. Compression here is the feature, not a loss, because the point of the price is to be usable without being unpacked.\nExam Trap: Option 4 reverses the passage: Hayek’s claim is that nobody holds the complete information. Option 2 reads “compression” as censorship, which is the opposite of what the sentence says.",
    evidence: "Each price is a compressed report on millions of decisions, and its virtue is precisely that no single mind needs to reconstruct them.",
    passage: "The claim that markets aggregate information rests on a condition that is rarely stated: that the information is already held by someone, in a form that can be acted upon. Hayek's argument was not that prices conjure knowledge but that they transmit the dispersed knowledge of participants who never meet. Each price is a compressed report on millions of decisions, and its virtue is precisely that no single mind needs to reconstruct them.\n\nThe argument is often extended beyond what it will carry. If prices compress dispersed knowledge, the extension runs, then anything with a price has been judged by a competent crowd. But a price reports only what people were willing to act on, and people act on what they can see. Where the consequences of a decision fall on parties who are not present at the transaction - the downstream river, the next decade, the patient who will need the drug after the patent expires - their knowledge has no route into the price. The compression is not biased against them; it is simply silent about them, and the silence is indistinguishable from a judgement that they do not matter.\n\nThis is why the discovery of externalities is so often described in the language of surprise. The price was working exactly as advertised; what failed was the assumption that the relevant knowledge had a route to the market. Economists then speak of an information problem, which is accurate, and of market failure, which is a misleading name for a mismatch between the boundary of the transaction and the boundary of the consequence.\n\nNone of this makes central planning superior, and Hayek's deeper point survives: no authority could gather what the price system transmits, because much of it is not a fact that exists until someone acts. But a defence of markets that treats every price as a verdict has stopped defending the argument and started worshipping its output. The useful posture is narrower and more uncomfortable: prices are extraordinary devices for aggregating what participants know, and they are structurally silent about what participants cannot see. Both halves are part of the same mechanism."
  };

  BANK["va1-a2"] = {
    id: "va1-a2", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author argues that the price mechanism is “silent” about parties outside a transaction because:",
    options: [
      "those parties are deliberately excluded by the parties to the trade",
      "their knowledge has no route into a transaction whose consequences fall on them",
      "they lack the technical expertise needed to express a preference about it",
      "prices in such markets are set by regulators who ignore their interests"
    ],
    answer: 1,
    explanation: "Key Concept: The paragraph lists the examples and then states the common reason.\nStep-by-Step Solution: “their knowledge has no route into the price” — the mechanism is not hostile but structurally uninformed, and “the silence is indistinguishable from a judgement that they do not matter”.\nExam Trap: Option 1 is the natural inference from “silent” and is exactly what the author denies: “The compression is not biased against them.”",
    evidence: "their knowledge has no route into the price",
    passage: "The claim that markets aggregate information rests on a condition that is rarely stated: that the information is already held by someone, in a form that can be acted upon. Hayek's argument was not that prices conjure knowledge but that they transmit the dispersed knowledge of participants who never meet. Each price is a compressed report on millions of decisions, and its virtue is precisely that no single mind needs to reconstruct them.\n\nThe argument is often extended beyond what it will carry. If prices compress dispersed knowledge, the extension runs, then anything with a price has been judged by a competent crowd. But a price reports only what people were willing to act on, and people act on what they can see. Where the consequences of a decision fall on parties who are not present at the transaction - the downstream river, the next decade, the patient who will need the drug after the patent expires - their knowledge has no route into the price. The compression is not biased against them; it is simply silent about them, and the silence is indistinguishable from a judgement that they do not matter.\n\nThis is why the discovery of externalities is so often described in the language of surprise. The price was working exactly as advertised; what failed was the assumption that the relevant knowledge had a route to the market. Economists then speak of an information problem, which is accurate, and of market failure, which is a misleading name for a mismatch between the boundary of the transaction and the boundary of the consequence.\n\nNone of this makes central planning superior, and Hayek's deeper point survives: no authority could gather what the price system transmits, because much of it is not a fact that exists until someone acts. But a defence of markets that treats every price as a verdict has stopped defending the argument and started worshipping its output. The useful posture is narrower and more uncomfortable: prices are extraordinary devices for aggregating what participants know, and they are structurally silent about what participants cannot see. Both halves are part of the same mechanism."
  };

  BANK["va1-a3"] = {
    id: "va1-a3", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author calls “market failure” a “misleading name” because the phenomenon described is really:",
    options: [
      "a mismatch between the boundary of the transaction and of the consequence",
      "a failure of economists to measure prices accurately in the first place",
      "an argument for replacing markets with some form of central planning",
      "a failure of competition between firms in the market in question"
    ],
    answer: 0,
    explanation: "Key Concept: The passage supplies the alternative description in the same sentence as the criticism.\nStep-by-Step Solution: “a misleading name for a mismatch between the boundary of the transaction and the boundary of the consequence”.\nExam Trap: Option 3 is the inference many readers supply, and the next paragraph rules it out: “None of this makes central planning superior.”",
    evidence: "which is a misleading name for a mismatch between the boundary of the transaction and the boundary of the consequence",
    passage: "The claim that markets aggregate information rests on a condition that is rarely stated: that the information is already held by someone, in a form that can be acted upon. Hayek's argument was not that prices conjure knowledge but that they transmit the dispersed knowledge of participants who never meet. Each price is a compressed report on millions of decisions, and its virtue is precisely that no single mind needs to reconstruct them.\n\nThe argument is often extended beyond what it will carry. If prices compress dispersed knowledge, the extension runs, then anything with a price has been judged by a competent crowd. But a price reports only what people were willing to act on, and people act on what they can see. Where the consequences of a decision fall on parties who are not present at the transaction - the downstream river, the next decade, the patient who will need the drug after the patent expires - their knowledge has no route into the price. The compression is not biased against them; it is simply silent about them, and the silence is indistinguishable from a judgement that they do not matter.\n\nThis is why the discovery of externalities is so often described in the language of surprise. The price was working exactly as advertised; what failed was the assumption that the relevant knowledge had a route to the market. Economists then speak of an information problem, which is accurate, and of market failure, which is a misleading name for a mismatch between the boundary of the transaction and the boundary of the consequence.\n\nNone of this makes central planning superior, and Hayek's deeper point survives: no authority could gather what the price system transmits, because much of it is not a fact that exists until someone acts. But a defence of markets that treats every price as a verdict has stopped defending the argument and started worshipping its output. The useful posture is narrower and more uncomfortable: prices are extraordinary devices for aggregating what participants know, and they are structurally silent about what participants cannot see. Both halves are part of the same mechanism."
  };

  BANK["va1-a4"] = {
    id: "va1-a4", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "In the final paragraph, “stopped defending the argument and started worshipping its output” suggests that some defenders of markets:",
    options: [
      "have misunderstood what Hayek wrote about dispersed information",
      "have become hostile to economic theory and to its practitioners",
      "have abandoned markets in favour of planning without saying so",
      "treat every price as a correct verdict rather than as a limited instrument"
    ],
    answer: 3,
    explanation: "Key Concept: The metaphor contrasts a defence with a veneration.\nStep-by-Step Solution: The sentence is preceded by “a defence of markets that treats every price as a verdict”. The failure is treating an instrument as an oracle.\nExam Trap: Option 1 is close but too narrow: the criticism is of a posture towards prices, not of a misreading of one author.",
    evidence: "a defence of markets that treats every price as a verdict",
    passage: "The claim that markets aggregate information rests on a condition that is rarely stated: that the information is already held by someone, in a form that can be acted upon. Hayek's argument was not that prices conjure knowledge but that they transmit the dispersed knowledge of participants who never meet. Each price is a compressed report on millions of decisions, and its virtue is precisely that no single mind needs to reconstruct them.\n\nThe argument is often extended beyond what it will carry. If prices compress dispersed knowledge, the extension runs, then anything with a price has been judged by a competent crowd. But a price reports only what people were willing to act on, and people act on what they can see. Where the consequences of a decision fall on parties who are not present at the transaction - the downstream river, the next decade, the patient who will need the drug after the patent expires - their knowledge has no route into the price. The compression is not biased against them; it is simply silent about them, and the silence is indistinguishable from a judgement that they do not matter.\n\nThis is why the discovery of externalities is so often described in the language of surprise. The price was working exactly as advertised; what failed was the assumption that the relevant knowledge had a route to the market. Economists then speak of an information problem, which is accurate, and of market failure, which is a misleading name for a mismatch between the boundary of the transaction and the boundary of the consequence.\n\nNone of this makes central planning superior, and Hayek's deeper point survives: no authority could gather what the price system transmits, because much of it is not a fact that exists until someone acts. But a defence of markets that treats every price as a verdict has stopped defending the argument and started worshipping its output. The useful posture is narrower and more uncomfortable: prices are extraordinary devices for aggregating what participants know, and they are structurally silent about what participants cannot see. Both halves are part of the same mechanism."
  };

  BANK["va1-a5"] = {
    id: "va1-a5", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which of the following, if true, would most strengthen the author’s argument?",
    options: [
      "Consumers frequently ignore price signals when they make ordinary purchases.",
      "Firms that pollute a river are usually unaware of the damage they cause downstream.",
      "Where downstream users hold enforceable rights, prices begin to reflect their losses.",
      "Central planners have historically collected more information than markets do."
    ],
    answer: 2,
    explanation: "Key Concept: Confirm the mechanism the author names, which is that excluded parties have no route into the price.\nStep-by-Step Solution: If giving those parties a route causes the price to change, the silence was caused by the absence of a route rather than by the parties having nothing to say.\nExam Trap: Option 2 is consistent with the passage but explains nothing about prices. Option 4 would count against Hayek and the author does not accept it.",
    evidence: "their knowledge has no route into the price",
    passage: "The claim that markets aggregate information rests on a condition that is rarely stated: that the information is already held by someone, in a form that can be acted upon. Hayek's argument was not that prices conjure knowledge but that they transmit the dispersed knowledge of participants who never meet. Each price is a compressed report on millions of decisions, and its virtue is precisely that no single mind needs to reconstruct them.\n\nThe argument is often extended beyond what it will carry. If prices compress dispersed knowledge, the extension runs, then anything with a price has been judged by a competent crowd. But a price reports only what people were willing to act on, and people act on what they can see. Where the consequences of a decision fall on parties who are not present at the transaction - the downstream river, the next decade, the patient who will need the drug after the patent expires - their knowledge has no route into the price. The compression is not biased against them; it is simply silent about them, and the silence is indistinguishable from a judgement that they do not matter.\n\nThis is why the discovery of externalities is so often described in the language of surprise. The price was working exactly as advertised; what failed was the assumption that the relevant knowledge had a route to the market. Economists then speak of an information problem, which is accurate, and of market failure, which is a misleading name for a mismatch between the boundary of the transaction and the boundary of the consequence.\n\nNone of this makes central planning superior, and Hayek's deeper point survives: no authority could gather what the price system transmits, because much of it is not a fact that exists until someone acts. But a defence of markets that treats every price as a verdict has stopped defending the argument and started worshipping its output. The useful posture is narrower and more uncomfortable: prices are extraordinary devices for aggregating what participants know, and they are structurally silent about what participants cannot see. Both halves are part of the same mechanism."
  };

  BANK["va1-a6"] = {
    id: "va1-a6", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The passage’s overall stance can best be described as:",
    options: ["a neutral summary of competing views on market efficiency", "a defence of central planning against Hayek", "a rejection of the price system as a source of information", "a defence of the price system that insists on its limits"],
    answer: 3,
    explanation: "Key Concept: Stance is assembled from what is affirmed and what is criticised.\nStep-by-Step Solution: The author calls prices “extraordinary devices” and says Hayek’s “deeper point survives”, while insisting they are “structurally silent” about some things. Both halves are affirmed.\nExam Trap: Option 3 seizes on the criticism and discards the defence; option 1 ignores the author’s clear commitments.",
    evidence: "prices are extraordinary devices for aggregating what participants know, and they are structurally silent about what participants cannot see",
    passage: "The claim that markets aggregate information rests on a condition that is rarely stated: that the information is already held by someone, in a form that can be acted upon. Hayek's argument was not that prices conjure knowledge but that they transmit the dispersed knowledge of participants who never meet. Each price is a compressed report on millions of decisions, and its virtue is precisely that no single mind needs to reconstruct them.\n\nThe argument is often extended beyond what it will carry. If prices compress dispersed knowledge, the extension runs, then anything with a price has been judged by a competent crowd. But a price reports only what people were willing to act on, and people act on what they can see. Where the consequences of a decision fall on parties who are not present at the transaction - the downstream river, the next decade, the patient who will need the drug after the patent expires - their knowledge has no route into the price. The compression is not biased against them; it is simply silent about them, and the silence is indistinguishable from a judgement that they do not matter.\n\nThis is why the discovery of externalities is so often described in the language of surprise. The price was working exactly as advertised; what failed was the assumption that the relevant knowledge had a route to the market. Economists then speak of an information problem, which is accurate, and of market failure, which is a misleading name for a mismatch between the boundary of the transaction and the boundary of the consequence.\n\nNone of this makes central planning superior, and Hayek's deeper point survives: no authority could gather what the price system transmits, because much of it is not a fact that exists until someone acts. But a defence of markets that treats every price as a verdict has stopped defending the argument and started worshipping its output. The useful posture is narrower and more uncomfortable: prices are extraordinary devices for aggregating what participants know, and they are structurally silent about what participants cannot see. Both halves are part of the same mechanism."
  };

  BANK["va1-b1"] = {
    id: "va1-b1", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author’s central claim about instruments is that they:",
    options: ["are studied by historians only when ideas fail to explain change", "have replaced ideas as the subject matter of the history of science", "are neutral tools whose influence on research is minimal", "determine what a discipline can ask, and therefore what it can discover"],
    answer: 3,
    explanation: "Key Concept: The first paragraph states the claim and then restates it as a chain.\nStep-by-Step Solution: “What a discipline can see is decided by what it can measure, and what it can measure is decided by what it has built.” The claim is causal, from building to inquiry.\nExam Trap: Option 2 confuses a change in what historians study with the author’s claim about what instruments do.",
    evidence: "What a discipline can see is decided by what it can measure, and what it can measure is decided by what it has built.",
    passage: "For most of the twentieth century, the history of a discipline was written as a history of its ideas, with instruments relegated to a chapter on method. The instruments were thought to be neutral: a telescope does not have opinions. Recent scholarship has reversed the priority, and the reversal is more interesting than a change of fashion. What a discipline can see is decided by what it can measure, and what it can measure is decided by what it has built.\n\nConsider the transition from the descriptive to the experimental in the study of vision. Once a stimulus could be presented for forty milliseconds and the subject's response timed to the millisecond, a whole class of questions - about what is perceived before it is identified, about the order in which features are bound - became askable. They had not been unasked because nobody thought of them. They had been unaskable, because the apparatus to ask them did not exist, and a question that cannot be answered is quickly reclassified as uninteresting.\n\nThis has an uncomfortable consequence for how we read the past. A discipline's failures look, in retrospect, like failures of imagination. More often they were failures of instrumentation, and the imagination was present but idle because it had nothing to work with. We congratulate ourselves on seeing what our predecessors missed, when the honest description is that we are standing on equipment they did not have.\n\nThe consequence for the present is harder to accept. The questions our own instruments cannot reach are invisible to us in a way that no amount of cleverness repairs, and we cannot enumerate them, because enumerating them would require the very apparatus we lack. The most we can do is notice where our questions cluster around what our machines do well, and treat that clustering as a warning rather than a research programme."
  };

  BANK["va1-b2"] = {
    id: "va1-b2", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The vision-research example is used to show that some questions were:",
    options: ["abandoned because they required subjects to be deceived", "uninteresting to earlier researchers", "unaskable because the apparatus to answer them did not exist", "answered by accident before they were formulated"],
    answer: 2,
    explanation: "Key Concept: The paragraph itself corrects the “uninteresting” reading.\nStep-by-Step Solution: “They had not been unasked because nobody thought of them. They had been unaskable, because the apparatus to ask them did not exist.”\nExam Trap: Option 2 is the explanation the sentence explicitly rejects.",
    evidence: "They had been unaskable, because the apparatus to ask them did not exist",
    passage: "For most of the twentieth century, the history of a discipline was written as a history of its ideas, with instruments relegated to a chapter on method. The instruments were thought to be neutral: a telescope does not have opinions. Recent scholarship has reversed the priority, and the reversal is more interesting than a change of fashion. What a discipline can see is decided by what it can measure, and what it can measure is decided by what it has built.\n\nConsider the transition from the descriptive to the experimental in the study of vision. Once a stimulus could be presented for forty milliseconds and the subject's response timed to the millisecond, a whole class of questions - about what is perceived before it is identified, about the order in which features are bound - became askable. They had not been unasked because nobody thought of them. They had been unaskable, because the apparatus to ask them did not exist, and a question that cannot be answered is quickly reclassified as uninteresting.\n\nThis has an uncomfortable consequence for how we read the past. A discipline's failures look, in retrospect, like failures of imagination. More often they were failures of instrumentation, and the imagination was present but idle because it had nothing to work with. We congratulate ourselves on seeing what our predecessors missed, when the honest description is that we are standing on equipment they did not have.\n\nThe consequence for the present is harder to accept. The questions our own instruments cannot reach are invisible to us in a way that no amount of cleverness repairs, and we cannot enumerate them, because enumerating them would require the very apparatus we lack. The most we can do is notice where our questions cluster around what our machines do well, and treat that clustering as a warning rather than a research programme."
  };

  BANK["va1-b3"] = {
    id: "va1-b3", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "“A question that cannot be answered is quickly reclassified as uninteresting” is best read as:",
    options: ["a defence of the view that some questions are meaningless", "a criticism of the vision researchers", "a claim about how research communities come to describe their own limits", "evidence that researchers avoid difficult work"],
    answer: 3,
    explanation: "Key Concept: The sentence explains a social process by which a technical limit becomes an intellectual judgement.\nStep-by-Step Solution: The reclassification turns a limit of apparatus into a verdict about significance, which is why later generations misread their predecessors.\nExam Trap: Option 4 attributes motive to individuals; the sentence describes a collective drift.",
    evidence: "and a question that cannot be answered is quickly reclassified as uninteresting",
    passage: "For most of the twentieth century, the history of a discipline was written as a history of its ideas, with instruments relegated to a chapter on method. The instruments were thought to be neutral: a telescope does not have opinions. Recent scholarship has reversed the priority, and the reversal is more interesting than a change of fashion. What a discipline can see is decided by what it can measure, and what it can measure is decided by what it has built.\n\nConsider the transition from the descriptive to the experimental in the study of vision. Once a stimulus could be presented for forty milliseconds and the subject's response timed to the millisecond, a whole class of questions - about what is perceived before it is identified, about the order in which features are bound - became askable. They had not been unasked because nobody thought of them. They had been unaskable, because the apparatus to ask them did not exist, and a question that cannot be answered is quickly reclassified as uninteresting.\n\nThis has an uncomfortable consequence for how we read the past. A discipline's failures look, in retrospect, like failures of imagination. More often they were failures of instrumentation, and the imagination was present but idle because it had nothing to work with. We congratulate ourselves on seeing what our predecessors missed, when the honest description is that we are standing on equipment they did not have.\n\nThe consequence for the present is harder to accept. The questions our own instruments cannot reach are invisible to us in a way that no amount of cleverness repairs, and we cannot enumerate them, because enumerating them would require the very apparatus we lack. The most we can do is notice where our questions cluster around what our machines do well, and treat that clustering as a warning rather than a research programme."
  };

  BANK["va1-b4"] = {
    id: "va1-b4", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author says we should read past failures as failures of instrumentation rather than imagination because:",
    options: ["the imagination was present but had nothing to work with", "instruments are more expensive than ideas", "history of science is written by instrument makers", "imagination is not distributed evenly between generations"],
    answer: 0,
    explanation: "Key Concept: The correction has a precise form.\nStep-by-Step Solution: “More often they were failures of instrumentation, and the imagination was present but idle because it had nothing to work with.”\nExam Trap: Option 3 is a cynical reading the passage does not support; its complaint is about how we interpret the past, not about who writes it.",
    evidence: "the imagination was present but idle because it had nothing to work with",
    passage: "For most of the twentieth century, the history of a discipline was written as a history of its ideas, with instruments relegated to a chapter on method. The instruments were thought to be neutral: a telescope does not have opinions. Recent scholarship has reversed the priority, and the reversal is more interesting than a change of fashion. What a discipline can see is decided by what it can measure, and what it can measure is decided by what it has built.\n\nConsider the transition from the descriptive to the experimental in the study of vision. Once a stimulus could be presented for forty milliseconds and the subject's response timed to the millisecond, a whole class of questions - about what is perceived before it is identified, about the order in which features are bound - became askable. They had not been unasked because nobody thought of them. They had been unaskable, because the apparatus to ask them did not exist, and a question that cannot be answered is quickly reclassified as uninteresting.\n\nThis has an uncomfortable consequence for how we read the past. A discipline's failures look, in retrospect, like failures of imagination. More often they were failures of instrumentation, and the imagination was present but idle because it had nothing to work with. We congratulate ourselves on seeing what our predecessors missed, when the honest description is that we are standing on equipment they did not have.\n\nThe consequence for the present is harder to accept. The questions our own instruments cannot reach are invisible to us in a way that no amount of cleverness repairs, and we cannot enumerate them, because enumerating them would require the very apparatus we lack. The most we can do is notice where our questions cluster around what our machines do well, and treat that clustering as a warning rather than a research programme."
  };

  BANK["va1-b5"] = {
    id: "va1-b5", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The final paragraph suggests that the questions our instruments cannot reach are:",
    options: [
      "fewer in number than the questions the instruments can reach",
      "impossible for us to enumerate, because listing them would need the apparatus we lack",
      "the most important questions a discipline could be asking of itself",
      "a problem that would be solved by better funding of instrumentation"
    ],
    answer: 1,
    explanation: "Key Concept: The paragraph reasons about a limit that cannot be surveyed from inside.\nStep-by-Step Solution: “we cannot enumerate them, because enumerating them would require the very apparatus we lack”.\nExam Trap: Option 1 is a quantitative claim the passage never makes, and option 3 asserts a value judgement it carefully avoids.",
    evidence: "we cannot enumerate them, because enumerating them would require the very apparatus we lack",
    passage: "For most of the twentieth century, the history of a discipline was written as a history of its ideas, with instruments relegated to a chapter on method. The instruments were thought to be neutral: a telescope does not have opinions. Recent scholarship has reversed the priority, and the reversal is more interesting than a change of fashion. What a discipline can see is decided by what it can measure, and what it can measure is decided by what it has built.\n\nConsider the transition from the descriptive to the experimental in the study of vision. Once a stimulus could be presented for forty milliseconds and the subject's response timed to the millisecond, a whole class of questions - about what is perceived before it is identified, about the order in which features are bound - became askable. They had not been unasked because nobody thought of them. They had been unaskable, because the apparatus to ask them did not exist, and a question that cannot be answered is quickly reclassified as uninteresting.\n\nThis has an uncomfortable consequence for how we read the past. A discipline's failures look, in retrospect, like failures of imagination. More often they were failures of instrumentation, and the imagination was present but idle because it had nothing to work with. We congratulate ourselves on seeing what our predecessors missed, when the honest description is that we are standing on equipment they did not have.\n\nThe consequence for the present is harder to accept. The questions our own instruments cannot reach are invisible to us in a way that no amount of cleverness repairs, and we cannot enumerate them, because enumerating them would require the very apparatus we lack. The most we can do is notice where our questions cluster around what our machines do well, and treat that clustering as a warning rather than a research programme."
  };

  BANK["va1-b6"] = {
    id: "va1-b6", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which of the following best captures the warning in the last sentence?",
    options: [
      "A research programme that clusters where machines are strong may be avoiding what is invisible.",
      "Researchers should describe their instruments in neutral and careful terms.",
      "The history of a discipline should leave its equipment out of the account.",
      "Instruments should be replaced more frequently than they currently are."
    ],
    answer: 0,
    explanation: "Key Concept: “Treat that clustering as a warning” needs unpacking, and the warning is about what clustering hides.\nStep-by-Step Solution: Questions cluster around what the machines do well; the danger is that the cluster looks like the whole field rather than like the edge of what can be seen.\nExam Trap: Option 4 is a plausible response but not the point, which concerns noticing a pattern rather than a remedy.",
    evidence: "treat that clustering as a warning rather than a research programme",
    passage: "For most of the twentieth century, the history of a discipline was written as a history of its ideas, with instruments relegated to a chapter on method. The instruments were thought to be neutral: a telescope does not have opinions. Recent scholarship has reversed the priority, and the reversal is more interesting than a change of fashion. What a discipline can see is decided by what it can measure, and what it can measure is decided by what it has built.\n\nConsider the transition from the descriptive to the experimental in the study of vision. Once a stimulus could be presented for forty milliseconds and the subject's response timed to the millisecond, a whole class of questions - about what is perceived before it is identified, about the order in which features are bound - became askable. They had not been unasked because nobody thought of them. They had been unaskable, because the apparatus to ask them did not exist, and a question that cannot be answered is quickly reclassified as uninteresting.\n\nThis has an uncomfortable consequence for how we read the past. A discipline's failures look, in retrospect, like failures of imagination. More often they were failures of instrumentation, and the imagination was present but idle because it had nothing to work with. We congratulate ourselves on seeing what our predecessors missed, when the honest description is that we are standing on equipment they did not have.\n\nThe consequence for the present is harder to accept. The questions our own instruments cannot reach are invisible to us in a way that no amount of cleverness repairs, and we cannot enumerate them, because enumerating them would require the very apparatus we lack. The most we can do is notice where our questions cluster around what our machines do well, and treat that clustering as a warning rather than a research programme."
  };

  BANK["va1-c1"] = {
    id: "va1-c1", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author’s main objection to the precautionary principle as usually stated is that it:",
    options: [
      "demands far more evidence than a regulator could reasonably collect",
      "has no stopping rule, and therefore becomes a rule about inaction",
      "is supported only by people who distrust science as an institution",
      "cannot be applied to drugs, since their effects are never certain"
    ],
    answer: 1,
    explanation: "Key Concept: The objection is stated in the first paragraph and named precisely.\nStep-by-Step Solution: “applied without a stopping rule, is not a rule about action at all but a rule about inaction, and inaction has consequences too”.\nExam Trap: Option 1 is the opposite complaint — that the principle asks for too little evidence in some cases — and the passage does not make it.",
    evidence: "is not a rule about action at all but a rule about inaction, and inaction has consequences too",
    passage: "The precautionary principle is usually stated as a rule about action: where the consequences of an activity are uncertain and potentially serious, the burden of proof falls on those who would proceed. Stated this way it sounds like caution, and caution is hard to argue with. The difficulty is that the principle, applied without a stopping rule, is not a rule about action at all but a rule about inaction, and inaction has consequences too.\n\nA regulator who refuses to approve a drug avoids the harm the drug might do and accepts the harm the disease will do. The second harm is not hypothetical and it is not borne by a diffuse public; it is borne by identifiable patients, on a schedule. Yet the asymmetry of the two harms in public argument is nearly total, because the harm from acting can be attributed to a decision while the harm from not acting is attributed to nature. This is a fact about how blame is assigned, not about which harm is larger.\n\nThe principle is most defensible where it is least often invoked in that form: as a rule about evidence rather than about permission. Where the costs of being wrong are irreversible, it is reasonable to demand more evidence before proceeding, and to say what evidence would be sufficient. That version has a stopping rule, because it names the condition under which proceeding becomes justified. The version that names no such condition cannot distinguish between a situation that needs more study and one that needs a decision now.\n\nNone of this is an argument for confidence. The point is structural: a principle that only ever counsels delay will systematically favour the status quo, and the status quo is not neutral merely because it is already in place. Whatever harm the present arrangement is doing is being done continuously, and a framework that cannot weigh it is not cautious. It is merely slow, and slow is a choice."
  };

  BANK["va1-c2"] = {
    id: "va1-c2", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The drug example is used to show that:",
    options: [
      "the harms of inaction are real, identifiable and distributed over time",
      "pharmaceutical companies should not be regulated by the same body",
      "public argument about risk is usually irrational in its structure",
      "drug regulators are excessively cautious about approving new drugs"
    ],
    answer: 0,
    explanation: "Key Concept: The example supplies the two features the argument needs.\nStep-by-Step Solution: “it is borne by identifiable patients, on a schedule”, in contrast with the harm from acting, which the passage has already conceded.\nExam Trap: Option 4 overstates the target, and option 2 is the deregulatory inference the author never draws.",
    evidence: "it is borne by identifiable patients, on a schedule",
    passage: "The precautionary principle is usually stated as a rule about action: where the consequences of an activity are uncertain and potentially serious, the burden of proof falls on those who would proceed. Stated this way it sounds like caution, and caution is hard to argue with. The difficulty is that the principle, applied without a stopping rule, is not a rule about action at all but a rule about inaction, and inaction has consequences too.\n\nA regulator who refuses to approve a drug avoids the harm the drug might do and accepts the harm the disease will do. The second harm is not hypothetical and it is not borne by a diffuse public; it is borne by identifiable patients, on a schedule. Yet the asymmetry of the two harms in public argument is nearly total, because the harm from acting can be attributed to a decision while the harm from not acting is attributed to nature. This is a fact about how blame is assigned, not about which harm is larger.\n\nThe principle is most defensible where it is least often invoked in that form: as a rule about evidence rather than about permission. Where the costs of being wrong are irreversible, it is reasonable to demand more evidence before proceeding, and to say what evidence would be sufficient. That version has a stopping rule, because it names the condition under which proceeding becomes justified. The version that names no such condition cannot distinguish between a situation that needs more study and one that needs a decision now.\n\nNone of this is an argument for confidence. The point is structural: a principle that only ever counsels delay will systematically favour the status quo, and the status quo is not neutral merely because it is already in place. Whatever harm the present arrangement is doing is being done continuously, and a framework that cannot weigh it is not cautious. It is merely slow, and slow is a choice."
  };

  BANK["va1-c3"] = {
    id: "va1-c3", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "“The harm from not acting is attributed to nature” implies that our perceptions of the two harms differ because of:",
    options: [
      "the sheer sizes involved in the two kinds of harm being compared",
      "how blame is assigned rather than how large the harms are",
      "the number of people who are affected by each of the two harms",
      "the degree of scientific uncertainty that attaches to each harm"
    ],
    answer: 1,
    explanation: "Key Concept: The sentence after it tells you what the difference is a fact about.\nStep-by-Step Solution: “This is a fact about how blame is assigned, not about which harm is larger.”\nExam Trap: Option 1 is what the author is explicitly setting aside. Option 3 is about the scale of the harm and option 4 about its uncertainty; the passage is explicit that neither is what changes the perception.",
    evidence: "This is a fact about how blame is assigned, not about which harm is larger.",
    passage: "The precautionary principle is usually stated as a rule about action: where the consequences of an activity are uncertain and potentially serious, the burden of proof falls on those who would proceed. Stated this way it sounds like caution, and caution is hard to argue with. The difficulty is that the principle, applied without a stopping rule, is not a rule about action at all but a rule about inaction, and inaction has consequences too.\n\nA regulator who refuses to approve a drug avoids the harm the drug might do and accepts the harm the disease will do. The second harm is not hypothetical and it is not borne by a diffuse public; it is borne by identifiable patients, on a schedule. Yet the asymmetry of the two harms in public argument is nearly total, because the harm from acting can be attributed to a decision while the harm from not acting is attributed to nature. This is a fact about how blame is assigned, not about which harm is larger.\n\nThe principle is most defensible where it is least often invoked in that form: as a rule about evidence rather than about permission. Where the costs of being wrong are irreversible, it is reasonable to demand more evidence before proceeding, and to say what evidence would be sufficient. That version has a stopping rule, because it names the condition under which proceeding becomes justified. The version that names no such condition cannot distinguish between a situation that needs more study and one that needs a decision now.\n\nNone of this is an argument for confidence. The point is structural: a principle that only ever counsels delay will systematically favour the status quo, and the status quo is not neutral merely because it is already in place. Whatever harm the present arrangement is doing is being done continuously, and a framework that cannot weigh it is not cautious. It is merely slow, and slow is a choice."
  };

  BANK["va1-c4"] = {
    id: "va1-c4", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The version of the principle the author endorses is described as “about evidence rather than about permission” because it:",
    options: [
      "applies only where the costs of being wrong are reversible",
      "forbids any action wherever a risk of harm exists at all",
      "demands more evidence before proceeding and says what would suffice",
      "treats permission as a formality rather than as a decision"
    ],
    answer: 2,
    explanation: "Key Concept: The endorsed version is defined by what distinguishes it from the criticised one: a stopping rule.\nStep-by-Step Solution: “it is reasonable to demand more evidence before proceeding, and to say what evidence would be sufficient. That version has a stopping rule”.\nExam Trap: Option 1 reverses the condition: the author invokes the principle where costs are irreversible.",
    evidence: "it is reasonable to demand more evidence before proceeding, and to say what evidence would be sufficient",
    passage: "The precautionary principle is usually stated as a rule about action: where the consequences of an activity are uncertain and potentially serious, the burden of proof falls on those who would proceed. Stated this way it sounds like caution, and caution is hard to argue with. The difficulty is that the principle, applied without a stopping rule, is not a rule about action at all but a rule about inaction, and inaction has consequences too.\n\nA regulator who refuses to approve a drug avoids the harm the drug might do and accepts the harm the disease will do. The second harm is not hypothetical and it is not borne by a diffuse public; it is borne by identifiable patients, on a schedule. Yet the asymmetry of the two harms in public argument is nearly total, because the harm from acting can be attributed to a decision while the harm from not acting is attributed to nature. This is a fact about how blame is assigned, not about which harm is larger.\n\nThe principle is most defensible where it is least often invoked in that form: as a rule about evidence rather than about permission. Where the costs of being wrong are irreversible, it is reasonable to demand more evidence before proceeding, and to say what evidence would be sufficient. That version has a stopping rule, because it names the condition under which proceeding becomes justified. The version that names no such condition cannot distinguish between a situation that needs more study and one that needs a decision now.\n\nNone of this is an argument for confidence. The point is structural: a principle that only ever counsels delay will systematically favour the status quo, and the status quo is not neutral merely because it is already in place. Whatever harm the present arrangement is doing is being done continuously, and a framework that cannot weigh it is not cautious. It is merely slow, and slow is a choice."
  };

  BANK["va1-c5"] = {
    id: "va1-c5", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The claim that “the status quo is not neutral merely because it is already in place” is used to argue that:",
    options: [
      "existing arrangements are always harmful to somebody involved",
      "regulators are biased in favour of the industries they regulate",
      "change should be resisted until it has been proven entirely safe",
      "a framework that cannot weigh ongoing harm is not cautious but slow"
    ],
    answer: 3,
    explanation: "Key Concept: The sentence is the premise for the final judgement.\nStep-by-Step Solution: “Whatever harm the present arrangement is doing is being done continuously, and a framework that cannot weigh it is not cautious.”\nExam Trap: Option 1 turns a claim about neutrality into a claim about harm, which is stronger than the text.",
    evidence: "Whatever harm the present arrangement is doing is being done continuously, and a framework that cannot weigh it is not cautious.",
    passage: "The precautionary principle is usually stated as a rule about action: where the consequences of an activity are uncertain and potentially serious, the burden of proof falls on those who would proceed. Stated this way it sounds like caution, and caution is hard to argue with. The difficulty is that the principle, applied without a stopping rule, is not a rule about action at all but a rule about inaction, and inaction has consequences too.\n\nA regulator who refuses to approve a drug avoids the harm the drug might do and accepts the harm the disease will do. The second harm is not hypothetical and it is not borne by a diffuse public; it is borne by identifiable patients, on a schedule. Yet the asymmetry of the two harms in public argument is nearly total, because the harm from acting can be attributed to a decision while the harm from not acting is attributed to nature. This is a fact about how blame is assigned, not about which harm is larger.\n\nThe principle is most defensible where it is least often invoked in that form: as a rule about evidence rather than about permission. Where the costs of being wrong are irreversible, it is reasonable to demand more evidence before proceeding, and to say what evidence would be sufficient. That version has a stopping rule, because it names the condition under which proceeding becomes justified. The version that names no such condition cannot distinguish between a situation that needs more study and one that needs a decision now.\n\nNone of this is an argument for confidence. The point is structural: a principle that only ever counsels delay will systematically favour the status quo, and the status quo is not neutral merely because it is already in place. Whatever harm the present arrangement is doing is being done continuously, and a framework that cannot weigh it is not cautious. It is merely slow, and slow is a choice."
  };

  BANK["va1-c6"] = {
    id: "va1-c6", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The tone of the passage is best described as:",
    options: [
      "resigned to the impossibility of rational regulation of risk",
      "advocating deregulation across the whole field of public health",
      "analytical, pressing a distinction rather than taking a side on caution",
      "polemical against the people who invoke the principle in argument"
    ],
    answer: 2,
    explanation: "Key Concept: Distinguish a structural criticism from a policy position.\nStep-by-Step Solution: The author opens “None of this is an argument for confidence” and criticises a logical form — the missing stopping rule — not caution itself.\nExam Trap: Option 2 is what the drug example might suggest, but the passage repeatedly declines the conclusion that more risk-taking is warranted.",
    evidence: "None of this is an argument for confidence.",
    passage: "The precautionary principle is usually stated as a rule about action: where the consequences of an activity are uncertain and potentially serious, the burden of proof falls on those who would proceed. Stated this way it sounds like caution, and caution is hard to argue with. The difficulty is that the principle, applied without a stopping rule, is not a rule about action at all but a rule about inaction, and inaction has consequences too.\n\nA regulator who refuses to approve a drug avoids the harm the drug might do and accepts the harm the disease will do. The second harm is not hypothetical and it is not borne by a diffuse public; it is borne by identifiable patients, on a schedule. Yet the asymmetry of the two harms in public argument is nearly total, because the harm from acting can be attributed to a decision while the harm from not acting is attributed to nature. This is a fact about how blame is assigned, not about which harm is larger.\n\nThe principle is most defensible where it is least often invoked in that form: as a rule about evidence rather than about permission. Where the costs of being wrong are irreversible, it is reasonable to demand more evidence before proceeding, and to say what evidence would be sufficient. That version has a stopping rule, because it names the condition under which proceeding becomes justified. The version that names no such condition cannot distinguish between a situation that needs more study and one that needs a decision now.\n\nNone of this is an argument for confidence. The point is structural: a principle that only ever counsels delay will systematically favour the status quo, and the status quo is not neutral merely because it is already in place. Whatever harm the present arrangement is doing is being done continuously, and a framework that cannot weigh it is not cautious. It is merely slow, and slow is a choice."
  };

  BANK["va1-s01"] = {
    id: "va1-s01", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The committee’s report was praised for its candour but criticised for its ______: it named every failure and proposed nothing.",
    options: ["sterility", "brevity", "partiality", "frankness"],
    answer: 0,
    explanation: "Key Concept: “But” sets up a contrast with candour, and the colon supplies the evidence for the blank.\nStep-by-Step Solution: Naming every failure and proposing nothing is a thoroughness that produces nothing, which is what sterility names. The blank must be a fault, and a fault that coexists with frankness.\nExam Trap: “Brevity” is the reflex choice when a sentence says “nothing was done”, but brevity is about length and the report is described as naming every failure, which suggests the opposite.",
  };

  BANK["va1-s02"] = {
    id: "va1-s02", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Flying this simple aeroplane is a ______ for an experienced pilot.",
    options: ["child’s toy", "piece of cake", "left-handed game", "slice of cake"],
    answer: 1,
    explanation: "Key Concept: Idioms have fixed forms, and a substitution that is close in meaning is still wrong.\nStep-by-Step Solution: “A piece of cake” is the established idiom for something effortless. The task is easy, and this is how the idiom records it.\nExam Trap: “Slice of cake” sounds equivalent and is not an idiom at all; this exact confusion is used in real papers because it tests recognition rather than inference.",
  };

  BANK["va1-s03"] = {
    id: "va1-s03", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Leela is always inconsiderate with her colleagues; now that she has a rude superior, she is getting ______.",
    options: ["a taste of her own medicine", "an unpleasant medicine dose", "a dose of bitter medicine", "a spoon of her own medicine"],
    answer: 0,
    explanation: "Key Concept: The idiom is fixed, and the wrong versions are plausible paraphrases.\nStep-by-Step Solution: “A taste of her own medicine” is the established form for receiving the treatment one has given others.\nExam Trap: “A spoon of” and “a dose of bitter medicine” both convey the meaning and neither is the idiom; examiners use this because meaning alone will not select the answer.",
  };

  BANK["va1-s04"] = {
    id: "va1-s04", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The company’s new policy was introduced to ______ the worst abuses, not to eliminate them.",
    options: ["condone", "enumerate", "exacerbate", "mitigate"],
    answer: 3,
    explanation: "Key Concept: The contrast “not to eliminate them” fixes how strong the missing verb can be.\nStep-by-Step Solution: The policy is meant to reduce the severity of the abuses without removing them, which is mitigation.\nExam Trap: “Condone” is tempting because both words appear in policy discussions, but to condone is to accept an offence, which no policy is introduced to do.",
  };

  BANK["va1-s05"] = {
    id: "va1-s05", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the word closest in meaning to “ephemeral” as used of a public mood.",
    options: ["unpredictable", "widespread", "short-lived", "exaggerated"],
    answer: 2,
    explanation: "Key Concept: The word names a duration, not a distribution or an intensity.\nStep-by-Step Solution: Ephemeral means lasting a very short time, which is the sense in which a mood passes quickly.\nExam Trap: “Unpredictable” is often confused with it because ephemeral things are hard to plan around, but duration and predictability are different properties.",
  };

  BANK["va1-s06"] = {
    id: "va1-s06",
    topic: "Vocabulary in context",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The consultant claimed a decade of experience in a field that had existed for six years, listed two qualifications that no institution had ever awarded, and was found to have done it before. The panel concluded that he was ______.",
    options: [
      "a charlatan, pretending to knowledge and standing he did not have",
      "a zealot, holding his beliefs with more conviction than judgement",
      "a pedant, insisting on points of detail that did not matter here",
      "a recluse, avoiding the company of the colleagues he worked with"
    ],
    answer: 0,
    explanation: "Key Concept: The sentence lists inventions — experience in a field too young for it, qualifications nobody awarded, a prior record — which describe a fraud rather than a temperament.\nStep-by-Step Solution: A charlatan is a person who pretends to knowledge or skill they do not possess, which is exactly what the invented credentials establish.\nExam Trap: “Pedant” is the nearest word in register and the easiest to pick if you match the tone of the sentence rather than its content — but a pedant over-values accuracy, and this man has none."
  };

  BANK["va1-s07"] = {
    id: "va1-s07", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The two words “affected” and “effected” are most often confused because they:",
    options: [
      "belong to different registers, one formal and one informal, and are therefore not interchangeable",
      "mean opposite things in formal writing, so the swap is an error",
      "differ in grammatical role and in meaning: one means to influence, the other to bring about",
      "are pronounced differently, although they look almost identical on the page"
    ],
    answer: 2,
    explanation: "Key Concept: Confusables are tested on the rule that separates them.\nStep-by-Step Solution: To affect is to influence; to effect is to bring about, and effect is also the noun for a result. The confusion is grammatical as much as semantic.\nExam Trap: Option 1 is a plausible-sounding distinction that does not exist; both words appear in formal prose.",
  };

  BANK["va1-s08"] = {
    id: "va1-s08", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The investigation was ______ after new evidence emerged, and the file reopened within a week.",
    options: ["called off", "drawn up", "put off", "taken up"],
    answer: 0,
    explanation: "Key Concept: The second clause fixes the meaning: the investigation stopped.\nStep-by-Step Solution: To call off is to cancel. The file was reopened a week later, so it must first have been closed.\nExam Trap: “Put off” also means to postpone and is the strongest distractor; postponing leaves the investigation open, so a reopening would not follow.",
  };

  BANK["va1-s09"] = {
    id: "va1-s09", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Both members of the panel ______ the chair’s summary, though for entirely different reasons.",
    options: ["took part in", "took issue with", "took exception at", "took stock of"],
    answer: 1,
    explanation: "Key Concept: The clause about different reasons tells you they disagreed, and idiom form decides the rest.\nStep-by-Step Solution: “Take issue with” is the fixed form for disputing something. “Take exception to” is the other idiom that means to object, and it takes “to”, not “at”.\nExam Trap: “Took exception at” is the examiner’s trap: the meaning is right and the preposition is wrong.",
  };

  BANK["va1-s10"] = {
    id: "va1-s10", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "“The minister’s answer was so ______ that the chair asked him to answer the question he had been asked.”",
    options: [
      "succinct, so that the chair thanked him for his brevity",
      "cursory, so that the chair asked him to look into the matter again",
      "obsequious, so that the chair asked him to be less deferential",
      "circumlocutory, wandering around the question he had been asked"
    ],
    answer: 3,
    explanation: "Key Concept: The consequence clause describes the fault.\nStep-by-Step Solution: Being asked to answer the actual question means the answer went around it, which is what circumlocutory describes.\nExam Trap: “Cursory” suggests haste and is a real criticism of an answer, but a hasty answer is still an answer.",
  };

  BANK["va1-s11"] = {
    id: "va1-s11", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "“To bell the cat” is used of a plan that:",
    options: [
      "is elegant in design but expensive to put into practice",
      "has already been attempted once and has already failed",
      "is easy to propose and dangerous to be the one to carry out",
      "requires the active cooperation of an adversary to succeed"
    ],
    answer: 2,
    explanation: "Key Concept: The idiom comes from the fable and carries its whole moral.\nStep-by-Step Solution: All the mice agree that a bell should be hung on the cat and none will do it. The plan is agreed and unexecutable because execution is dangerous.\nExam Trap: Option 4 is a detail of the fable, not the idiom’s use, which is about the gap between proposing and doing.",
  };

  BANK["va1-g01"] = {
    id: "va1-g01", topic: "Grammar & Usage", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the grammatically correct sentence.",
    options: ["Neither the professor nor the students were aware that the deadline had been advanced.", "Neither the professor or the students were aware that the deadline had been advanced.", "Neither the professor nor the students was being aware that the deadline had been advanced.", "Neither the professor nor the students was aware that the deadline had been advanced."],
    answer: 0,
    explanation: "Key Concept: With “neither … nor” the verb agrees with the nearer subject, here “students”.\nStep-by-Step Solution: The nearer subject is plural, so “were” is correct. The past perfect “had been advanced” is also right, because the change preceded their awareness.\nExam Trap: Option 4 is the commonest slip: agreement with the first subject rather than the nearer one.",
  };

  BANK["va1-g02"] = {
    id: "va1-g02", topic: "Grammar & Usage", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Identify the error, if any, in: “Having been postponed twice, the committee finally approved the proposal with the revised figures.”",
    options: [
      "“Having been postponed” should read “Having postponed” in the opening phrase",
      "The opening phrase describes the proposal, but the main clause subject is the committee",
      "“with the revised figures” should read “with revised figures” in that clause",
      "There is no error of grammar in the sentence as it stands"
    ],
    answer: 1,
    explanation: "Key Concept: A fronted participial phrase attaches to the subject of the main clause.\nStep-by-Step Solution: As written, the committee was postponed twice. What was postponed is the proposal, so the main clause must be recast.\nExam Trap: Option 3 is a real stylistic point but not an error; the definiteness of “the revised figures” is fine once the figures have been mentioned.",
  };

  BANK["va1-g03"] = {
    id: "va1-g03", topic: "Grammar & Usage", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Identify the error, if any, in: “The number of applicants for the programme have risen by a fifth, although the quality of the pool has not changed.”",
    options: [
      "“have risen” should be “has risen”, since the subject is “the number”",
      "“quality of the pool” should be “quality in the pool” in that clause",
      "There is no error of grammar in the sentence as it stands",
      "“The number of applicants” should be “A number of applicants”"
    ],
    answer: 0,
    explanation: "Key Concept: “The number of” is singular; “a number of” is plural.\nStep-by-Step Solution: The subject is “the number”, which is singular, so the verb is “has risen”. The plural noun after “of” is part of the modifier.\nExam Trap: Option 4 destroys the meaning: “a number of applicants have risen” would describe individuals rising, not a count increasing.",
  };

  BANK["va1-g04"] = {
    id: "va1-g04", topic: "Grammar & Usage", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the option that best completes the sentence: “Not until the audit was published ______ the scale of the shortfall.”",
    options: ["the board did understand", "understood the board", "the board understood", "did the board understand"],
    answer: 3,
    explanation: "Key Concept: A negative adverbial at the start of a clause triggers subject-auxiliary inversion.\nStep-by-Step Solution: “Not until … did the board understand …” is the inverted form, and the auxiliary carries the tense.\nExam Trap: Option 1 has the auxiliary but keeps it after the subject, which is not inversion, only emphasis.",
  };

  BANK["va1-g05"] = {
    id: "va1-g05", topic: "Grammar & Usage", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Identify the error, if any, in: “The manager insisted that the invoice is paid before the goods leave the warehouse.”",
    options: [
      "There is no error of grammar in the sentence as it stands",
      "“insisted” should be “insists”, to agree with its subject",
      "“is” should be “be”, because “insisted that” takes the subjunctive",
      "“leave” should be “will leave”, to mark the future event"
    ],
    answer: 2,
    explanation: "Key Concept: After verbs of demanding or insisting on an action, formal English uses the subjunctive.\nStep-by-Step Solution: “insisted that the invoice be paid” is the standard form. The indicative “is” is what the exam tests here.\nExam Trap: Option 4 is wrong: time clauses use the present simple for future events, so “before the goods leave” is correct.",
  };

  BANK["va1-g06"] = {
    id: "va1-g06", topic: "Grammar & Usage", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the most appropriate option: “If the panel ______ the evidence more carefully, the error ______ before publication.”",
    options: ["examined; would have been caught", "had examined; would be caught", "examined; would be caught", "had examined; would have been caught"],
    answer: 3,
    explanation: "Key Concept: An unreal past condition takes the past perfect, and its result takes “would have”.\nStep-by-Step Solution: The error was not caught, so both halves are counterfactual in the past: “had examined … would have been caught”.\nExam Trap: Option 1 is the commonest mistake, using the simple past in the condition of an unreal past.",
  };

  BANK["va1-r01"] = {
    id: "va1-r01", topic: "Paragraph Completion", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the sentence that best completes the paragraph.\n\n“The museum’s catalogue lists every object it holds, with date, provenance and material. It is an impressive document. What it does not record is the reasoning behind each acquisition: which offer was declined, which donor was placated, which object was bought to fill a gap in a story the curator wanted to tell. ______”",
    options: ["Museums should publish their acquisition policies in full.", "Provenance is the most difficult thing to establish.", "The catalogue is therefore unreliable as a record of the collection.", "A complete inventory is not the same thing as an account of a collection."],
    answer: 3,
    explanation: "Key Concept: The paragraph sets up an inventory accurate about what it holds and silent about why, so the completion must name that distinction rather than propose a remedy.\nStep-by-Step Solution: The contrast is between recording objects and accounting for choices, which is exactly the distinction option 4 draws.\nExam Trap: Option 3 is too strong: the catalogue is not unreliable about what it does record, and the paragraph says it is “impressive”.",
  };

  BANK["va1-r02"] = {
    id: "va1-r02", topic: "Paragraph Completion", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the sentence that best completes the paragraph.\n\n“Every organisation claims to value candour, and most punish it. The punishment is rarely formal; it takes the form of a meeting that is not scheduled, a draft that is not circulated, a question that is answered slowly. ______”",
    options: [
      "Formal punishment is the most damaging kind that an organisation can impose.",
      "Organisations should therefore ban informal meetings and unscheduled drafts.",
      "A value that is asserted but never rewarded is a decoration, not a policy.",
      "Employees who speak up in meetings are usually wrong about the facts."
    ],
    answer: 2,
    explanation: "Key Concept: The paragraph has described a value contradicted by small, informal penalties, so the completion should name what that combination amounts to.\nStep-by-Step Solution: Asserted and never rewarded is decoration, which is the conclusion the examples are building.\nExam Trap: Option 1 contradicts the paragraph’s own emphasis on informal penalties being the effective ones.",
  };

  BANK["va1-r03"] = {
    id: "va1-r03", topic: "Verbal Ability", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Four of these five sentences belong together. Which one does not fit?\n\nA. Anecdotes are persuasive because they are concrete.\nB. A single case can make a risk feel real in a way that a rate cannot.\nC. Statistics are collected by institutions with their own interests.\nD. The vividness of one story outweighs a table of a thousand outcomes.\nE. This is why a rare event that is easy to picture is feared more than a common one that is not.",
    options: ["D", "E", "A", "C"],
    answer: 3,
    explanation: "Key Concept: The odd sentence is the one whose subject is different, even where the topic is adjacent.\nStep-by-Step Solution: A, B, D and E are all about vividness and its effect on perception, with E referring back to the mechanism. C is about the reliability of statistics, which is a different argument.\nExam Trap: It is tempting to keep C because it is about evidence, the paragraph’s topic. The test is the sentence’s contribution to this paragraph, not its relevance to the theme.",
  };

  BANK["va1-r04"] = {
    id: "va1-r04", topic: "Verbal Ability", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which of the following best summarises the argument below?\n\n“A firm that cuts costs by reducing maintenance saves money this quarter and borrows against next year. The saving is real and appears in the accounts; the borrowing does not, because the machinery still works. By the time the machinery stops working, the manager who made the decision has been promoted, and the manager who inherits the problem will be blamed for the breakdown. Nothing in the accounting system records the transfer.”",
    options: [
      "When a cost is deferred rather than avoided, the accounts can reward the decision and punish its successor.",
      "Managers are promoted too quickly, before the consequences of their decisions appear.",
      "Machinery should be replaced rather than repaired, since repair defers the cost.",
      "Maintenance budgets are usually cut too aggressively in the first year of a squeeze."
    ],
    answer: 0,
    explanation: "Key Concept: A summary must carry the mechanism, not just the subject.\nStep-by-Step Solution: The paragraph’s point is the asymmetry between a saving that appears and a cost that does not, and the incentive that follows from it.\nExam Trap: Options 4 and 3 are judgements the passage illustrates but does not argue; neither captures the accounting mechanism that makes the argument work.",
  };

  BANK["va1-r05"] = {
    id: "va1-r05", topic: "Verbal Ability", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the sentence that best completes the paragraph.\n\n“The proposal was rejected for the wrong reason. The committee objected that it was expensive, which it is, and passed a cheaper alternative that achieves less than half as much. ______”",
    options: [
      "The proposal was therefore badly designed and deserved to be rejected on those grounds.",
      "A correct objection can still produce a worse decision when it is the only one considered.",
      "The committee should have consulted the finance office before deciding between them.",
      "Expense is never a valid objection to a proposal of this kind in principle."
    ],
    answer: 1,
    explanation: "Key Concept: The first sentence tells you the reason was wrong, and the rest shows what the wrongness consists of.\nStep-by-Step Solution: The objection was true and the outcome was worse, which is the distinction the paragraph needs named.\nExam Trap: Option 3 offers a procedural remedy that the paragraph does not point towards, and option 4 overstates: cost is a legitimate objection, just not a sufficient one.",
  };

  BANK["va1-j1"] = {
    id: "va1-j1", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as six letters, for example A B C D E F.\n\nA. The second is that a forecast is a claim about the world, and claims can be scored.\nB. Scoring is unpopular precisely because it makes the difference visible.\nC. Organisations that insist on the first and neglect the second are collecting promises.\nD. Two things distinguish a forecast from an opinion.\nE. The first is that it is made in advance, with a date attached.\nF. Only the first is routinely insisted upon.",
    answerText: "DEAFCB",
    traps: ["BEAFCD", "DEABCF", "DECFAB"],
    explanation: "Key Concept: a frame that promises two items, the two items in the promised order, then a narrowing and a consequence.\nStep-by-Step Solution: D announces the two distinctions. E supplies the first and A the second, signalled by 'The first is that' and 'The second is that'. F follows with 'Only the first', which reaches back to both. C then names the organisations that insist on the first and neglect the second, and B closes on why the second is neglected at all.\nExam Trap: BEAFCD opens on the consequence, so B arrives before the distinction it depends on and the paragraph ends on a definition. Putting A before E reverses the two items the frame promised, which no later sentence repairs.",
  };

  BANK["va1-j2"] = {
    id: "va1-j2", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as six letters, for example A B C D E F.\n\nA. The text, on this view, is complete before anyone decides whether to act on it.\nB. Enforcement is therefore not a supplement to a rule; it is part of what the rule means.\nC. A rule that is only ever enforced against the careless will be obeyed by the careful and ignored otherwise.\nD. That assumption survives because the failures of unenforced rules are dispersed and attributed to individuals.\nE. Drafters often treat a rule’s text as the substance and its enforcement as a matter of will.\nF. This is why an unenforced rule does more harm than no rule: it teaches that rules are negotiable.",
    answerText: "EDABCF",
    traps: ["EFABCD", "ADEBCF", "EBADCF"],
    explanation: "Key Concept: a stated assumption, the reason it survives, its effect, and a conclusion that redefines the rule.\nStep-by-Step Solution: E sets out what drafters assume, that text is substance and enforcement is will. A states that assumption plainly. D explains why it survives, because failures are dispersed and blamed on individuals. C gives the effect on behaviour, F the sharper verdict, and B the conclusion that enforcement is part of what a rule means.\nExam Trap: EFABCD moves the verdict ahead of the behaviour and reasoning that earn it, so 'does more harm than no rule' is asserted before anything has been shown. ADEBCF breaks the D-to-C chain by putting the effect of the assumption before the explanation of why it survives.",
  };

  BANK["va1-j3"] = {
    id: "va1-j3", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as six letters, for example A B C D E F.\n\nA. The result is a literature in which every claim is cautious and no claim is useful.\nB. The incentive is not dishonest and it does not require anyone to intend the outcome.\nC. A hedged conclusion is harder to attack than a bold one.\nD. It follows from a series of individually defensible decisions.\nE. So the safest strategy for an author is to hedge, regardless of what the evidence supports.\nF. Reviewers reward conclusions that cannot be attacked.",
    answerText: "FCEBAD",
    traps: ["FCDBAE", "CFEBAD", "FCEDAB"],
    explanation: "Key Concept: a causal chain, each sentence taking the previous one as its premise.\nStep-by-Step Solution: F states what reviewers reward. C says why, that a hedged conclusion is harder to attack. E draws the author's response, A the resulting literature, and B and D then insist that no bad intention was needed, since the outcome follows from individually defensible decisions.\nExam Trap: FCDBAE puts the diagnosis before the behaviour that produced it. CFEBAD opens on the reason rather than the fact it explains, so 'harder to attack' answers a question the paragraph has not yet asked.",
  };

  BANK["va1-j4"] = {
    id: "va1-j4", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as six letters, for example A B C D E F.\n\nA. Naming it as a decision is the first step towards arguing about it.\nB. Every regulatory regime depends on a line between what it will examine and what it will not.\nC. The point is that the line is a decision, and decisions can be revisited in a way that judgements about relevance rarely are.\nD. In practice the boundary is drawn by whichever authority has the power to draw it.\nE. The line is usually described as a matter of scientific judgement about relevance.\nF. This is not a criticism of any particular regime.",
    answerText: "BEDFCA",
    traps: ["BEDCFA", "BFDECA", "BEAFCD"],
    explanation: "Key Concept: a claim, the way it is usually described, what actually happens, a disclaimer, the point being made, and what follows from it.\nStep-by-Step Solution: B introduces the line every regime needs. E gives the standard description of it as scientific judgement, D the practice, and F the disclaimer that this is not an attack on any regime. C then makes the real point, that the line is a decision, and A says why that matters.\nExam Trap: BEDCFA puts the point before the disclaimer, so the paragraph sounds accusatory just before it denies being so. BFDECA puts the disclaimer before the practice it excuses, which leaves it defending nothing.",
  };

  BANK["va1-j5"] = {
    id: "va1-j5", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as six letters, for example A B C D E F.\n\nA. The difficulty is not statistical; it is that the useful question and the available answer are different questions.\nB. Whether it works for this patient depends on which part of the distribution they are in.\nC. Medicine is unusual in how often it must act on that kind of information anyway.\nD. This is why the most careful clinicians ask for the trial that resembles their patient rather than the largest trial.\nE. Averages are useful precisely because they discard the distribution.\nF. A patient told that a treatment works for most people has been told something true and unhelpful.",
    answerText: "EFBCAD",
    traps: ["EABCFD", "CFBEAD", "EFBDAC"],
    explanation: "Key Concept: a general claim about averages, its consequence for a patient, and the diagnosis of why the advice is unhelpful.\nStep-by-Step Solution: E says what averages are for, discarding the distribution. F turns that into the patient's position, B makes the dependence on the distribution explicit, and A names the real difficulty, that the useful question and the available answer differ. C notes that medicine must act anyway, and D closes on what careful clinicians therefore ask for.\nExam Trap: EFBDAC puts the remedy before the difficulty it answers. EABCFD states the difficulty before the average it is a difficulty with, so the contrast has no second term to work against.",
  };

  BANK["va2-a1"] = {
    id: "va2-a1", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author objects to the migration of “resilience” into social policy because the word:",
    options: [
      "is too technical a term to be carried over into policy at all",
      "carries an idea of success as restoration, which a changed community has not achieved",
      "was coined by engineers who had no interest in how communities behave",
      "implies that communities are incapable of changing in any respect"
    ],
    answer: 1,
    explanation: "Key Concept: The objection is about what the metaphor smuggles in, and the second paragraph states it.\nStep-by-Step Solution: “The metaphor imports a conservatism nobody argued for: the good outcome is defined as the restoration of what was there before.”\nExam Trap: Option 4 overstates: the author says communities do change, and that the change is often the point.",
    evidence: "the good outcome is defined as the restoration of what was there before",
    passage: "The word \"resilience\" has migrated from engineering, where it names the capacity of a material to return to its original shape, into social policy, where it names something the original definition cannot support. A material that returns to its shape has not changed. A community that survives a shock by reorganising itself has changed, and the change is often the point. The metaphor imports a conservatism nobody argued for: the good outcome is defined as the restoration of what was there before.\n\nThe consequence is that resilience, so defined, cannot distinguish between two very different successes. A neighbourhood that recovers from a flood because its residents already knew one another is displaying a strength that predates the flood. A neighbourhood that recovers because it built a mutual-aid network in the aftermath has done something harder, and the network will not show up in any measure that asks only whether the pre-flood level was regained.\n\nPolicy has an interest in the first kind of story, because it is cheaper to praise an existing strength than to fund the building of a new one. It is also, for the same reason, liable to mistake the absence of recovery for a failure of character. If the assumption is that resilient communities recover by themselves, then a community that does not recover is read as deficient, and the question of what it was never given goes unasked.\n\nA more honest use of the word would drop the connotation of return. What matters after a shock is not whether a place gets back to where it was, since where it was may be exactly what left it exposed, but whether it can become something that would survive the next one. That is a different question, it has different answers, and it cannot be answered by a measurement taken before the shock.\n\nNone of this is an argument against the study of resilience. It is an argument against borrowing a word from materials science and then being surprised that it smuggles in a material's idea of success."
  };

  BANK["va2-a2"] = {
    id: "va2-a2", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The two neighbourhoods are contrasted in order to show that resilience, as usually defined, cannot:",
    options: [
      "measure how quickly a community returns to the way it was before",
      "compare communities of different sizes on a single measure of recovery",
      "take account of what local government does before and after a flood",
      "distinguish a strength that already existed from one built in response to the shock"
    ],
    answer: 3,
    explanation: "Key Concept: The contrast names two mechanisms, and the paragraph says what the measure misses.\nStep-by-Step Solution: “the network will not show up in any measure that asks only whether the pre-flood level was regained”, so a measure of return cannot separate predating strength from created strength.\nExam Trap: Option 4 is a real limitation of many measures but not the one this example demonstrates.",
    evidence: "the network will not show up in any measure that asks only whether the pre-flood level was regained",
    passage: "The word \"resilience\" has migrated from engineering, where it names the capacity of a material to return to its original shape, into social policy, where it names something the original definition cannot support. A material that returns to its shape has not changed. A community that survives a shock by reorganising itself has changed, and the change is often the point. The metaphor imports a conservatism nobody argued for: the good outcome is defined as the restoration of what was there before.\n\nThe consequence is that resilience, so defined, cannot distinguish between two very different successes. A neighbourhood that recovers from a flood because its residents already knew one another is displaying a strength that predates the flood. A neighbourhood that recovers because it built a mutual-aid network in the aftermath has done something harder, and the network will not show up in any measure that asks only whether the pre-flood level was regained.\n\nPolicy has an interest in the first kind of story, because it is cheaper to praise an existing strength than to fund the building of a new one. It is also, for the same reason, liable to mistake the absence of recovery for a failure of character. If the assumption is that resilient communities recover by themselves, then a community that does not recover is read as deficient, and the question of what it was never given goes unasked.\n\nA more honest use of the word would drop the connotation of return. What matters after a shock is not whether a place gets back to where it was, since where it was may be exactly what left it exposed, but whether it can become something that would survive the next one. That is a different question, it has different answers, and it cannot be answered by a measurement taken before the shock.\n\nNone of this is an argument against the study of resilience. It is an argument against borrowing a word from materials science and then being surprised that it smuggles in a material's idea of success."
  };

  BANK["va2-a3"] = {
    id: "va2-a3", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "“Policy has an interest in the first kind of story” because such stories:",
    options: [
      "are easier to verify with data collected after the event",
      "allow existing strengths to be praised instead of new ones funded",
      "involve fewer residents and therefore cost less to administer",
      "are more common after a flood than the second kind of story"
    ],
    answer: 1,
    explanation: "Key Concept: The sentence gives the reason immediately after it.\nStep-by-Step Solution: “because it is cheaper to praise an existing strength than to fund the building of a new one”.\nExam Trap: Option 1 is plausible in general and unsupported here; the passage’s reason is about cost, not evidence.",
    passage: "The word \"resilience\" has migrated from engineering, where it names the capacity of a material to return to its original shape, into social policy, where it names something the original definition cannot support. A material that returns to its shape has not changed. A community that survives a shock by reorganising itself has changed, and the change is often the point. The metaphor imports a conservatism nobody argued for: the good outcome is defined as the restoration of what was there before.\n\nThe consequence is that resilience, so defined, cannot distinguish between two very different successes. A neighbourhood that recovers from a flood because its residents already knew one another is displaying a strength that predates the flood. A neighbourhood that recovers because it built a mutual-aid network in the aftermath has done something harder, and the network will not show up in any measure that asks only whether the pre-flood level was regained.\n\nPolicy has an interest in the first kind of story, because it is cheaper to praise an existing strength than to fund the building of a new one. It is also, for the same reason, liable to mistake the absence of recovery for a failure of character. If the assumption is that resilient communities recover by themselves, then a community that does not recover is read as deficient, and the question of what it was never given goes unasked.\n\nA more honest use of the word would drop the connotation of return. What matters after a shock is not whether a place gets back to where it was, since where it was may be exactly what left it exposed, but whether it can become something that would survive the next one. That is a different question, it has different answers, and it cannot be answered by a measurement taken before the shock.\n\nNone of this is an argument against the study of resilience. It is an argument against borrowing a word from materials science and then being surprised that it smuggles in a material's idea of success."
  };

  BANK["va2-a4"] = {
    id: "va2-a4", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author argues that the usual use of the word tends to:",
    options: [
      "reward communities that recover more slowly than the average",
      "overestimate the resources that poor communities have available",
      "convert a lack of provision into a failure of community character",
      "ignore the role of infrastructure in whether a community recovers"
    ],
    answer: 2,
    explanation: "Key Concept: Follow the conditional the author builds: if recovery is assumed, non-recovery becomes a defect.\nStep-by-Step Solution: “a community that does not recover is read as deficient, and the question of what it was never given goes unasked”.\nExam Trap: Option 4 is the opposite of the author’s point, which is that provision is precisely what goes unasked.",
    evidence: "a community that does not recover is read as deficient, and the question of what it was never given goes unasked",
    passage: "The word \"resilience\" has migrated from engineering, where it names the capacity of a material to return to its original shape, into social policy, where it names something the original definition cannot support. A material that returns to its shape has not changed. A community that survives a shock by reorganising itself has changed, and the change is often the point. The metaphor imports a conservatism nobody argued for: the good outcome is defined as the restoration of what was there before.\n\nThe consequence is that resilience, so defined, cannot distinguish between two very different successes. A neighbourhood that recovers from a flood because its residents already knew one another is displaying a strength that predates the flood. A neighbourhood that recovers because it built a mutual-aid network in the aftermath has done something harder, and the network will not show up in any measure that asks only whether the pre-flood level was regained.\n\nPolicy has an interest in the first kind of story, because it is cheaper to praise an existing strength than to fund the building of a new one. It is also, for the same reason, liable to mistake the absence of recovery for a failure of character. If the assumption is that resilient communities recover by themselves, then a community that does not recover is read as deficient, and the question of what it was never given goes unasked.\n\nA more honest use of the word would drop the connotation of return. What matters after a shock is not whether a place gets back to where it was, since where it was may be exactly what left it exposed, but whether it can become something that would survive the next one. That is a different question, it has different answers, and it cannot be answered by a measurement taken before the shock.\n\nNone of this is an argument against the study of resilience. It is an argument against borrowing a word from materials science and then being surprised that it smuggles in a material's idea of success."
  };

  BANK["va2-a5"] = {
    id: "va2-a5", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which of the following would the author most likely accept as a good measure of recovery?",
    options: ["The number of residents who remained in the area throughout.", "The amount of external aid received after the shock.", "The speed with which pre-shock conditions are re-established.", "Whether the community can now withstand a shock of the same kind."],
    answer: 3,
    explanation: "Key Concept: The final substantive paragraph names the question the author prefers.\nStep-by-Step Solution: “whether it can become something that would survive the next one”, explicitly contrasted with getting back to where it was.\nExam Trap: Option 3 is the definition the whole passage is arguing against.",
    passage: "The word \"resilience\" has migrated from engineering, where it names the capacity of a material to return to its original shape, into social policy, where it names something the original definition cannot support. A material that returns to its shape has not changed. A community that survives a shock by reorganising itself has changed, and the change is often the point. The metaphor imports a conservatism nobody argued for: the good outcome is defined as the restoration of what was there before.\n\nThe consequence is that resilience, so defined, cannot distinguish between two very different successes. A neighbourhood that recovers from a flood because its residents already knew one another is displaying a strength that predates the flood. A neighbourhood that recovers because it built a mutual-aid network in the aftermath has done something harder, and the network will not show up in any measure that asks only whether the pre-flood level was regained.\n\nPolicy has an interest in the first kind of story, because it is cheaper to praise an existing strength than to fund the building of a new one. It is also, for the same reason, liable to mistake the absence of recovery for a failure of character. If the assumption is that resilient communities recover by themselves, then a community that does not recover is read as deficient, and the question of what it was never given goes unasked.\n\nA more honest use of the word would drop the connotation of return. What matters after a shock is not whether a place gets back to where it was, since where it was may be exactly what left it exposed, but whether it can become something that would survive the next one. That is a different question, it has different answers, and it cannot be answered by a measurement taken before the shock.\n\nNone of this is an argument against the study of resilience. It is an argument against borrowing a word from materials science and then being surprised that it smuggles in a material's idea of success."
  };

  BANK["va2-a6"] = {
    id: "va2-a6", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The final sentence is best read as:",
    options: [
      "a prediction that the term will fall out of use within a generation",
      "a rejection of research into resilience as a whole, on principle",
      "a warning about inheriting a metaphor without examining its assumptions",
      "a defence of materials science against the claims of social scientists"
    ],
    answer: 2,
    explanation: "Key Concept: The closing sentence restates the criticism in a compressed form.\nStep-by-Step Solution: “It is an argument against borrowing a word from materials science and then being surprised that it smuggles in a material’s idea of success.”\nExam Trap: Option 2 is ruled out in the same paragraph: “None of this is an argument against the study of resilience.”",
    evidence: "and then being surprised that it smuggles in a material's idea of success",
    passage: "The word \"resilience\" has migrated from engineering, where it names the capacity of a material to return to its original shape, into social policy, where it names something the original definition cannot support. A material that returns to its shape has not changed. A community that survives a shock by reorganising itself has changed, and the change is often the point. The metaphor imports a conservatism nobody argued for: the good outcome is defined as the restoration of what was there before.\n\nThe consequence is that resilience, so defined, cannot distinguish between two very different successes. A neighbourhood that recovers from a flood because its residents already knew one another is displaying a strength that predates the flood. A neighbourhood that recovers because it built a mutual-aid network in the aftermath has done something harder, and the network will not show up in any measure that asks only whether the pre-flood level was regained.\n\nPolicy has an interest in the first kind of story, because it is cheaper to praise an existing strength than to fund the building of a new one. It is also, for the same reason, liable to mistake the absence of recovery for a failure of character. If the assumption is that resilient communities recover by themselves, then a community that does not recover is read as deficient, and the question of what it was never given goes unasked.\n\nA more honest use of the word would drop the connotation of return. What matters after a shock is not whether a place gets back to where it was, since where it was may be exactly what left it exposed, but whether it can become something that would survive the next one. That is a different question, it has different answers, and it cannot be answered by a measurement taken before the shock.\n\nNone of this is an argument against the study of resilience. It is an argument against borrowing a word from materials science and then being surprised that it smuggles in a material's idea of success."
  };

  BANK["va2-b1"] = {
    id: "va2-b1", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author’s central claim is that the two kinds of peer review:",
    options: [
      "are equally unreliable, and for much the same reasons in each case",
      "should be merged into a single process with a common set of criteria",
      "answer different questions, one about the present and one about the future",
      "differ mainly in the seniority of the reviewers each one attracts"
    ],
    answer: 2,
    explanation: "Key Concept: The first paragraph sets out the difference and then names the two questions.\nStep-by-Step Solution: “Reviewing a paper asks whether a claim is supported… Reviewing a proposal asks whether a claim is worth the money required to find out, which is a question about the future.”\nExam Trap: Option 2 is the opposite of the author’s conclusion, which is to separate rather than merge.",
    evidence: "which is a question about the future and cannot be settled by evidence that does not yet exist",
    passage: "The peer review of a scientific paper and the peer review of a grant application are usually discussed as the same institution. They share a name, a vocabulary and a pool of reviewers, and they do opposite kinds of work. Reviewing a paper asks whether a claim is supported by the evidence presented. Reviewing a proposal asks whether a claim is worth the money required to find out, which is a question about the future and cannot be settled by evidence that does not yet exist.\n\nThe confusion has costs. A proposal is judged by panels who must imagine the result, and imagination is governed by familiarity: a project that resembles work the panel already admires is easier to imagine succeeding. This is not bias in the sense of prejudice against individuals. It is a structural preference for the recognisable, and it operates most strongly on the proposals that would be hardest to predict, which are the ones a funder might most want to find.\n\nThe asymmetry runs the other way as well. A paper can be reviewed by anyone competent in its method, and usually is, because the claim is on the page. A proposal can only be reviewed by someone who can form a view about a person's likelihood of doing something they have not done, which means the reviewer is partly assessing the applicant. The two institutions look alike and are asking different questions about different objects.\n\nReform proposals usually try to fix this by changing the reviewers, on the theory that a more diverse panel will imagine more broadly. That helps at the margin. It does not touch the deeper problem, which is that a decision about a future is being made with the apparatus of a decision about a present, and no panel composition changes the apparatus.\n\nThe more promising direction is to separate the two functions rather than to improve the mixture: judge the track record where a track record exists, and judge the proposal on whether its plan could produce a decisive answer, including if that answer is negative. The second is a technical question and can be reviewed as one. It is the first that has been smuggled in, unexamined, under the heading of scientific merit."
  };

  BANK["va2-b2"] = {
    id: "va2-b2", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "“Imagination is governed by familiarity” is used to explain why panels:",
    options: [
      "cannot read proposals that are technical without specialist advice",
      "fund too many projects at once to imagine any of them succeeding",
      "prefer applications from people they already know personally",
      "find recognisable proposals easier to imagine succeeding"
    ],
    answer: 3,
    explanation: "Key Concept: The claim about familiarity is followed at once by its effect.\nStep-by-Step Solution: “a project that resembles work the panel already admires is easier to imagine succeeding”.\nExam Trap: Option 3 converts a structural preference into personal favouritism, which the author explicitly distinguishes: “not bias in the sense of prejudice against individuals”.",
    passage: "The peer review of a scientific paper and the peer review of a grant application are usually discussed as the same institution. They share a name, a vocabulary and a pool of reviewers, and they do opposite kinds of work. Reviewing a paper asks whether a claim is supported by the evidence presented. Reviewing a proposal asks whether a claim is worth the money required to find out, which is a question about the future and cannot be settled by evidence that does not yet exist.\n\nThe confusion has costs. A proposal is judged by panels who must imagine the result, and imagination is governed by familiarity: a project that resembles work the panel already admires is easier to imagine succeeding. This is not bias in the sense of prejudice against individuals. It is a structural preference for the recognisable, and it operates most strongly on the proposals that would be hardest to predict, which are the ones a funder might most want to find.\n\nThe asymmetry runs the other way as well. A paper can be reviewed by anyone competent in its method, and usually is, because the claim is on the page. A proposal can only be reviewed by someone who can form a view about a person's likelihood of doing something they have not done, which means the reviewer is partly assessing the applicant. The two institutions look alike and are asking different questions about different objects.\n\nReform proposals usually try to fix this by changing the reviewers, on the theory that a more diverse panel will imagine more broadly. That helps at the margin. It does not touch the deeper problem, which is that a decision about a future is being made with the apparatus of a decision about a present, and no panel composition changes the apparatus.\n\nThe more promising direction is to separate the two functions rather than to improve the mixture: judge the track record where a track record exists, and judge the proposal on whether its plan could produce a decisive answer, including if that answer is negative. The second is a technical question and can be reviewed as one. It is the first that has been smuggled in, unexamined, under the heading of scientific merit."
  };

  BANK["va2-b3"] = {
    id: "va2-b3", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author says the asymmetry “runs the other way as well” to point out that:",
    options: [
      "papers are usually reviewed by friends of the authors who wrote them",
      "papers are much harder to review than proposals, for methodological reasons",
      "a proposal reviewer is inevitably making some assessment of the applicant",
      "funders should not ask applicants for track records when they apply"
    ],
    answer: 2,
    explanation: "Key Concept: The paragraph explains what a proposal reviewer must do that a paper reviewer need not.\nStep-by-Step Solution: “the reviewer is partly assessing the applicant”, because the question is about someone’s likelihood of doing something they have not yet done.\nExam Trap: Option 2 reverses the point: the paragraph opens by saying a paper can be reviewed by anyone competent in its method.",
    passage: "The peer review of a scientific paper and the peer review of a grant application are usually discussed as the same institution. They share a name, a vocabulary and a pool of reviewers, and they do opposite kinds of work. Reviewing a paper asks whether a claim is supported by the evidence presented. Reviewing a proposal asks whether a claim is worth the money required to find out, which is a question about the future and cannot be settled by evidence that does not yet exist.\n\nThe confusion has costs. A proposal is judged by panels who must imagine the result, and imagination is governed by familiarity: a project that resembles work the panel already admires is easier to imagine succeeding. This is not bias in the sense of prejudice against individuals. It is a structural preference for the recognisable, and it operates most strongly on the proposals that would be hardest to predict, which are the ones a funder might most want to find.\n\nThe asymmetry runs the other way as well. A paper can be reviewed by anyone competent in its method, and usually is, because the claim is on the page. A proposal can only be reviewed by someone who can form a view about a person's likelihood of doing something they have not done, which means the reviewer is partly assessing the applicant. The two institutions look alike and are asking different questions about different objects.\n\nReform proposals usually try to fix this by changing the reviewers, on the theory that a more diverse panel will imagine more broadly. That helps at the margin. It does not touch the deeper problem, which is that a decision about a future is being made with the apparatus of a decision about a present, and no panel composition changes the apparatus.\n\nThe more promising direction is to separate the two functions rather than to improve the mixture: judge the track record where a track record exists, and judge the proposal on whether its plan could produce a decisive answer, including if that answer is negative. The second is a technical question and can be reviewed as one. It is the first that has been smuggled in, unexamined, under the heading of scientific merit."
  };

  BANK["va2-b4"] = {
    id: "va2-b4", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author’s view of “changing the reviewers” is that it:",
    options: [
      "would solve the problem if panels were made large enough",
      "helps a little but leaves the underlying apparatus untouched",
      "is the most important reform available to funders at present",
      "would make review less reliable by introducing more variability"
    ],
    answer: 1,
    explanation: "Key Concept: Concessions in this passage are carefully bounded.\nStep-by-Step Solution: “That helps at the margin. It does not touch the deeper problem, which is that a decision about a future is being made with the apparatus of a decision about a present.”\nExam Trap: Option 3 reads the concession as endorsement, which the next sentence cancels.",
    evidence: "It does not touch the deeper problem, which is that a decision about a future is being made with the apparatus of a decision about a present",
    passage: "The peer review of a scientific paper and the peer review of a grant application are usually discussed as the same institution. They share a name, a vocabulary and a pool of reviewers, and they do opposite kinds of work. Reviewing a paper asks whether a claim is supported by the evidence presented. Reviewing a proposal asks whether a claim is worth the money required to find out, which is a question about the future and cannot be settled by evidence that does not yet exist.\n\nThe confusion has costs. A proposal is judged by panels who must imagine the result, and imagination is governed by familiarity: a project that resembles work the panel already admires is easier to imagine succeeding. This is not bias in the sense of prejudice against individuals. It is a structural preference for the recognisable, and it operates most strongly on the proposals that would be hardest to predict, which are the ones a funder might most want to find.\n\nThe asymmetry runs the other way as well. A paper can be reviewed by anyone competent in its method, and usually is, because the claim is on the page. A proposal can only be reviewed by someone who can form a view about a person's likelihood of doing something they have not done, which means the reviewer is partly assessing the applicant. The two institutions look alike and are asking different questions about different objects.\n\nReform proposals usually try to fix this by changing the reviewers, on the theory that a more diverse panel will imagine more broadly. That helps at the margin. It does not touch the deeper problem, which is that a decision about a future is being made with the apparatus of a decision about a present, and no panel composition changes the apparatus.\n\nThe more promising direction is to separate the two functions rather than to improve the mixture: judge the track record where a track record exists, and judge the proposal on whether its plan could produce a decisive answer, including if that answer is negative. The second is a technical question and can be reviewed as one. It is the first that has been smuggled in, unexamined, under the heading of scientific merit."
  };

  BANK["va2-b5"] = {
    id: "va2-b5", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author proposes judging a proposal “on whether its plan could produce a decisive answer”, which includes:",
    options: ["the possibility that the answer turns out negative", "a cost-benefit analysis of the institution", "evidence that the applicant has published recently", "a guarantee that the project will succeed"],
    answer: 0,
    explanation: "Key Concept: The qualification is inside the sentence the author proposes.\nStep-by-Step Solution: “whether its plan could produce a decisive answer, including if that answer is negative”.\nExam Trap: Option 4 substitutes the project’s success for the plan’s informativeness, which is what the author wants to replace.",
    passage: "The peer review of a scientific paper and the peer review of a grant application are usually discussed as the same institution. They share a name, a vocabulary and a pool of reviewers, and they do opposite kinds of work. Reviewing a paper asks whether a claim is supported by the evidence presented. Reviewing a proposal asks whether a claim is worth the money required to find out, which is a question about the future and cannot be settled by evidence that does not yet exist.\n\nThe confusion has costs. A proposal is judged by panels who must imagine the result, and imagination is governed by familiarity: a project that resembles work the panel already admires is easier to imagine succeeding. This is not bias in the sense of prejudice against individuals. It is a structural preference for the recognisable, and it operates most strongly on the proposals that would be hardest to predict, which are the ones a funder might most want to find.\n\nThe asymmetry runs the other way as well. A paper can be reviewed by anyone competent in its method, and usually is, because the claim is on the page. A proposal can only be reviewed by someone who can form a view about a person's likelihood of doing something they have not done, which means the reviewer is partly assessing the applicant. The two institutions look alike and are asking different questions about different objects.\n\nReform proposals usually try to fix this by changing the reviewers, on the theory that a more diverse panel will imagine more broadly. That helps at the margin. It does not touch the deeper problem, which is that a decision about a future is being made with the apparatus of a decision about a present, and no panel composition changes the apparatus.\n\nThe more promising direction is to separate the two functions rather than to improve the mixture: judge the track record where a track record exists, and judge the proposal on whether its plan could produce a decisive answer, including if that answer is negative. The second is a technical question and can be reviewed as one. It is the first that has been smuggled in, unexamined, under the heading of scientific merit."
  };

  BANK["va2-b6"] = {
    id: "va2-b6", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The phrase “smuggled in, unexamined, under the heading of scientific merit” suggests that:",
    options: [
      "applicants conceal their track records when they submit a proposal",
      "judgements about people enter proposal review without being acknowledged",
      "scientific merit has no meaning that a panel could ever agree on",
      "panels are dishonest about the criteria they say they are applying"
    ],
    answer: 1,
    explanation: "Key Concept: The phrase describes an unnoticed substitution, not a deception.\nStep-by-Step Solution: The paragraph distinguishes the two functions and says it is “the first that has been smuggled in” — the track-record judgement, operating under the other name.\nExam Trap: Option 4 turns an unexamined practice into deliberate concealment, which the passage does not allege.",
    passage: "The peer review of a scientific paper and the peer review of a grant application are usually discussed as the same institution. They share a name, a vocabulary and a pool of reviewers, and they do opposite kinds of work. Reviewing a paper asks whether a claim is supported by the evidence presented. Reviewing a proposal asks whether a claim is worth the money required to find out, which is a question about the future and cannot be settled by evidence that does not yet exist.\n\nThe confusion has costs. A proposal is judged by panels who must imagine the result, and imagination is governed by familiarity: a project that resembles work the panel already admires is easier to imagine succeeding. This is not bias in the sense of prejudice against individuals. It is a structural preference for the recognisable, and it operates most strongly on the proposals that would be hardest to predict, which are the ones a funder might most want to find.\n\nThe asymmetry runs the other way as well. A paper can be reviewed by anyone competent in its method, and usually is, because the claim is on the page. A proposal can only be reviewed by someone who can form a view about a person's likelihood of doing something they have not done, which means the reviewer is partly assessing the applicant. The two institutions look alike and are asking different questions about different objects.\n\nReform proposals usually try to fix this by changing the reviewers, on the theory that a more diverse panel will imagine more broadly. That helps at the margin. It does not touch the deeper problem, which is that a decision about a future is being made with the apparatus of a decision about a present, and no panel composition changes the apparatus.\n\nThe more promising direction is to separate the two functions rather than to improve the mixture: judge the track record where a track record exists, and judge the proposal on whether its plan could produce a decisive answer, including if that answer is negative. The second is a technical question and can be reviewed as one. It is the first that has been smuggled in, unexamined, under the heading of scientific merit."
  };

  BANK["va2-c1"] = {
    id: "va2-c1", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author’s main criticism of writing about the simple life is that it:",
    options: [
      "presents a redistribution of effort as a reduction in activity",
      "is written only by people who are wealthy enough to choose it",
      "ignores the environmental costs of consumption and of disposal",
      "advocates poverty without saying so and without defending it"
    ],
    answer: 0,
    explanation: "Key Concept: The passage repeatedly reframes simplicity as a different allocation of work.\nStep-by-Step Solution: “A household that grows its own food, repairs its own tools and mends its own clothes is not living simply in the sense of doing less”, and later “not a return to less, but a different distribution of effort”.\nExam Trap: Option 2 is the ad hominem version of the author’s point; the criticism offered is structural, not about the writers’ income.",
    passage: "The desire for a simpler life is one of the oldest themes in moral writing and one of the least examined. It is usually presented as a rejection of excess, and it is usually expressed by someone whose livelihood does not depend on the excess being sold. This is not hypocrisy, but it is a position, and the position has consequences that the writing rarely follows through.\n\nConsider what simplicity requires. A household that grows its own food, repairs its own tools and mends its own clothes is not living simply in the sense of doing less; it is performing, itself, a great deal of work that a division of labour performs elsewhere. The simplicity is real in the sense that fewer transactions occur, and it is paid for in hours. The hours are frequently the hours of women, which is a fact the literature has been slow to notice and slower to count.\n\nThere is a second cost, less discussed. A society organised around self-sufficiency has less use for the specialist, and the specialist is where much of the accumulated knowledge of a craft lives. The person who can repair a sewing machine is not living simply; they are living inside a division of labour that made their skill possible. Simplicity at scale would not preserve that skill, it would strand it.\n\nNone of this makes the critique of excess wrong. Consumption that produces no welfare, work that exists to justify a salary, and the conversion of every hour into a transaction are real losses, and the writers who name them are doing something valuable. The point is narrower: the alternative they propose is not a return to less, but a different distribution of effort, and its costs fall unevenly in ways that the moral vocabulary of simplicity is designed to make invisible.\n\nA serious defence of the simple life would have to say who does the work it requires, and what is lost when the specialist is dispensed with. It would be a less attractive essay and a more useful one."
  };

  BANK["va2-c2"] = {
    id: "va2-c2", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The observation that the hours are “frequently the hours of women” is used to show that:",
    options: [
      "men are more likely than women to write about the simple life",
      "the costs of a simpler life fall unevenly, which the vocabulary conceals",
      "households should divide their labour equally between the adults",
      "simplicity is impossible to practise in cities of any size"
    ],
    answer: 1,
    explanation: "Key Concept: The observation is introduced as a cost, and the paragraph ends by naming what it is a cost of.\nStep-by-Step Solution: “The hours are frequently the hours of women, which is a fact the literature has been slow to notice and slower to count.” It is an incidence of cost.\nExam Trap: Option 3 is a policy conclusion the author does not draw; the observation is about accounting, not prescription.",
    passage: "The desire for a simpler life is one of the oldest themes in moral writing and one of the least examined. It is usually presented as a rejection of excess, and it is usually expressed by someone whose livelihood does not depend on the excess being sold. This is not hypocrisy, but it is a position, and the position has consequences that the writing rarely follows through.\n\nConsider what simplicity requires. A household that grows its own food, repairs its own tools and mends its own clothes is not living simply in the sense of doing less; it is performing, itself, a great deal of work that a division of labour performs elsewhere. The simplicity is real in the sense that fewer transactions occur, and it is paid for in hours. The hours are frequently the hours of women, which is a fact the literature has been slow to notice and slower to count.\n\nThere is a second cost, less discussed. A society organised around self-sufficiency has less use for the specialist, and the specialist is where much of the accumulated knowledge of a craft lives. The person who can repair a sewing machine is not living simply; they are living inside a division of labour that made their skill possible. Simplicity at scale would not preserve that skill, it would strand it.\n\nNone of this makes the critique of excess wrong. Consumption that produces no welfare, work that exists to justify a salary, and the conversion of every hour into a transaction are real losses, and the writers who name them are doing something valuable. The point is narrower: the alternative they propose is not a return to less, but a different distribution of effort, and its costs fall unevenly in ways that the moral vocabulary of simplicity is designed to make invisible.\n\nA serious defence of the simple life would have to say who does the work it requires, and what is lost when the specialist is dispensed with. It would be a less attractive essay and a more useful one."
  };

  BANK["va2-c3"] = {
    id: "va2-c3", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The argument about the sewing-machine repairer is intended to establish that:",
    options: [
      "specialist skill is a product of the division of labour that simplicity would strand",
      "craft knowledge is no longer worth preserving in an industrial economy",
      "repair is more valuable to a society than manufacture of new goods",
      "self-sufficiency requires expensive tools that most households lack"
    ],
    answer: 0,
    explanation: "Key Concept: The example is followed by the claim it supports.\nStep-by-Step Solution: “they are living inside a division of labour that made their skill possible… Simplicity at scale would not preserve that skill, it would strand it.”\nExam Trap: Option 4 takes the machine as the subject when the passage’s subject is the skill that maintains it.",
    passage: "The desire for a simpler life is one of the oldest themes in moral writing and one of the least examined. It is usually presented as a rejection of excess, and it is usually expressed by someone whose livelihood does not depend on the excess being sold. This is not hypocrisy, but it is a position, and the position has consequences that the writing rarely follows through.\n\nConsider what simplicity requires. A household that grows its own food, repairs its own tools and mends its own clothes is not living simply in the sense of doing less; it is performing, itself, a great deal of work that a division of labour performs elsewhere. The simplicity is real in the sense that fewer transactions occur, and it is paid for in hours. The hours are frequently the hours of women, which is a fact the literature has been slow to notice and slower to count.\n\nThere is a second cost, less discussed. A society organised around self-sufficiency has less use for the specialist, and the specialist is where much of the accumulated knowledge of a craft lives. The person who can repair a sewing machine is not living simply; they are living inside a division of labour that made their skill possible. Simplicity at scale would not preserve that skill, it would strand it.\n\nNone of this makes the critique of excess wrong. Consumption that produces no welfare, work that exists to justify a salary, and the conversion of every hour into a transaction are real losses, and the writers who name them are doing something valuable. The point is narrower: the alternative they propose is not a return to less, but a different distribution of effort, and its costs fall unevenly in ways that the moral vocabulary of simplicity is designed to make invisible.\n\nA serious defence of the simple life would have to say who does the work it requires, and what is lost when the specialist is dispensed with. It would be a less attractive essay and a more useful one."
  };

  BANK["va2-c4"] = {
    id: "va2-c4", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author says the critique of excess is “not wrong” in order to:",
    options: [
      "suggest that the writers of this literature are insincere in what they say",
      "show that consumption in a modern economy cannot be reduced at all",
      "endorse the policy proposals that the critique of excess implies",
      "separate the diagnosis, which is valuable, from the alternative, which is under-argued"
    ],
    answer: 3,
    explanation: "Key Concept: Grants are usually followed by a restriction of what they support.\nStep-by-Step Solution: “the writers who name them are doing something valuable. The point is narrower: the alternative they propose is not a return to less…”\nExam Trap: Option 1 contradicts the passage, which says the writers are “doing something valuable”.",
    passage: "The desire for a simpler life is one of the oldest themes in moral writing and one of the least examined. It is usually presented as a rejection of excess, and it is usually expressed by someone whose livelihood does not depend on the excess being sold. This is not hypocrisy, but it is a position, and the position has consequences that the writing rarely follows through.\n\nConsider what simplicity requires. A household that grows its own food, repairs its own tools and mends its own clothes is not living simply in the sense of doing less; it is performing, itself, a great deal of work that a division of labour performs elsewhere. The simplicity is real in the sense that fewer transactions occur, and it is paid for in hours. The hours are frequently the hours of women, which is a fact the literature has been slow to notice and slower to count.\n\nThere is a second cost, less discussed. A society organised around self-sufficiency has less use for the specialist, and the specialist is where much of the accumulated knowledge of a craft lives. The person who can repair a sewing machine is not living simply; they are living inside a division of labour that made their skill possible. Simplicity at scale would not preserve that skill, it would strand it.\n\nNone of this makes the critique of excess wrong. Consumption that produces no welfare, work that exists to justify a salary, and the conversion of every hour into a transaction are real losses, and the writers who name them are doing something valuable. The point is narrower: the alternative they propose is not a return to less, but a different distribution of effort, and its costs fall unevenly in ways that the moral vocabulary of simplicity is designed to make invisible.\n\nA serious defence of the simple life would have to say who does the work it requires, and what is lost when the specialist is dispensed with. It would be a less attractive essay and a more useful one."
  };

  BANK["va2-c5"] = {
    id: "va2-c5", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which of the following would the author consider a serious defence of the simple life?",
    options: [
      "A history of the movement and of its most influential writers.",
      "An account of the pleasure of owning fewer objects and buying less.",
      "An account of who performs the added labour and what specialist knowledge is lost.",
      "A proof that consumption does not in fact increase human welfare."
    ],
    answer: 2,
    explanation: "Key Concept: The final paragraph states what such a defence would have to do.\nStep-by-Step Solution: “A serious defence of the simple life would have to say who does the work it requires, and what is lost when the specialist is dispensed with.”\nExam Trap: Option 2 is the register the author finds agreeable but insufficient.",
    passage: "The desire for a simpler life is one of the oldest themes in moral writing and one of the least examined. It is usually presented as a rejection of excess, and it is usually expressed by someone whose livelihood does not depend on the excess being sold. This is not hypocrisy, but it is a position, and the position has consequences that the writing rarely follows through.\n\nConsider what simplicity requires. A household that grows its own food, repairs its own tools and mends its own clothes is not living simply in the sense of doing less; it is performing, itself, a great deal of work that a division of labour performs elsewhere. The simplicity is real in the sense that fewer transactions occur, and it is paid for in hours. The hours are frequently the hours of women, which is a fact the literature has been slow to notice and slower to count.\n\nThere is a second cost, less discussed. A society organised around self-sufficiency has less use for the specialist, and the specialist is where much of the accumulated knowledge of a craft lives. The person who can repair a sewing machine is not living simply; they are living inside a division of labour that made their skill possible. Simplicity at scale would not preserve that skill, it would strand it.\n\nNone of this makes the critique of excess wrong. Consumption that produces no welfare, work that exists to justify a salary, and the conversion of every hour into a transaction are real losses, and the writers who name them are doing something valuable. The point is narrower: the alternative they propose is not a return to less, but a different distribution of effort, and its costs fall unevenly in ways that the moral vocabulary of simplicity is designed to make invisible.\n\nA serious defence of the simple life would have to say who does the work it requires, and what is lost when the specialist is dispensed with. It would be a less attractive essay and a more useful one."
  };

  BANK["va2-c6"] = {
    id: "va2-c6", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "“A less attractive essay and a more useful one” implies that:",
    options: [
      "the author intends to write such an essay at a later date",
      "moral writing should avoid persuasion and stick to description",
      "useful writing is usually badly written and deserves no audience",
      "the attractive form of this genre depends on leaving its costs out"
    ],
    answer: 3,
    explanation: "Key Concept: The comparative is doing an argumentative job, not a stylistic one.\nStep-by-Step Solution: The preceding sentence asks for an accounting of costs, and the closing line says that accounting would spoil the appeal — which locates the appeal in the omission.\nExam Trap: Option 3 generalises beyond the passage, which contrasts two forms of one genre rather than making a claim about writing at large.",
    evidence: "A serious defence of the simple life would have to say who does the work it requires, and what is lost when the specialist is dispensed with.",
    passage: "The desire for a simpler life is one of the oldest themes in moral writing and one of the least examined. It is usually presented as a rejection of excess, and it is usually expressed by someone whose livelihood does not depend on the excess being sold. This is not hypocrisy, but it is a position, and the position has consequences that the writing rarely follows through.\n\nConsider what simplicity requires. A household that grows its own food, repairs its own tools and mends its own clothes is not living simply in the sense of doing less; it is performing, itself, a great deal of work that a division of labour performs elsewhere. The simplicity is real in the sense that fewer transactions occur, and it is paid for in hours. The hours are frequently the hours of women, which is a fact the literature has been slow to notice and slower to count.\n\nThere is a second cost, less discussed. A society organised around self-sufficiency has less use for the specialist, and the specialist is where much of the accumulated knowledge of a craft lives. The person who can repair a sewing machine is not living simply; they are living inside a division of labour that made their skill possible. Simplicity at scale would not preserve that skill, it would strand it.\n\nNone of this makes the critique of excess wrong. Consumption that produces no welfare, work that exists to justify a salary, and the conversion of every hour into a transaction are real losses, and the writers who name them are doing something valuable. The point is narrower: the alternative they propose is not a return to less, but a different distribution of effort, and its costs fall unevenly in ways that the moral vocabulary of simplicity is designed to make invisible.\n\nA serious defence of the simple life would have to say who does the work it requires, and what is lost when the specialist is dispensed with. It would be a less attractive essay and a more useful one."
  };

  BANK["va2-s01"] = {
    id: "va2-s01", topic: "Vocabulary", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the word closest in meaning to OBDURATE:",
    options: ["stubborn", "obsolete", "overbearing", "hesitant"],
    answer: 0,
    explanation: "Key Concept: OBDURATE means refusing to change one’s opinion or course.\nStep-by-Step Solution: “Stubborn” captures the refusal to yield. The root is the Latin obdurare, to harden.\nExam Trap: “Overbearing” is about manner, not about refusing to be moved. Option 2 is a sound-alike and option 4 is the opposite failure: hesitancy yields, which is precisely what obduracy refuses to do.",
  };

  BANK["va2-s02"] = {
    id: "va2-s02", topic: "Vocabulary", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the word closest in meaning to LACONIC:",
    options: ["verbose", "terse", "lenient", "mournful"],
    answer: 1,
    explanation: "Key Concept: Laconic means using very few words, from Laconia, the region of Sparta.\nStep-by-Step Solution: “Terse” is the nearest match.\nExam Trap: “Lenient” is a false friend in sound, not in meaning. “Verbose” is the exact antonym. Option 1 is the exact opposite of laconic, so it can be eliminated on the meaning alone rather than on the association with Sparta.",
  };

  BANK["va2-s03"] = {
    id: "va2-s03", topic: "Vocabulary", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the word most nearly opposite to EBULLIENT:",
    options: ["subdued", "bubbling", "spontaneous", "exuberant"],
    answer: 0,
    explanation: "Key Concept: Ebullient means overflowing with enthusiasm.\nStep-by-Step Solution: The opposite is low in energy and expression, so “subdued”.\nExam Trap: Options 4 and 3 are near-synonyms, not opposites. Read whether the stem asks for the opposite. Option 2 is the closest synonym of the word itself, which is the trap: the stem asks for the opposite.",
  };

  BANK["va2-s04"] = {
    id: "va2-s04", topic: "Vocabulary", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The word PUSILLANIMOUS would most likely describe someone who:",
    options: ["is generous with money", "argues in bad faith", "takes bold risks without calculation", "avoids conflict out of fear"],
    answer: 3,
    explanation: "Key Concept: Pusillanimous means showing a lack of courage.\nStep-by-Step Solution: The root animus, spirit, plus pusillus, very small: small-spirited. Option 4 fits.\nExam Trap: “Arguments in bad faith” describes dishonesty; the word describes timidity. Option 3 describes the opposite failure, recklessness, which is what pusillanimity is defined against.",
  };

  BANK["va2-s05"] = {
    id: "va2-s05",
    topic: "Vocabulary in context",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The minister’s apology to the committee was a ______: it cost him nothing, asked for nothing, and was tabled on the day the committee’s report was due.",
    options: [
      "a sop to the committee, offered to pacify it at no cost",
      "a rebuke to the committee, delivered in the plainest terms",
      "a recusal, removing him from any part in the committee’s work",
      "an overture, opening negotiations about the committee’s findings"
    ],
    answer: 0,
    explanation: "Key Concept: The colon defines the blank — it cost nothing, asked nothing, and arrived on the day the report was due — which is a gesture, not a concession.\nStep-by-Step Solution: A sop is a token offered to pacify someone, and every detail after the colon describes a token rather than a remedy.\nExam Trap: “An overture” also describes something offered to another party, and is the strongest distractor — but an overture opens a negotiation, whereas this gesture is designed to close one down cheaply."
  };

  BANK["va2-s06"] = {
    id: "va2-s06", topic: "Vocabulary", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the sentence in which TENABLE is used correctly:",
    options: [
      "She tenable the offer within a week of its being made.",
      "His tenable manner put the whole panel at ease immediately.",
      "The tenable roof leaked again after the storm had passed.",
      "The argument is tenable only if we accept its first premise."
    ],
    answer: 3,
    explanation: "Key Concept: Tenable means defensible, able to be maintained against objection. It describes positions, not roofs or manners.\nStep-by-Step Solution: Only option 4 gives it a proposition to describe, and the conditional is the kind of thing one says of a position.\nExam Trap: Option 1 treats it as a verb; option 2 as a personality adjective.",
  };

  BANK["va2-s07"] = {
    id: "va2-s07", topic: "Vocabulary", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The word INCHOATE most nearly means:",
    options: ["deliberately obscure", "recently completed", "half-formed", "chaotic beyond repair"],
    answer: 2,
    explanation: "Key Concept: Inchoate means just begun and so not fully formed.\nStep-by-Step Solution: “Half-formed”. The word carries no judgement about repairability.\nExam Trap: “Chaotic beyond repair” imports hopelessness; inchoate describes a stage, not a verdict. Option 1 is a different fault in the same family, and option 2 is the opposite stage; only option 3 preserves the idea of a beginning.",
  };

  BANK["va2-s08"] = {
    id: "va2-s08", topic: "Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The phrase “to take something with a pinch of salt” means to:",
    options: ["accept it with caution", "add flavour to a claim", "reject it outright", "repeat it carelessly"],
    answer: 0,
    explanation: "Key Concept: The idiom urges scepticism about the reliability of what is said, not outright dismissal.\nStep-by-Step Solution: “With caution” captures the reserve.\nExam Trap: Option 3 is stronger than the idiom; you still take it, just not wholly. Option 4 goes the other way and takes the claim uncritically, which is the error the idiom is warning against rather than committing.",
  };

  BANK["va2-s09"] = {
    id: "va2-s09",
    topic: "Idioms",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "For eighteen months the committee had ______: the auditors had flagged the same irregularity three times, and each time the minutes recorded that it would be considered at a later meeting.",
    options: [
      "buried its head in the sand about a problem that was obvious",
      "acted behind closed doors, keeping its proceedings from the public",
      "worked through the night on the question and made no progress",
      "lost the authority it needed in order to act on the question"
    ],
    answer: 0,
    explanation: "Key Concept: The colon gives the pattern — a flagged irregularity deferred three times — which is avoidance of a known problem, not secrecy or effort.\nStep-by-Step Solution: To bury one’s head in the sand is to refuse to face an obvious difficulty, which is what repeated deferral of a flagged irregularity amounts to.\nExam Trap: “Acted behind closed doors” is the tempting choice for anyone who reads “minutes” and infers concealment, but the minutes record the deferral openly; nothing is hidden."
  };

  BANK["va2-s10"] = {
    id: "va2-s10",
    topic: "Idioms",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The inspection found that the builder had ______: the roof had been laid with half the specified fixings, the insulation was thinner than the drawings required, and the fire doors had never been hung.",
    options: [
      "cut corners, saving effort by doing work less thoroughly than specified",
      "shortened the route, finding a faster way to complete the same work",
      "negotiated the costs down, reducing what the client was charged",
      "ended the argument early, closing the dispute before it reached a hearing"
    ],
    answer: 0,
    explanation: "Key Concept: The colon lists the evidence — half the fixings, thinner insulation, doors never hung — which describes work done improperly to save effort.\nStep-by-Step Solution: To cut corners is to do something less thoroughly or cheaply than it should be done, which is exactly what the three omissions establish.\nExam Trap: “Negotiated the costs down” matches the word “cost” in the explanation rather than the evidence: the builder saved money, but the finding is about the standard of the work, not the price agreed."
  };

  BANK["va2-s11"] = {
    id: "va2-s11", topic: "Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "In “the report was damning with faint praise”, the praise was:",
    options: [
      "given reluctantly by a rival who resented having to give it",
      "sincere but understated, and not intended to carry much weight",
      "so weak that it implied criticism rather than approval",
      "withheld entirely, so that no praise was offered at all"
    ],
    answer: 2,
    explanation: "Key Concept: To damn with faint praise is to praise so mildly that the mildness itself is the judgement.\nStep-by-Step Solution: The effect is criticism by degree.\nExam Trap: Option 2 takes the praise at face value; the idiom is ironic. Option 1 supplies a motive the words do not show, and option 3 removes the praise that the idiom requires in order to withhold it.",
  };

  BANK["va2-s12"] = {
    id: "va2-s12", topic: "Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "“To leave no stone unturned” means to:",
    options: ["make a mess of a task", "overturn a decision", "abandon a search", "try every possible means"],
    answer: 3,
    explanation: "Key Concept: The idiom describes exhaustive effort.\nStep-by-Step Solution: “Every possible means”.\nExam Trap: Option 2 confuses the literal image of an overturned stone with a decision being reversed. Option 3 describes giving up, which is the opposite of the exhaustive search the idiom names.",
  };

  BANK["va2-s13"] = {
    id: "va2-s13", topic: "Phrasal Verbs", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The meeting was ___ because too few members attended.",
    options: ["called up", "called for", "called off", "called on"],
    answer: 2,
    explanation: "Key Concept: Call off means to cancel.\nStep-by-Step Solution: Too few members means it did not happen, so “called off”.\nExam Trap: “Called for” means demanded or required, and reads plausibly but not with “because too few attended”. Option 1 means summoned, and option 4 means visited; neither describes a meeting that failed for want of a quorum.",
  };

  BANK["va2-s14"] = {
    id: "va2-s14", topic: "Phrasal Verbs", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "She managed to ___ her argument despite the interruptions.",
    options: ["put up with", "put across", "put off", "put down"],
    answer: 1,
    explanation: "Key Concept: Put across means to communicate successfully.\nStep-by-Step Solution: The sentence is about getting an argument understood.\nExam Trap: “Put up with” takes an object of the thing tolerated, and would mean she tolerated her own argument. Option 3 means postponed, which would describe a delay rather than the communication of an argument.",
  };

  BANK["va2-s15"] = {
    id: "va2-s15", topic: "Phrasal Verbs", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The new evidence ___ the earlier explanation, which no longer held.",
    options: ["broke down", "brought about", "blew over", "backed up"],
    answer: 0,
    explanation: "Key Concept: Break down here means to collapse or fail.\nStep-by-Step Solution: “Which no longer held” tells you the explanation failed.\nExam Trap: “Backed up” reverses the meaning; watch the second clause for the direction of the effect. Option 2 means caused, which reverses the direction: the explanation did not cause the doubt, it failed to answer it.",
  };

  BANK["va2-s16"] = {
    id: "va2-s16", topic: "Phrasal Verbs", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "They had to ___ the plan when the funding fell through.",
    options: ["fall back on", "scale back", "hold out", "carry off"],
    answer: 1,
    explanation: "Key Concept: Scale back means to reduce in size or ambition.\nStep-by-Step Solution: Losing funding does not end the plan necessarily; it reduces it. “Scale back” fits “had to”.\nExam Trap: “Fall back on” requires an alternative as its object, and none is named. Option 3 means resisted, which is the opposite of reducing a plan, and option 4 means to complete something difficult.",
  };

  BANK["va2-s17"] = {
    id: "va2-s17", topic: "Grammar", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Neither the supervisor nor the assistants ___ willing to sign the report.",
    options: ["were", "has been", "is", "was"],
    answer: 0,
    explanation: "Key Concept: With “neither… nor…”, the verb agrees with the nearer subject.\nStep-by-Step Solution: The nearer subject is “assistants”, plural, so “were”.\nExam Trap: The first noun (“supervisor”) is singular and tempts “was”; proximity, not position, decides. Option 2 is a perfect tense and option 4 a singular verb; only the plural is licensed by the nearer subject.",
  };

  BANK["va2-s18"] = {
    id: "va2-s18", topic: "Grammar", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the grammatically correct sentence.",
    options: ["The file, walking through the archive, was found.", "Walking through the archive, the file was found by me.", "Walking through the archive, I found the file.", "Walking through the archive, the file found me."],
    answer: 2,
    explanation: "Key Concept: A participial phrase must attach to the subject that performs the action.\nStep-by-Step Solution: The walker is “I”, so “I” must be the subject of the main clause.\nExam Trap: Option 2 is the classic dangling modifier: it makes the file walk. Option 1 makes the file do the walking and option 3 makes the file find itself, so both leave the participle without a subject that can perform it.",
  };

  BANK["va2-s19"] = {
    id: "va2-s19", topic: "Grammar", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "A large number of applications ___ received, and the number of shortlisted candidates ___ small.",
    options: ["were / are", "was / is", "was / were", "were / is"],
    answer: 3,
    explanation: "Key Concept: “A number of” takes a plural verb; “the number of” takes a singular one.\nStep-by-Step Solution: “A large number of applications were…” and “the number… is small”.\nExam Trap: The two constructions look identical and behave oppositely. Option 1 has both verbs plural and option 2 both singular, so each fails on one half of the sentence.",
  };

  BANK["va2-s20"] = {
    id: "va2-s20", topic: "Grammar", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Identify the sentence with an error.",
    options: ["Not only he resigned, but he also left the country.", "Hardly had the results been announced when the funding was withdrawn.", "No sooner had she spoken than the room fell silent.", "Scarcely had the vote passed when the protests began."],
    answer: 0,
    explanation: "Key Concept: Negative adverbials at the head of a clause require inversion, and “not only” is one of them.\nStep-by-Step Solution: Option 1 should read “Not only did he resign, but he also left the country.”\nExam Trap: Options 2–3 use inversion correctly, so they look wrong to a reader who has learned the pattern only by sound.",
  };

  BANK["va2-s21"] = {
    id: "va2-s21", topic: "Critical Reasoning", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Most students who attend the evening revision sessions improve their scores. The department concludes that the sessions cause the improvement. Which finding would most weaken this?",
    options: [
      "Some of the students who attended the sessions did not improve.",
      "The students who attend are those already most likely to improve.",
      "The sessions are taught by the most experienced staff in the school.",
      "Attendance at the sessions was voluntary rather than required."
    ],
    answer: 1,
    explanation: "Key Concept: A causal claim from a correlation is weakened by a confound: a pre-existing difference between the groups.\nStep-by-Step Solution: If attenders were already the likeliest to improve, the sessions add nothing, and the correlation is explained by selection.\nExam Trap: Option 1 weakens only a universal claim, and the premise was “most”. Option 4 matters only if voluntariness implies self-selection, which option 2 states directly.",
  };

  BANK["va2-s22"] = {
    id: "va2-s22", topic: "Critical Reasoning", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The city’s buses ran on time on every day it did not rain last month. Therefore rain causes delays. The reasoning is flawed because it:",
    options: [
      "late buses on dry days would never appear in the evidence described",
      "it overestimates the number of rainy days in the month in question",
      "it confuses correlation with causation, and in both directions",
      "it assumes that buses are the only form of transport available"
    ],
    answer: 0,
    explanation: "Key Concept: The premise is a statement about dry days only; late buses could also have occurred then.\nStep-by-Step Solution: “Ran on time on every day it did not rain” does not report what happened on those days in full, and the conclusion needs a comparison with dry-day delays.\nExam Trap: Option 3 is the vocabulary of the usual answer but not the actual defect, which is an incomplete base of evidence.",
  };

  BANK["va2-j1"] = {
    id: "va2-j1", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as six letters, for example A B C D E F.\n\nA. Every further decision made on that figure inherits the limitation, whatever its precision.\nB. What this view leaves out is that a number answers only the question it was built to ask.\nC. Measurement is often proposed as the answer to disagreement, on the ground that a number settles what an argument cannot.\nD. A city that counts waiting times at its clinics will learn how long patients wait and nothing at all about whether the care was any good.\nE. It is not that the measurement was inaccurate; it is that accuracy is not the same as relevance.\nF. The precision of the instrument is what makes the mistake so hard to see.",
    answerText: "CBDEAF",
    traps: ["EBDCAF", "ABDECF", "CBDEFA"],
    explanation: "Key Concept: A paragraph about measurement turns on the sentence that states the proposal and the sentence that carries the objection to it.\nStep-by-Step Solution: C makes the proposal, that a number settles what an argument cannot. B names what the view leaves out, “a number answers only the question it was built to ask”, and D gives the case: a clinic count that learns how long patients wait and nothing about the care. E rules out the wrong diagnosis, inaccuracy, in favour of irrelevance. A draws the consequence for later decisions, and F closes on why the mistake is hard to see: the precision of the instrument. Order: C-B-D-E-A-F.\nWhy not C-B-D-E-F-A? That puts F, the explanation of why the mistake is invisible, before A, which is the consequence a reader is meant to act on, so the paragraph ends on a remark about instruments rather than on the limitation.",
  };

  BANK["va2-j2"] = {
    id: "va2-j2", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as six letters, for example A B C D E F.\n\nA. The temptation to frame a claim this way is understandable, because a claim that cannot fail cannot be embarrassed.\nB. The difficulty is not that such a hypothesis is false, but that it forbids nothing.\nC. This is the oldest objection in the philosophy of science and it remains the hardest to answer in practice.\nD. But an unfalsifiable claim cannot be relied on either, since it will be equally consistent with the next observation as with the last.\nE. A theory that survives every test has not been confirmed; it has been excused from being tested.\nF. A hypothesis that explains every possible observation explains nothing in particular.",
    answerText: "FCBEAD",
    traps: ["ECBFAD", "CFBEAD", "DCBEAF"],
    explanation: "Key Concept: An objection must be made before it is named, so the history of an argument cannot open the paragraph.\nStep-by-Step Solution: F states the claim, that a hypothesis explaining every possible observation explains nothing in particular. C then names the objection historically, which is possible only once it has been put, and B says precisely why the hypothesis forbids nothing. E restates B as a verdict, so B must precede E. A explains the temptation to frame a claim so that it cannot fail, and D supplies the positive half: such a claim cannot be relied on either. Order: F-C-B-E-A-D.\nWhy not E-C-B-F-A-D? That opens on the verdict, that a theory surviving every test has been “excused from being tested”, before the claim it is a verdict on has been stated.",
  };

  BANK["va2-j3"] = {
    id: "va2-j3", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as six letters, for example A B C D E F.\n\nA. Groups asked to deliberate longer tend to converge on the view held with most confidence before the discussion began.\nB. It is widely assumed that a longer deliberation produces a better decision.\nC. Yet the empirical record gives this assumption much less support than its popularity suggests.\nD. The discussion is not pointless, since it can surface information the group did not have.\nE. What it rarely does is revise the judgement the group was already inclined to make.\nF. In one study of expert panels, six additional hours of discussion changed the final recommendation in roughly one case in twenty.",
    answerText: "BCAFDE",
    traps: ["BCADFE", "BACFDE", "BEAFDC"],
    explanation: "Key Concept: Where a paragraph concedes a point before limiting it, the concession must be complete before the limitation arrives.\nStep-by-Step Solution: B states the assumption, that longer deliberation produces better decisions, and C turns against it (“Yet the empirical record”). A generalises what the record shows, and F supplies the study: six extra hours changed one recommendation in twenty. D concedes that the discussion is not pointless, and E delivers the qualification that it rarely revises the judgement the group already held. Order: B-C-A-F-D-E.\nWhy not B-C-A-D-F-E? That concedes the value of discussion (D) before F has given the finding the concession is measured against, so “not pointless” is generous rather than precise.",
  };

  BANK["va2-j4"] = {
    id: "va2-j4", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as six letters, for example A B C D E F.\n\nA. But a design that ignores them will keep producing them accidentally, which is worse than producing them deliberately.\nB. A norm is not the same thing as a rule, although the two are constantly confused in institutional writing.\nC. A colleague who is quietly not invited again has been sanctioned, and no procedure was followed.\nD. This distinction matters because sanctions of the second kind are administered by people who are not aware of administering them.\nE. A rule specifies what will happen to you if you do a certain thing; a norm specifies what will be thought of you.\nF. The objection is that such informal penalties are too vague to count as institutional design.",
    answerText: "BEDCFA",
    traps: ["BEACFD", "BECDFA", "DEBCFA"],
    explanation: "Key Concept: A definition-and-distinction paragraph needs the definition, then the reason it matters, then the case, then the objection and its answer.\nStep-by-Step Solution: B states the difference to be drawn, and E draws it: a rule specifies what will happen to you, a norm what will be thought of you. D gives the reason the distinction matters, that sanctions of the second kind are administered by people unaware of administering them. C supplies the case, the colleague who is quietly not invited again, and F raises the objection that such penalties are too vague to count as design. A answers it. Order: B-E-D-C-F-A.\nWhy not B-E-C-D-F-A? That gives the case of the uninvited colleague (C) before D has said what the case is an instance of, so the illustration arrives before the point.",
  };

  BANK["va2-j5"] = {
    id: "va2-j5", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as six letters, for example A B C D E F.\n\nA. The lesson for anyone reading such an account is to ask, at each decision, what the alternatives looked like before the ending was known.\nB. The history of a successful institution is usually written backwards from its success.\nC. What it does produce is a systematic overestimate of how much of the outcome was intended.\nD. This is not dishonest, and it is not even avoidable, since the historian knows how the story ends.\nE. A choice that happened to work is remembered as a choice that was wise.\nF. The result is a narrative in which each early decision looks like a step towards an outcome that nobody at the time could have named.",
    answerText: "BFEDCA",
    traps: ["EFBDCA", "BAEDCF", "BDEFCA"],
    explanation: "Key Concept: A paragraph describing a bias must name the process that produces it before it reports the effect, and can only then excuse the people involved.\nStep-by-Step Solution: B makes the claim, that the history of a successful institution is written backwards from its success. F spells out the resulting narrative, in which every early decision looks like a step towards an outcome nobody could then have named. E gives the mechanism, a choice that happened to work remembered as one that was wise. D then excuses the historians, who know how the story ends, and C states what the account nevertheless produces, a systematic overestimate of intent. A closes with the lesson for a reader. Order: B-F-E-D-C-A.\nWhy not E-F-B-D-C-A? That opens on the mechanism, a choice remembered as wise, before B has said what it is a mechanism of, so the reader meets the effect before the claim it explains.",
  };

  BANK["va3-a1"] = {
    id: "va3-a1", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author says the pattern of metric-then-management is “not a story about bad faith” because:",
    options: [
      "hospitals are unusually honest institutions compared with others",
      "the public demands metrics and will not fund a hospital without them",
      "the people who design metrics are usually incompetent rather than cynical",
      "the drift happens through ordinary use rather than through anyone’s intention"
    ],
    answer: 3,
    explanation: "Key Concept: The phrase is explained by the sentence that follows it.\nStep-by-Step Solution: A hospital that counts waiting times “in order to reassure the public” ends up managed against the count. The motive is respectable; the outcome is structural.\nExam Trap: Option 3 confuses bad faith with error; the author is describing neither, but drift.",
    evidence: "in order to reassure the public",
    passage: "Every profession that has been asked to justify itself has produced a metric, and every metric has then become the thing the profession is managed against. The pattern is old enough to be a law, and it is worth noticing that it is not a story about bad faith. A hospital that begins counting waiting times in order to reassure the public will, within a decade, be a hospital whose waiting times are the object of management, and whose clinicians have learned which of their judgements are legible to the count and which are not.\n\nThe interesting question is not whether this happens but what is lost when it does. A clinician treating two patients with the same condition may reasonably give more time to the one whose situation is more complicated, and this is a judgement that no count of average waiting time can see. When the count becomes binding, the judgement does not disappear; it becomes a deviation that has to be justified, and the clinician learns that justifying it is expensive.\n\nThere is a tempting response, which is to say that the metric should be more sophisticated. Add a severity adjustment, a case-mix index, a weighted score. This improves the count, and it does not solve the problem, because the problem is structural: whatever the count includes, someone is doing work that the count does not describe, and is now doing it against the current.\n\nNone of this is an argument for abolishing measurement. A profession that cannot say what it does is not in a strong position to defend its judgement against a manager who has a spreadsheet. The argument is narrower and, unfortunately, less useful for a slogan: a metric is a description of work, and the moment it becomes a description of the worker, it stops being able to see the thing it was built for."
  };

  BANK["va3-a2"] = {
    id: "va3-a2", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The clinician example is used to show that:",
    options: [
      "average measures are always misleading when they describe clinical work",
      "doctors prefer complicated cases and give them time out of preference",
      "some clinical judgements are invisible to a count and become costly when the count binds",
      "waiting times are a poor measure of the quality of care that is delivered"
    ],
    answer: 2,
    explanation: "Key Concept: The example illustrates a specific mechanism, not a general scepticism about averages.\nStep-by-Step Solution: “the judgement does not disappear; it becomes a deviation that has to be justified, and the clinician learns that justifying it is expensive.”\nExam Trap: Option 4 is true in a loose sense but is not what the example demonstrates, which is about the cost of acting outside the count.",
    passage: "Every profession that has been asked to justify itself has produced a metric, and every metric has then become the thing the profession is managed against. The pattern is old enough to be a law, and it is worth noticing that it is not a story about bad faith. A hospital that begins counting waiting times in order to reassure the public will, within a decade, be a hospital whose waiting times are the object of management, and whose clinicians have learned which of their judgements are legible to the count and which are not.\n\nThe interesting question is not whether this happens but what is lost when it does. A clinician treating two patients with the same condition may reasonably give more time to the one whose situation is more complicated, and this is a judgement that no count of average waiting time can see. When the count becomes binding, the judgement does not disappear; it becomes a deviation that has to be justified, and the clinician learns that justifying it is expensive.\n\nThere is a tempting response, which is to say that the metric should be more sophisticated. Add a severity adjustment, a case-mix index, a weighted score. This improves the count, and it does not solve the problem, because the problem is structural: whatever the count includes, someone is doing work that the count does not describe, and is now doing it against the current.\n\nNone of this is an argument for abolishing measurement. A profession that cannot say what it does is not in a strong position to defend its judgement against a manager who has a spreadsheet. The argument is narrower and, unfortunately, less useful for a slogan: a metric is a description of work, and the moment it becomes a description of the worker, it stops being able to see the thing it was built for."
  };

  BANK["va3-a3"] = {
    id: "va3-a3", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Why does the author say that a more sophisticated metric “does not solve the problem”?",
    options: [
      "because managers cannot understand a metric of that degree of complexity",
      "because clinicians resist any measurement of their work on principle",
      "because sophisticated metrics are too expensive for a hospital to maintain",
      "because whatever is counted, some work remains undescribed"
    ],
    answer: 3,
    explanation: "Key Concept: The reason given is explicitly structural.\nStep-by-Step Solution: “whatever the count includes, someone is doing work that the count does not describe, and is now doing it against the current.”\nExam Trap: Option 2 contradicts the passage, which says clinicians adapt to counts rather than resist them.",
    passage: "Every profession that has been asked to justify itself has produced a metric, and every metric has then become the thing the profession is managed against. The pattern is old enough to be a law, and it is worth noticing that it is not a story about bad faith. A hospital that begins counting waiting times in order to reassure the public will, within a decade, be a hospital whose waiting times are the object of management, and whose clinicians have learned which of their judgements are legible to the count and which are not.\n\nThe interesting question is not whether this happens but what is lost when it does. A clinician treating two patients with the same condition may reasonably give more time to the one whose situation is more complicated, and this is a judgement that no count of average waiting time can see. When the count becomes binding, the judgement does not disappear; it becomes a deviation that has to be justified, and the clinician learns that justifying it is expensive.\n\nThere is a tempting response, which is to say that the metric should be more sophisticated. Add a severity adjustment, a case-mix index, a weighted score. This improves the count, and it does not solve the problem, because the problem is structural: whatever the count includes, someone is doing work that the count does not describe, and is now doing it against the current.\n\nNone of this is an argument for abolishing measurement. A profession that cannot say what it does is not in a strong position to defend its judgement against a manager who has a spreadsheet. The argument is narrower and, unfortunately, less useful for a slogan: a metric is a description of work, and the moment it becomes a description of the worker, it stops being able to see the thing it was built for."
  };

  BANK["va3-a4"] = {
    id: "va3-a4", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author’s attitude to abolishing measurement is:",
    options: ["opposed, because measurement strengthens a profession’s position", "neutral, since the question is empirical", "ambivalent, since measurement helps and harms equally", "supportive, since metrics distort professional judgement"],
    answer: 0,
    explanation: "Key Concept: The concession in the final paragraph is a reason against abolition.\nStep-by-Step Solution: “A profession that cannot say what it does is not in a strong position to defend its judgement against a manager who has a spreadsheet.”\nExam Trap: Option 3 flattens the argument; the author is not weighing equally, but rejecting abolition while criticising the metric.",
    passage: "Every profession that has been asked to justify itself has produced a metric, and every metric has then become the thing the profession is managed against. The pattern is old enough to be a law, and it is worth noticing that it is not a story about bad faith. A hospital that begins counting waiting times in order to reassure the public will, within a decade, be a hospital whose waiting times are the object of management, and whose clinicians have learned which of their judgements are legible to the count and which are not.\n\nThe interesting question is not whether this happens but what is lost when it does. A clinician treating two patients with the same condition may reasonably give more time to the one whose situation is more complicated, and this is a judgement that no count of average waiting time can see. When the count becomes binding, the judgement does not disappear; it becomes a deviation that has to be justified, and the clinician learns that justifying it is expensive.\n\nThere is a tempting response, which is to say that the metric should be more sophisticated. Add a severity adjustment, a case-mix index, a weighted score. This improves the count, and it does not solve the problem, because the problem is structural: whatever the count includes, someone is doing work that the count does not describe, and is now doing it against the current.\n\nNone of this is an argument for abolishing measurement. A profession that cannot say what it does is not in a strong position to defend its judgement against a manager who has a spreadsheet. The argument is narrower and, unfortunately, less useful for a slogan: a metric is a description of work, and the moment it becomes a description of the worker, it stops being able to see the thing it was built for."
  };

  BANK["va3-a5"] = {
    id: "va3-a5", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "“A metric is a description of work… a description of the worker” is a contrast between:",
    options: [
      "accurate and inaccurate data collected about the same process",
      "an account of a process and a judgement of a person",
      "information that is public and information that stays private",
      "quantitative and qualitative methods of research into care"
    ],
    answer: 1,
    explanation: "Key Concept: The shift described is one of object, not of precision.\nStep-by-Step Solution: Once the count is read as a verdict on the person, it can no longer register the work the person is doing outside it.\nExam Trap: Option 1 is the more familiar metric debate, and the author is not making it.",
    passage: "Every profession that has been asked to justify itself has produced a metric, and every metric has then become the thing the profession is managed against. The pattern is old enough to be a law, and it is worth noticing that it is not a story about bad faith. A hospital that begins counting waiting times in order to reassure the public will, within a decade, be a hospital whose waiting times are the object of management, and whose clinicians have learned which of their judgements are legible to the count and which are not.\n\nThe interesting question is not whether this happens but what is lost when it does. A clinician treating two patients with the same condition may reasonably give more time to the one whose situation is more complicated, and this is a judgement that no count of average waiting time can see. When the count becomes binding, the judgement does not disappear; it becomes a deviation that has to be justified, and the clinician learns that justifying it is expensive.\n\nThere is a tempting response, which is to say that the metric should be more sophisticated. Add a severity adjustment, a case-mix index, a weighted score. This improves the count, and it does not solve the problem, because the problem is structural: whatever the count includes, someone is doing work that the count does not describe, and is now doing it against the current.\n\nNone of this is an argument for abolishing measurement. A profession that cannot say what it does is not in a strong position to defend its judgement against a manager who has a spreadsheet. The argument is narrower and, unfortunately, less useful for a slogan: a metric is a description of work, and the moment it becomes a description of the worker, it stops being able to see the thing it was built for."
  };

  BANK["va3-a6"] = {
    id: "va3-a6", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which of the following best states the author’s thesis?",
    options: [
      "Metrics are useful descriptions that become harmful when used to evaluate those they describe.",
      "Metric design has improved considerably in recent years and will improve further.",
      "Professionals should refuse to be counted rather than defend their judgement.",
      "Metrics should be designed by clinicians rather than by hospital managers."
    ],
    answer: 0,
    explanation: "Key Concept: A thesis sentence must cover the whole passage, including its concession.\nStep-by-Step Solution: The closing sentence says exactly this, and the middle paragraphs supply the mechanism.\nExam Trap: Option 3 is the position the author explicitly refuses in paragraph four.",
    evidence: "a metric is a description of work, and the moment it becomes a description of the worker, it stops being able to see the thing it was built for",
    passage: "Every profession that has been asked to justify itself has produced a metric, and every metric has then become the thing the profession is managed against. The pattern is old enough to be a law, and it is worth noticing that it is not a story about bad faith. A hospital that begins counting waiting times in order to reassure the public will, within a decade, be a hospital whose waiting times are the object of management, and whose clinicians have learned which of their judgements are legible to the count and which are not.\n\nThe interesting question is not whether this happens but what is lost when it does. A clinician treating two patients with the same condition may reasonably give more time to the one whose situation is more complicated, and this is a judgement that no count of average waiting time can see. When the count becomes binding, the judgement does not disappear; it becomes a deviation that has to be justified, and the clinician learns that justifying it is expensive.\n\nThere is a tempting response, which is to say that the metric should be more sophisticated. Add a severity adjustment, a case-mix index, a weighted score. This improves the count, and it does not solve the problem, because the problem is structural: whatever the count includes, someone is doing work that the count does not describe, and is now doing it against the current.\n\nNone of this is an argument for abolishing measurement. A profession that cannot say what it does is not in a strong position to defend its judgement against a manager who has a spreadsheet. The argument is narrower and, unfortunately, less useful for a slogan: a metric is a description of work, and the moment it becomes a description of the worker, it stops being able to see the thing it was built for."
  };

  BANK["va3-b1"] = {
    id: "va3-b1", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author’s central objection to appeals to nature is that they:",
    options: [
      "slide from a description of a baseline to a standard for what should be preserved",
      "are always false considered as descriptions of how things actually are",
      "reject every intervention without considering what it is for",
      "are usually made by people who do not understand the science involved"
    ],
    answer: 0,
    explanation: "Key Concept: The first paragraph names the slide; the second says why it fails.\nStep-by-Step Solution: “moving from the first to the second without making the move visible”, and “a baseline is not a standard”.\nExam Trap: Option 2 is too strong: the author grants that the descriptive claim may be true.",
    evidence: "moving from the first to the second without making the move visible",
    passage: "The claim that something is natural is doing two different jobs in ordinary argument, and separating them makes the argument much weaker than it first appears. The first job is descriptive: this is how the thing is found, prior to any intervention. The second is evaluative: this is how the thing ought to be, and altering it is therefore suspect. Almost every appeal to nature relies on moving from the first to the second without making the move visible.\n\nThe move is illegitimate for a simple reason. The descriptive claim, even when true, tells us only about a baseline, and a baseline is not a standard. Smallpox was, in the relevant sense, natural; so was the mortality rate that made it a catastrophe. If the descriptive fact were a guide to what should be preserved, we would have to preserve both, and nobody does.\n\nDefenders of the notion sometimes reply that they mean something narrower: not what exists without intervention, but what belongs to the thing’s proper functioning. This is a much better idea and it is no longer an argument from nature. It requires an account of what the thing is for, and such an account can be argued about on its merits, which is exactly what the appeal to nature was designed to avoid.\n\nNone of this shows that interventions are wise. Most of them are not, and the suspicion that attaches to them has a long record of being right. But the suspicion needs a better defence than the one it usually gets, because an argument that cannot be examined cannot be answered, and an argument that cannot be answered does not persuade anyone who was not already persuaded."
  };

  BANK["va3-b2"] = {
    id: "va3-b2", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The smallpox example works because it shows that:",
    options: [
      "natural things are often dangerous and should therefore be altered",
      "the same descriptive fact would preserve a disease and the deaths it caused",
      "science has eliminated most natural threats and can eliminate the rest",
      "appeals to nature are unscientific and cannot be argued with at all"
    ],
    answer: 1,
    explanation: "Key Concept: The example is chosen for the parallel it forces, not for its danger.\nStep-by-Step Solution: “If the descriptive fact were a guide to what should be preserved, we would have to preserve both, and nobody does.”\nExam Trap: Option 1 is true but inert; the argument needs the reducibility of the position, not a fact about risk.",
    passage: "The claim that something is natural is doing two different jobs in ordinary argument, and separating them makes the argument much weaker than it first appears. The first job is descriptive: this is how the thing is found, prior to any intervention. The second is evaluative: this is how the thing ought to be, and altering it is therefore suspect. Almost every appeal to nature relies on moving from the first to the second without making the move visible.\n\nThe move is illegitimate for a simple reason. The descriptive claim, even when true, tells us only about a baseline, and a baseline is not a standard. Smallpox was, in the relevant sense, natural; so was the mortality rate that made it a catastrophe. If the descriptive fact were a guide to what should be preserved, we would have to preserve both, and nobody does.\n\nDefenders of the notion sometimes reply that they mean something narrower: not what exists without intervention, but what belongs to the thing’s proper functioning. This is a much better idea and it is no longer an argument from nature. It requires an account of what the thing is for, and such an account can be argued about on its merits, which is exactly what the appeal to nature was designed to avoid.\n\nNone of this shows that interventions are wise. Most of them are not, and the suspicion that attaches to them has a long record of being right. But the suspicion needs a better defence than the one it usually gets, because an argument that cannot be examined cannot be answered, and an argument that cannot be answered does not persuade anyone who was not already persuaded."
  };

  BANK["va3-b3"] = {
    id: "va3-b3", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The “narrower” defence the author considers is:",
    options: ["stronger, but no longer an appeal to nature", "weaker, because it depends on biology", "equivalent to the original claim", "unintelligible outside theology"],
    answer: 0,
    explanation: "Key Concept: The paragraph grants the improvement and removes the label.\nStep-by-Step Solution: “This is a much better idea and it is no longer an argument from nature. It requires an account of what the thing is for.”\nExam Trap: Option 3 misses the author’s point that a teleological argument is a different argument.",
    passage: "The claim that something is natural is doing two different jobs in ordinary argument, and separating them makes the argument much weaker than it first appears. The first job is descriptive: this is how the thing is found, prior to any intervention. The second is evaluative: this is how the thing ought to be, and altering it is therefore suspect. Almost every appeal to nature relies on moving from the first to the second without making the move visible.\n\nThe move is illegitimate for a simple reason. The descriptive claim, even when true, tells us only about a baseline, and a baseline is not a standard. Smallpox was, in the relevant sense, natural; so was the mortality rate that made it a catastrophe. If the descriptive fact were a guide to what should be preserved, we would have to preserve both, and nobody does.\n\nDefenders of the notion sometimes reply that they mean something narrower: not what exists without intervention, but what belongs to the thing’s proper functioning. This is a much better idea and it is no longer an argument from nature. It requires an account of what the thing is for, and such an account can be argued about on its merits, which is exactly what the appeal to nature was designed to avoid.\n\nNone of this shows that interventions are wise. Most of them are not, and the suspicion that attaches to them has a long record of being right. But the suspicion needs a better defence than the one it usually gets, because an argument that cannot be examined cannot be answered, and an argument that cannot be answered does not persuade anyone who was not already persuaded."
  };

  BANK["va3-b4"] = {
    id: "va3-b4", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author’s view of interventions is that:",
    options: [
      "they should be evaluated by whether they restore a natural baseline",
      "they are usually wise, and are opposed for reasons that make no sense",
      "they cannot be evaluated, because the standard of evaluation is contested",
      "they are usually unwise, but the argument against them is usually bad"
    ],
    answer: 3,
    explanation: "Key Concept: The final paragraph concedes the conclusion while attacking the reasoning offered for it.\nStep-by-Step Solution: “Most of them are not [wise]… But the suspicion needs a better defence than the one it usually gets.”\nExam Trap: Option 1 is the fallacy the passage is written against.",
    passage: "The claim that something is natural is doing two different jobs in ordinary argument, and separating them makes the argument much weaker than it first appears. The first job is descriptive: this is how the thing is found, prior to any intervention. The second is evaluative: this is how the thing ought to be, and altering it is therefore suspect. Almost every appeal to nature relies on moving from the first to the second without making the move visible.\n\nThe move is illegitimate for a simple reason. The descriptive claim, even when true, tells us only about a baseline, and a baseline is not a standard. Smallpox was, in the relevant sense, natural; so was the mortality rate that made it a catastrophe. If the descriptive fact were a guide to what should be preserved, we would have to preserve both, and nobody does.\n\nDefenders of the notion sometimes reply that they mean something narrower: not what exists without intervention, but what belongs to the thing’s proper functioning. This is a much better idea and it is no longer an argument from nature. It requires an account of what the thing is for, and such an account can be argued about on its merits, which is exactly what the appeal to nature was designed to avoid.\n\nNone of this shows that interventions are wise. Most of them are not, and the suspicion that attaches to them has a long record of being right. But the suspicion needs a better defence than the one it usually gets, because an argument that cannot be examined cannot be answered, and an argument that cannot be answered does not persuade anyone who was not already persuaded."
  };

  BANK["va3-b5"] = {
    id: "va3-b5", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The phrase “an argument that cannot be examined cannot be answered” implies that the appeal to nature:",
    options: [
      "should be made more often, since it cannot be answered",
      "is examined too closely by people who do not accept its premises",
      "is protected from scrutiny by the very form in which it is stated",
      "is answered too easily, and so is dismissed without being understood"
    ],
    answer: 2,
    explanation: "Key Concept: The sentence links unfalsifiability to rhetorical failure.\nStep-by-Step Solution: The rhetorical question “what the thing is for” is arguable, and the appeal to nature exists “to avoid” precisely that.\nExam Trap: Option 4 reverses it: something unanswerable is not thereby easy to answer.",
    passage: "The claim that something is natural is doing two different jobs in ordinary argument, and separating them makes the argument much weaker than it first appears. The first job is descriptive: this is how the thing is found, prior to any intervention. The second is evaluative: this is how the thing ought to be, and altering it is therefore suspect. Almost every appeal to nature relies on moving from the first to the second without making the move visible.\n\nThe move is illegitimate for a simple reason. The descriptive claim, even when true, tells us only about a baseline, and a baseline is not a standard. Smallpox was, in the relevant sense, natural; so was the mortality rate that made it a catastrophe. If the descriptive fact were a guide to what should be preserved, we would have to preserve both, and nobody does.\n\nDefenders of the notion sometimes reply that they mean something narrower: not what exists without intervention, but what belongs to the thing’s proper functioning. This is a much better idea and it is no longer an argument from nature. It requires an account of what the thing is for, and such an account can be argued about on its merits, which is exactly what the appeal to nature was designed to avoid.\n\nNone of this shows that interventions are wise. Most of them are not, and the suspicion that attaches to them has a long record of being right. But the suspicion needs a better defence than the one it usually gets, because an argument that cannot be examined cannot be answered, and an argument that cannot be answered does not persuade anyone who was not already persuaded."
  };

  BANK["va3-b6"] = {
    id: "va3-b6", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which best describes the structure of the passage?",
    options: [
      "a history of an idea, followed by an account of its decline",
      "two worked examples, followed by a general principle drawn from them",
      "a defence of a position, followed by a partial withdrawal of that defence",
      "a distinction, an objection, a concession, and a restatement of the objection’s limits"
    ],
    answer: 3,
    explanation: "Key Concept: Track the paragraphs: distinguish (1), refute (2), consider a reply (3), concede and restate (4).\nStep-by-Step Solution: Option 4 follows that sequence, including the concession that interventions are usually unwise.\nExam Trap: Option 3 misreads the concession as surrender.",
    passage: "The claim that something is natural is doing two different jobs in ordinary argument, and separating them makes the argument much weaker than it first appears. The first job is descriptive: this is how the thing is found, prior to any intervention. The second is evaluative: this is how the thing ought to be, and altering it is therefore suspect. Almost every appeal to nature relies on moving from the first to the second without making the move visible.\n\nThe move is illegitimate for a simple reason. The descriptive claim, even when true, tells us only about a baseline, and a baseline is not a standard. Smallpox was, in the relevant sense, natural; so was the mortality rate that made it a catastrophe. If the descriptive fact were a guide to what should be preserved, we would have to preserve both, and nobody does.\n\nDefenders of the notion sometimes reply that they mean something narrower: not what exists without intervention, but what belongs to the thing’s proper functioning. This is a much better idea and it is no longer an argument from nature. It requires an account of what the thing is for, and such an account can be argued about on its merits, which is exactly what the appeal to nature was designed to avoid.\n\nNone of this shows that interventions are wise. Most of them are not, and the suspicion that attaches to them has a long record of being right. But the suspicion needs a better defence than the one it usually gets, because an argument that cannot be examined cannot be answered, and an argument that cannot be answered does not persuade anyone who was not already persuaded."
  };

  BANK["va3-c1"] = {
    id: "va3-c1", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author’s main move is to replace an explanation in terms of:",
    options: [
      "education with one in terms of attention and its training",
      "technology with one in terms of the economics of publishing",
      "character with one in terms of the cost of interruption",
      "biology with one in terms of culture and upbringing"
    ],
    answer: 2,
    explanation: "Key Concept: The second paragraph states the substitution directly.\nStep-by-Step Solution: “What has changed is not the capacity but the price.”\nExam Trap: Option 2 is nearby but imprecise: the device is the means by which the price fell, not the explanation itself. Option 4 replaces one cultural explanation with another, which the passage never proposes; the substitution it makes is from character to cost.",
    passage: "The complaint that a generation has lost the ability to concentrate is usually accompanied by a comparison with an earlier generation that had it. The comparison is almost never examined, and it would not survive examination in the form it is usually made. The earlier generation read long books because there were fewer books, fewer channels, and a physical cost to interrupting oneself that no longer exists.\n\nWhat has changed is not the capacity but the price. Sustained attention has always required an environment that makes interruption expensive, and such environments were once supplied by scarcity rather than by discipline. A reader in a village with four books had a stable environment whether or not he had a stable character. Remove the scarcity and the discipline is being asked to do work it was never asked to do before.\n\nThis reframing matters because it changes what would help. If the problem is a defect of character, the remedy is exhortation, and no exhortation has ever worked on a structural problem. If the problem is that the cost of interruption has fallen to nearly zero, the remedy is to raise it deliberately: remove the device, choose a room, set a boundary. These are unglamorous measures, and they are what people who do concentrate actually do.\n\nThere is a cost to saying this. It is more flattering to describe the problem as a decline in a generation than as a change in the price of a distraction, because the first implies that the past was better and the second implies only that the present is differently furnished. The second is the less romantic claim, and it has the advantage of being actionable."
  };

  BANK["va3-c2"] = {
    id: "va3-c2", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The village reader is mentioned to make the point that:",
    options: [
      "reading four books is enough to sustain a habit of attention",
      "people in the past concentrated harder than people do now",
      "village life was intellectually richer than life in a city",
      "a stable environment, not a stable character, once did the work of discipline"
    ],
    answer: 3,
    explanation: "Key Concept: The example is offered as a case of a structural, not personal, condition.\nStep-by-Step Solution: “had a stable environment whether or not he had a stable character”.\nExam Trap: Option 2 is the claim under attack; the author is explaining it away. Option 1 mistakes sufficiency for the point, and option 3 imports a comparison between village and city that the passage does not make.",
    evidence: "had a stable environment whether or not he had a stable character",
    passage: "The complaint that a generation has lost the ability to concentrate is usually accompanied by a comparison with an earlier generation that had it. The comparison is almost never examined, and it would not survive examination in the form it is usually made. The earlier generation read long books because there were fewer books, fewer channels, and a physical cost to interrupting oneself that no longer exists.\n\nWhat has changed is not the capacity but the price. Sustained attention has always required an environment that makes interruption expensive, and such environments were once supplied by scarcity rather than by discipline. A reader in a village with four books had a stable environment whether or not he had a stable character. Remove the scarcity and the discipline is being asked to do work it was never asked to do before.\n\nThis reframing matters because it changes what would help. If the problem is a defect of character, the remedy is exhortation, and no exhortation has ever worked on a structural problem. If the problem is that the cost of interruption has fallen to nearly zero, the remedy is to raise it deliberately: remove the device, choose a room, set a boundary. These are unglamorous measures, and they are what people who do concentrate actually do.\n\nThere is a cost to saying this. It is more flattering to describe the problem as a decline in a generation than as a change in the price of a distraction, because the first implies that the past was better and the second implies only that the present is differently furnished. The second is the less romantic claim, and it has the advantage of being actionable."
  };

  BANK["va3-c3"] = {
    id: "va3-c3", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author argues that if the problem is one of character, then:",
    options: [
      "discipline is unnecessary, since the environment does the work",
      "exhortation is the right remedy, and it can be made to work",
      "exhortation is the only remedy available, and it has never worked",
      "the problem is insoluble and no remedy should be attempted"
    ],
    answer: 2,
    explanation: "Key Concept: The conditional is used to show the first diagnosis leads to a remedy that fails.\nStep-by-Step Solution: “the remedy is exhortation, and no exhortation has ever worked on a structural problem”.\nExam Trap: Option 2 stops reading halfway through the sentence. Option 3 is the one that follows the sentence to its end and keeps the second clause, which is the whole of the author’s point.",
    passage: "The complaint that a generation has lost the ability to concentrate is usually accompanied by a comparison with an earlier generation that had it. The comparison is almost never examined, and it would not survive examination in the form it is usually made. The earlier generation read long books because there were fewer books, fewer channels, and a physical cost to interrupting oneself that no longer exists.\n\nWhat has changed is not the capacity but the price. Sustained attention has always required an environment that makes interruption expensive, and such environments were once supplied by scarcity rather than by discipline. A reader in a village with four books had a stable environment whether or not he had a stable character. Remove the scarcity and the discipline is being asked to do work it was never asked to do before.\n\nThis reframing matters because it changes what would help. If the problem is a defect of character, the remedy is exhortation, and no exhortation has ever worked on a structural problem. If the problem is that the cost of interruption has fallen to nearly zero, the remedy is to raise it deliberately: remove the device, choose a room, set a boundary. These are unglamorous measures, and they are what people who do concentrate actually do.\n\nThere is a cost to saying this. It is more flattering to describe the problem as a decline in a generation than as a change in the price of a distraction, because the first implies that the past was better and the second implies only that the present is differently furnished. The second is the less romantic claim, and it has the advantage of being actionable."
  };

  BANK["va3-c4"] = {
    id: "va3-c4", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Why is the author’s preferred explanation described as “less romantic”?",
    options: [
      "because it has less evidence behind it than the rival explanation",
      "because it does not carry the implication that the past was superior",
      "because it concerns the furniture of a room rather than a person",
      "because it is harder to act on than the explanation it replaces"
    ],
    answer: 1,
    explanation: "Key Concept: The last paragraph gives the reason in the clause that follows.\nStep-by-Step Solution: “the first implies that the past was better and the second implies only that the present is differently furnished”.\nExam Trap: Option 1 confuses unromantic with unsupported. Option 4 reverses the claim: the author calls the preferred explanation more actionable, not harder to act on.",
    passage: "The complaint that a generation has lost the ability to concentrate is usually accompanied by a comparison with an earlier generation that had it. The comparison is almost never examined, and it would not survive examination in the form it is usually made. The earlier generation read long books because there were fewer books, fewer channels, and a physical cost to interrupting oneself that no longer exists.\n\nWhat has changed is not the capacity but the price. Sustained attention has always required an environment that makes interruption expensive, and such environments were once supplied by scarcity rather than by discipline. A reader in a village with four books had a stable environment whether or not he had a stable character. Remove the scarcity and the discipline is being asked to do work it was never asked to do before.\n\nThis reframing matters because it changes what would help. If the problem is a defect of character, the remedy is exhortation, and no exhortation has ever worked on a structural problem. If the problem is that the cost of interruption has fallen to nearly zero, the remedy is to raise it deliberately: remove the device, choose a room, set a boundary. These are unglamorous measures, and they are what people who do concentrate actually do.\n\nThere is a cost to saying this. It is more flattering to describe the problem as a decline in a generation than as a change in the price of a distraction, because the first implies that the past was better and the second implies only that the present is differently furnished. The second is the less romantic claim, and it has the advantage of being actionable."
  };

  BANK["va3-c5"] = {
    id: "va3-c5", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which of the following would the author regard as a genuine remedy?",
    options: ["A reading room in which phones are not permitted.", "A lecture on the neuroscience of attention.", "A comparison of reading habits across generations.", "A campaign urging students to focus harder."],
    answer: 0,
    explanation: "Key Concept: The remedies the author endorses raise the price of interruption rather than urging effort.\nStep-by-Step Solution: “remove the device, choose a room, set a boundary” — option 1 is exactly this.\nExam Trap: Options 4 and 3 address the diagnosis of character and understanding respectively, neither of which is the author’s.",
    passage: "The complaint that a generation has lost the ability to concentrate is usually accompanied by a comparison with an earlier generation that had it. The comparison is almost never examined, and it would not survive examination in the form it is usually made. The earlier generation read long books because there were fewer books, fewer channels, and a physical cost to interrupting oneself that no longer exists.\n\nWhat has changed is not the capacity but the price. Sustained attention has always required an environment that makes interruption expensive, and such environments were once supplied by scarcity rather than by discipline. A reader in a village with four books had a stable environment whether or not he had a stable character. Remove the scarcity and the discipline is being asked to do work it was never asked to do before.\n\nThis reframing matters because it changes what would help. If the problem is a defect of character, the remedy is exhortation, and no exhortation has ever worked on a structural problem. If the problem is that the cost of interruption has fallen to nearly zero, the remedy is to raise it deliberately: remove the device, choose a room, set a boundary. These are unglamorous measures, and they are what people who do concentrate actually do.\n\nThere is a cost to saying this. It is more flattering to describe the problem as a decline in a generation than as a change in the price of a distraction, because the first implies that the past was better and the second implies only that the present is differently furnished. The second is the less romantic claim, and it has the advantage of being actionable."
  };

  BANK["va3-c6"] = {
    id: "va3-c6", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author’s claim that the comparison with an earlier generation “would not survive examination” rests on:",
    options: [
      "data about the reading speeds of earlier and present generations",
      "the observation that the earlier generation’s concentration was supported by scarcity",
      "the decline of publishing and the consequent scarcity of new books",
      "the claim that attention cannot be trained by any means at all"
    ],
    answer: 1,
    explanation: "Key Concept: The comparison fails because the two situations differ in a variable the comparison ignores.\nStep-by-Step Solution: “the earlier generation read long books because there were fewer books, fewer channels”.\nExam Trap: Option 4 is stronger than the passage, which recommends measures rather than denying that attention can be trained.",
    evidence: "The earlier generation read long books because there were fewer books, fewer channels, and a physical cost to interrupting oneself that no longer exists.",
    passage: "The complaint that a generation has lost the ability to concentrate is usually accompanied by a comparison with an earlier generation that had it. The comparison is almost never examined, and it would not survive examination in the form it is usually made. The earlier generation read long books because there were fewer books, fewer channels, and a physical cost to interrupting oneself that no longer exists.\n\nWhat has changed is not the capacity but the price. Sustained attention has always required an environment that makes interruption expensive, and such environments were once supplied by scarcity rather than by discipline. A reader in a village with four books had a stable environment whether or not he had a stable character. Remove the scarcity and the discipline is being asked to do work it was never asked to do before.\n\nThis reframing matters because it changes what would help. If the problem is a defect of character, the remedy is exhortation, and no exhortation has ever worked on a structural problem. If the problem is that the cost of interruption has fallen to nearly zero, the remedy is to raise it deliberately: remove the device, choose a room, set a boundary. These are unglamorous measures, and they are what people who do concentrate actually do.\n\nThere is a cost to saying this. It is more flattering to describe the problem as a decline in a generation than as a change in the price of a distraction, because the first implies that the past was better and the second implies only that the present is differently furnished. The second is the less romantic claim, and it has the advantage of being actionable."
  };

  BANK["va3-s01"] = {
    id: "va3-s01",
    topic: "Vocabulary in context",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The review was ______: it repeated the plot for two pages, called the book “interesting”, and was filed the same afternoon it was commissioned.",
    options: [
      "perfunctory — done as a routine duty, without care or interest",
      "partisan — written to advance the interests of one side",
      "punctilious — careful to observe every point of form and detail",
      "prolix — tediously long and wordy in proportion to its matter"
    ],
    answer: 0,
    explanation: "Key Concept: The colon gives the evidence — a plot summary, one empty adjective, filed the same day — which is a description of work done without care.\nStep-by-Step Solution: “Perfunctory” means done as a routine duty without interest, and each detail after the colon is an instance of it.\nExam Trap: “Prolix” also criticises a review, and tempts anyone who counts the two pages of plot, but prolixity is length; this review is short and careless rather than long and wordy."
  };

  BANK["va3-s02"] = {
    id: "va3-s02", topic: "Vocabulary", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the word closest in meaning to INIMICAL:",
    options: ["inimitable", "harmful", "unfriendly in manner", "identical"],
    answer: 1,
    explanation: "Key Concept: Inimical means tending to obstruct or harm.\nStep-by-Step Solution: “Conditions inimical to growth” is the standard collocation: it is about conditions, not people.\nExam Trap: Option 3 confuses it with “inimitable”, which means matchless, and with the unrelated “unfriendly”.",
  };

  BANK["va3-s03"] = {
    id: "va3-s03", topic: "Vocabulary", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the word most nearly opposite to PROFLIGATE:",
    options: ["frugal", "prolific", "profligate in speech", "wasteful"],
    answer: 0,
    explanation: "Key Concept: Profligate means recklessly extravagant.\nStep-by-Step Solution: The antonym is careful with resources, so “frugal”.\nExam Trap: “Prolific” is a sound-alike; it means producing a great deal. Option 4 is the synonymous distractor, since wasteful is close to profligate in meaning, and option 3 uses the word correctly but in the wrong grammatical role.",
  };

  BANK["va3-s04"] = {
    id: "va3-s04", topic: "Vocabulary", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "A decision described as CAPRICIOUS is one that is:",
    options: [
      "required by law and therefore not open to question by anyone",
      "popular with the majority of the people who are affected by it",
      "made after long deliberation and with the advice of counsel",
      "subject to sudden change without good reason"
    ],
    answer: 3,
    explanation: "Key Concept: Caprice is a sudden change of mind.\nStep-by-Step Solution: “Sudden change without good reason”. The word carries censure because the reason is absent, not because the change is frequent.\nExam Trap: Option 3 is its opposite; capricious decisions are the classic complaint against arbitrary authority.",
  };

  BANK["va3-s05"] = {
    id: "va3-s05", topic: "Vocabulary", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "In “the proposal was stillborn”, the writer means that it:",
    options: ["was withdrawn after criticism", "was never formally presented", "failed at the outset", "was delayed for years"],
    answer: 2,
    explanation: "Key Concept: Stillborn is used figuratively of anything that fails from the beginning.\nStep-by-Step Solution: “Failed at the outset” preserves the timing, which is the point of the metaphor.\nExam Trap: Option 1 gives a cause the sentence does not supply. Option 2 describes something that never started, which is a different failure from one that starts and then dies.",
  };

  BANK["va3-s06"] = {
    id: "va3-s06", topic: "Vocabulary", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the sentence in which ENDEMIC is used correctly:",
    options: [
      "Her endemic enthusiasm for the work tired the others in the team.",
      "He endemically refused to answer any question put to him by the chair.",
      "The endemic traffic made him late for the meeting again that morning.",
      "The disease is endemic to the region and returns in the same season each year."
    ],
    answer: 3,
    explanation: "Key Concept: Endemic describes a disease or condition regularly present in a population or place.\nStep-by-Step Solution: Option 4 gives both the place and the regularity the word requires.\nExam Trap: The other options substitute “constant”, which loses the technical sense; “endemic” is not a general intensifier.",
  };

  BANK["va3-s07"] = {
    id: "va3-s07", topic: "Vocabulary", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The word INTRANSIGENT most nearly means:",
    options: ["difficult to understand", "temporarily suspended", "refusing to compromise", "travelling secretly"],
    answer: 2,
    explanation: "Key Concept: Intransigence is the refusal to abandon a position.\nStep-by-Step Solution: “Refusing to compromise”, from the Spanish intransigente, applied to parties that would not come to terms.\nExam Trap: “Difficult to understand” confuses it with “unintelligible”, a different and unrelated word.",
  };

  BANK["va3-s08"] = {
    id: "va3-s08", topic: "Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "“To throw down the gauntlet” means to:",
    options: ["issue a challenge", "abandon a plan", "ask for permission", "admit defeat"],
    answer: 0,
    explanation: "Key Concept: The gauntlet is a glove, thrown to challenge someone to combat.\nStep-by-Step Solution: The meaning survives the medieval setting: an open challenge.\nExam Trap: “Run the gauntlet” looks similar but means to endure criticism; the two idioms are distinct. Option 2 mistakes an image of challenge for an image of retreat, and option 4 is the outcome of accepting a challenge rather than issuing one.",
  };

  BANK["va3-s09"] = {
    id: "va3-s09", topic: "Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "In “the proposal was given short shrift”, it was:",
    options: [
      "accepted without any discussion, since nobody had an objection",
      "rejected with little consideration given to what it proposed",
      "postponed indefinitely, with no date set for it to return",
      "revised extensively by the committee before it was circulated"
    ],
    answer: 1,
    explanation: "Key Concept: Shrift is confession; short shrift was the brief time allowed before execution. The idiom now means minimal attention.\nStep-by-Step Solution: Given little consideration, and in practice dismissed.\nExam Trap: Option 3 is the tempting hedge, but the idiom implies a decision made, not deferred.",
  };

  BANK["va3-s10"] = {
    id: "va3-s10", topic: "Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The phrase “to hedge one’s bets” means to:",
    options: [
      "avoid all commitment to any view until the position is clearer",
      "change one’s mind often as new information becomes available",
      "gamble recklessly on a single outcome with money one cannot afford",
      "protect against loss by supporting more than one possible outcome"
    ],
    answer: 3,
    explanation: "Key Concept: Hedging is insurance, not indecision.\nStep-by-Step Solution: Two positions held deliberately, to limit exposure to either failing.\nExam Trap: Option 1 describes vacillation; hedging is a deliberate strategy and is perfectly compatible with conviction. Option 4 is the only option that keeps the idea of deliberate protection; option 3 is the opposite and options 1 and 2 are forms of indecision.",
  };

  BANK["va3-s11"] = {
    id: "va3-s11", topic: "Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "“The report was long on rhetoric and short on substance” means the report:",
    options: [
      "was written by committee and shows every mark of it",
      "was brief but forceful, and made its case in a few lines",
      "was wordy and said little of any consequence",
      "contained too many statistics for its argument to be followed"
    ],
    answer: 2,
    explanation: "Key Concept: The pair “long on / short on” sets up a proportion between form and content.\nStep-by-Step Solution: Plenty of rhetorically impressive language, little verifiable content.\nExam Trap: Option 2 reads “short” as a length of document rather than a shortage of substance.",
  };

  BANK["va3-s12"] = {
    id: "va3-s12", topic: "Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "“To take a leaf out of someone’s book” means to:",
    options: ["borrow their belongings", "read what they have written", "criticise the person", "imitate their approach"],
    answer: 3,
    explanation: "Key Concept: The leaf is a page; the idiom is about copying a practice.\nStep-by-Step Solution: “Imitate their approach”, which survives the metaphor of copying a page out of a book.\nExam Trap: Option 2 is the literal reading again; the idiom never means reading. Option 1 takes the leaf as an object to be taken and option 3 misdirects the action at the person rather than the practice.",
  };

  BANK["va3-s13"] = {
    id: "va3-s13", topic: "Phrasal Verbs", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The report ___ the need for better record-keeping.",
    options: ["brings in", "brings off", "brings up", "brings about"],
    answer: 2,
    explanation: "Key Concept: Bring up, of a document or speaker, means to raise or draw attention to.\nStep-by-Step Solution: The report raises the need; “brings up”.\nExam Trap: “Brings about” means causes, which would claim the report produced the need. Option 1 means introduces and option 2 means achieves, so neither leaves the report merely raising a question.",
  };

  BANK["va3-s14"] = {
    id: "va3-s14", topic: "Phrasal Verbs", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Two members of the panel ___ at the last minute, leaving three to decide.",
    options: ["dropped in", "dropped out", "dropped by", "dropped off"],
    answer: 1,
    explanation: "Key Concept: Drop out means to withdraw from a group or activity.\nStep-by-Step Solution: The arithmetic matters: five members minus two leaves three, so the two withdrew.\nExam Trap: “Dropped off” suggests falling asleep, which would leave the panel larger. Option 1 means visited briefly and option 3 means called in, both of which increase rather than reduce the number present.",
  };

  BANK["va3-s15"] = {
    id: "va3-s15", topic: "Phrasal Verbs", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "It took her a week to ___ the documents she had inherited.",
    options: ["go through", "go over", "go in for", "go along with"],
    answer: 0,
    explanation: "Key Concept: Go through means to examine or search a collection in order.\nStep-by-Step Solution: A week of examining papers is “go through”.\nExam Trap: “Go over” means review and is used of a plan or an argument, not of a pile of unsorted documents. Option 3 means to enjoy or approve of and option 4 means to agree with, neither of which describes examining a collection of documents.",
  };

  BANK["va3-s16"] = {
    id: "va3-s16",
    topic: "Phrasal Verbs",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The negotiations ______ because neither side would move on the inspection clause, and the mediator went home without a draft.",
    options: [
      "fell through when the inspection clause could not be agreed",
      "fell out over an inspection clause that neither side had read",
      "fell for a proposal that the mediator had put to both sides",
      "fell in with a draft that the two delegations had prepared"
    ],
    answer: 0,
    explanation: "Key Concept: The clause after the blank reports a failure, so the verb must mean that the negotiations did not succeed.\nStep-by-Step Solution: To fall through is for a plan or arrangement to fail to happen, which is what a mediator going home without a draft confirms.\nExam Trap: “Fell out” looks almost identical and is the hardest to reject — but to fall out is to quarrel, which describes what the parties did to each other, not what became of the negotiations."
  };

  BANK["va3-s17"] = {
    id: "va3-s17", topic: "Grammar", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the correct sentence.",
    options: ["The committee, having reviewed the evidence for months, has produced a verdict.", "The committee, reviewed the evidence for months, has produced a verdict.", "The committee has reviewed the evidence for months and produced a verdict, splitting.", "The committee, after reviewing the evidence for months, have produced a split verdict."],
    answer: 0,
    explanation: "Key Concept: A multi-word modifier should be a complete participle phrase, and “committee” as a body takes a singular verb.\nStep-by-Step Solution: Option 1 uses “having reviewed” correctly and agrees “has” with the body.\nExam Trap: Option 4 is defensible in British usage only where the members act individually, and it also muddles the modifier.",
  };

  BANK["va3-s18"] = {
    id: "va3-s18", topic: "Grammar", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Fill in: The fewer resources a department has, ___.",
    options: ["more carefully it plans", "the more careful it plans", "the more carefully it must plan", "it plans more carefully"],
    answer: 2,
    explanation: "Key Concept: The “the fewer… the more…” construction requires “the” before both comparatives.\nStep-by-Step Solution: “the more carefully it must plan”.\nExam Trap: Option 4 drops the second “the”, which breaks the correlative pair. Option 2 uses an adjective where an adverb is needed, and option 1 loses the correlative \"the\" that the construction requires in both halves.",
  };

  BANK["va3-s19"] = {
    id: "va3-s19", topic: "Grammar", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Identify the error: “The data collected over the ten years suggest that the pattern is more complicated than was previously believed by researchers in the field.”",
    options: ["that the pattern is more complicated", "than was previously believed", "by researchers in the field", "no error"],
    answer: 3,
    explanation: "Key Concept: “Data” as a plural takes “suggest”, and the passive “than was previously believed” is elliptical and correct.\nStep-by-Step Solution: Each part is standard; the sentence is grammatical.\nExam Trap: “Data” with a plural verb attracts doubt, but the usage is correct and increasingly standard, and no other part fails.",
  };

  BANK["va3-s20"] = {
    id: "va3-s20", topic: "Grammar", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the sentence with correct subjunctive use.",
    options: ["It is essential that he attend every meeting.", "It is essential that he will attend every meeting.", "It is essential for him that he attends every meeting.", "It is essential that he attends every meeting."],
    answer: 0,
    explanation: "Key Concept: After “it is essential that”, formal usage takes the bare subjunctive.\nStep-by-Step Solution: “that he attend”.\nExam Trap: Option 4 is common in speech but not the required form where the subjunctive is being tested. Option 1 alters the tense of the subordinate verb, and option 2 makes the sentence mean the opposite of a requirement.",
  };

  BANK["va3-s21"] = {
    id: "va3-s21", topic: "Critical Reasoning", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "A library reports that lending fell by a fifth after it extended its opening hours. It concludes that longer hours make books less attractive. Which is the most serious flaw?",
    options: [
      "The library may have miscalculated its lending figures for the year.",
      "Longer hours may have attracted visitors who read on site rather than borrow.",
      "Some borrowers may have moved away from the area during the year.",
      "Lending figures do not measure reading, and never have done so."
    ],
    answer: 1,
    explanation: "Key Concept: The alternative explanation must be one the evidence itself supports.\nStep-by-Step Solution: If longer hours brought in a different population, the fall in borrowing need not reflect a loss of interest in books at all.\nExam Trap: Option 4 is true and too general: it does not explain a change in the figures. Option 1 attacks the data without any basis.",
  };

  BANK["va3-s22"] = {
    id: "va3-s22", topic: "Critical Reasoning", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The argument: “Every candidate we have hired from that university has performed well. So we should hire more of them.” The reasoning is weakest because:",
    options: ["it generalises from a small, self-selected sample", "it is impossible to know how a candidate will perform", "the university may be expensive to recruit from", "past performance is irrelevant to hiring"],
    answer: 0,
    explanation: "Key Concept: A conclusion about a population drawn from a handful of hires ignores the base rate and the selection that produced them.\nStep-by-Step Solution: The hires already passed the firm’s own filter, so their success is partly the filter’s, and “every” says nothing about how many there were.\nExam Trap: Option 2 is too strong; hiring always predicts, and the defect is the sample, not the attempt to predict.",
  };

  BANK["va3-j1"] = {
    id: "va3-j1", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as six letters, for example A B C D E F.\n\nA. That silence is the whole problem, and it is invisible in the figure itself.\nB. The mechanism is not corruption but attention: what is measured becomes what is discussed, and what is discussed becomes what is funded.\nC. A ranking of universities by graduate salary will, within a few years, be a ranking that universities manage themselves towards.\nD. The number was accurate about salaries and silent about everything else a degree does.\nE. Departments that are cheap to run and weak in earnings data quietly lose ground to departments that are expensive and strong in it.\nF. Nobody decided that the humanities were less valuable; a number was published and the decisions followed.",
    answerText: "CBEFDA",
    traps: ["CAEFDB", "CBEADF", "CBEDFA"],
    explanation: "Key Concept: A causal account of a ranking runs from the ranking, to the mechanism, to the loss, to the silence that is the real problem.\nStep-by-Step Solution: C sets out the mechanism, a ranking that universities manage themselves towards. B names the driver, attention: what is measured becomes discussed, and what is discussed becomes funded. E shows the loss, cheap departments weak in earnings data giving ground to expensive ones strong in it, and F denies the charge of intent. D records what the number was accurate about and what it was silent about, and A turns that silence into the whole problem. Order: C-B-E-F-D-A.\nWhy not C-B-E-D-F-A? That interrupts the link between D and A: A’s “That silence” must point at D’s account of what the number left out, and F’s denial of bad faith between them breaks the reference.",
  };

  BANK["va3-j2"] = {
    id: "va3-j2", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as six letters, for example A B C D E F.\n\nA. The difference matters for anyone choosing between two options now.\nB. If passion precedes work, the choice is a matter of introspection; if it follows, the choice is a matter of trying something.\nC. Advice to “follow your passion” assumes that a passion exists before the work that would reveal it.\nD. What looks like a discovery of vocation is usually a recognition, on finally doing the thing, that one is good at it.\nE. The second account is less comforting and gives much better advice.\nF. In most biographies the passion appears late, after years of indifferent work in an adjacent field.",
    answerText: "CFDABE",
    traps: ["CFDBAE", "BFDACE", "CFADBE"],
    explanation: "Key Concept: When a paragraph sets two accounts of the same thing against each other, the practical stake comes before the restatement and the verdict.\nStep-by-Step Solution: C states the assumption behind the advice, that a passion exists before the work which would reveal it. F gives the biographical evidence, the passion appearing late after years of indifferent work, and D names what that amounts to: a recognition, on doing the thing, that one is good at it. A states the stake for anyone choosing between two options now, B restates the two accounts as introspection against trial, and E delivers the verdict, less comforting and better advice. Order: C-F-D-A-B-E.\nWhy not C-F-D-B-A-E? That gives B’s restatement, if passion precedes work or follows it, before A has said why the difference matters to anyone, so the two accounts are numbered before the reader has a reason to care which is true.",
  };

  BANK["va3-j3"] = {
    id: "va3-j3", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as six letters, for example A B C D E F.\n\nA. The case for open-plan offices rested on an experiment whose results were published in the wrong direction.\nB. The error propagated because it was useful: open plan was cheaper, and a study supported it.\nC. By the time the correction was published, the design had been installed in several hundred buildings.\nD. The study found that face-to-face interaction fell when walls were removed, and the finding was widely reported as the opposite.\nE. It was not a fabrication; the paper’s conclusion described an increase in “electronic interaction” and readers took that for conversation.\nF. A useful error is harder to correct than a useless one, because correcting it costs money that has already been spent.",
    answerText: "ADEBCF",
    traps: ["EDABCF", "ADEBFC", "ACEBDF"],
    explanation: "Key Concept: In a narrative of error, the study must be described before it is misreported, and the defence of the authors before the explanation of the cost.\nStep-by-Step Solution: A introduces the case and the experiment behind it. D says what the study found, that face-to-face interaction fell when walls came down, and E defends the authors: the paper reported a rise in “electronic interaction” and readers took that for conversation, which needs D’s finding first. B gives the reason the error propagated, that open plan was cheaper and a study supported it, C dates the cost, and F generalises. Order: A-D-E-B-C-F.\nWhy not E-D-A-B-C-F? That opens on the defence of the authors before the study has been described, so the reader is asked to excuse a misreporting they have not yet seen.",
  };

  BANK["va3-j4"] = {
    id: "va3-j4", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as six letters, for example A B C D E F.\n\nA. But the same is true of two engineers describing a bridge, one of whom thinks it will hold.\nB. Agreement about the description does not settle the evaluation in either case, and it does not follow that neither evaluation is arguable.\nC. This is usually taken to show that judgements of taste are merely preferences.\nD. Two people can give identical descriptions of a painting and disagree about whether it is good.\nE. A reason about structural load can be examined; a reason about a painting can be examined too, only not in the same way.\nF. What distinguishes the cases is not certainty but the kind of reason that can be offered.",
    answerText: "DCABFE",
    traps: ["CDABFE", "DBACFE", "FCABDE"],
    explanation: "Key Concept: An analogy paragraph runs from the case, to the conclusion drawn from it, to the parallel case, to the difference between them.\nStep-by-Step Solution: D gives the case: identical descriptions of a painting, disagreement about whether it is good. C states what is usually concluded, that judgements of taste are merely preferences, and A supplies the parallel case of two engineers and a bridge, which needs C’s conclusion to be the thing it unsettles. F names what distinguishes the cases, the kind of reason available, E gives that reason in each, and B refuses both the sceptical and the dogmatic reading. Order: D-C-A-B-F-E.\nWhy not C-D-A-B-F-E? That states the conclusion (“This is usually taken to show”) before the painting case it draws on, so C’s “This” has no referent.",
  };

  BANK["va3-j5"] = {
    id: "va3-j5", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as six letters, for example A B C D E F.\n\nA. That is still worth doing, and it is not the same as keeping the language alive.\nB. A grammar and a dictionary recorded from a fluent elderly speaker preserve the language as a description, not as a practice.\nC. The expectation that archives can rescue a language is therefore a category error, and a consoling one.\nD. A language dies when the last speaker stops using it in ordinary conversation, not when the last speaker dies.\nE. This distinction matters because it changes what documentation can achieve.\nF. What rescues a language is a reason for children to speak it, which is a question about schools, work and status, not about recording.",
    answerText: "DEBACF",
    traps: ["DECABF", "FEBACD", "DCBAEF"],
    explanation: "Key Concept: When the pivot of a paragraph is a distinction, the distinction must be drawn before either side of it is applied.\nStep-by-Step Solution: D draws the distinction: a language dies when the last speaker stops using it in ordinary conversation, not when the last speaker dies. E marks why it matters, that it changes what documentation can achieve, and B applies it, a grammar and a dictionary preserving the language as a description rather than a practice. A concedes that this is still worth doing, C names the category error of expecting archives to rescue a language, and F says what would rescue it. Order: D-E-B-A-C-F.\nWhy not D-E-C-A-B-F? That names the category error (C) before B has described the archival work that commits it, so the charge is made before the evidence for it exists.",
  };

  BANK["va4-a1"] = {
    id: "va4-a1", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author says the three properties are “independent” in order to explain:",
    options: [
      "why statistical claims are usually false in practice",
      "why arguments about numbers continue without either side being refuted",
      "why raw data should never be published for public use",
      "why hospitals choose to report survival rates at all"
    ],
    answer: 1,
    explanation: "Key Concept: The independence is offered as the cause of a particular conversational deadlock.\nStep-by-Step Solution: “a defender can answer a criticism of its importance by restating its truth… Neither moves.”\nExam Trap: Option 1 is a stronger claim than the passage makes: the claims discussed are true.",
    evidence: "Neither moves",
    passage: "A statistical claim can be true, important and misleading at the same time, and the three properties are independent. The independence is what makes public argument about numbers so frustrating: a defender of the claim can answer a criticism of its importance by restating its truth, and a critic can answer a defence of its truth by restating that it is unimportant. Neither moves.\n\nThe most common form of misleading truth is the choice of comparison. A hospital that reports its survival rate as high as the national average may be reporting success in a population that was younger than average, or failure in one that was older. The figure is true; the comparison is what does the work, and the comparison is almost never in the figure.\n\nThis is why the demand for raw data, sensible as it is, does not settle disagreements of this kind. The data are not hidden; they are uninterpreted. What would settle the disagreement is an argument about which comparison is the relevant one, and that argument cannot be conducted in numbers, because it is an argument about what the numbers are supposed to represent.\n\nNone of this supports the lazy conclusion that statistics can prove anything. They cannot, and the people who say so usually mean that they have lost an argument they could have won by asking a better question. The useful discipline is narrower: ask what comparison the claim is making, and whether the comparison was chosen before or after the result was known."
  };

  BANK["va4-a2"] = {
    id: "va4-a2", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "In the hospital example, what “does the work” of misleading the reader?",
    options: [
      "the national average against which the figure is measured",
      "the size of the hospital that is reporting the figure",
      "the choice of the comparison group rather than the figure itself",
      "the survival rate itself, which is rarely reported accurately"
    ],
    answer: 2,
    explanation: "Key Concept: The passage locates the misleading element outside the figure.\nStep-by-Step Solution: “The figure is true; the comparison is what does the work, and the comparison is almost never in the figure.”\nExam Trap: Option 3 is part of the comparison but not the choice being made about it.",
    passage: "A statistical claim can be true, important and misleading at the same time, and the three properties are independent. The independence is what makes public argument about numbers so frustrating: a defender of the claim can answer a criticism of its importance by restating its truth, and a critic can answer a defence of its truth by restating that it is unimportant. Neither moves.\n\nThe most common form of misleading truth is the choice of comparison. A hospital that reports its survival rate as high as the national average may be reporting success in a population that was younger than average, or failure in one that was older. The figure is true; the comparison is what does the work, and the comparison is almost never in the figure.\n\nThis is why the demand for raw data, sensible as it is, does not settle disagreements of this kind. The data are not hidden; they are uninterpreted. What would settle the disagreement is an argument about which comparison is the relevant one, and that argument cannot be conducted in numbers, because it is an argument about what the numbers are supposed to represent.\n\nNone of this supports the lazy conclusion that statistics can prove anything. They cannot, and the people who say so usually mean that they have lost an argument they could have won by asking a better question. The useful discipline is narrower: ask what comparison the claim is making, and whether the comparison was chosen before or after the result was known."
  };

  BANK["va4-a3"] = {
    id: "va4-a3", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Why does the author think raw data will not settle the disagreement?",
    options: [
      "because the data are usually withheld by the bodies that hold them",
      "because the data are uninterpreted and the dispute is about relevance",
      "because raw data are too technical for the public to assess",
      "because hospitals refuse to share their figures with rivals"
    ],
    answer: 1,
    explanation: "Key Concept: The distinction drawn is between having and interpreting.\nStep-by-Step Solution: “The data are not hidden; they are uninterpreted.” What is needed is “an argument about which comparison is the relevant one”.\nExam Trap: Option 1 is exactly what the author denies.",
    passage: "A statistical claim can be true, important and misleading at the same time, and the three properties are independent. The independence is what makes public argument about numbers so frustrating: a defender of the claim can answer a criticism of its importance by restating its truth, and a critic can answer a defence of its truth by restating that it is unimportant. Neither moves.\n\nThe most common form of misleading truth is the choice of comparison. A hospital that reports its survival rate as high as the national average may be reporting success in a population that was younger than average, or failure in one that was older. The figure is true; the comparison is what does the work, and the comparison is almost never in the figure.\n\nThis is why the demand for raw data, sensible as it is, does not settle disagreements of this kind. The data are not hidden; they are uninterpreted. What would settle the disagreement is an argument about which comparison is the relevant one, and that argument cannot be conducted in numbers, because it is an argument about what the numbers are supposed to represent.\n\nNone of this supports the lazy conclusion that statistics can prove anything. They cannot, and the people who say so usually mean that they have lost an argument they could have won by asking a better question. The useful discipline is narrower: ask what comparison the claim is making, and whether the comparison was chosen before or after the result was known."
  };

  BANK["va4-a4"] = {
    id: "va4-a4", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author’s attitude to the claim that “statistics can prove anything” is:",
    options: ["qualified agreement, since it is true of medical statistics", "agreement, since numbers are easily manipulated", "dismissal, since it usually rationalises a lost argument", "indifference, since the question is semantic"],
    answer: 2,
    explanation: "Key Concept: The final paragraph labels the conclusion “lazy” and diagnoses the motive.\nStep-by-Step Solution: “the people who say so usually mean that they have lost an argument they could have won by asking a better question”.\nExam Trap: Option 1 picks up a single example and generalises it into the author’s view.",
    passage: "A statistical claim can be true, important and misleading at the same time, and the three properties are independent. The independence is what makes public argument about numbers so frustrating: a defender of the claim can answer a criticism of its importance by restating its truth, and a critic can answer a defence of its truth by restating that it is unimportant. Neither moves.\n\nThe most common form of misleading truth is the choice of comparison. A hospital that reports its survival rate as high as the national average may be reporting success in a population that was younger than average, or failure in one that was older. The figure is true; the comparison is what does the work, and the comparison is almost never in the figure.\n\nThis is why the demand for raw data, sensible as it is, does not settle disagreements of this kind. The data are not hidden; they are uninterpreted. What would settle the disagreement is an argument about which comparison is the relevant one, and that argument cannot be conducted in numbers, because it is an argument about what the numbers are supposed to represent.\n\nNone of this supports the lazy conclusion that statistics can prove anything. They cannot, and the people who say so usually mean that they have lost an argument they could have won by asking a better question. The useful discipline is narrower: ask what comparison the claim is making, and whether the comparison was chosen before or after the result was known."
  };

  BANK["va4-a5"] = {
    id: "va4-a5", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The recommended discipline is to ask:",
    options: [
      "whether the sample the claim rests on was large enough",
      "who funded the study, and whether they had an interest",
      "whether the source is reliable and the method sound",
      "which comparison is being made and when it was chosen"
    ],
    answer: 3,
    explanation: "Key Concept: The final sentence states the discipline; the timing clause is easy to skim past.\nStep-by-Step Solution: “ask what comparison the claim is making, and whether the comparison was chosen before or after the result was known”.\nExam Trap: Options 3, 3 and 4 are sound general habits and are not the author’s specific proposal.",
    passage: "A statistical claim can be true, important and misleading at the same time, and the three properties are independent. The independence is what makes public argument about numbers so frustrating: a defender of the claim can answer a criticism of its importance by restating its truth, and a critic can answer a defence of its truth by restating that it is unimportant. Neither moves.\n\nThe most common form of misleading truth is the choice of comparison. A hospital that reports its survival rate as high as the national average may be reporting success in a population that was younger than average, or failure in one that was older. The figure is true; the comparison is what does the work, and the comparison is almost never in the figure.\n\nThis is why the demand for raw data, sensible as it is, does not settle disagreements of this kind. The data are not hidden; they are uninterpreted. What would settle the disagreement is an argument about which comparison is the relevant one, and that argument cannot be conducted in numbers, because it is an argument about what the numbers are supposed to represent.\n\nNone of this supports the lazy conclusion that statistics can prove anything. They cannot, and the people who say so usually mean that they have lost an argument they could have won by asking a better question. The useful discipline is narrower: ask what comparison the claim is making, and whether the comparison was chosen before or after the result was known."
  };

  BANK["va4-a6"] = {
    id: "va4-a6", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The passage would be weakened if it were shown that:",
    options: [
      "the public is uninterested in statistical claims of this kind",
      "some statistical claims are false as well as misleading",
      "choosing a comparison always precedes knowing the result",
      "hospitals rarely publish survival rates in a usable form"
    ],
    answer: 2,
    explanation: "Key Concept: The author’s final proposal assumes the timing of the comparison can be examined and can be wrong.\nStep-by-Step Solution: If comparison choice could never follow the result, the discipline would have no target, though the earlier argument about independence would survive.\nExam Trap: Option 2 is compatible with everything in the passage.",
    passage: "A statistical claim can be true, important and misleading at the same time, and the three properties are independent. The independence is what makes public argument about numbers so frustrating: a defender of the claim can answer a criticism of its importance by restating its truth, and a critic can answer a defence of its truth by restating that it is unimportant. Neither moves.\n\nThe most common form of misleading truth is the choice of comparison. A hospital that reports its survival rate as high as the national average may be reporting success in a population that was younger than average, or failure in one that was older. The figure is true; the comparison is what does the work, and the comparison is almost never in the figure.\n\nThis is why the demand for raw data, sensible as it is, does not settle disagreements of this kind. The data are not hidden; they are uninterpreted. What would settle the disagreement is an argument about which comparison is the relevant one, and that argument cannot be conducted in numbers, because it is an argument about what the numbers are supposed to represent.\n\nNone of this supports the lazy conclusion that statistics can prove anything. They cannot, and the people who say so usually mean that they have lost an argument they could have won by asking a better question. The useful discipline is narrower: ask what comparison the claim is making, and whether the comparison was chosen before or after the result was known."
  };

  BANK["va4-b1"] = {
    id: "va4-b1", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author says the usual framing of the right to be forgotten is “not wrong” but obscures:",
    options: [
      "the legitimate interests of newspapers and of their archives",
      "the technical difficulty of building and ranking a search index",
      "the difference between a statement made now and an old record made easy to find",
      "the cost of litigating these claims through the courts over many years"
    ],
    answer: 2,
    explanation: "Key Concept: The first paragraph sets up a contrast the rest of the passage depends on.\nStep-by-Step Solution: “the harm of something said ten years ago remaining as easy to find as something said this morning”.\nExam Trap: Option 1 names a party without naming the distinction, which is what the author is after.",
    evidence: "It is the harm of something said ten years ago remaining as easy to find as something said this morning",
    passage: "The right to be forgotten is usually discussed as a conflict between privacy and free expression, and this framing, while not wrong, obscures the more interesting difficulty. A news archive is not a speaker in the ordinary sense. It is a record that happens to be readable, and the harm it does is not the harm of someone saying something today. It is the harm of something said ten years ago remaining as easy to find as something said this morning.\n\nSearch has changed the character of that harm without changing the archive at all. A photograph published in 2009 was, in 2009, one item in an edition read once. The same photograph, indexed and ranked, is now the first thing a prospective employer sees. The publisher did nothing different; the cost of retrieval fell to zero, and the meaning of publication changed underneath it.\n\nThis matters for how the remedy is designed. If the harm is the archive, the remedy is deletion, and deletion is both heavy-handed and destructive: the historical record loses the very material that shows how norms once worked. If the harm is the ease of retrieval, the remedy can be narrower — delisting from a name search while leaving the record in place — and the objection that this is censorship of the archive is met, since nothing has been removed from it.\n\nThat design has costs of its own, and they are not trivial. Delisting is administered by private companies applying rules they did not write, deciding what the public can find when it looks for a person. The question is not whether this is a power worth worrying about; it evidently is. The question is whether it is worse than the alternative, which is that every minor error a person made at twenty remains a permanent first impression."
  };

  BANK["va4-b2"] = {
    id: "va4-b2", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The photograph example is used to show that:",
    options: [
      "editors in 2009 were careless about what they chose to publish",
      "search engines should be regulated as publishers of old material",
      "photographs are inherently more damaging to a reputation than text",
      "publication can change meaning without the publisher doing anything different"
    ],
    answer: 3,
    explanation: "Key Concept: The example isolates a change in circumstances from a change in conduct.\nStep-by-Step Solution: “The publisher did nothing different; the cost of retrieval fell to zero, and the meaning of publication changed underneath it.”\nExam Trap: Option 1 asserts negligent conduct where the passage asserts no change at all.",
    passage: "The right to be forgotten is usually discussed as a conflict between privacy and free expression, and this framing, while not wrong, obscures the more interesting difficulty. A news archive is not a speaker in the ordinary sense. It is a record that happens to be readable, and the harm it does is not the harm of someone saying something today. It is the harm of something said ten years ago remaining as easy to find as something said this morning.\n\nSearch has changed the character of that harm without changing the archive at all. A photograph published in 2009 was, in 2009, one item in an edition read once. The same photograph, indexed and ranked, is now the first thing a prospective employer sees. The publisher did nothing different; the cost of retrieval fell to zero, and the meaning of publication changed underneath it.\n\nThis matters for how the remedy is designed. If the harm is the archive, the remedy is deletion, and deletion is both heavy-handed and destructive: the historical record loses the very material that shows how norms once worked. If the harm is the ease of retrieval, the remedy can be narrower — delisting from a name search while leaving the record in place — and the objection that this is censorship of the archive is met, since nothing has been removed from it.\n\nThat design has costs of its own, and they are not trivial. Delisting is administered by private companies applying rules they did not write, deciding what the public can find when it looks for a person. The question is not whether this is a power worth worrying about; it evidently is. The question is whether it is worse than the alternative, which is that every minor error a person made at twenty remains a permanent first impression."
  };

  BANK["va4-b3"] = {
    id: "va4-b3", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author prefers delisting to deletion chiefly because delisting:",
    options: [
      "it removes the material from the archive entirely and for good",
      "it is cheaper for the search engine to administer than deletion",
      "it preserves the historical record while reducing the specific harm",
      "it is required by law in the jurisdictions that have adopted it"
    ],
    answer: 2,
    explanation: "Key Concept: The advantage is stated as a pair: narrower harm, record intact.\nStep-by-Step Solution: “leaving the record in place — and the objection that this is censorship of the archive is met, since nothing has been removed from it”.\nExam Trap: Option 1 is the definition of deletion; the answer reverses it.",
    passage: "The right to be forgotten is usually discussed as a conflict between privacy and free expression, and this framing, while not wrong, obscures the more interesting difficulty. A news archive is not a speaker in the ordinary sense. It is a record that happens to be readable, and the harm it does is not the harm of someone saying something today. It is the harm of something said ten years ago remaining as easy to find as something said this morning.\n\nSearch has changed the character of that harm without changing the archive at all. A photograph published in 2009 was, in 2009, one item in an edition read once. The same photograph, indexed and ranked, is now the first thing a prospective employer sees. The publisher did nothing different; the cost of retrieval fell to zero, and the meaning of publication changed underneath it.\n\nThis matters for how the remedy is designed. If the harm is the archive, the remedy is deletion, and deletion is both heavy-handed and destructive: the historical record loses the very material that shows how norms once worked. If the harm is the ease of retrieval, the remedy can be narrower — delisting from a name search while leaving the record in place — and the objection that this is censorship of the archive is met, since nothing has been removed from it.\n\nThat design has costs of its own, and they are not trivial. Delisting is administered by private companies applying rules they did not write, deciding what the public can find when it looks for a person. The question is not whether this is a power worth worrying about; it evidently is. The question is whether it is worse than the alternative, which is that every minor error a person made at twenty remains a permanent first impression."
  };

  BANK["va4-b4"] = {
    id: "va4-b4", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author concedes that delisting:",
    options: [
      "it is easily evaded by anyone who knows how to search for an archive",
      "it gives private companies power over what the public can find about a person",
      "it cannot work in practice, since delisting is trivially circumvented",
      "it is unconstitutional in the countries where it has been attempted"
    ],
    answer: 1,
    explanation: "Key Concept: The concession occupies most of the final paragraph.\nStep-by-Step Solution: “Delisting is administered by private companies applying rules they did not write… The question is not whether this is a power worth worrying about; it evidently is.”\nExam Trap: Option 3 goes further than the author, who accepts the design while naming its cost.",
    passage: "The right to be forgotten is usually discussed as a conflict between privacy and free expression, and this framing, while not wrong, obscures the more interesting difficulty. A news archive is not a speaker in the ordinary sense. It is a record that happens to be readable, and the harm it does is not the harm of someone saying something today. It is the harm of something said ten years ago remaining as easy to find as something said this morning.\n\nSearch has changed the character of that harm without changing the archive at all. A photograph published in 2009 was, in 2009, one item in an edition read once. The same photograph, indexed and ranked, is now the first thing a prospective employer sees. The publisher did nothing different; the cost of retrieval fell to zero, and the meaning of publication changed underneath it.\n\nThis matters for how the remedy is designed. If the harm is the archive, the remedy is deletion, and deletion is both heavy-handed and destructive: the historical record loses the very material that shows how norms once worked. If the harm is the ease of retrieval, the remedy can be narrower — delisting from a name search while leaving the record in place — and the objection that this is censorship of the archive is met, since nothing has been removed from it.\n\nThat design has costs of its own, and they are not trivial. Delisting is administered by private companies applying rules they did not write, deciding what the public can find when it looks for a person. The question is not whether this is a power worth worrying about; it evidently is. The question is whether it is worse than the alternative, which is that every minor error a person made at twenty remains a permanent first impression."
  };

  BANK["va4-b5"] = {
    id: "va4-b5", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The final sentence suggests the author regards the comparison as:",
    options: [
      "a matter for the courts rather than for analysis of this kind",
      "a question that cannot be decided by argument of the kind offered",
      "a choice in which one side is clearly worse, despite real costs on both",
      "a choice between two options that are equally acceptable"
    ],
    answer: 2,
    explanation: "Key Concept: “Whether it is worse than the alternative” presupposes that the costs of the alternative are larger.\nStep-by-Step Solution: The alternative is that every minor error remains a permanent first impression, which the author presents as the more serious harm.\nExam Trap: Option 4 misreads the concession as neutrality.",
    passage: "The right to be forgotten is usually discussed as a conflict between privacy and free expression, and this framing, while not wrong, obscures the more interesting difficulty. A news archive is not a speaker in the ordinary sense. It is a record that happens to be readable, and the harm it does is not the harm of someone saying something today. It is the harm of something said ten years ago remaining as easy to find as something said this morning.\n\nSearch has changed the character of that harm without changing the archive at all. A photograph published in 2009 was, in 2009, one item in an edition read once. The same photograph, indexed and ranked, is now the first thing a prospective employer sees. The publisher did nothing different; the cost of retrieval fell to zero, and the meaning of publication changed underneath it.\n\nThis matters for how the remedy is designed. If the harm is the archive, the remedy is deletion, and deletion is both heavy-handed and destructive: the historical record loses the very material that shows how norms once worked. If the harm is the ease of retrieval, the remedy can be narrower — delisting from a name search while leaving the record in place — and the objection that this is censorship of the archive is met, since nothing has been removed from it.\n\nThat design has costs of its own, and they are not trivial. Delisting is administered by private companies applying rules they did not write, deciding what the public can find when it looks for a person. The question is not whether this is a power worth worrying about; it evidently is. The question is whether it is worse than the alternative, which is that every minor error a person made at twenty remains a permanent first impression."
  };

  BANK["va4-b6"] = {
    id: "va4-b6", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The phrase “a record that happens to be readable” is doing which kind of work?",
    options: [
      "describing a legal status that the archive holds under statute",
      "recharacterising the publisher as a recorder, which shifts what the objection is about",
      "praising archivists for the care they take with fragile old material",
      "distinguishing printed from digital media as the carriers of the record"
    ],
    answer: 1,
    explanation: "Key Concept: The phrase is a reframing, and the paragraph then uses it to attack the usual framing.\nStep-by-Step Solution: If the archive is a recorder rather than a speaker, the conflict is between privacy and retrieval, not between privacy and expression.\nExam Trap: Option 4 is a media distinction the passage explicitly declines, since the archive is unchanged by digitisation.",
    passage: "The right to be forgotten is usually discussed as a conflict between privacy and free expression, and this framing, while not wrong, obscures the more interesting difficulty. A news archive is not a speaker in the ordinary sense. It is a record that happens to be readable, and the harm it does is not the harm of someone saying something today. It is the harm of something said ten years ago remaining as easy to find as something said this morning.\n\nSearch has changed the character of that harm without changing the archive at all. A photograph published in 2009 was, in 2009, one item in an edition read once. The same photograph, indexed and ranked, is now the first thing a prospective employer sees. The publisher did nothing different; the cost of retrieval fell to zero, and the meaning of publication changed underneath it.\n\nThis matters for how the remedy is designed. If the harm is the archive, the remedy is deletion, and deletion is both heavy-handed and destructive: the historical record loses the very material that shows how norms once worked. If the harm is the ease of retrieval, the remedy can be narrower — delisting from a name search while leaving the record in place — and the objection that this is censorship of the archive is met, since nothing has been removed from it.\n\nThat design has costs of its own, and they are not trivial. Delisting is administered by private companies applying rules they did not write, deciding what the public can find when it looks for a person. The question is not whether this is a power worth worrying about; it evidently is. The question is whether it is worse than the alternative, which is that every minor error a person made at twenty remains a permanent first impression."
  };

  BANK["va4-c1"] = {
    id: "va4-c1", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The designer’s decisions are described as “individually rational” to make the point that:",
    options: [
      "the outcome is the product of sensible choices rather than a conspiracy",
      "manufacturers do not understand how their own products are assembled",
      "consumers behave irrationally when they choose between devices",
      "regulation of design is unnecessary because the choices are defensible"
    ],
    answer: 0,
    explanation: "Key Concept: The phrase distinguishes an aggregate outcome from an intention.\nStep-by-Step Solution: “Each decision is defensible in isolation, and their sum is a device that is replaced rather than mended.”\nExam Trap: Option 4 is the reverse of the author’s conclusion, which recommends a regulatory change.",
    passage: "Manufacturers have spent thirty years learning to make products that cannot be repaired, and they have done so for reasons that are individually rational. A sealed battery allows a thinner phone. A proprietary screw deters a competitor’s parts. A glued screen survives a drop better than a clipped one. Each decision is defensible in isolation, and their sum is a device that is replaced rather than mended.\n\nThe standard remedy proposed is a legal right to repair, and it faces an awkward objection: a device designed to be sealed cannot be made repairable by legislation, only by redesign, and redesign costs money that a competitive market punishes. A manufacturer who unilaterally makes a thicker, repairable phone will lose the comparison on thickness in every review, and the reviewer will not be wrong to say so.\n\nThis suggests the remedy has to operate on the comparison rather than on the product. If repairability were reported in the same place as weight and battery life, the trade-off would at least be visible to the person making it, and a manufacturer could compete on it without losing the only contest anyone scores. This is a modest intervention, and it is the kind that actually changes markets: not a prohibition, but a change in what has to be disclosed.\n\nWhether consumers would then choose repairable devices is an open question and not one the argument needs to answer. The complaint being made is not that people are choosing wrongly, but that they are choosing on incomplete information and then discovering, two years later, that the choice was not the one they thought they were making."
  };

  BANK["va4-c2"] = {
    id: "va4-c2", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The “awkward objection” to a legal right to repair is that:",
    options: [
      "repair requires skills that most owners do not have and will not acquire",
      "a sealed design cannot be made repairable by law, only by redesign that competition punishes",
      "manufacturers would simply ignore a law that conflicted with their margins",
      "the law would raise prices for consumers who do not intend to repair"
    ],
    answer: 1,
    explanation: "Key Concept: The objection has two halves: feasibility and incentive.\nStep-by-Step Solution: “a device designed to be sealed cannot be made repairable by legislation, only by redesign, and redesign costs money that a competitive market punishes”.\nExam Trap: Option 4 states a consequence the passage never mentions, and misses the mechanism.",
    passage: "Manufacturers have spent thirty years learning to make products that cannot be repaired, and they have done so for reasons that are individually rational. A sealed battery allows a thinner phone. A proprietary screw deters a competitor’s parts. A glued screen survives a drop better than a clipped one. Each decision is defensible in isolation, and their sum is a device that is replaced rather than mended.\n\nThe standard remedy proposed is a legal right to repair, and it faces an awkward objection: a device designed to be sealed cannot be made repairable by legislation, only by redesign, and redesign costs money that a competitive market punishes. A manufacturer who unilaterally makes a thicker, repairable phone will lose the comparison on thickness in every review, and the reviewer will not be wrong to say so.\n\nThis suggests the remedy has to operate on the comparison rather than on the product. If repairability were reported in the same place as weight and battery life, the trade-off would at least be visible to the person making it, and a manufacturer could compete on it without losing the only contest anyone scores. This is a modest intervention, and it is the kind that actually changes markets: not a prohibition, but a change in what has to be disclosed.\n\nWhether consumers would then choose repairable devices is an open question and not one the argument needs to answer. The complaint being made is not that people are choosing wrongly, but that they are choosing on incomplete information and then discovering, two years later, that the choice was not the one they thought they were making."
  };

  BANK["va4-c3"] = {
    id: "va4-c3", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The proposed remedy operates on “the comparison rather than on the product” by:",
    options: [
      "requiring repairability to be disclosed alongside weight and battery life",
      "subsidising repairable designs so that they can compete on price",
      "requiring manufacturers to publish repair manuals and parts lists",
      "banning devices that cannot be opened and repaired by their owners"
    ],
    answer: 0,
    explanation: "Key Concept: The remedy is disclosure, and the passage names the shelf it belongs on.\nStep-by-Step Solution: “If repairability were reported in the same place as weight and battery life… not a prohibition, but a change in what has to be disclosed.”\nExam Trap: Option 4 is exactly what the author rules out.",
    passage: "Manufacturers have spent thirty years learning to make products that cannot be repaired, and they have done so for reasons that are individually rational. A sealed battery allows a thinner phone. A proprietary screw deters a competitor’s parts. A glued screen survives a drop better than a clipped one. Each decision is defensible in isolation, and their sum is a device that is replaced rather than mended.\n\nThe standard remedy proposed is a legal right to repair, and it faces an awkward objection: a device designed to be sealed cannot be made repairable by legislation, only by redesign, and redesign costs money that a competitive market punishes. A manufacturer who unilaterally makes a thicker, repairable phone will lose the comparison on thickness in every review, and the reviewer will not be wrong to say so.\n\nThis suggests the remedy has to operate on the comparison rather than on the product. If repairability were reported in the same place as weight and battery life, the trade-off would at least be visible to the person making it, and a manufacturer could compete on it without losing the only contest anyone scores. This is a modest intervention, and it is the kind that actually changes markets: not a prohibition, but a change in what has to be disclosed.\n\nWhether consumers would then choose repairable devices is an open question and not one the argument needs to answer. The complaint being made is not that people are choosing wrongly, but that they are choosing on incomplete information and then discovering, two years later, that the choice was not the one they thought they were making."
  };

  BANK["va4-c4"] = {
    id: "va4-c4", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author’s view of consumers who buy sealed devices is that they:",
    options: [
      "do not care about repair, and would not repair even if they could",
      "are the main cause of the problem by refusing to pay for repairable design",
      "choose badly and should be corrected by regulation of the market",
      "may be choosing reasonably on incomplete information"
    ],
    answer: 3,
    explanation: "Key Concept: The final paragraph explicitly refuses to blame the choice.\nStep-by-Step Solution: “not that people are choosing wrongly, but that they are choosing on incomplete information”.\nExam Trap: Option 3 is the position the author is at pains to reject. Option 1 denies that the choice matters and option 2 blames the choosers, both of which the author explicitly declines to do.",
    passage: "Manufacturers have spent thirty years learning to make products that cannot be repaired, and they have done so for reasons that are individually rational. A sealed battery allows a thinner phone. A proprietary screw deters a competitor’s parts. A glued screen survives a drop better than a clipped one. Each decision is defensible in isolation, and their sum is a device that is replaced rather than mended.\n\nThe standard remedy proposed is a legal right to repair, and it faces an awkward objection: a device designed to be sealed cannot be made repairable by legislation, only by redesign, and redesign costs money that a competitive market punishes. A manufacturer who unilaterally makes a thicker, repairable phone will lose the comparison on thickness in every review, and the reviewer will not be wrong to say so.\n\nThis suggests the remedy has to operate on the comparison rather than on the product. If repairability were reported in the same place as weight and battery life, the trade-off would at least be visible to the person making it, and a manufacturer could compete on it without losing the only contest anyone scores. This is a modest intervention, and it is the kind that actually changes markets: not a prohibition, but a change in what has to be disclosed.\n\nWhether consumers would then choose repairable devices is an open question and not one the argument needs to answer. The complaint being made is not that people are choosing wrongly, but that they are choosing on incomplete information and then discovering, two years later, that the choice was not the one they thought they were making."
  };

  BANK["va4-c5"] = {
    id: "va4-c5", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Why does the author call the intervention “modest” but effective?",
    options: [
      "because consumers already prefer repairable goods when they are offered",
      "because a disclosure rule is cheap for a regulator to enforce",
      "because changing what must be disclosed can change what firms compete on",
      "because it avoids legislation entirely and relies on the market"
    ],
    answer: 2,
    explanation: "Key Concept: The claim about markets is in the sentence after “modest”.\nStep-by-Step Solution: “it is the kind that actually changes markets: not a prohibition, but a change in what has to be disclosed”, which lets a firm compete on repair without losing the thickness contest.\nExam Trap: Option 4 is wrong: disclosure would itself be legislated.",
    passage: "Manufacturers have spent thirty years learning to make products that cannot be repaired, and they have done so for reasons that are individually rational. A sealed battery allows a thinner phone. A proprietary screw deters a competitor’s parts. A glued screen survives a drop better than a clipped one. Each decision is defensible in isolation, and their sum is a device that is replaced rather than mended.\n\nThe standard remedy proposed is a legal right to repair, and it faces an awkward objection: a device designed to be sealed cannot be made repairable by legislation, only by redesign, and redesign costs money that a competitive market punishes. A manufacturer who unilaterally makes a thicker, repairable phone will lose the comparison on thickness in every review, and the reviewer will not be wrong to say so.\n\nThis suggests the remedy has to operate on the comparison rather than on the product. If repairability were reported in the same place as weight and battery life, the trade-off would at least be visible to the person making it, and a manufacturer could compete on it without losing the only contest anyone scores. This is a modest intervention, and it is the kind that actually changes markets: not a prohibition, but a change in what has to be disclosed.\n\nWhether consumers would then choose repairable devices is an open question and not one the argument needs to answer. The complaint being made is not that people are choosing wrongly, but that they are choosing on incomplete information and then discovering, two years later, that the choice was not the one they thought they were making."
  };

  BANK["va4-c6"] = {
    id: "va4-c6", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author leaves open whether consumers would choose repairable devices because:",
    options: [
      "the question is a matter of taste, which argument cannot settle",
      "manufacturers would not comply with a disclosure requirement of this kind",
      "the evidence is unavailable to the author at the time of writing the passage",
      "the argument concerns the information available at the point of choice, not the choice"
    ],
    answer: 3,
    explanation: "Key Concept: The open question is deliberately outside the scope of the claim.\nStep-by-Step Solution: “not one the argument needs to answer”, since the complaint is about choosing on incomplete information.\nExam Trap: Option 3 supplies an evidential gap where the author is making a scope distinction.",
    evidence: "Whether consumers would then choose repairable devices is an open question and not one the argument needs to answer.",
    passage: "Manufacturers have spent thirty years learning to make products that cannot be repaired, and they have done so for reasons that are individually rational. A sealed battery allows a thinner phone. A proprietary screw deters a competitor’s parts. A glued screen survives a drop better than a clipped one. Each decision is defensible in isolation, and their sum is a device that is replaced rather than mended.\n\nThe standard remedy proposed is a legal right to repair, and it faces an awkward objection: a device designed to be sealed cannot be made repairable by legislation, only by redesign, and redesign costs money that a competitive market punishes. A manufacturer who unilaterally makes a thicker, repairable phone will lose the comparison on thickness in every review, and the reviewer will not be wrong to say so.\n\nThis suggests the remedy has to operate on the comparison rather than on the product. If repairability were reported in the same place as weight and battery life, the trade-off would at least be visible to the person making it, and a manufacturer could compete on it without losing the only contest anyone scores. This is a modest intervention, and it is the kind that actually changes markets: not a prohibition, but a change in what has to be disclosed.\n\nWhether consumers would then choose repairable devices is an open question and not one the argument needs to answer. The complaint being made is not that people are choosing wrongly, but that they are choosing on incomplete information and then discovering, two years later, that the choice was not the one they thought they were making."
  };

  BANK["va4-s01"] = {
    id: "va4-s01",
    topic: "Vocabulary in context",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The ministry’s reply was ______: it neither confirmed nor denied the order, and each sentence was drafted so that either reading could be defended later.",
    options: [
      "equivocal, being open to two readings and committing to neither",
      "cursory, having been drafted quickly and without proper review",
      "reticent, saying little because the minister was unwilling to speak",
      "inconsistent, contradicting the position taken in an earlier reply"
    ],
    answer: 0,
    explanation: "Key Concept: The colon defines the blank — neither confirmed nor denied, with each sentence defensible either way.\nStep-by-Step Solution: “Equivocal” is precisely language that admits two readings and commits to neither, which is what the drafting is described as achieving.\nExam Trap: “Reticent” tempts anyone reading only the word “neither”, but reticence is saying little; this reply says a great deal, carefully arranged so as to mean nothing."
  };

  BANK["va4-s02"] = {
    id: "va4-s02",
    topic: "Vocabulary in context",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The discovery of the undisclosed payment ______ the inquiry’s findings: a report that had rested on the accounts of two witnesses now rested on the accounts of two men who had been paid.",
    options: [
      "vitiated — destroyed the validity of the findings",
      "corroborated — strengthened the findings with further support",
      "postponed — delayed the findings until the payment could be examined",
      "qualified — narrowed the findings to a smaller set of claims"
    ],
    answer: 0,
    explanation: "Key Concept: The colon gives the effect — evidence that had supported the report now undermines it — so the blank must mean the destruction of its validity.\nStep-by-Step Solution: To vitiate something is to impair or destroy its validity, which is exactly what happens when both supporting witnesses turn out to have been paid.\nExam Trap: “Qualified” looks like a scholarly word and is the strongest distractor — but qualified findings survive in narrowed form, whereas these findings lose their evidential base altogether."
  };

  BANK["va4-s03"] = {
    id: "va4-s03", topic: "Vocabulary", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the word most nearly opposite to MENDACIOUS:",
    options: ["truthful", "mendicant", "careful", "dishonest"],
    answer: 0,
    explanation: "Key Concept: Mendacious means lying or given to lying.\nStep-by-Step Solution: The opposite is “truthful”.\nExam Trap: “Mendicant” means begging and is a sound-alike, not an antonym. Option 2 is the sound-alike and option 4 is the antonym of the key, so the item separates knowing the word from recognising its shape.",
  };

  BANK["va4-s04"] = {
    id: "va4-s04", topic: "Vocabulary", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "A GLIB answer is one that is:",
    options: ["slow and considered", "hostile in tone", "supported by evidence", "fluent and insincere"],
    answer: 3,
    explanation: "Key Concept: Glibness is surface fluency that substitutes for thought.\nStep-by-Step Solution: “Fluent and insincere” captures both halves; fluency alone would be a compliment.\nExam Trap: Option 1 is the opposite; a considered answer is precisely what glibness is not. Option 2 describes tone and option 3 describes evidential support, neither of which is what the word says about the fluency itself.",
  };

  BANK["va4-s05"] = {
    id: "va4-s05",
    topic: "Vocabulary in context",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The claim was not merely ______ but false: it was written to advance a case, and it advanced it with an error of arithmetic that a single check would have caught.",
    options: [
      "tendentious — written to promote a particular view",
      "tentative — offered provisionally and subject to later revision",
      "tenuous — weakly connected to the evidence adduced for it",
      "tortuous — expressed in a needlessly complicated form"
    ],
    answer: 0,
    explanation: "Key Concept: The construction “not merely X but false” asks for a fault distinct from falsity, and the colon names it — the claim was written to advance a case.\nStep-by-Step Solution: “Tendentious” means written to promote a particular view, which is a fault in motive rather than in truth value, and so is distinct from the falsity that follows.\nExam Trap: “Tenuous” is one letter away and sounds scholarly, but a tenuous claim is weakly supported — which is a fault in the evidence, not a motive for writing it."
  };

  BANK["va4-s06"] = {
    id: "va4-s06", topic: "Vocabulary", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the sentence in which SALIENT is used correctly:",
    options: [
      "He saliented the argument with an illustrative example drawn from the audit.",
      "Her salient manner offended the panel, who had expected a quieter witness.",
      "The salient was too salty for the soup and was sent back to the kitchen.",
      "The most salient feature of the report is the omission of the costs."
    ],
    answer: 3,
    explanation: "Key Concept: Salient means most noticeable or important.\nStep-by-Step Solution: A feature of a report can be salient; it describes prominence, not taste or manners.\nExam Trap: Option 1 invents a verb; option 2 misuses the adjective as a description of behaviour. Option 3 turns the adjective into a noun, which is the commonest misuse of this word in formal writing.",
  };

  BANK["va4-s07"] = {
    id: "va4-s07",
    topic: "Vocabulary in context",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "His reading was ______: he began three books a week, finished none, and moved between them by whichever paragraph happened to catch his eye.",
    options: [
      "desultory — lacking a plan or settled purpose",
      "eclectic — drawing on a wide range of sources",
      "dilatory — slow, and inclined to put things off",
      "perfunctory — done as a duty, without real interest"
    ],
    answer: 0,
    explanation: "Key Concept: The colon supplies the pattern — three books begun, none finished, movement by accident — which describes a lack of plan, not breadth of taste.\nStep-by-Step Solution: “Desultory” means without method or settled purpose, which is exactly what jumping between books by chance paragraph describes.\nExam Trap: “Eclectic” is the same behaviour described admiringly, and it is the strongest distractor — but eclectic reading is selected from a wide range, whereas this reading is not selected at all."
  };

  BANK["va4-s08"] = {
    id: "va4-s08",
    topic: "Idioms",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Asked whether the delay had cost the project its funding, the director did not soften the answer: she ______ and told the board the money was gone.",
    options: [
      "called a spade a spade, speaking plainly about something unpleasant",
      "beat about the bush, avoiding the central question put to her",
      "left no stone unturned, having checked every possible source",
      "drew a line in the sand, setting a limit she would not cross"
    ],
    answer: 0,
    explanation: "Key Concept: The sentence defines the blank by contrast — she did not soften the answer — so the idiom must name plain, blunt speech about something bad.\nStep-by-Step Solution: To call a spade a spade is to name an unpleasant thing plainly instead of dressing it up, which is what telling the board the money is gone amounts to.\nExam Trap: “Drew a line in the sand” suits a boardroom and attracts anyone reading only the setting, but it means setting a limit, which she does not do here."
  };

  BANK["va4-s09"] = {
    id: "va4-s09", topic: "Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "In “the committee sat on the fence for six months”, it:",
    options: ["delayed deliberately", "refused to take sides", "inspected the site", "met infrequently"],
    answer: 1,
    explanation: "Key Concept: Fence-sitting is the refusal to commit to either side.\nStep-by-Step Solution: The duration emphasises sustained non-commitment rather than the frequency of meetings.\nExam Trap: Option 1 is possible in practice but is not what the image asserts. Option 3 mistakes a metaphor of indecision for one of inspection, and option 4 takes the length of the dispute as its subject.",
  };

  BANK["va4-s10"] = {
    id: "va4-s10", topic: "Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "“The figures were massaged” most nearly means the figures were:",
    options: [
      "recalculated carefully by the finance team before release",
      "published late, after the deadline the regulator had set",
      "checked by hand against the original ledgers and receipts",
      "manipulated so that they would look better than they were"
    ],
    answer: 3,
    explanation: "Key Concept: To massage figures is to present them favourably without outright falsifying them.\nStep-by-Step Solution: “Manipulated to look better”; the word implies selection and framing, not invention.\nExam Trap: Option 1 is the innocent reading and misses the idiom’s censure.",
  };

  BANK["va4-s11"] = {
    id: "va4-s11",
    topic: "Idioms",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The press release was headed with the chairman’s honorary degree; the plant closure it was announcing appeared in the fourth paragraph. The paper had ______.",
    options: [
      "buried the lede, concealing the most important point",
      "begun with a summary, placing the news where readers expect it",
      "ended an argument that had been running for several weeks",
      "published an obituary, which the closure notice did not warrant"
    ],
    answer: 0,
    explanation: "Key Concept: The blank must name what has been done to the news, and the contrast between paragraph one and paragraph four supplies it.\nStep-by-Step Solution: To bury the lede is to place the most important part of a story where it will not be noticed, which is exactly what happens to the closure.\nExam Trap: “Began with a summary” is the opposite practice, and is there to catch anyone who matches the word “headed” without reading what the heading contains."
  };

  BANK["va4-s12"] = {
    id: "va4-s12", topic: "Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "“To draw a line under something” means to:",
    options: ["underline its importance", "postpone it", "investigate it further", "regard it as settled"],
    answer: 3,
    explanation: "Key Concept: Drawing a line under an entry closes the account.\nStep-by-Step Solution: “Regard it as settled”, usually after a dispute.\nExam Trap: Option 1 confuses a line under with an underline. Option 2 treats a closing gesture as a postponement and option 3 as a reopening, both of which run against the direction of the image.",
  };

  BANK["va4-s13"] = {
    id: "va4-s13", topic: "Phrasal Verbs", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The evidence does not ___ the conclusion the report reaches.",
    options: ["bear on", "bear with", "bear out", "bear up"],
    answer: 2,
    explanation: "Key Concept: Bear out means to confirm or support.\nStep-by-Step Solution: Evidence supports a conclusion, so “bear out”. Note the negative: it does not support it.\nExam Trap: “Bear on” means to be relevant to, which would make the sentence incoherent, since relevance is not what is denied.",
  };

  BANK["va4-s14"] = {
    id: "va4-s14", topic: "Phrasal Verbs", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The editor asked him to ___ the final paragraph, which was too long.",
    options: ["cut up", "cut down", "cut in", "cut across"],
    answer: 1,
    explanation: "Key Concept: Cut down means to reduce in length or quantity.\nStep-by-Step Solution: Too long points to shortening, so “cut down”.\nExam Trap: “Cut up” means to divide into pieces, which would lose the paragraph rather than shorten it. Option 1 means to divide and option 3 means to interrupt, so neither produces a shorter paragraph.",
  };

  BANK["va4-s15"] = {
    id: "va4-s15", topic: "Phrasal Verbs", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "After the scandal the minister ___ from public life for a year.",
    options: ["stepped aside", "stepped in", "stepped up", "stepped on"],
    answer: 0,
    explanation: "Key Concept: Step aside means to withdraw from a role, usually under pressure.\nStep-by-Step Solution: The scandal and the duration signal withdrawal, so “stepped aside”.\nExam Trap: “Stepped up” means to increase effort, which reverses the sense. Option 2 means intervened and option 3 means increased effort, which is the opposite of withdrawing from a role.",
  };

  BANK["va4-s16"] = {
    id: "va4-s16", topic: "Phrasal Verbs", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The two accounts of the meeting ___ in almost every detail.",
    options: ["tally against", "tally", "tally up", "tally with"],
    answer: 1,
    explanation: "Key Concept: Tally, as an intransitive verb, means to correspond or agree.\nStep-by-Step Solution: “The accounts tally” requires no particle; “in every detail” specifies the correspondence.\nExam Trap: “Tally with” needs an object of comparison, and here the two accounts are the joint subject.",
  };

  BANK["va4-s17"] = {
    id: "va4-s17", topic: "Grammar", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the correct sentence.",
    options: ["Neither of the proposals was acceptable to the board.", "Neither of the proposals are acceptable to the board.", "Neither of the proposal was acceptable to the board.", "Neither of the proposals were acceptable to the board."],
    answer: 0,
    explanation: "Key Concept: “Neither of” plus a plural noun takes a singular verb in formal usage.\nStep-by-Step Solution: “Neither of the proposals was…”, since neither refers to one of the two.\nExam Trap: The plural noun next to the verb pulls the agreement astray. Option 2 and option 4 both treat the subject as plural, which is the error the item exists to catch.",
  };

  BANK["va4-s18"] = {
    id: "va4-s18", topic: "Grammar", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Fill in: Hardly ___ the announcement when the questions began.",
    options: ["did he made", "he made", "had he made", "he had made"],
    answer: 2,
    explanation: "Key Concept: A negative adverb at the head of a clause triggers inversion, and “hardly… when” fixes the tense sequence.\nStep-by-Step Solution: “Hardly had he made… when…”.\nExam Trap: Option 4 is the uninverted form, which is grammatical in speech but fails the construction being tested.",
  };

  BANK["va4-s19"] = {
    id: "va4-s19", topic: "Grammar", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Identify the error: “The number of students applying to the programme have risen sharply since the fee was reduced.”",
    options: ["since the fee", "was reduced", "The number of students", "have risen"],
    answer: 3,
    explanation: "Key Concept: “The number of” is singular and takes “has”.\nStep-by-Step Solution: Replace “have risen” with “has risen”.\nExam Trap: “Students” sits immediately before the verb and pulls it into the plural. Option 1 is a different error entirely and option 2 changes the tense, so the sentence-level fix has to be the agreement.",
  };

  BANK["va4-s20"] = {
    id: "va4-s20", topic: "Grammar", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the sentence that is grammatically correct.",
    options: ["It being a difficult problem, we approached it carefully.", "Being difficult, we approached the problem carefully.", "A difficult problem, we approached it carefully.", "Being a difficult problem, we approached it carefully."],
    answer: 0,
    explanation: "Key Concept: A participial phrase must be attached to a subject that can bear it.\nStep-by-Step Solution: Option 1 supplies an explicit subject (“it”) for the participle, removing the dangler.\nExam Trap: Option 4 makes “we” the difficult problem. Option 2 leaves \"we\" as the difficult problem and option 3 drops the participle’s subject altogether.",
  };

  BANK["va4-s21"] = {
    id: "va4-s21", topic: "Critical Reasoning", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "A study finds that towns with more bookshops have higher average incomes. A council concludes that opening bookshops would raise incomes. The reasoning is flawed because it:",
    options: [
      "it ignores the growth of online bookselling in towns of this size",
      "it confuses a correlation with a cause and ignores that income may support bookshops",
      "it assumes that all towns in the sample are alike in every relevant respect",
      "it uses average rather than median income as its measure of prosperity"
    ],
    answer: 1,
    explanation: "Key Concept: Reverse causation is the standard alternative explanation for a positive correlation between a facility and income.\nStep-by-Step Solution: Higher incomes may create demand for bookshops, in which case opening one would not raise income.\nExam Trap: Options 3 and 3 are real methodological points but do not defeat the specific inference drawn.",
  };

  BANK["va4-s22"] = {
    id: "va4-s22", topic: "Critical Reasoning", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The argument: “Our competitors cut prices and lost market share, so cutting prices must not work.” The argument assumes that:",
    options: [
      "the competitors’ price cuts were the only relevant change in their position",
      "prices are the most important factor in the market at every level",
      "market share is the right measure of success for a business of this kind",
      "competitors always act rationally when they decide to cut their prices"
    ],
    answer: 0,
    explanation: "Key Concept: The inference selects one cause among many without argument.\nStep-by-Step Solution: If the competitors also changed quality, service or distribution, the price cut might have helped while the other changes hurt.\nExam Trap: Option 2 is a general claim about importance; the flaw is the isolation of a single cause.",
  };

  BANK["va4-j1"] = {
    id: "va4-j1", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as six letters, for example A B C D E F.\n\nA. A minister who has visited three schools has evidence; a trial has different evidence.\nB. The phrase “evidence-based policy” implies that policy is otherwise made without evidence, which is rarely true.\nC. The phrase is therefore less a description than a preference, and the preference has to be argued for.\nD. Until it is, the slogan will be used to close arguments it was meant to open.\nE. What distinguishes the two is not the presence of evidence but the kind that is admitted.\nF. The first is vivid, unrepresentative and fast; the second is dull, representative and slow.",
    answerText: "BEAFCD",
    traps: ["BEADCF", "BEFACD", "BFAECD"],
    explanation: "Key Concept: A phrase is defined by its contrast, so the sentence naming the two kinds of evidence is the hinge of the paragraph.\nStep-by-Step Solution: B states what “evidence-based policy” implies, that policy is otherwise made without evidence, which is rarely true. E draws the distinction the phrase hides, not the presence of evidence but the kind admitted, and A puts the two kinds side by side, a minister who has visited three schools against a trial. F names their properties, vivid and unrepresentative against dull and representative, C concludes that the phrase is a preference rather than a description, and D says what happens while it goes unargued. Order: B-E-A-F-C-D.\nWhy not B-E-A-D-C-F? That inserts the consequence (D, the slogan closing arguments) between the two examples and the account of what distinguishes them, so F’s “the first” and “the second” are separated from the pair they point at.",
  };

  BANK["va4-j2"] = {
    id: "va4-j2", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as six letters, for example A B C D E F.\n\nA. Transparency would let us see the variables; accountability would let us ask someone to answer for the decision.\nB. The model can be asked what variables it weighted, and the answer tells you nothing about what it took them to mean.\nC. Only the second is available for a judge, and only the first is available for a model.\nD. This is usually presented as a problem of transparency, and it is better described as a problem of accountability.\nE. The judge can be asked why, and the answer, even when wrong, can be examined.\nF. A machine-learning model that predicts recidivism accurately and a judge who predicts it accurately are not doing the same thing.",
    answerText: "FEBDAC",
    traps: ["CEBDAF", "FEBCAD", "FEBDCA"],
    explanation: "Key Concept: Two things compared point by point must each be established before the asymmetry between them is named.\nStep-by-Step Solution: F sets up the comparison, a model and a judge who predict recidivism equally well and are not doing the same thing. E states what the judge can be asked, why, and B what the model can be asked, which variables it weighted. D renames the problem, usually presented as transparency and better described as accountability, and A defines the two: transparency lets us see the variables, accountability lets us ask someone to answer. C closes with the asymmetry, only the second for a judge and only the first for a model. Order: F-E-B-D-A-C.\nWhy not F-E-B-D-C-A? That closes on the asymmetry (C) before A has supplied the two terms it trades on, so “the second” and “the first” refer to a contrast the reader has only inferred.",
  };

  BANK["va4-j3"] = {
    id: "va4-j3", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as six letters, for example A B C D E F.\n\nA. The trouble with this response is arithmetic: adding measures does not resolve a disagreement about weight.\nB. A country that scores well on income and badly on leisure can be ranked either way depending on a coefficient nobody voted for.\nC. It is an argument for publishing the weights alongside the result, since the weights are the argument.\nD. Every index of national wellbeing has been criticised for what it leaves out, and each criticism has been answered by adding a column.\nE. This is not an argument against indexes, which are more informative than a single figure and usually more honest than a speech.\nF. The ranking therefore conceals a political judgement inside what looks like a measurement.",
    answerText: "DABFEC",
    traps: ["DABFCE", "DFBAEC", "CABFED"],
    explanation: "Key Concept: Criticism, reply and counter-reply run in a fixed chain; the concession comes before the remedy.\nStep-by-Step Solution: D states the standing criticism of every index and the standing reply to it, which is to add a column. A names the arithmetical trouble with that reply, that adding measures does not settle a disagreement about weight, and B shows it in a ranking, a country scored well on income and badly on leisure and ranked either way on a coefficient nobody voted for. F draws out what is concealed, E concedes that indexes are worth having, and C delivers the remedy, publishing the weights because the weights are the argument. Order: D-A-B-F-E-C.\nWhy not D-A-B-F-C-E? That prescribes publishing the weights (C) before conceding that indexes are worth publishing at all, so the remedy is issued before the objection to indexes has been answered.",
  };

  BANK["va4-j4"] = {
    id: "va4-j4", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as six letters, for example A B C D E F.\n\nA. Structured tests can rank candidates on the skills a job requires; an interview can establish whether the candidate can be worked with.\nB. The criticism that interviews are unscientific therefore misses a real function, even as it correctly identifies the weakness.\nC. An interview is a poor instrument for predicting performance and an excellent one for establishing rapport.\nD. What follows is not that interviews should be abandoned, but that they should stop being asked to do a job they are bad at.\nE. Doing both, and keeping the evidence separate, is more work than doing one badly and calling it a decision.\nF. Firms keep using it because rapport is what a hiring manager will have to live with, and no test measures it.",
    answerText: "CFBDAE",
    traps: ["CEBDAF", "CFDBAE", "CABDFE"],
    explanation: "Key Concept: A paragraph rescuing a practice from a fair criticism states the practice’s other function first, then answers the criticism on its own ground.\nStep-by-Step Solution: C claims that an interview is a poor instrument for predicting performance and an excellent one for establishing rapport. F explains why firms keep using it, that rapport is what the hiring manager lives with and no test measures it, and B answers the criticism: it misses a real function while correctly identifying the weakness. D draws the conclusion, not abandonment but a different job, A assigns the two jobs, and E prices the arrangement honestly. Order: C-F-B-D-A-E.\nWhy not C-F-D-B-A-E? That draws the conclusion (D, stop asking interviews to do a job they are bad at) before B has conceded the criticism and its limit, so the prescription arrives before the case for it.",
  };

  BANK["va4-j5"] = {
    id: "va4-j5", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as six letters, for example A B C D E F.\n\nA. The convenience is real, and it is also a transfer of authority: the judgement moves from the board to the share price.\nB. The serious objection is that it removes a decision from the people who were appointed to make it.\nC. A single number is easier to report than a balance of obligations, and it makes a board’s decisions look like arithmetic.\nD. Critics who attack the doctrine as greedy are answered easily, because greed is not what it recommends.\nE. The idea that a company exists to maximise shareholder value is younger than most of the companies that now cite it.\nF. It became dominant in the 1970s, largely because it gave managers a single number to defend.",
    answerText: "EFCADB",
    traps: ["EFACDB", "EFCABD", "BFCADE"],
    explanation: "Key Concept: A doctrine’s provenance and its appeal come before the objection it attracts, and the objection comes before the rebuttal.\nStep-by-Step Solution: E names the doctrine and how young it is compared with the companies citing it, and F dates its dominance to the 1970s, when it gave managers a single number to defend. C explains that number’s attraction, easier to report than a balance of obligations and making a board’s decisions look like arithmetic. A turns the convenience into a transfer of authority, from the board to the share price, which B sharpens into the serious objection. D clears away the objection critics usually make. Order: E-F-C-A-D-B.\nWhy not E-F-A-C-D-B? That calls the convenience real (A) before C has described what the convenience is, so the transfer of authority is announced before the reader knows what is being transferred.",
  };

  BANK["va5-a1"] = {
    id: "va5-a1", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author’s main criticism of literal translation is that it:",
    options: [
      "takes so long to produce that the reader loses interest in it",
      "is impossible to achieve between two unrelated languages",
      "uses words too difficult for the ordinary reader to follow",
      "preserves vocabulary at the cost of the argument’s movement"
    ],
    answer: 3,
    explanation: "Key Concept: The first paragraph names what is lost and why.\nStep-by-Step Solution: “A literal rendering preserves the words and loses the order of the argument… will still not know what the author was doing.”\nExam Trap: Option 2 overstates: the author claims it is unhelpful, not impossible.",
    evidence: "A literal rendering preserves the words and loses the order of the argument",
    passage: "The complaint that a translation is unfaithful often means only that it is not literal, which is the one thing a translation of a difficult text cannot usefully be. A literal rendering preserves the words and loses the order of the argument, because the languages organise the same thought differently. The reader of a literal translation can check the words against a dictionary and will still not know what the author was doing.\n\nWhat is preserved in a good translation is not the sentence but the movement of the sentence: the concession that arrives a clause later than it does in English, the term that has to be repeated because the target language has no pronoun that can carry it. These are decisions, they are arguable, and a translator who makes none has not been neutral. He has reproduced the foreign syntax and called the result fidelity.\n\nThere is a real cost to accepting this. If translation is decision, then a translator’s politics, period and purposes are in the text, and the reader who wants the author unmediated has been offered something else. But that reader was always being offered something else. The choice is between a mediation that is visible and can be discussed and one that hides inside the appearance of literalism.\n\nThe practical consequence is that a translation should be reviewed the way an argument is reviewed: not by checking whether each word has an equivalent, but by asking what the author was doing at each turn, and whether the move survives. The first method can be applied by anyone with a dictionary. The second requires knowing the subject, which is why the best translations are usually made by people who did not begin as translators."
  };

  BANK["va5-a2"] = {
    id: "va5-a2", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "“A translator who makes none has not been neutral” because:",
    options: [
      "he has followed the grammar of the source language too closely",
      "he has supplied footnotes in place of the movement of the argument",
      "he has chosen to reproduce the foreign syntax and called it fidelity",
      "he has declined to translate the passages that were hardest to render"
    ],
    answer: 2,
    explanation: "Key Concept: The sentence is answered by the one before and the one after it.\nStep-by-Step Solution: The second paragraph lists decisions a translator must make; the man who makes none has made the decision to follow the syntax.\nExam Trap: Option 4 misreads “makes none” as producing no translation.",
    passage: "The complaint that a translation is unfaithful often means only that it is not literal, which is the one thing a translation of a difficult text cannot usefully be. A literal rendering preserves the words and loses the order of the argument, because the languages organise the same thought differently. The reader of a literal translation can check the words against a dictionary and will still not know what the author was doing.\n\nWhat is preserved in a good translation is not the sentence but the movement of the sentence: the concession that arrives a clause later than it does in English, the term that has to be repeated because the target language has no pronoun that can carry it. These are decisions, they are arguable, and a translator who makes none has not been neutral. He has reproduced the foreign syntax and called the result fidelity.\n\nThere is a real cost to accepting this. If translation is decision, then a translator’s politics, period and purposes are in the text, and the reader who wants the author unmediated has been offered something else. But that reader was always being offered something else. The choice is between a mediation that is visible and can be discussed and one that hides inside the appearance of literalism.\n\nThe practical consequence is that a translation should be reviewed the way an argument is reviewed: not by checking whether each word has an equivalent, but by asking what the author was doing at each turn, and whether the move survives. The first method can be applied by anyone with a dictionary. The second requires knowing the subject, which is why the best translations are usually made by people who did not begin as translators."
  };

  BANK["va5-a3"] = {
    id: "va5-a3", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The “real cost” the author accepts is that:",
    options: [
      "some texts cannot be translated at all without losing the order of the argument",
      "readers will always prefer a literal translation when one is offered to them",
      "a good translation is expensive to commission and slow to produce for a press",
      "the translator’s context enters the text, so the reader does not receive the author unmediated"
    ],
    answer: 3,
    explanation: "Key Concept: The cost is a consequence of the view just established, not an unrelated drawback.\nStep-by-Step Solution: “a translator’s politics, period and purposes are in the text”.\nExam Trap: Option 2 contradicts the passage, which says readers want the author unmediated, not literal prose.",
    passage: "The complaint that a translation is unfaithful often means only that it is not literal, which is the one thing a translation of a difficult text cannot usefully be. A literal rendering preserves the words and loses the order of the argument, because the languages organise the same thought differently. The reader of a literal translation can check the words against a dictionary and will still not know what the author was doing.\n\nWhat is preserved in a good translation is not the sentence but the movement of the sentence: the concession that arrives a clause later than it does in English, the term that has to be repeated because the target language has no pronoun that can carry it. These are decisions, they are arguable, and a translator who makes none has not been neutral. He has reproduced the foreign syntax and called the result fidelity.\n\nThere is a real cost to accepting this. If translation is decision, then a translator’s politics, period and purposes are in the text, and the reader who wants the author unmediated has been offered something else. But that reader was always being offered something else. The choice is between a mediation that is visible and can be discussed and one that hides inside the appearance of literalism.\n\nThe practical consequence is that a translation should be reviewed the way an argument is reviewed: not by checking whether each word has an equivalent, but by asking what the author was doing at each turn, and whether the move survives. The first method can be applied by anyone with a dictionary. The second requires knowing the subject, which is why the best translations are usually made by people who did not begin as translators."
  };

  BANK["va5-a4"] = {
    id: "va5-a4", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "“That reader was always being offered something else” is an argument that:",
    options: [
      "the alternative to visible mediation is hidden mediation, not no mediation",
      "translation should be abandoned where fidelity cannot be guaranteed",
      "readers are not in a position to understand foreign texts without help",
      "readers should trust translators more than they currently do in practice"
    ],
    answer: 0,
    explanation: "Key Concept: The sentence denies that there is a neutral option.\nStep-by-Step Solution: “The choice is between a mediation that is visible and can be discussed and one that hides inside the appearance of literalism.”\nExam Trap: Option 4 draws a practical conclusion the author states later and differently: discussion, not trust.",
    passage: "The complaint that a translation is unfaithful often means only that it is not literal, which is the one thing a translation of a difficult text cannot usefully be. A literal rendering preserves the words and loses the order of the argument, because the languages organise the same thought differently. The reader of a literal translation can check the words against a dictionary and will still not know what the author was doing.\n\nWhat is preserved in a good translation is not the sentence but the movement of the sentence: the concession that arrives a clause later than it does in English, the term that has to be repeated because the target language has no pronoun that can carry it. These are decisions, they are arguable, and a translator who makes none has not been neutral. He has reproduced the foreign syntax and called the result fidelity.\n\nThere is a real cost to accepting this. If translation is decision, then a translator’s politics, period and purposes are in the text, and the reader who wants the author unmediated has been offered something else. But that reader was always being offered something else. The choice is between a mediation that is visible and can be discussed and one that hides inside the appearance of literalism.\n\nThe practical consequence is that a translation should be reviewed the way an argument is reviewed: not by checking whether each word has an equivalent, but by asking what the author was doing at each turn, and whether the move survives. The first method can be applied by anyone with a dictionary. The second requires knowing the subject, which is why the best translations are usually made by people who did not begin as translators."
  };

  BANK["va5-a5"] = {
    id: "va5-a5", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The recommended method of reviewing a translation is to ask:",
    options: [
      "whether every word in the source has an exact equivalent in the target",
      "what the author was doing at each turn and whether the move survives",
      "whether the translator is a native speaker of the target language",
      "how many editions the translation has sold since publication"
    ],
    answer: 1,
    explanation: "Key Concept: The final paragraph contrasts two methods, and endorses the second.\nStep-by-Step Solution: “not by checking whether each word has an equivalent, but by asking what the author was doing at each turn”.\nExam Trap: Option 3 is a credential the author never mentions, and in fact argues against by praising non-translators.",
    passage: "The complaint that a translation is unfaithful often means only that it is not literal, which is the one thing a translation of a difficult text cannot usefully be. A literal rendering preserves the words and loses the order of the argument, because the languages organise the same thought differently. The reader of a literal translation can check the words against a dictionary and will still not know what the author was doing.\n\nWhat is preserved in a good translation is not the sentence but the movement of the sentence: the concession that arrives a clause later than it does in English, the term that has to be repeated because the target language has no pronoun that can carry it. These are decisions, they are arguable, and a translator who makes none has not been neutral. He has reproduced the foreign syntax and called the result fidelity.\n\nThere is a real cost to accepting this. If translation is decision, then a translator’s politics, period and purposes are in the text, and the reader who wants the author unmediated has been offered something else. But that reader was always being offered something else. The choice is between a mediation that is visible and can be discussed and one that hides inside the appearance of literalism.\n\nThe practical consequence is that a translation should be reviewed the way an argument is reviewed: not by checking whether each word has an equivalent, but by asking what the author was doing at each turn, and whether the move survives. The first method can be applied by anyone with a dictionary. The second requires knowing the subject, which is why the best translations are usually made by people who did not begin as translators."
  };

  BANK["va5-a6"] = {
    id: "va5-a6", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The claim that the best translators “did not begin as translators” supports the author’s view that translation requires:",
    options: [
      "knowledge of the subject matter, not only of the languages",
      "a strictly literal method, applied consistently by the translator",
      "the original author’s approval of the finished translation",
      "formal training in linguistics rather than in the subject itself"
    ],
    answer: 0,
    explanation: "Key Concept: The clause explains why the second method is harder.\nStep-by-Step Solution: “The second requires knowing the subject, which is why the best translations are usually made by people who did not begin as translators.”\nExam Trap: Option 3 imports a requirement the passage never raises.",
    passage: "The complaint that a translation is unfaithful often means only that it is not literal, which is the one thing a translation of a difficult text cannot usefully be. A literal rendering preserves the words and loses the order of the argument, because the languages organise the same thought differently. The reader of a literal translation can check the words against a dictionary and will still not know what the author was doing.\n\nWhat is preserved in a good translation is not the sentence but the movement of the sentence: the concession that arrives a clause later than it does in English, the term that has to be repeated because the target language has no pronoun that can carry it. These are decisions, they are arguable, and a translator who makes none has not been neutral. He has reproduced the foreign syntax and called the result fidelity.\n\nThere is a real cost to accepting this. If translation is decision, then a translator’s politics, period and purposes are in the text, and the reader who wants the author unmediated has been offered something else. But that reader was always being offered something else. The choice is between a mediation that is visible and can be discussed and one that hides inside the appearance of literalism.\n\nThe practical consequence is that a translation should be reviewed the way an argument is reviewed: not by checking whether each word has an equivalent, but by asking what the author was doing at each turn, and whether the move survives. The first method can be applied by anyone with a dictionary. The second requires knowing the subject, which is why the best translations are usually made by people who did not begin as translators."
  };

  BANK["va5-b1"] = {
    id: "va5-b1", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author’s central point about reading surveys is that they:",
    options: [
      "ask about a container that is no longer the only one for long texts",
      "have suffered a steady decline in their response rates over time",
      "measure how quickly people read rather than how well they understand",
      "are conducted in a way that invites respondents to answer dishonestly"
    ],
    answer: 0,
    explanation: "Key Concept: The second paragraph names the instrument problem.\nStep-by-Step Solution: “The survey was designed when a book was the only portable container… and it has kept asking about the container.”\nExam Trap: Option 4 converts a design flaw into misconduct, which the passage does not allege.",
    evidence: "it has kept asking about the container",
    passage: "The decline of reading is usually measured by asking people whether they read books, and the answers have been getting worse for fifty years. It is worth asking what the question is measuring, because a culture that reads intensively on screens and reports itself as not reading books is not the same as a culture that has stopped reading.\n\nThe confusion is one of instrument. The survey was designed when a book was the only portable container for a long text, and it has kept asking about the container. A reader who finishes a hundred thousand words of long-form journalism in a year, in instalments delivered to a phone, will answer the question honestly in the negative and be counted as a non-reader.\n\nThis is not an argument that nothing has changed. Something clearly has: the attention given to a single text has shortened, and the practice of reading one book over several weeks, with the memory of where one was in it, is less common than it was. That practice has properties no feed reproduces, chiefly that it requires the reader to hold the structure in mind without assistance.\n\nBut the diagnosis matters for the remedy. If the problem is that people have stopped reading, the remedy is to give them books. If the problem is that long-form reading has become one option among many, and the option that builds a particular kind of memory is losing, the remedy is to protect the practice rather than to distribute the object. The second is harder, and it is the one the evidence supports."
  };

  BANK["va5-b2"] = {
    id: "va5-b2", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The long-form reader who answers “no” to the survey question is described as:",
    options: [
      "dishonest, since he knows that he does in fact read a great deal",
      "counted as a non-reader despite reading a very great deal",
      "unusual, since most long-form readers count themselves as readers",
      "reading only short texts, which is what the survey is designed to detect"
    ],
    answer: 1,
    explanation: "Key Concept: The example is a reductio of the instrument.\nStep-by-Step Solution: “will answer the question honestly in the negative and be counted as a non-reader”.\nExam Trap: Option 1 misreads “honestly”, which the passage asserts. Option 3 assumes most long-form readers answer as readers, which is exactly the assumption the passage is questioning.",
    passage: "The decline of reading is usually measured by asking people whether they read books, and the answers have been getting worse for fifty years. It is worth asking what the question is measuring, because a culture that reads intensively on screens and reports itself as not reading books is not the same as a culture that has stopped reading.\n\nThe confusion is one of instrument. The survey was designed when a book was the only portable container for a long text, and it has kept asking about the container. A reader who finishes a hundred thousand words of long-form journalism in a year, in instalments delivered to a phone, will answer the question honestly in the negative and be counted as a non-reader.\n\nThis is not an argument that nothing has changed. Something clearly has: the attention given to a single text has shortened, and the practice of reading one book over several weeks, with the memory of where one was in it, is less common than it was. That practice has properties no feed reproduces, chiefly that it requires the reader to hold the structure in mind without assistance.\n\nBut the diagnosis matters for the remedy. If the problem is that people have stopped reading, the remedy is to give them books. If the problem is that long-form reading has become one option among many, and the option that builds a particular kind of memory is losing, the remedy is to protect the practice rather than to distribute the object. The second is harder, and it is the one the evidence supports."
  };

  BANK["va5-b3"] = {
    id: "va5-b3", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which of the following does the author accept has genuinely changed?",
    options: [
      "The length of attention given to a single text, and the habit of holding its structure in mind.",
      "The availability of books to readers, which has fallen steadily since the survey began.",
      "The honesty of survey respondents, which has declined over the same fifty years.",
      "The number of words the average person reads in a year, which has fallen sharply."
    ],
    answer: 0,
    explanation: "Key Concept: The third paragraph opens with a concession, and its content is specific.\nStep-by-Step Solution: “the attention given to a single text has shortened, and the practice of reading one book over several weeks… is less common”.\nExam Trap: Option 4 is the claim the author has just shown the surveys cannot support.",
    passage: "The decline of reading is usually measured by asking people whether they read books, and the answers have been getting worse for fifty years. It is worth asking what the question is measuring, because a culture that reads intensively on screens and reports itself as not reading books is not the same as a culture that has stopped reading.\n\nThe confusion is one of instrument. The survey was designed when a book was the only portable container for a long text, and it has kept asking about the container. A reader who finishes a hundred thousand words of long-form journalism in a year, in instalments delivered to a phone, will answer the question honestly in the negative and be counted as a non-reader.\n\nThis is not an argument that nothing has changed. Something clearly has: the attention given to a single text has shortened, and the practice of reading one book over several weeks, with the memory of where one was in it, is less common than it was. That practice has properties no feed reproduces, chiefly that it requires the reader to hold the structure in mind without assistance.\n\nBut the diagnosis matters for the remedy. If the problem is that people have stopped reading, the remedy is to give them books. If the problem is that long-form reading has become one option among many, and the option that builds a particular kind of memory is losing, the remedy is to protect the practice rather than to distribute the object. The second is harder, and it is the one the evidence supports."
  };

  BANK["va5-b4"] = {
    id: "va5-b4", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The distinction between “distributing the object” and “protecting the practice” is used to argue that:",
    options: [
      "reading cannot be taught once the habit of long-form attention has been lost",
      "screens are harmful to the kind of memory that long-form reading builds",
      "books should be made cheaper and more widely available to the public",
      "the remedy depends on which diagnosis is correct, and the evidence supports the second"
    ],
    answer: 3,
    explanation: "Key Concept: The final paragraph ties remedy to diagnosis and states which one is supported.\nStep-by-Step Solution: “If the problem is that people have stopped reading, the remedy is to give them books… The second is harder, and it is the one the evidence supports.”\nExam Trap: Option 2 is never asserted; the passage is careful about screens.",
    passage: "The decline of reading is usually measured by asking people whether they read books, and the answers have been getting worse for fifty years. It is worth asking what the question is measuring, because a culture that reads intensively on screens and reports itself as not reading books is not the same as a culture that has stopped reading.\n\nThe confusion is one of instrument. The survey was designed when a book was the only portable container for a long text, and it has kept asking about the container. A reader who finishes a hundred thousand words of long-form journalism in a year, in instalments delivered to a phone, will answer the question honestly in the negative and be counted as a non-reader.\n\nThis is not an argument that nothing has changed. Something clearly has: the attention given to a single text has shortened, and the practice of reading one book over several weeks, with the memory of where one was in it, is less common than it was. That practice has properties no feed reproduces, chiefly that it requires the reader to hold the structure in mind without assistance.\n\nBut the diagnosis matters for the remedy. If the problem is that people have stopped reading, the remedy is to give them books. If the problem is that long-form reading has become one option among many, and the option that builds a particular kind of memory is losing, the remedy is to protect the practice rather than to distribute the object. The second is harder, and it is the one the evidence supports."
  };

  BANK["va5-b5"] = {
    id: "va5-b5", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The tone of the passage towards the survey evidence is best described as:",
    options: [
      "indifferent to the evidence, since the author does not rely on it",
      "contemptuous of the surveys and of the people who design them",
      "corrective but not dismissive of the evidence itself",
      "enthusiastic about the surveys as a measure of reading"
    ],
    answer: 2,
    explanation: "Key Concept: Tone questions turn on how the author handles the target, not on the target’s existence.\nStep-by-Step Solution: The survey is explained as an outdated instrument (corrective), and the author still uses evidence to reach a conclusion (not dismissive).\nExam Trap: “Contemptuous” is too strong; the author grants that something has changed.",
    passage: "The decline of reading is usually measured by asking people whether they read books, and the answers have been getting worse for fifty years. It is worth asking what the question is measuring, because a culture that reads intensively on screens and reports itself as not reading books is not the same as a culture that has stopped reading.\n\nThe confusion is one of instrument. The survey was designed when a book was the only portable container for a long text, and it has kept asking about the container. A reader who finishes a hundred thousand words of long-form journalism in a year, in instalments delivered to a phone, will answer the question honestly in the negative and be counted as a non-reader.\n\nThis is not an argument that nothing has changed. Something clearly has: the attention given to a single text has shortened, and the practice of reading one book over several weeks, with the memory of where one was in it, is less common than it was. That practice has properties no feed reproduces, chiefly that it requires the reader to hold the structure in mind without assistance.\n\nBut the diagnosis matters for the remedy. If the problem is that people have stopped reading, the remedy is to give them books. If the problem is that long-form reading has become one option among many, and the option that builds a particular kind of memory is losing, the remedy is to protect the practice rather than to distribute the object. The second is harder, and it is the one the evidence supports."
  };

  BANK["va5-b6"] = {
    id: "va5-b6", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which claim would the author be most likely to reject?",
    options: ["Long-form reading builds a kind of memory that feeds do not.", "Surveys can be well designed and still answer the wrong question.", "Reading practices can be measured by more than one instrument.", "Nothing about reading has changed except the technology."],
    answer: 3,
    explanation: "Key Concept: “Most likely to reject” targets a claim that contradicts an explicit concession.\nStep-by-Step Solution: The author concedes that attention spans and the practice of long reading have changed, so option 4 is denied directly.\nExam Trap: Option 2 restates the author’s own view, so it cannot be the rejection.",
    passage: "The decline of reading is usually measured by asking people whether they read books, and the answers have been getting worse for fifty years. It is worth asking what the question is measuring, because a culture that reads intensively on screens and reports itself as not reading books is not the same as a culture that has stopped reading.\n\nThe confusion is one of instrument. The survey was designed when a book was the only portable container for a long text, and it has kept asking about the container. A reader who finishes a hundred thousand words of long-form journalism in a year, in instalments delivered to a phone, will answer the question honestly in the negative and be counted as a non-reader.\n\nThis is not an argument that nothing has changed. Something clearly has: the attention given to a single text has shortened, and the practice of reading one book over several weeks, with the memory of where one was in it, is less common than it was. That practice has properties no feed reproduces, chiefly that it requires the reader to hold the structure in mind without assistance.\n\nBut the diagnosis matters for the remedy. If the problem is that people have stopped reading, the remedy is to give them books. If the problem is that long-form reading has become one option among many, and the option that builds a particular kind of memory is losing, the remedy is to protect the practice rather than to distribute the object. The second is harder, and it is the one the evidence supports."
  };

  BANK["va5-c1"] = {
    id: "va5-c1", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "According to the author, a procedure becomes vulnerable when:",
    options: [
      "it is documented but never archived by the institution",
      "it is written down in more detail than anyone can use",
      "the people who know why it exists have left the institution",
      "it is reviewed too often by people who do not understand it"
    ],
    answer: 2,
    explanation: "Key Concept: The first paragraph sets out the mechanism and its trigger.\nStep-by-Step Solution: “When the last person who remembers the reason retires… the first person to propose changing it has no way to know which parts are load-bearing.”\nExam Trap: Option 4 reverses the argument: reviews are where the danger becomes visible.",
    evidence: "no way to know which parts are load-bearing",
    passage: "An institution’s memory is not stored in its archives but in the people who know why a procedure exists. The archives record what the procedure is. When the last person who remembers the reason retires, the procedure continues, and the first person to propose changing it has no way to know which parts are load-bearing.\n\nThis is why reorganisations are so often followed by the rediscovery of problems that were solved a decade earlier. The solution was never written down, because the people who understood it did not think of it as a solution; they thought of it as how the work is done. Knowledge of that kind is invisible precisely because it is not contested.\n\nThe usual response is to write more down, and it helps less than expected. A manual can record that a step must be performed, not why; and a step whose reason is unknown will be removed by the first efficiency review that finds it redundant. What protects such a step is not documentation but a person who can say, in the meeting, that removing it will break something in six months.\n\nThis suggests that the relevant investment is not in records but in overlap: periods when the person who knows and the person who will need to know are working on the same thing. Overlap is expensive, it looks like duplication to anyone measuring output, and it is the only mechanism that transfers a reason rather than a rule."
  };

  BANK["va5-c2"] = {
    id: "va5-c2", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The reason tacit knowledge is “invisible” is that it is:",
    options: [
      "too complex to be explained to anyone who has not done the work",
      "held only by senior staff who have been in post for many years",
      "kept secret deliberately, since it is the source of the holder’s power",
      "not contested, and so never thought of as knowledge that could be lost"
    ],
    answer: 3,
    explanation: "Key Concept: The explanation is at the end of the second paragraph.\nStep-by-Step Solution: “Knowledge of that kind is invisible precisely because it is not contested.”\nExam Trap: Option 2 is an incidental feature, not the reason offered. Option 1 describes a difficulty of explanation and option 3 a deliberate concealment, neither of which makes knowledge invisible to its holders.",
    passage: "An institution’s memory is not stored in its archives but in the people who know why a procedure exists. The archives record what the procedure is. When the last person who remembers the reason retires, the procedure continues, and the first person to propose changing it has no way to know which parts are load-bearing.\n\nThis is why reorganisations are so often followed by the rediscovery of problems that were solved a decade earlier. The solution was never written down, because the people who understood it did not think of it as a solution; they thought of it as how the work is done. Knowledge of that kind is invisible precisely because it is not contested.\n\nThe usual response is to write more down, and it helps less than expected. A manual can record that a step must be performed, not why; and a step whose reason is unknown will be removed by the first efficiency review that finds it redundant. What protects such a step is not documentation but a person who can say, in the meeting, that removing it will break something in six months.\n\nThis suggests that the relevant investment is not in records but in overlap: periods when the person who knows and the person who will need to know are working on the same thing. Overlap is expensive, it looks like duplication to anyone measuring output, and it is the only mechanism that transfers a reason rather than a rule."
  };

  BANK["va5-c3"] = {
    id: "va5-c3", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Why does writing more down help less than expected?",
    options: [
      "Archives are often lost in the reorganisations that follow a change of leadership.",
      "Manuals are expensive to produce and are rarely read by the staff they address.",
      "A manual records that a step is performed but not why, so a reviewer finds it redundant.",
      "Staff do not follow written procedures when they are working under time pressure."
    ],
    answer: 2,
    explanation: "Key Concept: The third paragraph gives a specific failure mode.\nStep-by-Step Solution: “a step whose reason is unknown will be removed by the first efficiency review that finds it redundant”.\nExam Trap: Option 2 is a general complaint about cost and does not explain the specific weakness.",
    passage: "An institution’s memory is not stored in its archives but in the people who know why a procedure exists. The archives record what the procedure is. When the last person who remembers the reason retires, the procedure continues, and the first person to propose changing it has no way to know which parts are load-bearing.\n\nThis is why reorganisations are so often followed by the rediscovery of problems that were solved a decade earlier. The solution was never written down, because the people who understood it did not think of it as a solution; they thought of it as how the work is done. Knowledge of that kind is invisible precisely because it is not contested.\n\nThe usual response is to write more down, and it helps less than expected. A manual can record that a step must be performed, not why; and a step whose reason is unknown will be removed by the first efficiency review that finds it redundant. What protects such a step is not documentation but a person who can say, in the meeting, that removing it will break something in six months.\n\nThis suggests that the relevant investment is not in records but in overlap: periods when the person who knows and the person who will need to know are working on the same thing. Overlap is expensive, it looks like duplication to anyone measuring output, and it is the only mechanism that transfers a reason rather than a rule."
  };

  BANK["va5-c4"] = {
    id: "va5-c4", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The phrase “in the meeting” is important because it shows that the protection of a step depends on:",
    options: [
      "a document being available in the room at the moment of the decision",
      "a person being present to make the argument when a decision is taken",
      "the meeting being minuted so that the decision can be reviewed later",
      "seniority rather than knowledge, since only seniors are listened to"
    ],
    answer: 1,
    explanation: "Key Concept: The contrast is between a record and a presence.\nStep-by-Step Solution: “What protects such a step is not documentation but a person who can say, in the meeting, that removing it will break something in six months.”\nExam Trap: Option 3 is a documentation remedy in disguise, which the sentence is arguing against.",
    passage: "An institution’s memory is not stored in its archives but in the people who know why a procedure exists. The archives record what the procedure is. When the last person who remembers the reason retires, the procedure continues, and the first person to propose changing it has no way to know which parts are load-bearing.\n\nThis is why reorganisations are so often followed by the rediscovery of problems that were solved a decade earlier. The solution was never written down, because the people who understood it did not think of it as a solution; they thought of it as how the work is done. Knowledge of that kind is invisible precisely because it is not contested.\n\nThe usual response is to write more down, and it helps less than expected. A manual can record that a step must be performed, not why; and a step whose reason is unknown will be removed by the first efficiency review that finds it redundant. What protects such a step is not documentation but a person who can say, in the meeting, that removing it will break something in six months.\n\nThis suggests that the relevant investment is not in records but in overlap: periods when the person who knows and the person who will need to know are working on the same thing. Overlap is expensive, it looks like duplication to anyone measuring output, and it is the only mechanism that transfers a reason rather than a rule."
  };

  BANK["va5-c5"] = {
    id: "va5-c5", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author recommends overlap because it:",
    options: ["transfers a reason rather than a rule", "makes output easier to measure", "reduces the number of procedures", "is cheaper than documentation"],
    answer: 0,
    explanation: "Key Concept: The final sentence names exactly what overlap does.\nStep-by-Step Solution: “it is the only mechanism that transfers a reason rather than a rule”.\nExam Trap: Option 4 is directly contradicted: overlap is called expensive. Option 2 is what overlap conspicuously does not do, since it looks like duplication, and option 4 reverses the cost the passage states.",
    passage: "An institution’s memory is not stored in its archives but in the people who know why a procedure exists. The archives record what the procedure is. When the last person who remembers the reason retires, the procedure continues, and the first person to propose changing it has no way to know which parts are load-bearing.\n\nThis is why reorganisations are so often followed by the rediscovery of problems that were solved a decade earlier. The solution was never written down, because the people who understood it did not think of it as a solution; they thought of it as how the work is done. Knowledge of that kind is invisible precisely because it is not contested.\n\nThe usual response is to write more down, and it helps less than expected. A manual can record that a step must be performed, not why; and a step whose reason is unknown will be removed by the first efficiency review that finds it redundant. What protects such a step is not documentation but a person who can say, in the meeting, that removing it will break something in six months.\n\nThis suggests that the relevant investment is not in records but in overlap: periods when the person who knows and the person who will need to know are working on the same thing. Overlap is expensive, it looks like duplication to anyone measuring output, and it is the only mechanism that transfers a reason rather than a rule."
  };

  BANK["va5-c6"] = {
    id: "va5-c6", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author says overlap “looks like duplication to anyone measuring output” in order to explain:",
    options: [
      "why overlap is popular with the staff who are asked to do it",
      "why it is under-provided even though it is the only means of transfer",
      "why output measures are inaccurate as a guide to institutional health",
      "why institutions reorganise whenever a generation of staff retires"
    ],
    answer: 1,
    explanation: "Key Concept: The clause links a measurement problem to an incentive.\nStep-by-Step Solution: Something necessary that appears as waste to a measurer will be cut, which is why it must be argued for rather than assumed.\nExam Trap: Option 3 broadens the claim: the point is about this practice’s visibility, not about the general accuracy of output measures.",
    evidence: "Overlap is expensive, it looks like duplication to anyone measuring output, and it is the only mechanism that transfers a reason rather than a rule.",
    passage: "An institution’s memory is not stored in its archives but in the people who know why a procedure exists. The archives record what the procedure is. When the last person who remembers the reason retires, the procedure continues, and the first person to propose changing it has no way to know which parts are load-bearing.\n\nThis is why reorganisations are so often followed by the rediscovery of problems that were solved a decade earlier. The solution was never written down, because the people who understood it did not think of it as a solution; they thought of it as how the work is done. Knowledge of that kind is invisible precisely because it is not contested.\n\nThe usual response is to write more down, and it helps less than expected. A manual can record that a step must be performed, not why; and a step whose reason is unknown will be removed by the first efficiency review that finds it redundant. What protects such a step is not documentation but a person who can say, in the meeting, that removing it will break something in six months.\n\nThis suggests that the relevant investment is not in records but in overlap: periods when the person who knows and the person who will need to know are working on the same thing. Overlap is expensive, it looks like duplication to anyone measuring output, and it is the only mechanism that transfers a reason rather than a rule."
  };

  BANK["va5-s01"] = {
    id: "va5-s01",
    topic: "Vocabulary in context",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Its contents were ______: three hundred letters on points of theology, cited by nobody and reprinted nowhere, had kept scholars away for decades.",
    options: [
      "recondite, being intelligible only to a handful of specialists",
      "voluminous, running to three hundred letters and several appendices",
      "illegible, written in a hand that scholars could not decipher",
      "miscatalogued, listed under headings that no longer made sense"
    ],
    answer: 0,
    explanation: "Key Concept: The colon explains the blank — nobody cites the letters and nowhere reprints them, which is a statement about who could understand them.\nStep-by-Step Solution: “Recondite” means understood by very few, and the list of reasons after the colon is a list of reasons nobody reads it.\nExam Trap: “Illegible” is tempting because of the reference to the letters’ hand, but illegibility is a physical obstacle; these letters are unread because they are obscure, not because they cannot be made out."
  };

  BANK["va5-s02"] = {
    id: "va5-s02", topic: "Vocabulary", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the word closest in meaning to PROPITIOUS:",
    options: ["reluctant", "favourable", "prophetic", "proportional"],
    answer: 1,
    explanation: "Key Concept: Propitious means giving a good chance of success, of circumstances or timing.\nStep-by-Step Solution: “Propitious weather for a launch”: favourable.\nExam Trap: “Prophetic” shares a sound and a Roman origin but means foretelling, not favouring. Option 1 is close to the opposite of favourable and option 4 is a false friend formed from the same root.",
  };

  BANK["va5-s03"] = {
    id: "va5-s03", topic: "Vocabulary", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the word most nearly opposite to TACITURN:",
    options: ["talkative", "tactful", "gloomy", "reserved"],
    answer: 0,
    explanation: "Key Concept: A taciturn person says little by disposition.\nStep-by-Step Solution: The antonym is a person who says a great deal: “talkative”.\nExam Trap: “Tactful” is a sound-alike and belongs to a different quality entirely. Option 2 is the sound-alike trap and option 4 is a near-synonym of the word itself, so both fail on the direction of the question.",
  };

  BANK["va5-s04"] = {
    id: "va5-s04", topic: "Vocabulary", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "A UBIQUITOUS practice is one that is:",
    options: ["rarely permitted", "recently introduced", "widely criticised", "found everywhere"],
    answer: 3,
    explanation: "Key Concept: Ubiquity is presence everywhere at once.\nStep-by-Step Solution: “Found everywhere”. Frequency of criticism is unrelated.\nExam Trap: Option 3 confuses being common with being contested, which are independent. Option 1 is the antonym and option 2 narrows the word to a question of time, neither of which touches presence everywhere.",
  };

  BANK["va5-s05"] = {
    id: "va5-s05", topic: "Vocabulary", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "In “the minister’s statement was studiously vague”, STUDIOUSLY suggests:",
    options: [
      "the statement was brief, and said less than it might have",
      "the vagueness was accidental, and was later corrected",
      "the vagueness was deliberate, and the wording was chosen for it",
      "the statement was academic, addressed to specialists only"
    ],
    answer: 2,
    explanation: "Key Concept: Studiously with a negative quality signals deliberate effort.\nStep-by-Step Solution: “Studiously vague” implies evasion maintained with care.\nExam Trap: Option 2 treats the adverb as filler, when it is the whole accusation. Option 1 describes brevity rather than purpose and option 4 misreads the adverb as a marker of register.",
  };

  BANK["va5-s06"] = {
    id: "va5-s06",
    topic: "Vocabulary in context",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the sentence in which SANCTION is used correctly.",
    options: [
      "The minister’s sanction of the room was noted in the minutes as pleasant.",
      "He was sanctioned by the view from the window and said so to the clerk.",
      "They hoped to sanction the delay by complaining about it to the chair.",
      "The committee sanctioned the expenditure, allowing the work to begin."
    ],
    answer: 3,
    explanation: "Key Concept: “Sanction” as a verb means to authorise or approve; as a noun it means an authorisation or a penalty. The correct sentence must use one of those senses with an object that fits.\nStep-by-Step Solution: A committee sanctions expenditure — it authorises money to be spent — so option 4 uses the verb in its ordinary institutional sense.\nExam Trap: Option 3 is the trap for anyone who knows the second noun sense, a penalty: but a penalty is imposed, not hoped for by complaint, and the verb here would still have to mean authorise."
  };

  BANK["va5-s07"] = {
    id: "va5-s07",
    topic: "Vocabulary in context",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The director was ______ to the point of refusing to replace a broken chair: the office ran on second-hand furniture, and she signed every order twice before releasing it.",
    options: [
      "parsimonious — excessively unwilling to spend money",
      "meticulous — attentive to the smallest detail of every transaction",
      "austere — severe in manner and indifferent to comfort",
      "prudent — careful to avoid unnecessary risk in spending"
    ],
    answer: 0,
    explanation: "Key Concept: The blank has to name the trait that explains refusing to replace a broken chair, and the colon supplies the evidence — second-hand furniture, orders checked twice.\nStep-by-Step Solution: “Parsimonious” is excessive unwillingness to spend, which is what refusing a necessary repair demonstrates.\nExam Trap: “Prudent” is the same behaviour described kindly, and it is the strongest distractor — but prudence avoids unnecessary risk, and a broken chair is a necessary cost, not a risk."
  };

  BANK["va5-s08"] = {
    id: "va5-s08",
    topic: "Idioms",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The finance director put the case for delaying the launch, although she had voted against the delay a week earlier; the minutes record that she was ______.",
    options: [
      "playing devil’s advocate, testing a decision she had supported",
      "speaking off the record, and asked for her remarks to be struck out",
      "taking the minutes in a personal capacity, contrary to procedure",
      "abstaining from the vote so that the decision could be revisited"
    ],
    answer: 0,
    explanation: "Key Concept: The idiom has to explain the one fact the sentence stresses — she argued for a position opposite to the one she had voted for.\nStep-by-Step Solution: To play devil’s advocate is to argue a position one does not hold in order to test it, which is exactly what the reversal of her vote shows.\nExam Trap: “Abstaining” sounds like caution and attracts anyone reading only the word “minutes”, but abstention is the absence of an argument, and she made one."
  };

  BANK["va5-s09"] = {
    id: "va5-s09", topic: "Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "In “the plan was still up in the air”, it was:",
    options: ["decided", "undecided", "abandoned", "announced"],
    answer: 1,
    explanation: "Key Concept: The idiom means unresolved.\nStep-by-Step Solution: “Undecided”, not yet settled one way or the other.\nExam Trap: Option 3 goes too far; undecided is not abandoned. Option 1 is the opposite of the key and option 4 confuses a decision still open with one that has been made public.",
  };

  BANK["va5-s10"] = {
    id: "va5-s10", topic: "Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "“To cut to the chase” means to:",
    options: ["end a conversation rudely", "change the subject", "begin a story", "get to the point"],
    answer: 3,
    explanation: "Key Concept: The idiom asks for the main point without preliminaries.\nStep-by-Step Solution: “Get to the point”, from film editing.\nExam Trap: Option 1 reads urgency as rudeness; the idiom is neutral about manners. Option 2 is the opposite of addressing the point and option 3 describes the preliminaries the idiom asks you to skip.",
  };

  BANK["va5-s11"] = {
    id: "va5-s11",
    topic: "Idioms",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The company won the contract, but its bid was so far below cost that the litigation the win invited consumed the profit twice over. The board later called it ______.",
    options: [
      "a moral victory, since the principle had been established at the hearing",
      "a Pyrrhic victory, since the cost of winning exceeded what was won",
      "a hollow victory, since no competitor had bid for the contract at all",
      "a foregone conclusion, since the tender had been decided in advance"
    ],
    answer: 1,
    explanation: "Key Concept: The blank must name a win whose cost is set against its value, which the first sentence establishes in money terms.\nStep-by-Step Solution: A Pyrrhic victory is one that costs the winner so much that it is barely a victory, which is what consuming the profit twice over describes.\nExam Trap: “Hollow victory” is the nearest idiom, and the hardest to reject — but a hollow victory is one with no real benefit because nothing was at stake, not one whose benefits were outweighed by their price."
  };

  BANK["va5-s12"] = {
    id: "va5-s12", topic: "Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "“To know something by heart” means to:",
    options: ["care about it personally", "have learned it recently", "understand it deeply", "have memorised it exactly"],
    answer: 3,
    explanation: "Key Concept: The idiom is about memorisation, not comprehension.\nStep-by-Step Solution: A poem known by heart can be recited whether or not it is understood, which is the distinction the idiom preserves.\nExam Trap: Option 3 is the tempting upgrade: understanding is not what the phrase claims.",
  };

  BANK["va5-s13"] = {
    id: "va5-s13", topic: "Phrasal Verbs", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The historian ___ the myth that the treaty was signed in the palace.",
    options: ["disposed to", "dispensed of", "disposed of", "dispensed with"],
    answer: 2,
    explanation: "Key Concept: Dispose of means to get rid of, and of an argument, to refute it.\nStep-by-Step Solution: The historian removed the myth by showing where the signing happened, so “disposed of”.\nExam Trap: “Dispensed with” means did without, which would mean the historian avoided the myth rather than refuted it.",
  };

  BANK["va5-s14"] = {
    id: "va5-s14", topic: "Phrasal Verbs", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The committee was asked to ___ the proposal before the deadline.",
    options: ["look down on", "look into", "look up to", "look out for"],
    answer: 1,
    explanation: "Key Concept: Look into means to investigate.\nStep-by-Step Solution: A proposal awaiting examination is “looked into”.\nExam Trap: “Look out for” means watch for something not yet present, which does not fit a proposal already received. Option 1 means to regard with contempt and option 3 means to respect, neither of which fits a proposal awaiting examination.",
  };

  BANK["va5-s15"] = {
    id: "va5-s15",
    topic: "Phrasal Verbs",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The report’s conclusion ______: it holds only if the data are complete, and the data are not complete.",
    options: [
      "stands or falls with the completeness of the data",
      "stands in for a fuller analysis that was never published",
      "stands for a position the committee has since abandoned",
      "stands by the assumptions it set out at the beginning"
    ],
    answer: 0,
    explanation: "Key Concept: The colon gives the logical relation — the conclusion is conditional on the data — so the blank must express dependence, not substitution or endorsement.\nStep-by-Step Solution: To stand or fall with something is to depend entirely on it, which is what the conditional clause states.\nExam Trap: “Stands by” is the tempting choice for anyone matching the verb rather than the relation: to stand by an assumption is to keep asserting it, which is not what a conditional conclusion does."
  };

  BANK["va5-s16"] = {
    id: "va5-s16", topic: "Phrasal Verbs", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "They had to ___ the meeting because the chair was ill.",
    options: ["put through", "put off", "put on", "put up"],
    answer: 1,
    explanation: "Key Concept: Put off means to postpone.\nStep-by-Step Solution: Illness and “had to” together imply deferral, so “put off”.\nExam Trap: “Put through” means connected by telephone, which would require a caller. Option 1 means connected and option 3 means applied, so neither describes a date that has been deferred.",
  };

  BANK["va5-s17"] = {
    id: "va5-s17", topic: "Grammar", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the correct sentence.",
    options: ["The report, which was published in March, and which ran to forty pages, was widely read.", "The report which was published in March and ran to forty pages was widely read.", "The report, published in March, running to forty pages, widely read.", "The report was published in March and forty pages widely read."],
    answer: 0,
    explanation: "Key Concept: Parallel relative clauses must be parallel in form; option 0 keeps “which… and which…”.\nStep-by-Step Solution: Option 1 drops the second “which” and so mismatches a clause with a bare verb phrase.\nExam Trap: Option 1 is perfectly comprehensible, and examiners test form rather than comprehensibility.",
  };

  BANK["va5-s18"] = {
    id: "va5-s18", topic: "Grammar", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Fill in: So difficult ___ the passage that half the candidates left it blank.",
    options: ["has been", "were", "was", "it was"],
    answer: 2,
    explanation: "Key Concept: “So + adjective” at the head of a clause requires inversion of the verb and subject.\nStep-by-Step Solution: “So difficult was the passage that…”.\nExam Trap: Option 4 is the uninverted order, which cannot follow “so difficult” in this construction. Option 1 is a perfect tense and option 2 a plural verb, and the subject is singular, which leaves only the correct form.",
  };

  BANK["va5-s19"] = {
    id: "va5-s19", topic: "Grammar", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Identify the error: “Having been told the results, the decision to postpone the announcement seemed wise to us.”",
    options: [
      "“seemed wise to us” should read “seemed to us wise” in that clause",
      "There is no error of grammar in the sentence as it stands",
      "“Having been told the results” should read “Having told the results”",
      "“the decision to postpone” cannot be the subject of a participle it did not perform"
    ],
    answer: 3,
    explanation: "Key Concept: The participial phrase must attach to the subject of the main clause, which here is “the decision”.\nStep-by-Step Solution: Decisions cannot be told results; the sentence needs “we thought the decision wise”.\nExam Trap: The rest of the sentence is flawless, which draws attention away from the subject of the main clause.",
  };

  BANK["va5-s20"] = {
    id: "va5-s20", topic: "Grammar", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the sentence with correct use of the unreal past.",
    options: ["If I were Prime Minister, I would abolish the tax.", "If I would be Prime Minister, I abolished the tax.", "If I am Prime Minister, I would abolish the tax.", "If I was Prime Minister, I would abolish the tax."],
    answer: 0,
    explanation: "Key Concept: Hypothetical present conditions take “were” in formal usage.\nStep-by-Step Solution: “If I were… I would…”.\nExam Trap: Option 4 is common in informal speech and is still not the form this question tests. Option 2 confuses the conditional with the future and option 3 mixes the tenses across the two clauses.",
  };

  BANK["va5-s21"] = {
    id: "va5-s21", topic: "Critical Reasoning", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "A firm finds that employees who attend its optional training sessions are promoted more often. It concludes that the training causes promotion. Which assumption is required for the conclusion to hold?",
    options: [
      "All employees in the firm want promotion and are eligible to apply for it.",
      "Those who attend are not already more likely to be promoted for other reasons.",
      "The training is well designed and taught by experienced managers.",
      "Promotion decisions are made by managers who know who attended."
    ],
    answer: 1,
    explanation: "Key Concept: A causal conclusion from a voluntary programme requires that selection not explain the correlation.\nStep-by-Step Solution: If ambitious or well-connected staff both attend and get promoted, the training is incidental.\nExam Trap: Option 3 is about quality and cannot be assessed from the evidence; the argument fails earlier than that.",
  };

  BANK["va5-s22"] = {
    id: "va5-s22", topic: "Critical Reasoning", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The argument: “Our journal rejects ninety per cent of submissions, therefore its standards are high.” The reasoning is weak because:",
    options: [
      "a high rejection rate may reflect the volume of submissions rather than the standard",
      "rejection rates are not usually published by journals of this kind",
      "editorial standards cannot be measured by any numerical means at all",
      "most journals in the field reject more submissions than they accept"
    ],
    answer: 0,
    explanation: "Key Concept: A ratio has two terms, and the argument fixes on one.\nStep-by-Step Solution: A journal attracting thousands of weak submissions rejects most of them with modest standards; the rate alone says nothing about the threshold.\nExam Trap: Option 4 is a true generalisation that gives no reason to doubt this instance.",
  };

  BANK["va5-j1"] = {
    id: "va5-j1", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as six letters, for example A B C D E F.\n\nA. This is the difficulty with the ordinary use of “art”, which is applied to a novel, a shampoo advertisement and a child’s drawing alike.\nB. What settles it is an argument about what the category is for, which is a question the dictionary was never asked.\nC. A definition that fits every case is usually a definition that has stopped distinguishing anything.\nD. Appealing to usage, in such an argument, is a way of changing the subject without appearing to.\nE. The word is not therefore meaningless, but its meaning has to be recovered from the way it is used, not from what it is applied to.\nF. A critic who says a film is not art is making a claim about a category, and the ordinary use of the word will not settle it.",
    answerText: "CAEFBD",
    traps: ["CAEFDB", "EACFBD", "CAFEBD"],
    explanation: "Key Concept: An argument about a category moves from the ordinary use of a word, to what that use cannot do, to what would settle the question.\nStep-by-Step Solution: C states the general trouble, that a definition fitting every case has stopped distinguishing anything. A applies it to “art”, which covers a novel, a shampoo advertisement and a child’s drawing alike, and E blocks the wrong conclusion, that the word is therefore meaningless, in favour of recovering its meaning from use. F puts the case that matters, a critic denying that a film is art, and B says what would settle it: an argument about what the category is for. D closes by diagnosing the appeal to usage as a change of subject. Order: C-A-E-F-B-D.\nWhy not C-A-E-F-D-B? That closes on D, the diagnosis of the appeal to usage, before B has said what would settle the question instead, so the paragraph ends on what will not work without saying what will.",
  };

  BANK["va5-j2"] = {
    id: "va5-j2", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as six letters, for example A B C D E F.\n\nA. The idea that a dictionary should record the language as it is spoken came later, and it was contested.\nB. What replaced it was a division of labour: dictionaries record, and the judgement is left to the reader.\nC. The objection has never been fully answered, and it has been quietly abandoned rather than resolved.\nD. Johnson’s dictionary was commissioned by booksellers, and its purpose was commercial: readers needed to understand the books they were buying.\nE. The first dictionaries were not attempts to fix a language but to explain words that readers were likely to find difficult.\nF. Critics objected that recording usage without judging it would license error.",
    answerText: "EDAFCB",
    traps: ["ADEFCB", "EDFACB", "EADFCB"],
    explanation: "Key Concept: A short history of an idea must put each purpose before the purpose that replaced it, and a “later” claim must have something to be later than.\nStep-by-Step Solution: E states the first purpose of a dictionary, explaining words readers would find difficult, and D gives the case: Johnson’s, commissioned by booksellers for a commercial reason. A then marks the later idea, that a dictionary should record the language as it is spoken, which is only later once the earlier purpose is on the page. F gives the objection to recording without judging, C records that the objection was abandoned rather than answered, and B ends with the division of labour. Order: E-D-A-F-C-B.\nWhy not A-D-E-F-C-B? That announces the later idea first, so “came later” has nothing to be later than, and it separates Johnson from the commercial purpose that explains him.",
  };

  BANK["va5-j3"] = {
    id: "va5-j3", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as six letters, for example A B C D E F.\n\nA. This is a poor trade in the accounting of a museum and a good one in the accounting of a collection.\nB. The difference is between counting what is held and counting what can be borrowed.\nC. A museum that returns an object to its country of origin loses an exhibit and gains a relationship.\nD. The second count is larger, less certain and much harder to put in an annual report.\nE. This is why restitution is resisted by institutions that are not, in any ordinary sense, acting in bad faith.\nF. They are measuring the thing the report measures, and the report was designed before restitution was a question.",
    answerText: "CABDEF",
    traps: ["CAEDBF", "FABDEC", "CBADEF"],
    explanation: "Key Concept: The distinction at the centre of a paragraph must be named after both of its terms have been shown.\nStep-by-Step Solution: C sets out the exchange a restitution makes, an exhibit lost and a relationship gained, and A weighs it: a poor trade in the museum’s accounting and a good one in the collection’s. B names the difference the two accounting systems come down to, counting what is held against counting what can be borrowed, and D observes that the second count is larger, less certain and harder to report. E explains why institutions resist, and F shows them measuring what the report was designed to measure. Order: C-A-B-D-E-F.\nWhy not C-A-E-D-B-F? That explains institutional resistance (E, “This is why”) before B has named the distinction and D has developed the second count that the resistance is a response to.",
  };

  BANK["va5-j4"] = {
    id: "va5-j4", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as six letters, for example A B C D E F.\n\nA. The disguise works because content is easy to argue about and time is not.\nB. Nobody proposes this, and everybody votes for it.\nC. Most arguments about school curricula are arguments about time, disguised as arguments about content.\nD. The result is that each subject is taught more thinly than its syllabus claims.\nE. A subject is added and nothing is removed, so the hours available to every existing subject quietly fall.\nF. Making the cost visible, by requiring a subject to be removed whenever one is added, would improve the argument and make it much harder to win.",
    answerText: "CEBDAF",
    traps: ["CDBEAF", "CEDBAF", "CEFDAB"],
    explanation: "Key Concept: A disguised argument is exposed by naming the mechanism before its result, and the disguise is explained before the remedy.\nStep-by-Step Solution: C makes the claim, that curriculum arguments are arguments about time disguised as arguments about content. E gives the mechanism: a subject is added and nothing removed, so the hours available to every existing subject quietly fall. D states the result, each subject taught more thinly than its syllabus claims, B puts it sharply, that nobody proposes this and everybody votes for it, and A explains why the disguise holds, content being easy to argue about and time not. F prescribes making the cost visible. Order: C-E-B-D-A-F.\nWhy not C-E-D-B-A-F? That gives the consequence (D, subjects taught more thinly) before B has put the paradox, so “The result” is asserted of a trade the reader has not yet been told nobody proposes.",
  };

  BANK["va5-j5"] = {
    id: "va5-j5", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as six letters, for example A B C D E F.\n\nA. The remedy is institutional rather than individual, since no single researcher is rewarded for doing it.\nB. A field that never reports a failure is either very lucky or not trying.\nC. Replication is unattractive work: it is slow, it is rarely cited, and it cannot produce a novel finding.\nD. Journals that publish replications, and funders that pay for them, are doing more for a field than any number of new outlets.\nE. The most reliable sign that a field is mature is not the number of its journals but the number of its failed replications.\nF. This is why it is under-supplied, and why its absence is not evidence of rigour.",
    answerText: "EBCFAD",
    traps: ["DBCFAE", "EBCFDA", "EACFBD"],
    explanation: "Key Concept: A claim about what a field should do needs its supporting fact, its explanation, and then its prescription.\nStep-by-Step Solution: E states the claim, that failed replications rather than journal count mark a mature field, and B offers the supporting observation, that a field which never reports a failure is lucky or not trying. C explains why replication is under-supplied, D draws the conclusion that its absence is not evidence of rigour, and A announces that the remedy is institutional rather than individual. D names the institutions that would supply it. Order: E-B-C-F-A-D.\nWhy not E-B-C-F-D-A? That names the journals and funders (D) before A has announced that the remedy is institutional, so the answer arrives before the question and the paragraph ends on an example instead of on a conclusion.",
  };

  BANK["va6-a1"] = {
    id: "va6-a1", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author says the difference between a poll and a market is “not accuracy… but information” because:",
    options: [
      "polls cannot be repeated on the same population at all",
      "polls are in every case the less accurate of the two instruments",
      "they aggregate different kinds of thing, one of which costs the respondent something",
      "markets of this kind are banned outright in several of the countries that rely on them"
    ],
    answer: 2,
    explanation: "Key Concept: The second half of the first paragraph defines the distinction.\nStep-by-Step Solution: “the market price aggregates convictions that people have paid to hold, and the poll aggregates answers that cost nothing to give”.\nExam Trap: Option 2 is the comparison the author explicitly sets aside.",
    evidence: "aggregates answers that cost nothing to give",
    passage: "A prediction market and an opinion poll can produce the same number and mean entirely different things. A poll reports what people say when asked; a market reports what people do when they have something at stake. The difference is not accuracy, which can be compared, but information, which cannot: the market price aggregates convictions that people have paid to hold, and the poll aggregates answers that cost nothing to give.\n\nThis distinction is usually deployed to defend markets, and it cuts both ways. A price is informative only about what is tradeable. The market on an election outcome reflects people’s willingness to bet on a candidate, which is closely related to their expectation and only loosely related to their reasons. If a large number of participants are betting on the same outcome for unrelated reasons, the price is high and says nothing about why.\n\nThe poll has the opposite weakness: it can ask why, and the answers are cheap and therefore unreliable, since a person asked to justify a view will produce a justification whether or not they had one. Neither instrument is better; they answer different questions, and the common practice of treating the cheaper one as the more scientific is an artefact of arithmetic rather than of evidence.\n\nWhat follows for the reader is modest and useful. When a market price is reported, ask what was tradeable. When a poll is reported, ask what the question allowed. The number in each case is the least interesting thing about it."
  };

  BANK["va6-a2"] = {
    id: "va6-a2", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The point that a price “is informative only about what is tradeable” is directed against:",
    options: [
      "the proposal to regulate prediction markets more tightly",
      "the statistical methods by which samples are drawn",
      "the use of opinion polls to forecast election outcomes",
      "the defence of markets as superior information aggregators"
    ],
    answer: 3,
    explanation: "Key Concept: The paragraph says the distinction “is usually deployed to defend markets” and then limits it.\nStep-by-Step Solution: The limit is on what a price can report, which undercuts the general claim that markets know better.\nExam Trap: Option 1 is a policy question the passage does not raise.",
    passage: "A prediction market and an opinion poll can produce the same number and mean entirely different things. A poll reports what people say when asked; a market reports what people do when they have something at stake. The difference is not accuracy, which can be compared, but information, which cannot: the market price aggregates convictions that people have paid to hold, and the poll aggregates answers that cost nothing to give.\n\nThis distinction is usually deployed to defend markets, and it cuts both ways. A price is informative only about what is tradeable. The market on an election outcome reflects people’s willingness to bet on a candidate, which is closely related to their expectation and only loosely related to their reasons. If a large number of participants are betting on the same outcome for unrelated reasons, the price is high and says nothing about why.\n\nThe poll has the opposite weakness: it can ask why, and the answers are cheap and therefore unreliable, since a person asked to justify a view will produce a justification whether or not they had one. Neither instrument is better; they answer different questions, and the common practice of treating the cheaper one as the more scientific is an artefact of arithmetic rather than of evidence.\n\nWhat follows for the reader is modest and useful. When a market price is reported, ask what was tradeable. When a poll is reported, ask what the question allowed. The number in each case is the least interesting thing about it."
  };

  BANK["va6-a3"] = {
    id: "va6-a3", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Why is a high price uninformative when many participants bet for unrelated reasons?",
    options: [
      "because a poll on the same question would return a different number",
      "because a small number of participants can move the price deliberately",
      "because the price reflects the volume of expectation but not the reasons behind it",
      "because people betting on an outcome are rarely able to explain it"
    ],
    answer: 2,
    explanation: "Key Concept: The example isolates aggregation from explanation.\nStep-by-Step Solution: “the price is high and says nothing about why”.\nExam Trap: Option 2 adds a cause the passage does not mention. Option 1 makes the poll the explanation of the market price, and option 4 adds a limit on participants that the passage never states.",
    passage: "A prediction market and an opinion poll can produce the same number and mean entirely different things. A poll reports what people say when asked; a market reports what people do when they have something at stake. The difference is not accuracy, which can be compared, but information, which cannot: the market price aggregates convictions that people have paid to hold, and the poll aggregates answers that cost nothing to give.\n\nThis distinction is usually deployed to defend markets, and it cuts both ways. A price is informative only about what is tradeable. The market on an election outcome reflects people’s willingness to bet on a candidate, which is closely related to their expectation and only loosely related to their reasons. If a large number of participants are betting on the same outcome for unrelated reasons, the price is high and says nothing about why.\n\nThe poll has the opposite weakness: it can ask why, and the answers are cheap and therefore unreliable, since a person asked to justify a view will produce a justification whether or not they had one. Neither instrument is better; they answer different questions, and the common practice of treating the cheaper one as the more scientific is an artefact of arithmetic rather than of evidence.\n\nWhat follows for the reader is modest and useful. When a market price is reported, ask what was tradeable. When a poll is reported, ask what the question allowed. The number in each case is the least interesting thing about it."
  };

  BANK["va6-a4"] = {
    id: "va6-a4", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The weakness the author finds in polls is that:",
    options: [
      "they draw samples too small to speak for the wider public",
      "they can ask for reasons, but the reasons are cheap and therefore unreliable",
      "they depend on respondents who may simply refuse to answer",
      "they are conducted by telephone, which excludes some voters"
    ],
    answer: 1,
    explanation: "Key Concept: Note the structure: the poll’s strength and weakness are the same feature.\nStep-by-Step Solution: “it can ask why, and the answers are cheap and therefore unreliable, since a person asked to justify a view will produce a justification whether or not they had one”.\nExam Trap: Option 1 is a familiar survey objection that the passage does not make.",
    passage: "A prediction market and an opinion poll can produce the same number and mean entirely different things. A poll reports what people say when asked; a market reports what people do when they have something at stake. The difference is not accuracy, which can be compared, but information, which cannot: the market price aggregates convictions that people have paid to hold, and the poll aggregates answers that cost nothing to give.\n\nThis distinction is usually deployed to defend markets, and it cuts both ways. A price is informative only about what is tradeable. The market on an election outcome reflects people’s willingness to bet on a candidate, which is closely related to their expectation and only loosely related to their reasons. If a large number of participants are betting on the same outcome for unrelated reasons, the price is high and says nothing about why.\n\nThe poll has the opposite weakness: it can ask why, and the answers are cheap and therefore unreliable, since a person asked to justify a view will produce a justification whether or not they had one. Neither instrument is better; they answer different questions, and the common practice of treating the cheaper one as the more scientific is an artefact of arithmetic rather than of evidence.\n\nWhat follows for the reader is modest and useful. When a market price is reported, ask what was tradeable. When a poll is reported, ask what the question allowed. The number in each case is the least interesting thing about it."
  };

  BANK["va6-a5"] = {
    id: "va6-a5", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "“Treating the cheaper one as the more scientific” is described as an artefact of arithmetic because:",
    options: [
      "a precise figure is mistaken for stronger evidence",
      "a larger number of participants is mistaken for a better sample",
      "a rising price is mistaken for a rising probability",
      "a familiar instrument is mistaken for an accurate one"
    ],
    answer: 0,
    explanation: "Key Concept: The phrase criticises a confusion between precision and warrant.\nStep-by-Step Solution: A price has more decimal places and no more claim to represent reasons; the arithmetic of the instrument is mistaken for the strength of the evidence.\nExam Trap: Option 4 takes “cheaper” literally, when it refers to the cost of obtaining the data.",
    passage: "A prediction market and an opinion poll can produce the same number and mean entirely different things. A poll reports what people say when asked; a market reports what people do when they have something at stake. The difference is not accuracy, which can be compared, but information, which cannot: the market price aggregates convictions that people have paid to hold, and the poll aggregates answers that cost nothing to give.\n\nThis distinction is usually deployed to defend markets, and it cuts both ways. A price is informative only about what is tradeable. The market on an election outcome reflects people’s willingness to bet on a candidate, which is closely related to their expectation and only loosely related to their reasons. If a large number of participants are betting on the same outcome for unrelated reasons, the price is high and says nothing about why.\n\nThe poll has the opposite weakness: it can ask why, and the answers are cheap and therefore unreliable, since a person asked to justify a view will produce a justification whether or not they had one. Neither instrument is better; they answer different questions, and the common practice of treating the cheaper one as the more scientific is an artefact of arithmetic rather than of evidence.\n\nWhat follows for the reader is modest and useful. When a market price is reported, ask what was tradeable. When a poll is reported, ask what the question allowed. The number in each case is the least interesting thing about it."
  };

  BANK["va6-a6"] = {
    id: "va6-a6", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The advice in the final paragraph is best summarised as:",
    options: [
      "trust neither instrument, since both are compromised by their own design",
      "interrogate what each instrument could possibly represent before reading its number",
      "prefer markets wherever the stakes are high enough to make betting informative",
      "use both and average them, so that each corrects the weakness of the other"
    ],
    answer: 1,
    explanation: "Key Concept: The two questions are given as the reader’s task, and the number is subordinated to them.\nStep-by-Step Solution: “ask what was tradeable… ask what the question allowed. The number in each case is the least interesting thing about it.”\nExam Trap: Option 4 is a plausible-sounding synthesis that the passage never proposes.",
    passage: "A prediction market and an opinion poll can produce the same number and mean entirely different things. A poll reports what people say when asked; a market reports what people do when they have something at stake. The difference is not accuracy, which can be compared, but information, which cannot: the market price aggregates convictions that people have paid to hold, and the poll aggregates answers that cost nothing to give.\n\nThis distinction is usually deployed to defend markets, and it cuts both ways. A price is informative only about what is tradeable. The market on an election outcome reflects people’s willingness to bet on a candidate, which is closely related to their expectation and only loosely related to their reasons. If a large number of participants are betting on the same outcome for unrelated reasons, the price is high and says nothing about why.\n\nThe poll has the opposite weakness: it can ask why, and the answers are cheap and therefore unreliable, since a person asked to justify a view will produce a justification whether or not they had one. Neither instrument is better; they answer different questions, and the common practice of treating the cheaper one as the more scientific is an artefact of arithmetic rather than of evidence.\n\nWhat follows for the reader is modest and useful. When a market price is reported, ask what was tradeable. When a poll is reported, ask what the question allowed. The number in each case is the least interesting thing about it."
  };

  BANK["va6-b1"] = {
    id: "va6-b1", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author’s first objection to the word “artificial” is that:",
    options: [
      "it is too technical a term to be used in public argument",
      "its literal sense would condemn things nobody means to condemn",
      "it is used mainly by advertisers rather than by scientists",
      "it has no settled dictionary definition to appeal to"
    ],
    answer: 1,
    explanation: "Key Concept: The first paragraph tests the word against its own definition.\nStep-by-Step Solution: “bread, anaesthesia and the English language together, and nobody who uses the word as a warning means to warn against all three”.\nExam Trap: Option 3 attributes a motive that the passage locates in rhetoric rather than in any group.",
    evidence: "and nobody who uses the word as a warning means to warn against all three",
    passage: "The word “artificial” does a great deal of unearned work in arguments about food, intelligence and medicine. Its literal meaning is made by human beings, which would classify bread, anaesthesia and the English language together, and nobody who uses the word as a warning means to warn against all three.\n\nWhat the warning usually means is that the thing in question differs from some baseline in a way that matters. That is a claim about the difference, and it has to be made rather than assumed. A laboratory-grown sweetener and a honeybee’s honey are both produced by a process; the question is whether the process introduces a difference that is worth caring about, which requires knowing which differences matter to health.\n\nThe rhetorical power of the word comes from its second, unstated move: from made by humans to therefore worse. Nothing licenses that step. Anaesthesia is artificial and better than the alternative; a splint is artificial and better than an unset bone. The step survives because the examples that would refute it are not the ones that come to mind when the word is used.\n\nThe remedy is to refuse the word and ask for the difference. If a food additive is harmful, say which effect and at what dose. If a technology is dehumanising, say which human practice it displaces. The request is not a demand for proof, which would be unreasonable; it is a demand for a claim that could be examined, and the word “artificial” exists partly to spare the speaker from making one."
  };

  BANK["va6-b2"] = {
    id: "va6-b2", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The comparison of a sweetener with honey is used to show that:",
    options: [
      "both are produced by a process, so “made by humans” does not separate them usefully",
      "honey is itself artificial, once the word is applied consistently",
      "sweeteners should be avoided in favour of honey wherever possible",
      "natural foods are always healthier than manufactured equivalents"
    ],
    answer: 0,
    explanation: "Key Concept: The example removes the feature the word relies on.\nStep-by-Step Solution: “both produced by a process; the question is whether the process introduces a difference that is worth caring about”.\nExam Trap: Option 4 is the conclusion the passage is arguing cannot be reached from this distinction.",
    passage: "The word “artificial” does a great deal of unearned work in arguments about food, intelligence and medicine. Its literal meaning is made by human beings, which would classify bread, anaesthesia and the English language together, and nobody who uses the word as a warning means to warn against all three.\n\nWhat the warning usually means is that the thing in question differs from some baseline in a way that matters. That is a claim about the difference, and it has to be made rather than assumed. A laboratory-grown sweetener and a honeybee’s honey are both produced by a process; the question is whether the process introduces a difference that is worth caring about, which requires knowing which differences matter to health.\n\nThe rhetorical power of the word comes from its second, unstated move: from made by humans to therefore worse. Nothing licenses that step. Anaesthesia is artificial and better than the alternative; a splint is artificial and better than an unset bone. The step survives because the examples that would refute it are not the ones that come to mind when the word is used.\n\nThe remedy is to refuse the word and ask for the difference. If a food additive is harmful, say which effect and at what dose. If a technology is dehumanising, say which human practice it displaces. The request is not a demand for proof, which would be unreasonable; it is a demand for a claim that could be examined, and the word “artificial” exists partly to spare the speaker from making one."
  };

  BANK["va6-b3"] = {
    id: "va6-b3", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The “second, unstated move” is the step from:",
    options: [
      "from natural evidence to healthy",
      "from made by humans to therefore worse",
      "from artificial to recent fashion",
      "from food to medicine and drugs"
    ],
    answer: 1,
    explanation: "Key Concept: The phrase names a logical slide, quoted by the author.\nStep-by-Step Solution: “from made by humans to therefore worse. Nothing licenses that step.”\nExam Trap: Option 1 reverses the direction of the argument being criticised. Option 2 reverses the direction from worse to better and option 4 substitutes a different domain, food, for the argument about what is made.",
    passage: "The word “artificial” does a great deal of unearned work in arguments about food, intelligence and medicine. Its literal meaning is made by human beings, which would classify bread, anaesthesia and the English language together, and nobody who uses the word as a warning means to warn against all three.\n\nWhat the warning usually means is that the thing in question differs from some baseline in a way that matters. That is a claim about the difference, and it has to be made rather than assumed. A laboratory-grown sweetener and a honeybee’s honey are both produced by a process; the question is whether the process introduces a difference that is worth caring about, which requires knowing which differences matter to health.\n\nThe rhetorical power of the word comes from its second, unstated move: from made by humans to therefore worse. Nothing licenses that step. Anaesthesia is artificial and better than the alternative; a splint is artificial and better than an unset bone. The step survives because the examples that would refute it are not the ones that come to mind when the word is used.\n\nThe remedy is to refuse the word and ask for the difference. If a food additive is harmful, say which effect and at what dose. If a technology is dehumanising, say which human practice it displaces. The request is not a demand for proof, which would be unreasonable; it is a demand for a claim that could be examined, and the word “artificial” exists partly to spare the speaker from making one."
  };

  BANK["va6-b4"] = {
    id: "va6-b4", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The examples of anaesthesia and a splint are effective because they:",
    options: [
      "are familiar and indisputable cases where the artificial is better",
      "show that nature, left to itself, is actively harmful to people",
      "are recent inventions, and so carry the authority of modern science",
      "come from medicine, which settles the question of what counts as better"
    ],
    answer: 2,
    explanation: "Key Concept: The examples are chosen to be undeniable, not to appeal to expertise.\nStep-by-Step Solution: Both are made by humans and obviously preferable to the alternative, which refutes the inference directly.\nExam Trap: Option 1 generalises from two cases to nature as a whole, which the passage does not do.",
    passage: "The word “artificial” does a great deal of unearned work in arguments about food, intelligence and medicine. Its literal meaning is made by human beings, which would classify bread, anaesthesia and the English language together, and nobody who uses the word as a warning means to warn against all three.\n\nWhat the warning usually means is that the thing in question differs from some baseline in a way that matters. That is a claim about the difference, and it has to be made rather than assumed. A laboratory-grown sweetener and a honeybee’s honey are both produced by a process; the question is whether the process introduces a difference that is worth caring about, which requires knowing which differences matter to health.\n\nThe rhetorical power of the word comes from its second, unstated move: from made by humans to therefore worse. Nothing licenses that step. Anaesthesia is artificial and better than the alternative; a splint is artificial and better than an unset bone. The step survives because the examples that would refute it are not the ones that come to mind when the word is used.\n\nThe remedy is to refuse the word and ask for the difference. If a food additive is harmful, say which effect and at what dose. If a technology is dehumanising, say which human practice it displaces. The request is not a demand for proof, which would be unreasonable; it is a demand for a claim that could be examined, and the word “artificial” exists partly to spare the speaker from making one."
  };

  BANK["va6-b5"] = {
    id: "va6-b5", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author says the request for a specific difference “is not a demand for proof” in order to:",
    options: [
      "concede that his own argument cannot be tested against evidence",
      "criticise scientists for demanding more certainty than is available",
      "weaken the standard of evidence he is applying to the word",
      "distinguish asking for an examinable claim from asking for certainty"
    ],
    answer: 3,
    explanation: "Key Concept: Qualifications of this kind usually pre-empt an over-reading of the demand.\nStep-by-Step Solution: The next sentence defines what is being asked for: “a claim that could be examined”.\nExam Trap: Option 3 mistakes a clarification of the standard for a lowering of it.",
    passage: "The word “artificial” does a great deal of unearned work in arguments about food, intelligence and medicine. Its literal meaning is made by human beings, which would classify bread, anaesthesia and the English language together, and nobody who uses the word as a warning means to warn against all three.\n\nWhat the warning usually means is that the thing in question differs from some baseline in a way that matters. That is a claim about the difference, and it has to be made rather than assumed. A laboratory-grown sweetener and a honeybee’s honey are both produced by a process; the question is whether the process introduces a difference that is worth caring about, which requires knowing which differences matter to health.\n\nThe rhetorical power of the word comes from its second, unstated move: from made by humans to therefore worse. Nothing licenses that step. Anaesthesia is artificial and better than the alternative; a splint is artificial and better than an unset bone. The step survives because the examples that would refute it are not the ones that come to mind when the word is used.\n\nThe remedy is to refuse the word and ask for the difference. If a food additive is harmful, say which effect and at what dose. If a technology is dehumanising, say which human practice it displaces. The request is not a demand for proof, which would be unreasonable; it is a demand for a claim that could be examined, and the word “artificial” exists partly to spare the speaker from making one."
  };

  BANK["va6-b6"] = {
    id: "va6-b6", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The phrase “exists partly to spare the speaker from making one” suggests that the word functions as:",
    options: [
      "a term recently coined to fill a gap in the vocabulary",
      "a technical term with a fixed meaning in a specialist field",
      "a way of appearing to argue while avoiding a claim",
      "a legal category that decides which products may be sold"
    ],
    answer: 2,
    explanation: "Key Concept: The phrase attributes a rhetorical function, not a meaning.\nStep-by-Step Solution: “spare the speaker from making” a claim that could be examined: the word does the work of an argument without supplying one.\nExam Trap: Option 2 takes the word at its own valuation, which the passage is written to refuse.",
    passage: "The word “artificial” does a great deal of unearned work in arguments about food, intelligence and medicine. Its literal meaning is made by human beings, which would classify bread, anaesthesia and the English language together, and nobody who uses the word as a warning means to warn against all three.\n\nWhat the warning usually means is that the thing in question differs from some baseline in a way that matters. That is a claim about the difference, and it has to be made rather than assumed. A laboratory-grown sweetener and a honeybee’s honey are both produced by a process; the question is whether the process introduces a difference that is worth caring about, which requires knowing which differences matter to health.\n\nThe rhetorical power of the word comes from its second, unstated move: from made by humans to therefore worse. Nothing licenses that step. Anaesthesia is artificial and better than the alternative; a splint is artificial and better than an unset bone. The step survives because the examples that would refute it are not the ones that come to mind when the word is used.\n\nThe remedy is to refuse the word and ask for the difference. If a food additive is harmful, say which effect and at what dose. If a technology is dehumanising, say which human practice it displaces. The request is not a demand for proof, which would be unreasonable; it is a demand for a claim that could be examined, and the word “artificial” exists partly to spare the speaker from making one."
  };

  BANK["va6-c1"] = {
    id: "va6-c1", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author’s position on “consensus is not evidence” is that it is:",
    options: [
      "true of the natural sciences but not of the social ones",
      "a claim made only by people outside the field",
      "false, because a consensus is the best evidence available",
      "true, but of very little use in deciding what to believe"
    ],
    answer: 3,
    explanation: "Key Concept: The first sentence concedes the technical point and disputes its significance.\nStep-by-Step Solution: “technically correct and useless in practice”, and the rest of the paragraph explains the invalid inference drawn from it.\nExam Trap: Option 3 denies the concession the author makes.",
    evidence: "technically correct and useless in practice",
    passage: "The claim that a scientific consensus is not evidence is technically correct and useless in practice. A consensus is not a proof; it is a summary of what a large number of people who have examined a question currently believe, and they can be wrong. But the inference from “a consensus can be wrong” to “a consensus carries no information” is invalid, and it is the inference that most public scepticism depends on.\n\nThe information a consensus carries is conditional. If a field is one in which errors are detectable and careers are made by detecting them, then a settled view is informative precisely because so many people had an incentive to unsettle it. If a field is one in which errors are hard to detect and dissent is expensive, agreement tells you much less. The question is never “is there a consensus?” but “what would it have taken to break it?”.\n\nThis gives a way of reading dissent that is more useful than either deference or suspicion. A dissenter who has examined the strongest version of the consensus view, and who has produced a specific reason to doubt it, is doing the work the field depends on. A dissenter who has not read the consensus, and whose objection would apply equally to the evidence that supports it, is not.\n\nNone of this makes agreement a proof, and the temptation to treat it as one is real, since it saves the effort of the conditional judgement described above. The saving is an illusion: someone still has to make that judgement, and if the reader will not, they are relying on a summary of other people’s judgements without asking what the summary was for."
  };

  BANK["va6-c2"] = {
    id: "va6-c2", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "A consensus is informative where:",
    options: [
      "the public trusts it enough to act on what it reports",
      "everyone working in the field agrees without exception",
      "errors are detectable and detecting them is rewarded",
      "the field has been settled for a long enough period to be safe"
    ],
    answer: 2,
    explanation: "Key Concept: The condition is stated as a pair of properties of the field.\nStep-by-Step Solution: “a field is one in which errors are detectable and careers are made by detecting them”.\nExam Trap: Option 2 states agreement itself, which is the thing whose value the paragraph is qualifying.",
    passage: "The claim that a scientific consensus is not evidence is technically correct and useless in practice. A consensus is not a proof; it is a summary of what a large number of people who have examined a question currently believe, and they can be wrong. But the inference from “a consensus can be wrong” to “a consensus carries no information” is invalid, and it is the inference that most public scepticism depends on.\n\nThe information a consensus carries is conditional. If a field is one in which errors are detectable and careers are made by detecting them, then a settled view is informative precisely because so many people had an incentive to unsettle it. If a field is one in which errors are hard to detect and dissent is expensive, agreement tells you much less. The question is never “is there a consensus?” but “what would it have taken to break it?”.\n\nThis gives a way of reading dissent that is more useful than either deference or suspicion. A dissenter who has examined the strongest version of the consensus view, and who has produced a specific reason to doubt it, is doing the work the field depends on. A dissenter who has not read the consensus, and whose objection would apply equally to the evidence that supports it, is not.\n\nNone of this makes agreement a proof, and the temptation to treat it as one is real, since it saves the effort of the conditional judgement described above. The saving is an illusion: someone still has to make that judgement, and if the reader will not, they are relying on a summary of other people’s judgements without asking what the summary was for."
  };

  BANK["va6-c3"] = {
    id: "va6-c3", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The question “what would it have taken to break it?” is recommended because it:",
    options: [
      "measures how long the consensus has survived without any challenge",
      "identifies the most senior researchers who signed up to the consensus",
      "tests whether the consensus is popular with the wider public who rely on it",
      "asks whether the field had both incentives and means to dissent"
    ],
    answer: 3,
    explanation: "Key Concept: The question converts a static fact into a conditional judgement.\nStep-by-Step Solution: The paragraph contrasts fields where errors are detectable and dissent is cheap with those where they are not.\nExam Trap: Option 1 substitutes duration for the incentive structure, which the paragraph distinguishes.",
    passage: "The claim that a scientific consensus is not evidence is technically correct and useless in practice. A consensus is not a proof; it is a summary of what a large number of people who have examined a question currently believe, and they can be wrong. But the inference from “a consensus can be wrong” to “a consensus carries no information” is invalid, and it is the inference that most public scepticism depends on.\n\nThe information a consensus carries is conditional. If a field is one in which errors are detectable and careers are made by detecting them, then a settled view is informative precisely because so many people had an incentive to unsettle it. If a field is one in which errors are hard to detect and dissent is expensive, agreement tells you much less. The question is never “is there a consensus?” but “what would it have taken to break it?”.\n\nThis gives a way of reading dissent that is more useful than either deference or suspicion. A dissenter who has examined the strongest version of the consensus view, and who has produced a specific reason to doubt it, is doing the work the field depends on. A dissenter who has not read the consensus, and whose objection would apply equally to the evidence that supports it, is not.\n\nNone of this makes agreement a proof, and the temptation to treat it as one is real, since it saves the effort of the conditional judgement described above. The saving is an illusion: someone still has to make that judgement, and if the reader will not, they are relying on a summary of other people’s judgements without asking what the summary was for."
  };

  BANK["va6-c4"] = {
    id: "va6-c4", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "A dissenter who “has not read the consensus” is criticised because:",
    options: [
      "his objection would equally undermine the evidence he relies on",
      "he has no formal qualification in the field he is disputing",
      "his view is unpopular among the researchers who work in it",
      "his objection is impolite, and so unlikely to persuade anyone"
    ],
    answer: 0,
    explanation: "Key Concept: The criterion is symmetric: does the objection discriminate?\nStep-by-Step Solution: “whose objection would apply equally to the evidence that supports it”, which means it is not an argument about the claim at all.\nExam Trap: Option 2 imports a credential test the passage never uses.",
    passage: "The claim that a scientific consensus is not evidence is technically correct and useless in practice. A consensus is not a proof; it is a summary of what a large number of people who have examined a question currently believe, and they can be wrong. But the inference from “a consensus can be wrong” to “a consensus carries no information” is invalid, and it is the inference that most public scepticism depends on.\n\nThe information a consensus carries is conditional. If a field is one in which errors are detectable and careers are made by detecting them, then a settled view is informative precisely because so many people had an incentive to unsettle it. If a field is one in which errors are hard to detect and dissent is expensive, agreement tells you much less. The question is never “is there a consensus?” but “what would it have taken to break it?”.\n\nThis gives a way of reading dissent that is more useful than either deference or suspicion. A dissenter who has examined the strongest version of the consensus view, and who has produced a specific reason to doubt it, is doing the work the field depends on. A dissenter who has not read the consensus, and whose objection would apply equally to the evidence that supports it, is not.\n\nNone of this makes agreement a proof, and the temptation to treat it as one is real, since it saves the effort of the conditional judgement described above. The saving is an illusion: someone still has to make that judgement, and if the reader will not, they are relying on a summary of other people’s judgements without asking what the summary was for."
  };

  BANK["va6-c5"] = {
    id: "va6-c5", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The final paragraph warns against treating consensus as proof because:",
    options: [
      "proof is in principle impossible in any empirical science",
      "it appears to save the reader a judgement that still has to be made by someone",
      "consensus on any question changes too quickly to be relied on",
      "readers are rarely qualified to assess the consensus themselves"
    ],
    answer: 1,
    explanation: "Key Concept: The warning concerns where the judgement goes, not whether it exists.\nStep-by-Step Solution: “someone still has to make that judgement, and if the reader will not, they are relying on a summary… without asking what the summary was for”.\nExam Trap: Option 1 is a general scepticism the passage does not hold, having just defended the evidential value of agreement.",
    passage: "The claim that a scientific consensus is not evidence is technically correct and useless in practice. A consensus is not a proof; it is a summary of what a large number of people who have examined a question currently believe, and they can be wrong. But the inference from “a consensus can be wrong” to “a consensus carries no information” is invalid, and it is the inference that most public scepticism depends on.\n\nThe information a consensus carries is conditional. If a field is one in which errors are detectable and careers are made by detecting them, then a settled view is informative precisely because so many people had an incentive to unsettle it. If a field is one in which errors are hard to detect and dissent is expensive, agreement tells you much less. The question is never “is there a consensus?” but “what would it have taken to break it?”.\n\nThis gives a way of reading dissent that is more useful than either deference or suspicion. A dissenter who has examined the strongest version of the consensus view, and who has produced a specific reason to doubt it, is doing the work the field depends on. A dissenter who has not read the consensus, and whose objection would apply equally to the evidence that supports it, is not.\n\nNone of this makes agreement a proof, and the temptation to treat it as one is real, since it saves the effort of the conditional judgement described above. The saving is an illusion: someone still has to make that judgement, and if the reader will not, they are relying on a summary of other people’s judgements without asking what the summary was for."
  };

  BANK["va6-c6"] = {
    id: "va6-c6", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The overall structure of the passage is best described as:",
    options: [
      "a concession, then the condition that limits it, then the test for applying it",
      "a history of an idea, followed by the objections that were raised against it",
      "a defence of expertise against the scepticism of the general public",
      "a refutation of one claim, followed by an alternative account of the evidence"
    ],
    answer: 0,
    explanation: "Key Concept: The passage grants the technical point first, so a structure that begins with refutation misdescribes it.\nStep-by-Step Solution: Paragraph one concedes; paragraph two supplies the conditional; paragraph three gives the criterion and its two cases.\nExam Trap: Option 3 misreads deference to experts as the author’s position, when the author insists the reader make the conditional judgement.",
    evidence: "But the inference from “a consensus can be wrong” to “a consensus carries no information” is invalid",
    passage: "The claim that a scientific consensus is not evidence is technically correct and useless in practice. A consensus is not a proof; it is a summary of what a large number of people who have examined a question currently believe, and they can be wrong. But the inference from “a consensus can be wrong” to “a consensus carries no information” is invalid, and it is the inference that most public scepticism depends on.\n\nThe information a consensus carries is conditional. If a field is one in which errors are detectable and careers are made by detecting them, then a settled view is informative precisely because so many people had an incentive to unsettle it. If a field is one in which errors are hard to detect and dissent is expensive, agreement tells you much less. The question is never “is there a consensus?” but “what would it have taken to break it?”.\n\nThis gives a way of reading dissent that is more useful than either deference or suspicion. A dissenter who has examined the strongest version of the consensus view, and who has produced a specific reason to doubt it, is doing the work the field depends on. A dissenter who has not read the consensus, and whose objection would apply equally to the evidence that supports it, is not.\n\nNone of this makes agreement a proof, and the temptation to treat it as one is real, since it saves the effort of the conditional judgement described above. The saving is an illusion: someone still has to make that judgement, and if the reader will not, they are relying on a summary of other people’s judgements without asking what the summary was for."
  };

  BANK["va6-s01"] = {
    id: "va6-s01",
    topic: "Vocabulary in context",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Asked to describe the funding formula, the official gave an answer so ______ that two departments left the meeting with opposite understandings of what they had been promised.",
    options: [
      "candid in its detail but silent on its purpose",
      "deliberately obscure where clarity was possible",
      "blunt to the point of giving offence to both sides",
      "precise about the amounts and vague about the dates"
    ],
    answer: 1,
    explanation: "Key Concept: The blank is fixed by the result — two departments understood opposite things — so the answer must name an obscurity that was avoidable.\nStep-by-Step Solution: “Deliberately obscure where clarity was possible” explains both halves: the confusion, and the implication that it need not have happened.\nExam Trap: “Vague about the dates” is vague about something specific, which is a detail, not the systematic obscurity that produces opposite understandings."
  };

  BANK["va6-s02"] = {
    id: "va6-s02",
    topic: "Vocabulary in context",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The committee’s ruling was ______: once it had been issued, no appeal and no revision of the file could alter it.",
    options: [
      "inchoate but likely to be settled by review",
      "beyond recall, admitting no appeal or revision",
      "provisional, and open to review on request",
      "ambiguous, and likely to be read in two ways"
    ],
    answer: 1,
    explanation: "Key Concept: The blank has to be filled by whatever the clause after the colon demonstrates — no appeal, no revision.\nStep-by-Step Solution: Only “beyond recall” names the finality the sentence then explains. The colon is the instruction: the second half defines the first.\nExam Trap: “Provisional” and “ambiguous” are both weak words, but weakness is not the same as wrongness — they contradict the sentence rather than merely soften it."
  };

  BANK["va6-s03"] = {
    id: "va6-s03", topic: "Vocabulary", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the word most nearly opposite to PRODIGAL:",
    options: ["thrifty", "prodigious", "prodigy", "wasteful"],
    answer: 0,
    explanation: "Key Concept: Prodigal means recklessly wasteful, especially of money.\nStep-by-Step Solution: The opposite is careful with resources: “thrifty”.\nExam Trap: “Prodigious” means enormous and is not a synonym. Option 2 is the near-synonym that means large rather than wasteful, and option 3 is the noun from which it is formed.",
  };

  BANK["va6-s04"] = {
    id: "va6-s04",
    topic: "Vocabulary in context",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The lecture was ______ rather than instructive: the slides were well made, the delivery was fluent, and by the end the audience knew exactly as much as when it had arrived.",
    options: [
      "magisterial in its command of the material",
      "soporific in effect, though never dull in form",
      "designed to persuade rather than to inform",
      "elegant in presentation but empty of content"
    ],
    answer: 3,
    explanation: "Key Concept: The construction “X rather than instructive” contrasts the blank with instruction, and the colon supplies the evidence — fluent form, no gain in knowledge.\nStep-by-Step Solution: “Elegant in presentation but empty of content” is the only option that separates the quality of the form from the absence of instruction.\nExam Trap: “Soporific” is the tempting word if you are matching vocabulary rather than reading the evidence — but the audience is never said to be bored, only uninformed."
  };

  BANK["va6-s05"] = {
    id: "va6-s05",
    topic: "Vocabulary in context",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The objection was not merely weak but ______: it turned on a document the appellants had themselves submitted, and it would have failed the same way whichever way the court ruled.",
    options: [
      "nugatory, since it could not have altered the outcome",
      "vexatious, since it was brought to waste the court’s time",
      "premature, since the ruling it attacked had not been issued",
      "academic, since it concerned a question no longer live"
    ],
    answer: 0,
    explanation: "Key Concept: The colon gives two proofs of unimportance — the objection defeats itself, and it could not have changed the result either way.\nStep-by-Step Solution: “Nugatory” means of no consequence, which the second half restates almost word for word.\nExam Trap: “Academic” also means of no practical consequence, and is the strongest distractor — but an academic point is one that no longer matters, not one that could never have mattered."
  };

  BANK["va6-s06"] = {
    id: "va6-s06", topic: "Vocabulary", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the sentence in which CANDOUR is used correctly:",
    options: ["The candour of the room made photography difficult.", "She candoured the minutes before the meeting.", "His candour was a delicious dessert.", "He spoke with candour about his own mistake."],
    answer: 3,
    explanation: "Key Concept: Candour is frankness of expression.\nStep-by-Step Solution: Speaking frankly about one’s own mistake is the standard use.\nExam Trap: “Candour” is not a light source despite its resemblance to “candle” and “candela”. Option 1 treats the word as a source of light and option 2 turns it into a verb, both of which are forms it does not take.",
  };

  BANK["va6-s07"] = {
    id: "va6-s07",
    topic: "Vocabulary in context",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Her research was ______ rather than brilliant: nothing in it was original, and yet not one of the four hundred footnotes was wrong, and the archive had not been read so completely in fifty years.",
    options: [
      "adequate, in the sense of being just sufficient for the purpose",
      "erudite in the sense of wide reading rather than original thought",
      "assiduous in the sense of careful, persistent and thorough in the work",
      "fastidious in the sense of hard to please about the smallest detail"
    ],
    answer: 2,
    explanation: "Key Concept: “X rather than brilliant” sets up a contrast with originality, and the colon then gives evidence of care and persistence, not of taste or learning as such.\nStep-by-Step Solution: “Assiduous” is the word for steady, attentive application, which is exactly what four hundred correct footnotes and a complete reading of the archive describe.\nExam Trap: “Fastidious” sounds close — both are words of meticulousness — but fastidious describes a person who is difficult to satisfy, not the work produced by persistence."
  };

  BANK["va6-s08"] = {
    id: "va6-s08",
    topic: "Idioms",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The ministry had spent two years denying that the levy would rise. When the notification finally appeared, it ______: the increase was announced on a Friday afternoon, with no briefing and no minister available to answer for it.",
    options: [
      "took the bull by the horns and announced the rise openly",
      "bit the bullet and announced the rise it had long resisted",
      "buried the lede and announced the rise in an obscure annexure",
      "let the cat out of the bag before the notification was due"
    ],
    answer: 1,
    explanation: "Key Concept: The idiom has to match the whole shape of the sentence — a long-resisted decision finally faced — not just the fact that a bad announcement was made.\nStep-by-Step Solution: “Bit the bullet” is accepting an unpleasant thing that cannot be avoided, which is what two years of denial followed by the rise amounts to.\nExam Trap: “Buried the lede” fits the Friday-afternoon detail and tempts anyone reading only the last clause — but the sentence is about a decision that could no longer be deferred, not about how it was concealed."
  };

  BANK["va6-s09"] = {
    id: "va6-s09",
    topic: "Idioms",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "By the time the third review reported, the proposal was ______: two ministries had refused to fund it, the legal opinion had gone against it, and nobody had asked for a redraft.",
    options: [
      "dead in the water, with no prospect of being carried further",
      "up in the air, with the outcome still genuinely uncertain",
      "on the back burner, awaiting a more favourable season",
      "still in the pipeline, moving slowly towards a decision"
    ],
    answer: 0,
    explanation: "Key Concept: Three independent refusals and an adverse opinion, with no request for a redraft, describe a proposal that has stopped rather than one that is merely waiting.\nStep-by-Step Solution: “Dead in the water” is the idiom for something that cannot move, which is what the list of closed routes establishes.\nExam Trap: “On the back burner” also means not currently active, and is the hardest option to reject — but it implies the proposal is being kept for later, and nothing in the sentence suggests anyone intends to revive it."
  };

  BANK["va6-s10"] = {
    id: "va6-s10", topic: "Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "“To have a finger in every pie” means to:",
    options: ["bake professionally", "interfere without authority", "take credit for others’ work", "be involved in many activities"],
    answer: 3,
    explanation: "Key Concept: The idiom reports wide involvement, which may or may not be resented.\nStep-by-Step Solution: “Involved in many activities”. The censure, when present, comes from context.\nExam Trap: Option 2 adds criticism the idiom does not itself carry. Option 1 mistakes involvement for occupation and options 2 and 3 add the criticism that the idiom leaves to context.",
  };

  BANK["va6-s11"] = {
    id: "va6-s11",
    topic: "Idioms",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The new auditor was competent, but the partners gave her a ______ for the first year: her predecessor had been dismissed after a disagreement, and none of them wanted to be the next to be investigated.",
    options: [
      "a wide berth, keeping a careful distance from her",
      "a free hand, letting her conduct the audits as she wished",
      "a short leash, restricting what she was allowed to examine",
      "a cold shoulder, treating her with open unfriendliness"
    ],
    answer: 0,
    explanation: "Key Concept: The blank is defined by the reason given — the partners did not want to be investigated themselves — which is a motive for distance, not for control or rudeness.\nStep-by-Step Solution: To give someone a wide berth is to keep well clear of them, which is exactly the caution the dismissal and the fear describe.\nExam Trap: “A short leash” produces caution too, and is the strongest distractor — but it means restricting her scope, whereas the sentence describes the partners avoiding her, not managing her."
  };

  BANK["va6-s12"] = {
    id: "va6-s12", topic: "Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "“The policy was a stopgap” means it was:",
    options: ["a permanent solution", "a complete failure", "an unannounced change", "a temporary measure"],
    answer: 3,
    explanation: "Key Concept: A stopgap fills a gap until something better is available.\nStep-by-Step Solution: “Temporary measure”. It carries no judgement about whether it worked.\nExam Trap: Option 2 confuses the temporary with the unsuccessful. Option 1 is the opposite in duration and option 2 confuses temporary with unsuccessful, which the idiom does not assert.",
  };

  BANK["va6-s13"] = {
    id: "va6-s13", topic: "Phrasal Verbs", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The committee could not ___ the two accounts of the event.",
    options: ["reconcile to", "reconcile against", "reconcile", "reconcile with"],
    answer: 2,
    explanation: "Key Concept: Reconcile is transitive when it means to make consistent.\nStep-by-Step Solution: Two accounts are reconciled, with no particle required.\nExam Trap: “Reconciled to” means resigned to, which would mean the committee accepted both accounts rather than harmonised them.",
  };

  BANK["va6-s14"] = {
    id: "va6-s14", topic: "Phrasal Verbs", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The scheme was ___ after the audit revealed the shortfall.",
    options: ["wound through", "wound up", "wound down", "wound on"],
    answer: 1,
    explanation: "Key Concept: Wind up means to bring to an end, especially a company or scheme.\nStep-by-Step Solution: An audit revealing a shortfall leads to closure, so “wound up”.\nExam Trap: “Wound down” means reduced gradually, which would not follow so directly from a revelation. Option 3 means reduced gradually and option 4 means continued, neither of which follows from an audit revealing a shortfall.",
  };

  BANK["va6-s15"] = {
    id: "va6-s15", topic: "Phrasal Verbs", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "We must ___ the possibility that the data were misreported.",
    options: ["allow for", "allow of", "allow in", "allow up"],
    answer: 0,
    explanation: "Key Concept: Allow for means to take into account.\nStep-by-Step Solution: “Allow for the possibility” is the standard collocation for making provision.\nExam Trap: “Allow of” means permit, and takes a thing permitted rather than a possibility to be considered. Option 2 means permits and option 3 means admits, neither of which takes a possibility as its object.",
  };

  BANK["va6-s16"] = {
    id: "va6-s16", topic: "Phrasal Verbs", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "His account of the meeting does not ___ with the minutes.",
    options: ["square away", "square", "square up", "square off"],
    answer: 1,
    explanation: "Key Concept: Square with means to agree or be consistent with.\nStep-by-Step Solution: “Does not square with the minutes”; the bare verb plus “with” is required.\nExam Trap: “Square up” means to prepare for a fight or settle a debt, which reverses the sense. Option 1 means to settle a matter and option 3 to prepare for a confrontation, both of which change the relation being described.",
  };

  BANK["va6-s17"] = {
    id: "va6-s17", topic: "Grammar", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the correct sentence.",
    options: ["The lecturer, together with her two assistants, was asked to revise the module.", "The lecturer together with her two assistants were asked revising the module.", "The lecturer along with her assistants were asked to revise.", "The lecturer, together with her two assistants, were asked to revise the module."],
    answer: 0,
    explanation: "Key Concept: “Together with” is a parenthetical addition and does not change the number of the subject.\nStep-by-Step Solution: The subject is “the lecturer”, singular, so “was”.\nExam Trap: The intervening plural phrase pulls the verb into the plural. Option 2 and option 4 both let the intervening plural phrase govern the verb, which is precisely the error the item tests.",
  };

  BANK["va6-s18"] = {
    id: "va6-s18", topic: "Grammar", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Fill in: No sooner ___ the results than the queries began.",
    options: ["had they published", "did publish they", "were published", "they were published"],
    answer: 2,
    explanation: "Key Concept: “No sooner… than” requires inversion with the auxiliary, and the publication is passive.\nStep-by-Step Solution: “No sooner were the results published than…”.\nExam Trap: Option 1 makes the results the publisher, which reverses the roles. Option 1 makes the results the agents of publishing and option 4 fails to invert, which the construction requires after \"no sooner\".",
  };

  BANK["va6-s19"] = {
    id: "va6-s19", topic: "Grammar", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Identify the error: “Each of the candidates were given fifteen minutes to present their case to the panel.”",
    options: ["to present their case", "no error", "Each of the candidates", "were given"],
    answer: 3,
    explanation: "Key Concept: “Each of” takes a singular verb.\nStep-by-Step Solution: “Each of the candidates was given…”.\nExam Trap: The plural noun after “of” again decides the verb by proximity, and “their” later in the sentence reinforces the error. Option 3 is the subject of the sentence and cannot be the error, which leaves the agreement in the verb as the only candidate.",
  };

  BANK["va6-s20"] = {
    id: "va6-s20", topic: "Grammar", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the sentence that is grammatically correct.",
    options: ["Scarcely had he arrived when he was asked to leave.", "Scarcely he had arrived when he was asked to leave.", "Scarcely had he arrived than he was asked to leave.", "Scarcely he arrived when asked to leave."],
    answer: 0,
    explanation: "Key Concept: “Scarcely… when” pairs with inversion; “no sooner… than” is the other pairing.\nStep-by-Step Solution: Option 1 has both the inversion and the correct conjunction.\nExam Trap: Option 3 is the classic trap: it uses “than”, which belongs with “no sooner”. Option 2 fails to invert and option 4 drops the auxiliary, so both break the construction rather than the conjunction pairing.",
  };

  BANK["va6-s21"] = {
    id: "va6-s21",
    topic: "Critical Reasoning",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "A hospital’s infection rate fell sharply in the year after it introduced a hand-washing campaign, and the hospital credited the campaign. Which finding, if true, would most weaken that conclusion?",
    options: [
      "The campaign was unpopular with the nursing staff who had to enforce it.",
      "A new sterilisation protocol took effect in the same month the campaign began.",
      "The hospital did not measure actual hand-washing rates during the campaign.",
      "The hospital’s infection rate had been unusually low for several years beforehand."
    ],
    answer: 1,
    explanation: "Key Concept: A causal conclusion is weakened by a rival cause that changed at the same time, because the observed fall is then explained twice.\nStep-by-Step Solution: If sterilisation changed in the same month, the fall is attributable to either intervention, and the hospital cannot claim the campaign did it.\nExam Trap: Not measuring hand-washing is the tempting choice — it is a real gap in the evidence — but a missing measure only lowers the support for the claim; it does not supply a competing explanation."
  };

  BANK["va6-s22"] = {
    id: "va6-s22",
    topic: "Critical Reasoning",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "“We should stop teaching grammar. Students who were never taught it write just as well as those who were.” The argument depends on assuming that:",
    options: [
      "grammar is unusually difficult to teach to students who have never met it before.",
      "students who were not taught grammar received no instruction in it at all, directly or incidentally.",
      "students enjoy writing less when grammar is taught as a separate subject in school.",
      "the ability to write well is entirely unrelated to any knowledge of grammatical rules."
    ],
    answer: 1,
    explanation: "Key Concept: A comparison supports a causal claim only if the two groups really differ in the thing being compared — here, exposure to grammar teaching.\nStep-by-Step Solution: If the “untaught” group picked grammar up incidentally, the comparison is between two taught groups and licenses no conclusion about teaching.\nExam Trap: The unrelatedness of writing to grammar feels like the intended assumption, but it is far stronger than the argument needs — and if it were true, the argument would need no evidence at all."
  };

  BANK["va6-j1"] = {
    id: "va6-j1", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as six letters, for example A B C D E F.\n\nA. Two economists can agree on every figure in a report and disagree about what should be done.\nB. This is usually treated as a sign that economics is not a science.\nC. Learning to tell the two apart is most of what economic literacy consists of.\nD. A policy that maximises growth and one that maximises employment can use identical data.\nE. It is a sign instead that the figures do not determine the objective, and disagreement about objectives is not a disagreement about facts.\nF. The interesting disputes are the ones where the objectives are shared and the data are contested, since those can be settled.",
    answerText: "ABEDFC",
    traps: ["AFEDBC", "ABFDEC", "ABECFD"],
    explanation: "Key Concept: A paragraph correcting a diagnosis must state the phenomenon, the diagnosis, and only then the correction and the disputes it settles.\nStep-by-Step Solution: A sets out the phenomenon: two economists agreeing on every figure and disagreeing about what should be done. B reports the diagnosis usually made of it, that economics is not a science, and E supplies the correction, that the figures do not determine the objective (“a sign instead”). D makes E concrete, two policies with different objectives and identical data, F names the disputes that can be settled, and C closes with what follows for economic literacy. Order: A-B-E-D-F-C.\nWhy not A-B-F-D-E-C? That offers the observation about which disputes can be settled (F) before the correction (E) that makes it true, so the paragraph explains how disputes differ before saying why they do.",
  };

  BANK["va6-j2"] = {
    id: "va6-j2", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as six letters, for example A B C D E F.\n\nA. A review that lists everything a book contains is not a review but a description.\nB. Most reviewing avoids the risk by summarising, which cannot be wrong and cannot be useful.\nC. The exception is the review that quarrels with a book on its own terms, which is the only kind an author reads twice.\nD. Readers would be better served by fewer reviews of that kind than by more of the other.\nE. The reviewer’s task is to say what the book attempts and whether the attempt succeeds.\nF. This requires a judgement, and a judgement requires that the reviewer risk being wrong.",
    answerText: "AEFBCD",
    traps: ["AEFDCB", "AEFCBD", "BEFACD"],
    explanation: "Key Concept: A definition of a practice precedes the cost of performing it, the evasion of that cost, and the one exception.\nStep-by-Step Solution: A draws the line between a review and a description, and E states the task so defined, to say what the book attempts and whether the attempt succeeds. F attaches the cost to the task, that judgement requires risking being wrong, and B describes the general evasion, most reviewing summarising because it cannot be wrong and cannot be useful. C names the exception, and D draws the conclusion for readers. Order: A-E-F-B-C-D.\nWhy not A-E-F-D-C-B? That draws the conclusion for readers (D, “fewer reviews of that kind”) before C has named the kind, so “that kind” points at the wrong review.",
  };

  BANK["va6-j3"] = {
    id: "va6-j3", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as six letters, for example A B C D E F.\n\nA. Induced demand is not a paradox; it is what happens when a system is measured at one point and optimised at that point.\nB. The reason is that the new capacity makes the city reachable at a greater distance, and people move further out.\nC. The traffic returns to the level the roads were built to relieve, having spread over a larger area.\nD. The same model is applied to hospital beds and to airport terminals, with the same result.\nE. A city that builds more roads to reduce congestion usually finds congestion unchanged a decade later.\nF. This is not a failure of engineering but of a model that treats demand as fixed.",
    answerText: "EBCFDA",
    traps: ["EBCFAD", "DBCFEA", "EBFCDA"],
    explanation: "Key Concept: An explanation runs from the observation to its mechanism to its result before naming the phenomenon.\nStep-by-Step Solution: E states the observation, that a city building roads to relieve congestion finds congestion unchanged a decade later. B supplies the mechanism, new capacity making the city reachable at a greater distance, and C gives the result, traffic returning to its old level over a larger area. F rules out the engineering explanation in favour of a model that treats demand as fixed, D extends the model to beds and terminals, and A closes by naming the phenomenon. Order: E-B-C-F-D-A.\nWhy not E-B-C-F-A-D? That names induced demand (A) and then extends to beds and terminals (D), ending on the extension rather than on the name; the name is earned only once the mechanism has been described, so the paragraph should close on it.",
  };

  BANK["va6-j4"] = {
    id: "va6-j4", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as six letters, for example A B C D E F.\n\nA. A fact-check can establish that a number is wrong and cannot establish that a policy is unwise.\nB. This is a selection effect, and it flatters one side of an argument without anyone intending it.\nC. A verdict that is silent about its own scope is read as a verdict on everything.\nD. The remedy is not to abandon checking but to say plainly which claims were not checked and why.\nE. Campaigns therefore tend to check the claims that are checkable, which are rarely the claims that matter most.\nF. The idea of a fact-check is older than the phrase and narrower than the practice.",
    answerText: "FAEBDC",
    traps: ["FADBEC", "FCEBDA", "FDEBAC"],
    explanation: "Key Concept: A scope problem runs from the narrow power, to the selection it produces, to the misreading, to the remedy.\nStep-by-Step Solution: F makes the claim, that the idea of a fact-check is older than the phrase and narrower than the practice, and A spells the narrowness out: it can establish that a number is wrong and cannot establish that a policy is unwise. E draws the consequence, that campaigns check what is checkable, and B names it a selection effect that flatters one side without anyone intending it. D prescribes the remedy, saying plainly which claims were not checked, and C explains the misreading that makes the remedy necessary. Order: F-A-E-B-D-C.\nWhy not F-A-D-B-E-C? That offers the remedy (D) before E has shown the selection effect it is meant to correct, so the paragraph reaches its prescription with the diagnosis only half made.",
  };

  BANK["va6-j5"] = {
    id: "va6-j5", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as six letters, for example A B C D E F.\n\nA. Both choices are defensible, and neither is neutral.\nB. The error is to present one of them as the text itself, rather than as one reading of it.\nC. A translation that reads smoothly in English and a translation that is accurate are frequently the same translation, and sometimes they are not.\nD. Where they diverge, the choice is a decision about the reader rather than about the text.\nE. A smoother version asks less of its reader and conceals more of the original’s difficulty.\nF. A rougher version transfers the difficulty to the reader, who may then mistake difficulty for fidelity.",
    answerText: "CDEFAB",
    traps: ["CFEDAB", "CBEFAD", "DCEFAB"],
    explanation: "Key Concept: Two options must both be described before they can be weighed, and weighed before a mistaken reading of them can be corrected.\nStep-by-Step Solution: C sets up the two translations, smooth and accurate, and notes that they are frequently the same and sometimes not. D locates the divergence, where the choice is a decision about the reader rather than the text, and the pair then describes each version: E the smoother, which asks less of its reader and conceals more, and F the rougher, which transfers the difficulty and invites the reader to mistake it for fidelity. A delivers the verdict, both defensible and neither neutral, and B names the error. Order: C-D-E-F-A-B.\nWhy not C-F-E-D-A-B? That describes the rougher version (F) before the smoother one it is rougher than, so the comparison runs backwards and “the difficulty” has not been established.",
  };

  /* END:BANK */

  /* ---------------------------------------------------------------------
   * Merge into the app's data. Additive only: an id that already exists is
   * left alone rather than overwritten, so this file can never damage the
   * curated bank.
   * ------------------------------------------------------------------- */
  var added = 0;
  for (var qid in BANK) {
    if (!Object.prototype.hasOwnProperty.call(BANK, qid)) continue;
    if (!DATA.bank[qid]) { DATA.bank[qid] = BANK[qid]; added += 1; }
  }

  DATA.practice = DATA.practice || [];
  var stream = null;
  for (var i = 0; i < DATA.practice.length; i++) {
    if (DATA.practice[i].stream === 'VARC') { stream = DATA.practice[i]; break; }
  }
  if (!stream) {
    stream = { id: 'varc', stream: 'VARC', title: 'Verbal Ability & Reading Comprehension', groups: [] };
    DATA.practice.push(stream);
  }
  stream.groups = stream.groups || [];

  // TWO shelves, because the papers are not the same product and should not be
  // presented as though they were. The first six sit at starter difficulty: the
  // right place to begin, and not a substitute for the paper. The exam-standard
  // papers carry the real structure - two passages of six questions, which is
  // the pattern the real Indore VARC section uses - and are pitched at the
  // difficulty of the published exam. Grouping them separately lets a student
  // choose, rather than discovering halfway through that a paper was a warm-up.
  var GROUPS = [
    {
      name: 'IPMAT Indore VARC \u2014 Exam Standard',
      blurb: 'Exam-standard sectionals: two readings of six questions each, 45 questions in 40 minutes, everything marked +4 / \u22121.'
    },
    {
      name: 'VARC Easy Practice \u2014 Warm-up',
      blurb: 'A first paper at reduced difficulty: the Indore shape, with easier vocabulary and fewer question types. Sit this, then move to the exam-standard papers.'
    },
    {
      name: 'VARC Sectionals \u2014 Starter',
      blurb: 'Where to begin: 45 questions in 40 minutes, three shorter passages, gentler stems. Build the habit here, then move to the exam-standard papers.'
    }
  ];
  GROUPS.forEach(function (spec) {
    var found = false;
    for (var g = 0; g < stream.groups.length; g++) {
      if (stream.groups[g].group === spec.name) { found = true; break; }
    }
    if (!found) stream.groups.push({ group: spec.name, blurb: spec.blurb, items: [] });
  });
  // A paper may name its own group, and the exam-standard shelf is now a shelf of
  // several papers. `mix: 'legacy'` marks a paper written before the mix gate
  // existed: its structure is right and its verbal blocks are not, so the
  // catalogue says so in its note instead of presenting it as equivalent.
  function groupName(paper) {
    if (paper.group) return paper.group;
    return paper.shelf === 'exam'
      ? 'IPMAT Indore VARC \u2014 Exam Standard'
      : 'VARC Sectionals \u2014 Starter';
  }
  function shelfFor(paper) {
    var want = groupName(paper);
    for (var g = 0; g < stream.groups.length; g++) {
      if (stream.groups[g].group === want) return stream.groups[g];
    }
    // A paper that names a group the stream does not have would otherwise be
    // filed silently under the first shelf, which is how a paper ends up on the
    // wrong shelf and looks fine in every data check.
    stream.groups.push({ group: want, blurb: '', items: [] });
    return stream.groups[stream.groups.length - 1];
  }

  PAPERS.forEach(function (paper) {
    var group = shelfFor(paper);
    var exists = group.items.some(function (it) { return it.id === paper.id; });
    if (exists) return;
    group.items.push({
      id: paper.id,
      kind: 'sectional',
      title: paper.title,
      subtitle: paper.subtitle,
      questionCount: paper.ids.length,
      durationMin: paper.durationMin || 40,
      subject: 'VARC',
      category: 'VARC',
      subcategory: 'Mixed',
      subtopicGroup: groupName(paper),
      correct: 4,
      negative: 1,
      negativeSA: 0,
      locked: false,
      note: paper.note,
      // Carried through so the catalogue and the probes can tell a paper that
      // meets the block gate from one written before the gate existed.
      mix: paper.mix || 'exam',
      difficulty: paper.difficulty || 'Sectional \u00b7 IIM Indore level \u00b7 40 MCQ + 5 typed',
      stream: 'VARC',
      sections: [{
        key: 'main',
        short: 'VARC',
        label: paper.title,
        // 40 MCQs and 5 typed para-jumbles, every one at +4 / -1: a typed
        // answer is exempt only in a quant short-answer section. Declared
        // 'mixed' so the engine offers a text box for the typed items and the
        // Sectional tab lists the paper as a mixed block rather than pure MCQ.
        qtype: 'mixed',
        count: paper.ids.length,
        durationMin: paper.durationMin || 40,
        questionIds: paper.ids
      }]
    });
  });

  // Exposed for the content probes: what this file actually contributed, so a
  // silent failure to merge is visible rather than an empty shelf.
  window.ORBIT_VARC_SECTIONAL = { papers: PAPERS.length, questions: added };
})();
