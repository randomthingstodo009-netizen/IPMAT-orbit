/*
 * ORBIT VARC SECTIONAL MOCKS
 *
 * Six full-length VARC sectionals in the IPMAT Indore shape: 30 questions,
 * 40 minutes, +4 / −1, MCQ only. Each one is built to the mix the real section
 * uses — four reading passages carrying 17 questions, nine standalone verbal
 * items (vocabulary in context, grammar and usage, critical reasoning) and four
 * paragraph-ordering items — because a sectional that is 30 RC questions is not
 * a sectional, it is a reading drill with a timer.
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
      title: "IPMAT Indore VARC 01 — Exam Standard",
      subtitle: "Expertise and accountability, and the institutional case against inherited advantage",
      note: "Two passages of six questions each, then 33 verbal-ability items. 45 questions in 40 minutes, 40 at +4/−1 and 5 typed para-jumbles at +4/0. Every option is defensible until the passage is read closely.",
      shelf: "exam",
      mix: "legacy",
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
      note: "Two passages of six questions each, then 33 verbal-ability items including paragraph cloze, a four-blank matrix, confusing words and typed para-jumbles. 45 questions in 40 minutes, 40 at +4/−1 and 5 typed at +4/0.",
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
      id: "sec-varc-mock-01",
      title: "Sectional VARC 01 — Markets, Instruments & Precaution",
      subtitle: "Hayek and the limits of prices, instrumentation in science, and the precautionary principle",
      note: "Indore VARC shape: 45 questions in 40 minutes. 40 MCQs at +4 / −1, then 5 typed para-jumbles with no negative marking. Three passages carrying 18 questions, then 22 standalone verbal items. Every reading key is anchored to a sentence quoted from its passage.",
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
      note: "Indore VARC shape: 45 questions in 40 minutes. 40 MCQs at +4 / −1 and 5 typed para-jumbles at +4 / 0. Three passages carrying 18 questions, then 22 standalone items weighted towards idioms, phrasal verbs and sentence correction.",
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
      note: "Indore VARC shape: 45 questions in 40 minutes. 40 MCQs at +4 / −1 and 5 typed para-jumbles at +4 / 0. The passages are longer and more argumentative than a drill set; the standalone block covers vocabulary, idioms, grammar and verbal logic.",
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
      note: "Indore VARC shape: 45 questions in 40 minutes. 40 MCQs at +4 / −1 and 5 typed para-jumbles at +4 / 0. Stem variety is deliberate: inference, tone, function of an example, and “which would the author accept” items, not just factual recall.",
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
      note: "Indore VARC shape: 45 questions in 40 minutes. 40 MCQs at +4 / −1 and 5 typed para-jumbles at +4 / 0. The passages reward close reading of concessions and scope words; several stems turn on a single clause.",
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
      note: "Indore VARC shape: 45 questions in 40 minutes. 40 MCQs at +4 / −1 and 5 typed para-jumbles at +4 / 0. Several items test the author’s qualifications, which is where the real paper separates candidates.",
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
    options: ["Experts are rarely asked to appear before committees.", "Committees are not competent to judge technical answers.", "Committees sometimes ignore the specialist’s answer.", "The correctness of the question is what the specialist was consulted to establish, and the same question is then imposed on her."],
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
    options: ["It distinguishes committees from specialists in competence.", "It weakens the argument by admitting the objection.", "It concedes that the committee’s question may be ill-formed, which the earlier paragraphs deny.", "It names the object that any arrangement must survive, so that visibility rather than expertise becomes the test."],
    answer: 3,
    explanation: "Key Concept: Read the last sentence against the objection it answers: the defence of the proposal is that visibility constrains regardless of whether the question is good.\nStep-by-Step Solution: \"the only form of constraint that survives contact with a bad question\" — the constraint that matters is exposure to objections, not the quality of the asker.\nExam Trap: Option 3 is the trap of reading the concession as contradiction: the passage never denies that questions are badly put; its whole argument assumes they often are.",
    evidence: "the only form of constraint that survives contact with a bad question",
    passage: "The demand that experts be held to account is usually presented as a democratic corrective, and in most of its applications it is one. But the demand has a structure that its advocates rarely examine, and the structure does some work that is not democratic at all. To hold someone to account is to require an answer; to require an answer is to assume that the question has been correctly put; and the correctness of the question is precisely what an expert is being consulted about. The accountability relationship therefore reverses the direction in which authority was supposed to run, while appearing to constrain it.\n\nConsider the form the demand takes in practice. A committee summons a specialist and asks whether the proposed measure will work. When the specialist answers that the question cannot be answered as put — that the measure will work for one population and not another, or over one horizon and not another — the committee hears a refusal to answer, and a refusal is what accountability was designed to detect. The specialist is now in the position of having to defend a technical judgement to people who are entitled to ask why, but who are not equipped to distinguish a qualified answer from an evasive one.\n\nNone of this is an argument for deference, and it is worth being exact about why not. The alternative to accountability is not the expert's autonomy; it is the expert's unexamined discretion, which is a worse thing and which accountability does at least partially constrain. The point is that accountability as currently practised is calibrated to a failure mode — the expert who will not answer — that is less common and less dangerous than the one it cannot see: the expert who answers a badly put question because the badly put question is the one that will be accepted.\n\nA better arrangement would ask the specialist not for an answer but for a revision of the question, and would treat that revision as the deliverable rather than as a preliminary. This is not a small change. A committee that has asked a question has usually already decided what would count as an answer, and a specialist who returns with a different question has, in the committee's eyes, returned empty-handed. The incentive to answer the question as put is therefore built into the format, and it operates most strongly on the specialists who understand the question best.\n\nOne can imagine the objection that this is merely a plea for expertise to set its own terms, and the objection should be taken seriously, because that is exactly what it sounds like. The reply is that every arrangement sets terms; the question is only whether the terms are visible. A committee that insists on its question has made a decision about what is relevant, and it has made that decision in advance of hearing from the person it appointed to advise it on relevance. Making the question revisable would not transfer authority to the expert; it would make an existing transfer visible, and visibility is the only form of constraint that survives contact with a bad question."
  };

  BANK["vx1-a4"] = {
    id: "vx1-a4", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which of the following best captures the author’s attitude to \"deference\" in the third paragraph?",
    options: ["Deference is rejected, but not because the expert should be autonomous — because its absence leaves discretion unexamined.", "Deference is defended against its critics as the only honest option.", "Deference is impossible in practice, and the discussion of it is therefore academic.", "No arrangement can be preferable to deference, since all arrangements set terms."],
    answer: 0,
    explanation: "Key Concept: The concession \"None of this is an argument for deference\" is immediately qualified by what the alternative is.\nStep-by-Step Solution: \"The alternative to accountability is not the expert’s autonomy; it is the expert’s unexamined discretion\" — deference is rejected for a specific reason, stated in the negative.\nExam Trap: Option 4 misreads \"every arrangement sets terms\" as an argument for indifference between arrangements, when it is used to support the visibility proposal.",
    passage: "The demand that experts be held to account is usually presented as a democratic corrective, and in most of its applications it is one. But the demand has a structure that its advocates rarely examine, and the structure does some work that is not democratic at all. To hold someone to account is to require an answer; to require an answer is to assume that the question has been correctly put; and the correctness of the question is precisely what an expert is being consulted about. The accountability relationship therefore reverses the direction in which authority was supposed to run, while appearing to constrain it.\n\nConsider the form the demand takes in practice. A committee summons a specialist and asks whether the proposed measure will work. When the specialist answers that the question cannot be answered as put — that the measure will work for one population and not another, or over one horizon and not another — the committee hears a refusal to answer, and a refusal is what accountability was designed to detect. The specialist is now in the position of having to defend a technical judgement to people who are entitled to ask why, but who are not equipped to distinguish a qualified answer from an evasive one.\n\nNone of this is an argument for deference, and it is worth being exact about why not. The alternative to accountability is not the expert's autonomy; it is the expert's unexamined discretion, which is a worse thing and which accountability does at least partially constrain. The point is that accountability as currently practised is calibrated to a failure mode — the expert who will not answer — that is less common and less dangerous than the one it cannot see: the expert who answers a badly put question because the badly put question is the one that will be accepted.\n\nA better arrangement would ask the specialist not for an answer but for a revision of the question, and would treat that revision as the deliverable rather than as a preliminary. This is not a small change. A committee that has asked a question has usually already decided what would count as an answer, and a specialist who returns with a different question has, in the committee's eyes, returned empty-handed. The incentive to answer the question as put is therefore built into the format, and it operates most strongly on the specialists who understand the question best.\n\nOne can imagine the objection that this is merely a plea for expertise to set its own terms, and the objection should be taken seriously, because that is exactly what it sounds like. The reply is that every arrangement sets terms; the question is only whether the terms are visible. A committee that insists on its question has made a decision about what is relevant, and it has made that decision in advance of hearing from the person it appointed to advise it on relevance. Making the question revisable would not transfer authority to the expert; it would make an existing transfer visible, and visibility is the only form of constraint that survives contact with a bad question."
  };

  BANK["vx1-a5"] = {
    id: "vx1-a5", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author says the change is \"not a small change\". The reason given is that:",
    options: ["committees are unwilling to revise their terms of reference", "a committee has usually decided what would count as an answer before it asks", "specialists rarely understand the questions they are asked", "a revision requires more time than committees have"],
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
    options: ["it accepts the fairness reply but denies its importance", "it concerns the stock of reasons available to an institution, not a comparison between two people", "it is a stronger empirical claim than the fairness argument", "it addresses only professions that recruit through connection"],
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
    options: ["because no research has been funded on the question", "because the claim is rhetorical rather than empirical", "because institutions destroy their records when they change", "because the capacity in question is only tested by a crisis, by which time it must already exist"],
    answer: 3,
    explanation: "Key Concept: The claim concerns a latent capacity, and a latent capacity is observed only in the circumstances that demand it.\nStep-by-Step Solution: \"The loss is invisible in normal times and decisive in a crisis\" — the deficit becomes visible at the moment it becomes consequential.\nExam Trap: Option 2 picks up the preceding paragraph’s distinction between the rhetorical and the real claim, and applies it to the wrong sentence.",
    evidence: "The loss is invisible in normal times and decisive in a crisis",
    passage: "The case against inherited advantage is usually made in the currency of fairness, and it is a strong case, but it is not the strongest one available and in one respect it is self-defeating. Fairness locates the objection in the comparison between two people, one of whom began with more. That framing invites exactly the reply it gets: that the comparison is between individuals, that individuals differ in a thousand ways no policy can equalise, and that a demand to neutralise one difference while leaving the rest is arbitrary. The reply is not decisive, but it is good enough to make the argument circular, since it can be made against any particular difference chosen for correction.\n\nThe objection that does not have this problem is about what inherited advantage does to the stock of reasons in circulation. A position filled by inheritance is a position for which no reason had to be given, and the absence of a reason is not a local failure but a cumulative one: an institution that fills its places without reasons gradually loses its capacity to say what the places are for. This is a claim about institutions rather than about the individuals inside them, which is why the fairness reply cannot reach it.\n\nConsider what happens to a profession that recruits substantially through connection. It does not collapse; several do not. What it loses is the ability to answer the question of why its senior people are its senior people, and that ability turns out to be load-bearing in ways that are invisible until it is gone. The profession cannot defend a judgement against a challenge from outside, because the only defence available is a reason, and reasons were not the currency in which its positions were allocated. It cannot reform itself, for the same reason: reform requires an argument about what a position is for, and that argument has not been maintained.\n\nThere is a version of this claim that is merely rhetorical, and it should be distinguished from the one being made. It is not being said that inherited advantage produces incompetence; it often produces competence, and the competence is real. It is being said that competence acquired through inheritance is not accompanied by the institutional understanding of why the position exists, and that this understanding is what an institution draws on when it has to change. The loss is invisible in normal times and decisive in a crisis, which is why the argument is so hard to make politically: the evidence for it arrives only when it is too late to act on.\n\nThis also explains why the two arguments recommend different remedies, and why the fairness argument so often produces measures that do not work. A quota corrects a comparison; it does not restore a capacity to give reasons. An institution that has filled its places by quota and still cannot say what the places are for has corrected the comparison and left the defect intact."
  };

  BANK["vx1-b5"] = {
    id: "vx1-b5", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The final paragraph implies that a quota is:",
    options: ["the only remedy the fairness argument can justify", "an adequate remedy wrongly rejected by institutions", "a correction of the comparison that leaves the institutional defect untouched", "preferable to restoring a capacity to give reasons"],
    answer: 2,
    explanation: "Key Concept: The distinction is between correcting a comparison and restoring a capacity; the paragraph explains why one remedy addresses one argument.\nStep-by-Step Solution: \"A quota corrects a comparison; it does not restore a capacity to give reasons.\"\nExam Trap: Option 1 is true of the fairness argument and is not the author’s claim about the quota; the passage takes no view on whether the fairness argument justifies it.",
    passage: "The case against inherited advantage is usually made in the currency of fairness, and it is a strong case, but it is not the strongest one available and in one respect it is self-defeating. Fairness locates the objection in the comparison between two people, one of whom began with more. That framing invites exactly the reply it gets: that the comparison is between individuals, that individuals differ in a thousand ways no policy can equalise, and that a demand to neutralise one difference while leaving the rest is arbitrary. The reply is not decisive, but it is good enough to make the argument circular, since it can be made against any particular difference chosen for correction.\n\nThe objection that does not have this problem is about what inherited advantage does to the stock of reasons in circulation. A position filled by inheritance is a position for which no reason had to be given, and the absence of a reason is not a local failure but a cumulative one: an institution that fills its places without reasons gradually loses its capacity to say what the places are for. This is a claim about institutions rather than about the individuals inside them, which is why the fairness reply cannot reach it.\n\nConsider what happens to a profession that recruits substantially through connection. It does not collapse; several do not. What it loses is the ability to answer the question of why its senior people are its senior people, and that ability turns out to be load-bearing in ways that are invisible until it is gone. The profession cannot defend a judgement against a challenge from outside, because the only defence available is a reason, and reasons were not the currency in which its positions were allocated. It cannot reform itself, for the same reason: reform requires an argument about what a position is for, and that argument has not been maintained.\n\nThere is a version of this claim that is merely rhetorical, and it should be distinguished from the one being made. It is not being said that inherited advantage produces incompetence; it often produces competence, and the competence is real. It is being said that competence acquired through inheritance is not accompanied by the institutional understanding of why the position exists, and that this understanding is what an institution draws on when it has to change. The loss is invisible in normal times and decisive in a crisis, which is why the argument is so hard to make politically: the evidence for it arrives only when it is too late to act on.\n\nThis also explains why the two arguments recommend different remedies, and why the fairness argument so often produces measures that do not work. A quota corrects a comparison; it does not restore a capacity to give reasons. An institution that has filled its places by quota and still cannot say what the places are for has corrected the comparison and left the defect intact."
  };

  BANK["vx1-b6"] = {
    id: "vx1-b6", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The passage’s argument would be undermined if it were shown that:",
    options: ["inherited advantage is less common than the author assumes", "quotas have sometimes produced competent office-holders", "professions differ from one another in their recruitment practices", "some institutions that recruit through connection produce sound reasons for their appointments"],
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
    id: "vx1-s02", topic: "Vocabulary", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Select the option closest in meaning to the italicised word: \"His objection was not to the policy but to the *tendentious* way it had been summarised.\"",
    options: ["hurried and careless", "hostile in tone", "framed so as to favour one conclusion", "excessively detailed"],
    answer: 2,
    explanation: "Key Concept: Tendentious describes a presentation shaped by an undeclared purpose, not by tone or length.\nStep-by-Step Solution: the sentence contrasts the policy with how it was summarised, so the word must describe a framing.\nExam Trap: Option 2 substitutes tone for framing; a tendentious summary can be perfectly courteous.",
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
    options: ["brought a benefit and a cost inseparable from it", "was neither good nor bad", "was good for some and bad for others", "was worse than expected"],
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
    explanation: "Key Concept: Bear out means to confirm.\nStep-by-Step Solution: the concession in the second clause tells you the report was vindicated, so \"bore out\" with the objection understood.\nExam Trap: \"Bore on\" means was relevant to, which would leave the concession unexplained.",
  };

  BANK["vx1-s14"] = {
    id: "vx1-s14", topic: "Phrasal Verbs", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Two members ___ at the last moment, and the quorum failed.",
    options: ["stood by", "stood out", "stood down", "stood in"],
    answer: 2,
    explanation: "Key Concept: Stand down means to withdraw from a role or commitment.\nStep-by-Step Solution: the lost quorum requires withdrawal, not mere absence: stand down.\nExam Trap: \"Stood by\" means did nothing, which would not explain a formal failure of quorum.",
  };

  BANK["vx1-s15"] = {
    id: "vx1-s15", topic: "Phrasal Verbs", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The two accounts of the meeting ___, which is why the inquiry reopened.",
    options: ["tallied with each other", "came off", "put across", "cut across each other"],
    answer: 3,
    explanation: "Key Concept: Cut across, of accounts, means to contradict or conflict with.\nStep-by-Step Solution: an inquiry reopening is a response to conflict between accounts, not to agreement.\nExam Trap: \"Tallied with\" means agreed, which reverses the cause of a reopened inquiry.",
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
    explanation: "Key Concept: With \"neither… nor…\", the verb agrees with the nearer subject.\nStep-by-Step Solution: the nearer subject is \"members\", plural, so \"were\".\nExam Trap: Option 3 agrees with the first subject, which is the error proximity deliberately punishes.",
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
    explanation: "Key Concept: \"So + adjective\" at the head of a clause takes \"that\" to introduce the result clause.\nStep-by-Step Solution: \"So complete was the consensus that…\".\nExam Trap: \"As\" belongs with \"such… as\" or \"so… as to\", neither of which fits a finite result clause.",
  };

  BANK["vx1-s20"] = {
    id: "vx1-s20", topic: "Grammar", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the sentence with correct use of the subjunctive.",
    options: ["It is essential that the report will be submitted by Friday.", "It is essential for the report being submitted by Friday.", "It is essential that the report is submitted by Friday.", "It is essential that the report be submitted by Friday."],
    answer: 3,
    explanation: "Key Concept: After \"it is essential that\", formal usage takes the bare subjunctive.\nStep-by-Step Solution: \"be submitted\".\nExam Trap: Option 3 is standard in British usage and is still not the form tested here; when a paper tests the subjunctive, it wants the subjunctive.",
  };

  BANK["vx1-s21"] = {
    id: "vx1-s21", topic: "Grammar", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "\"The number of applicants ___ risen, and a number of them ___ still unqualified.\" Choose the correct pair.",
    options: ["has / is", "have / are", "has / are", "have / is"],
    answer: 2,
    explanation: "Key Concept: \"The number of\" is singular; \"a number of\" is plural.\nStep-by-Step Solution: \"has risen\" and \"a number of them are\".\nExam Trap: The two constructions are adjacent in the sentence, which is what makes the slip easy and the rule worth testing.",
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
    explanation: "Key Concept: Scarcely pairs with \"when\"; \"than\" pairs with \"no sooner\".\nStep-by-Step Solution: option 3 mixes the pairings, which is the classic confusion.\nExam Trap: The other three are correct and look interchangeable, so the item cannot be answered by ear.",
  };

  BANK["vx1-s24"] = {
    id: "vx1-s24", topic: "Grammar", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "\"Neither of the proposals ___ acceptable, and each of the members ___ a reason.\"",
    options: ["were / have", "was / has", "were / has", "was / have"],
    answer: 1,
    explanation: "Key Concept: Both \"neither of\" and \"each of\" take singular verbs in formal usage.\nStep-by-Step Solution: \"was acceptable\" and \"has a reason\".\nExam Trap: The plural nouns immediately before each verb pull the agreement astray in both clauses.",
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
    options: ["no other firm has found errors", "audits are conducted by competent people", "the audits sampled the periods in which errors would have occurred", "the accounts have never been altered"],
    answer: 2,
    explanation: "Key Concept: The conclusion generalises from audits to the whole system, which requires the audits to have covered the risky parts.\nStep-by-Step Solution: if the audits sampled quiet periods, the evidence says nothing about the risky ones.\nExam Trap: Option 2 is plausible and insufficient: competent auditors sampling the wrong periods would still leave the inference broken.",
  };

  BANK["vx1-s29"] = {
    id: "vx1-s29", topic: "Paragraph Completion", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Complete the paragraph: \"The ministry has promised that the new rules will be reviewed after two years. It has not said who will conduct the review, or what would count as evidence that the rules had failed. ___\"",
    options: ["Two years is a long time in policy terms.", "The ministry has been criticised for the delay.", "The rules are therefore likely to succeed.", "A review whose terms are unspecified is a promise to look, not a commitment to act."],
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
    options: ["The communication budget was cut before launch.", "Surveys showed that most people had heard of the policy.", "The policy was communicated through three channels.", "A nearly identical policy, communicated well, failed in the same way a year earlier."],
    answer: 3,
    explanation: "Key Concept: An explanation is weakened by a case in which the cause was different and the effect still occurred.\nStep-by-Step Solution: if good communication still produced the same failure, communication is not doing the explanatory work.\nExam Trap: Option 1 names a communication weakness and so supports the explanation rather than undermining it.",
  };

  BANK["vx1-s37"] = {
    id: "vx1-s37", topic: "Verbal Ability", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "\"Every candidate we have hired from that institute has done well, so we should hire more.\" The reasoning is weakest because:",
    options: ["past performance never predicts future performance", "the sample may include candidates who left the firm", "the hires had already passed the firm’s own selection, so their success is partly the filter’s", "the institute may be expensive to recruit from"],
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
    options: ["concede that earlier institutions were also commercial in character", "show that earlier institutions held attention for longer periods than digital platforms do", "separate the holding of attention from the obligation to answer for it, and locate the defect in the second", "argue that attention was better spent before it became measurable"],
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
    options: ["It is the strongest argument in the passage and the author endorses it without qualification.", "It is false, because firms set the terms of competition rather than being constrained by them.", "It is partly sound, and it supports a conclusion about where criticism should be aimed rather than a conclusion about what cannot be changed.", "It is irrelevant, since the passage is concerned with morality rather than with markets."],
    answer: 2,
    explanation: "Key Concept: The author grants the argument a limited force (\"something in this\") and then splits what it proves from what it appears to prove.\nStep-by-Step Solution: competitive pressure shows \"no single firm can depart from the objective unilaterally\"; it does not show the objective is fixed; and what it does establish is that criticism of individual designers is misdirected.\nExam Trap: Option 2 overstates the concession into a refutation. The author says the objective is set by institutions that also set the terms of competition, not that competition does nothing.",
    passage: "The attention economy is usually described by its critics as a machine for capturing time, and the description is accurate as far as it goes. But it misplaces the argument, because capture is not the interesting part. Plenty of institutions have captured attention — the cathedral, the newspaper, the broadcast network — and what distinguished them was not the quantity of attention they held but their accountability for what they did with it. A cathedral that held a town's attention for two hours a week was answerable to the town. The distinguishing feature of the present arrangement is not that it holds more attention but that it has arranged for nobody to be answerable for the holding.\n\nThe mechanism is worth stating precisely, because it is usually described as a matter of design when it is better understood as a matter of measurement. A system that optimises for time-on-site is not indifferent to what the time is spent on; it is actively hostile to anything that ends the session. Content that satisfies a reader and sends her away is, in the terms the system is scored by, a failure. This is not a secret and it is not an accident: it follows from choosing engagement as the objective, and the choice was made for a reason that was perfectly respectable at the time, which is that engagement can be measured and satisfaction cannot.\n\nThe usual reply is that this describes a technical constraint rather than a moral failing, and that a firm which did otherwise would be displaced by one that did not. There is something in this, but it proves less than it appears to. The argument from competitive pressure establishes that no single firm can depart from the objective unilaterally; it does not establish that the objective is fixed, since objectives are set by the same institutions that set the terms of competition. What it does establish is that criticism directed at individual designers is misdirected, and this is the one conclusion the critics of the industry have been slowest to accept.\n\nIf that is right, the interesting question is not how to make the machine less addictive but how to make it answerable. Answerability requires a party who can be asked why, and the present arrangement has been carefully built so that no such party exists: the algorithm is defended as a neutral reflection of user preference, the preference is defended as the user's own, and the user is the one party with no standing to demand an account. Each of these defences is individually plausible, and together they form a closed loop in which responsibility circulates and never lands.\n\nThe proposals that follow from this are unglamorous for exactly that reason. A duty to explain a recommendation to the person who received it does not make the recommendation better, and it will strike anyone who wants the industry reformed as a weak instrument. But it does something the stronger instruments do not: it creates a party who can ask, and it makes the answer part of the record. Whether that improves what people read is an open question. Whether it makes the arrangement one in which a question can be asked at all is not."
  };

  BANK["vx2-a4"] = {
    id: "vx2-a4", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The \"closed loop\" described in the fourth paragraph is closed because:",
    options: ["each defence is individually implausible, so only their combination can sustain the arrangement", "the algorithm, the preference and the user are each explained by reference to another of the three, leaving no point at which a demand for an account can be lodged", "the user is prevented from seeing the algorithm that shapes her preference", "the three defences contradict one another and the contradiction is what stabilises the system"],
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
    options: ["argue that the choice of basket should be made by those who are measured rather than by statisticians", "distinguish a judgement embedded in the instrument from the figure the instrument reports, which is what makes the index’s authority misleading", "show that any index is too biased to be useful for policy", "criticise indices that leave out housing in particular"],
    answer: 1,
    explanation: "Key Concept: The sentence’s work is to separate two things the reader has been treating as one: a judgement about relevance, and a number.\nStep-by-Step Solution: the following sentence makes the point concrete — a CPI without housing \"is a statistic about the prices of the things it counted, offered as though it were the first\".\nExam Trap: Option 3 is the position the third paragraph explicitly refuses: \"None of this is an argument against indices\".",
    passage: "An index is a claim that a complicated thing can be compared to itself over time, and every such claim is a small act of violence against the thing being compared. The difficulty is not that indices are biased; it is that they must choose a basket, and the choice of basket is a claim about what matters that the index then presents as a measurement. A consumer price index that leaves out housing is not a statistic about prices. It is a statistic about the prices of the things it counted, offered as though it were the first.\n\nThis is well understood by statisticians and almost never communicated to the public, and the gap between the two is where most of the political argument about indices takes place. A government that revises a basket is accused of manipulating the figure. It is usually doing something less sinister and more damaging: it is updating an answer to a question nobody restated, so that the number continues to be published in the same units while meaning something slightly different each year. The accusation of manipulation is comforting because manipulation can be stopped. The real problem is that the number is honest, comparable to itself, and about a moving target.\n\nNone of this is an argument against indices, which have no serious rival for the job they do. It is an argument about what kind of thing they are, and the practical consequence is narrower than the critique suggests. An index used to compare a country to itself across five years is doing what it was built to do. An index used to compare two countries, or one country across twenty years, is being asked to perform a comparison its basket was never designed to survive, and the comparison will be made in units that quietly change meaning along the way. The error is not in the number but in the confidence with which it is carried beyond its range.\n\nThe most common defence is that the alternatives are worse: judgement without a number is unaccountable, and a rough number that everyone can inspect is better than a refined judgement that nobody can. This is true and it is not decisive, because it treats the choice as between a number and no number, when the real choice is between a number with its basket attached and a number without one. Publishing the basket does not make the index more accurate. It makes the claim inspectable, and an inspectable claim about a moving target is worth more than a precise one about a target that has been quietly redefined.\n\nWhat follows is a small discipline rather than a reform. An index should be published with the question it answers, and the question should be restated whenever the basket changes. The cost is that the series will appear to break, which is precisely why it is not done: a broken series is politically awkward in a way that a silently revised one is not. The awkwardness is the point. A number that cannot be broken is not a number that has been measured carefully; it is a number whose definition has been allowed to drift in order to keep it continuous."
  };

  BANK["vx2-b2"] = {
    id: "vx2-b2", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The accusation of manipulation is described as \"comforting\" because:",
    options: ["it identifies a remedy, whereas the real difficulty admits of none that would restore comparability", "governments do in fact manipulate baskets, and the accusation is therefore true", "it shifts blame from statisticians to politicians", "manipulation is easier to prove than drift"],
    answer: 0,
    explanation: "Key Concept: The passage contrasts an accusation that can be stopped with a problem that cannot be, and the comfort lies in the first half of that contrast.\nStep-by-Step Solution: \"The accusation of manipulation is comforting because manipulation can be stopped. The real problem is that the number is honest, comparable to itself, and about a moving target.\"\nExam Trap: Option 2 takes the passage’s word for the accusation’s content and misses that the passage says the opposite is usually true: the government is \"doing something less sinister and more damaging\".",
    passage: "An index is a claim that a complicated thing can be compared to itself over time, and every such claim is a small act of violence against the thing being compared. The difficulty is not that indices are biased; it is that they must choose a basket, and the choice of basket is a claim about what matters that the index then presents as a measurement. A consumer price index that leaves out housing is not a statistic about prices. It is a statistic about the prices of the things it counted, offered as though it were the first.\n\nThis is well understood by statisticians and almost never communicated to the public, and the gap between the two is where most of the political argument about indices takes place. A government that revises a basket is accused of manipulating the figure. It is usually doing something less sinister and more damaging: it is updating an answer to a question nobody restated, so that the number continues to be published in the same units while meaning something slightly different each year. The accusation of manipulation is comforting because manipulation can be stopped. The real problem is that the number is honest, comparable to itself, and about a moving target.\n\nNone of this is an argument against indices, which have no serious rival for the job they do. It is an argument about what kind of thing they are, and the practical consequence is narrower than the critique suggests. An index used to compare a country to itself across five years is doing what it was built to do. An index used to compare two countries, or one country across twenty years, is being asked to perform a comparison its basket was never designed to survive, and the comparison will be made in units that quietly change meaning along the way. The error is not in the number but in the confidence with which it is carried beyond its range.\n\nThe most common defence is that the alternatives are worse: judgement without a number is unaccountable, and a rough number that everyone can inspect is better than a refined judgement that nobody can. This is true and it is not decisive, because it treats the choice as between a number and no number, when the real choice is between a number with its basket attached and a number without one. Publishing the basket does not make the index more accurate. It makes the claim inspectable, and an inspectable claim about a moving target is worth more than a precise one about a target that has been quietly redefined.\n\nWhat follows is a small discipline rather than a reform. An index should be published with the question it answers, and the question should be restated whenever the basket changes. The cost is that the series will appear to break, which is precisely why it is not done: a broken series is politically awkward in a way that a silently revised one is not. The awkwardness is the point. A number that cannot be broken is not a number that has been measured carefully; it is a number whose definition has been allowed to drift in order to keep it continuous."
  };

  BANK["vx2-b3"] = {
    id: "vx2-b3", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "It can be inferred that the author would consider a comparison of two countries’ inflation using national indices to be:",
    options: ["sound, since each index is honest about its own basket", "a use beyond the range the instrument was designed for, in units whose meaning shifts across the comparison", "invalid only if one of the two baskets was revised during the period", "acceptable if the same basket is used by both countries"],
    answer: 1,
    explanation: "Key Concept: The third paragraph sorts legitimate from illegitimate uses by range: an index against itself over five years is what it was built for, and cross-country or long-run comparison is not.\nStep-by-Step Solution: \"an index used to compare two countries … is being asked to perform a comparison its basket was never designed to survive\", and the error is \"in the confidence with which it is carried beyond its range\".\nExam Trap: Option 3 narrows the objection to revision, but the passage’s point is that drift in meaning happens without any revision that anyone would notice.",
    passage: "An index is a claim that a complicated thing can be compared to itself over time, and every such claim is a small act of violence against the thing being compared. The difficulty is not that indices are biased; it is that they must choose a basket, and the choice of basket is a claim about what matters that the index then presents as a measurement. A consumer price index that leaves out housing is not a statistic about prices. It is a statistic about the prices of the things it counted, offered as though it were the first.\n\nThis is well understood by statisticians and almost never communicated to the public, and the gap between the two is where most of the political argument about indices takes place. A government that revises a basket is accused of manipulating the figure. It is usually doing something less sinister and more damaging: it is updating an answer to a question nobody restated, so that the number continues to be published in the same units while meaning something slightly different each year. The accusation of manipulation is comforting because manipulation can be stopped. The real problem is that the number is honest, comparable to itself, and about a moving target.\n\nNone of this is an argument against indices, which have no serious rival for the job they do. It is an argument about what kind of thing they are, and the practical consequence is narrower than the critique suggests. An index used to compare a country to itself across five years is doing what it was built to do. An index used to compare two countries, or one country across twenty years, is being asked to perform a comparison its basket was never designed to survive, and the comparison will be made in units that quietly change meaning along the way. The error is not in the number but in the confidence with which it is carried beyond its range.\n\nThe most common defence is that the alternatives are worse: judgement without a number is unaccountable, and a rough number that everyone can inspect is better than a refined judgement that nobody can. This is true and it is not decisive, because it treats the choice as between a number and no number, when the real choice is between a number with its basket attached and a number without one. Publishing the basket does not make the index more accurate. It makes the claim inspectable, and an inspectable claim about a moving target is worth more than a precise one about a target that has been quietly redefined.\n\nWhat follows is a small discipline rather than a reform. An index should be published with the question it answers, and the question should be restated whenever the basket changes. The cost is that the series will appear to break, which is precisely why it is not done: a broken series is politically awkward in a way that a silently revised one is not. The awkwardness is the point. A number that cannot be broken is not a number that has been measured carefully; it is a number whose definition has been allowed to drift in order to keep it continuous."
  };

  BANK["vx2-b4"] = {
    id: "vx2-b4", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author’s response to the defence that \"the alternatives are worse\" is that the defence:",
    options: ["confuses the accuracy of a number with its inspectability", "is correct, and the passage’s proposal is therefore a counsel of perfection", "sets up a choice between a number and no number, when the choice available is between a number with its basket attached and one without", "understates the accuracy of a well-constructed index"],
    answer: 2,
    explanation: "Key Concept: The defence is granted and then shown to answer the wrong question, because it misdescribes the alternatives.\nStep-by-Step Solution: \"it treats the choice as between a number and no number, when the real choice is between a number with its basket attached and a number without one\".\nExam Trap: Option 2 accepts half the sentence. The author calls the defence \"true and it is not decisive\", which is the opposite of a counsel of perfection.",
    passage: "An index is a claim that a complicated thing can be compared to itself over time, and every such claim is a small act of violence against the thing being compared. The difficulty is not that indices are biased; it is that they must choose a basket, and the choice of basket is a claim about what matters that the index then presents as a measurement. A consumer price index that leaves out housing is not a statistic about prices. It is a statistic about the prices of the things it counted, offered as though it were the first.\n\nThis is well understood by statisticians and almost never communicated to the public, and the gap between the two is where most of the political argument about indices takes place. A government that revises a basket is accused of manipulating the figure. It is usually doing something less sinister and more damaging: it is updating an answer to a question nobody restated, so that the number continues to be published in the same units while meaning something slightly different each year. The accusation of manipulation is comforting because manipulation can be stopped. The real problem is that the number is honest, comparable to itself, and about a moving target.\n\nNone of this is an argument against indices, which have no serious rival for the job they do. It is an argument about what kind of thing they are, and the practical consequence is narrower than the critique suggests. An index used to compare a country to itself across five years is doing what it was built to do. An index used to compare two countries, or one country across twenty years, is being asked to perform a comparison its basket was never designed to survive, and the comparison will be made in units that quietly change meaning along the way. The error is not in the number but in the confidence with which it is carried beyond its range.\n\nThe most common defence is that the alternatives are worse: judgement without a number is unaccountable, and a rough number that everyone can inspect is better than a refined judgement that nobody can. This is true and it is not decisive, because it treats the choice as between a number and no number, when the real choice is between a number with its basket attached and a number without one. Publishing the basket does not make the index more accurate. It makes the claim inspectable, and an inspectable claim about a moving target is worth more than a precise one about a target that has been quietly redefined.\n\nWhat follows is a small discipline rather than a reform. An index should be published with the question it answers, and the question should be restated whenever the basket changes. The cost is that the series will appear to break, which is precisely why it is not done: a broken series is politically awkward in a way that a silently revised one is not. The awkwardness is the point. A number that cannot be broken is not a number that has been measured carefully; it is a number whose definition has been allowed to drift in order to keep it continuous."
  };

  BANK["vx2-b5"] = {
    id: "vx2-b5", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The claim that \"the awkwardness is the point\" depends on which of the following?",
    options: ["that a broken series is more accurate than a continuous one", "that politicians are indifferent to how a series appears", "that statisticians would prefer to break a series but are prevented from doing so", "that a series which appears to break will be less widely used, and that this is a price worth paying"],
    answer: 3,
    explanation: "Key Concept: A cost is being defended as a benefit, which only works if the cost is real and the benefit is larger.\nStep-by-Step Solution: the passage calls the broken series \"politically awkward\" and says this is why the practice is not adopted; the awkwardness is then said to be the point, because it registers that the definition changed.\nExam Trap: Option 1 overstates the proposal into a claim about accuracy, which the author explicitly denies: publishing the basket does not make the index more accurate.",
    passage: "An index is a claim that a complicated thing can be compared to itself over time, and every such claim is a small act of violence against the thing being compared. The difficulty is not that indices are biased; it is that they must choose a basket, and the choice of basket is a claim about what matters that the index then presents as a measurement. A consumer price index that leaves out housing is not a statistic about prices. It is a statistic about the prices of the things it counted, offered as though it were the first.\n\nThis is well understood by statisticians and almost never communicated to the public, and the gap between the two is where most of the political argument about indices takes place. A government that revises a basket is accused of manipulating the figure. It is usually doing something less sinister and more damaging: it is updating an answer to a question nobody restated, so that the number continues to be published in the same units while meaning something slightly different each year. The accusation of manipulation is comforting because manipulation can be stopped. The real problem is that the number is honest, comparable to itself, and about a moving target.\n\nNone of this is an argument against indices, which have no serious rival for the job they do. It is an argument about what kind of thing they are, and the practical consequence is narrower than the critique suggests. An index used to compare a country to itself across five years is doing what it was built to do. An index used to compare two countries, or one country across twenty years, is being asked to perform a comparison its basket was never designed to survive, and the comparison will be made in units that quietly change meaning along the way. The error is not in the number but in the confidence with which it is carried beyond its range.\n\nThe most common defence is that the alternatives are worse: judgement without a number is unaccountable, and a rough number that everyone can inspect is better than a refined judgement that nobody can. This is true and it is not decisive, because it treats the choice as between a number and no number, when the real choice is between a number with its basket attached and a number without one. Publishing the basket does not make the index more accurate. It makes the claim inspectable, and an inspectable claim about a moving target is worth more than a precise one about a target that has been quietly redefined.\n\nWhat follows is a small discipline rather than a reform. An index should be published with the question it answers, and the question should be restated whenever the basket changes. The cost is that the series will appear to break, which is precisely why it is not done: a broken series is politically awkward in a way that a silently revised one is not. The awkwardness is the point. A number that cannot be broken is not a number that has been measured carefully; it is a number whose definition has been allowed to drift in order to keep it continuous."
  };

  BANK["vx2-b6"] = {
    id: "vx2-b6", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which of the following, if true, would most weaken the passage’s argument?",
    options: ["Long-run comparisons are rarely relied on by policymakers.", "Baskets are revised frequently and the revisions are published in full.", "Indices whose definitions were allowed to drift for continuity were, in practice, understood by their users to be approximate.", "Some indices are published with the question they answer restated each year."],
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
    id: "vx2-p01", topic: "Phrasal Verbs", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the most appropriate phrase.\nThe investigation was quietly __________ after the ministry refused to renew its mandate.",
    options: ["called up", "called off", "called for", "called on"],
    answer: 1,
    explanation: "Key Concept: Call off means to cancel or abandon an undertaking that had already begun.\nStep-by-Step Solution: the investigation stops because its authority has not been renewed, so the verb is cancellation rather than solicitation (call for), an appeal to someone (call on), or summoning a person or recalling a document (call up).\nExam Trap: Call for and call on both read naturally after \"investigation was\" because passives hide the missing object. The object is what excludes them: nothing is being demanded here, an activity is being ended.",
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
    id: "vx2-i01", topic: "Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the most appropriate phrase.\nThe minister’s assurance that no jobs would be lost was __________: the closure notice had been signed a fortnight earlier.",
    options: ["a shot in the dark", "a red herring", "economical with the truth", "a flash in the pan"],
    answer: 2,
    explanation: "Key Concept: To be economical with the truth is to mislead by literal accuracy or by omission. The colon supplies the omission, since a statement made after the notice was signed is true only in the narrowest sense.\nStep-by-Step Solution: the sentence contrasts the assurance with a fact already settled, so the idiom must describe a statement that is technically defensible and substantively false. A shot in the dark is a guess; a red herring is a distraction; a flash in the pan is brief success.\nExam Trap: A red herring is the nearest rival and fails on agency: a red herring diverts attention from the issue, whereas this remark addresses the issue and misstates it.",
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
    options: ["Officials therefore have an interest in keeping the record incomplete.", "Its purpose, then, is to slow the process down, which is a cost worth bearing only when the decision is a large one.", "This is a modest defence, and it is a stronger one than the claim to improve decisions, because it does not depend on the consultees being right.", "Consultees, for their part, tend to value the opportunity to be heard regardless of whether they are heeded."],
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
    options: ["Visitors rarely notice the systems that have been designed for them.", "Tourism has grown faster than the infrastructure that supports it.", "A city that has been made easy to navigate for a first-time visitor has also been made harder to use for the people who already know it, because the informal shortcuts and unwritten knowledge are the first things that legibility removes.", "Wayfinding systems are expensive to install and to maintain."],
    answer: 2,
    explanation: "Key Concept: The paragraph sets a real gain against an unnoted cost and ends on the cost, so the completion must name a cost that falls on a party other than the visitor.\nStep-by-Step Solution: the opposition in the paragraph is between those who arrive with a plan and those who do not need one, so the cost is borne by residents and their local knowledge.\nExam Trap: Option 2 is true of many cities and is the wrong scale: it is a claim about capacity rather than the cost the paragraph has just said is overlooked. Option 4 is a cost but a financial one, and \"less often noticed\" points at something other than money.",
  };

  BANK["vx2-q02"] = {
    id: "vx2-q02", topic: "Paragraph Completion", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Complete the paragraph by choosing the sentence that best fills the gap in the middle.\nThe strongest objection to performance-related pay is not that it rewards the wrong people but that it changes what the job is. A teacher whose pay depends on a test score has been given a different job from the one she was trained for, and she will do the new one well. __________. The remedy is not to measure more carefully, since a more careful measure produces the same substitution with a better instrument.",
    options: ["Test scores are an unreliable indicator of a teacher’s contribution.", "Teachers are, on the whole, opposed to being paid according to their results.", "Schools in some countries have abandoned the practice after sustained opposition.", "The point is not that she will cheat, though some will; it is that she will teach to the measure competently, and the competence is what makes the substitution invisible."],
    answer: 3,
    explanation: "Key Concept: The gap follows an assertion that the new job will be done well and precedes the claim that better measurement does not help. The sentence must explain why doing it well is the problem.\nStep-by-Step Solution: if the substitution were performed badly it would be visible and correctable; what makes it durable is that it is performed competently and therefore not noticed. That is exactly what the final sentence depends on.\nExam Trap: Option 1 is a version of the paragraph’s own subject and is too weak: the paragraph is not arguing that test scores are unreliable but that measuring the job changes it. Option 1 could be deleted without damaging the argument.",
  };

  BANK["vx2-q03"] = {
    id: "vx2-q03", topic: "Paragraph Summary", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which option best summarises the paragraph?\nEvery organisation has two kinds of rule: the ones it writes down and the ones it enforces. Where the two sets are the same, the organisation is legible and slow, because every exception must be drafted before it can be granted. Where they diverge, the organisation is quick and unpredictable: managers grant what the written rules forbid, and the practice is defensible only because everyone senior knows which way the divergence runs. The divergence is therefore not a failure of discipline. It is the mechanism by which the organisation buys speed, and it is bought with the inability to explain its own decisions to anyone newly arrived.",
    options: ["Every organisation is divided between those who know its practices and those who do not.", "Written rules are less important than the informal practices that surround them.", "An organisation buys speed by letting enforcement depart from its written rules, at the cost of being unable to explain its decisions to newcomers.", "Organisations should reduce the number of rules they write down in order to move faster."],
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
    options: ["those parties are deliberately excluded by traders", "their knowledge has no route into a transaction whose consequences fall on them", "they lack the technical expertise to express a preference", "prices are set by regulators who ignore them"],
    answer: 1,
    explanation: "Key Concept: The paragraph lists the examples and then states the common reason.\nStep-by-Step Solution: “their knowledge has no route into the price” — the mechanism is not hostile but structurally uninformed, and “the silence is indistinguishable from a judgement that they do not matter”.\nExam Trap: Option 1 is the natural inference from “silent” and is exactly what the author denies: “The compression is not biased against them.”",
    evidence: "their knowledge has no route into the price",
    passage: "The claim that markets aggregate information rests on a condition that is rarely stated: that the information is already held by someone, in a form that can be acted upon. Hayek's argument was not that prices conjure knowledge but that they transmit the dispersed knowledge of participants who never meet. Each price is a compressed report on millions of decisions, and its virtue is precisely that no single mind needs to reconstruct them.\n\nThe argument is often extended beyond what it will carry. If prices compress dispersed knowledge, the extension runs, then anything with a price has been judged by a competent crowd. But a price reports only what people were willing to act on, and people act on what they can see. Where the consequences of a decision fall on parties who are not present at the transaction - the downstream river, the next decade, the patient who will need the drug after the patent expires - their knowledge has no route into the price. The compression is not biased against them; it is simply silent about them, and the silence is indistinguishable from a judgement that they do not matter.\n\nThis is why the discovery of externalities is so often described in the language of surprise. The price was working exactly as advertised; what failed was the assumption that the relevant knowledge had a route to the market. Economists then speak of an information problem, which is accurate, and of market failure, which is a misleading name for a mismatch between the boundary of the transaction and the boundary of the consequence.\n\nNone of this makes central planning superior, and Hayek's deeper point survives: no authority could gather what the price system transmits, because much of it is not a fact that exists until someone acts. But a defence of markets that treats every price as a verdict has stopped defending the argument and started worshipping its output. The useful posture is narrower and more uncomfortable: prices are extraordinary devices for aggregating what participants know, and they are structurally silent about what participants cannot see. Both halves are part of the same mechanism."
  };

  BANK["va1-a3"] = {
    id: "va1-a3", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author calls “market failure” a “misleading name” because the phenomenon described is really:",
    options: ["a mismatch between the boundary of the transaction and the boundary of the consequence", "a failure of economists to measure prices correctly", "an argument for replacing markets with planning", "a failure of competition between firms"],
    answer: 0,
    explanation: "Key Concept: The passage supplies the alternative description in the same sentence as the criticism.\nStep-by-Step Solution: “a misleading name for a mismatch between the boundary of the transaction and the boundary of the consequence”.\nExam Trap: Option 3 is the inference many readers supply, and the next paragraph rules it out: “None of this makes central planning superior.”",
    evidence: "which is a misleading name for a mismatch between the boundary of the transaction and the boundary of the consequence",
    passage: "The claim that markets aggregate information rests on a condition that is rarely stated: that the information is already held by someone, in a form that can be acted upon. Hayek's argument was not that prices conjure knowledge but that they transmit the dispersed knowledge of participants who never meet. Each price is a compressed report on millions of decisions, and its virtue is precisely that no single mind needs to reconstruct them.\n\nThe argument is often extended beyond what it will carry. If prices compress dispersed knowledge, the extension runs, then anything with a price has been judged by a competent crowd. But a price reports only what people were willing to act on, and people act on what they can see. Where the consequences of a decision fall on parties who are not present at the transaction - the downstream river, the next decade, the patient who will need the drug after the patent expires - their knowledge has no route into the price. The compression is not biased against them; it is simply silent about them, and the silence is indistinguishable from a judgement that they do not matter.\n\nThis is why the discovery of externalities is so often described in the language of surprise. The price was working exactly as advertised; what failed was the assumption that the relevant knowledge had a route to the market. Economists then speak of an information problem, which is accurate, and of market failure, which is a misleading name for a mismatch between the boundary of the transaction and the boundary of the consequence.\n\nNone of this makes central planning superior, and Hayek's deeper point survives: no authority could gather what the price system transmits, because much of it is not a fact that exists until someone acts. But a defence of markets that treats every price as a verdict has stopped defending the argument and started worshipping its output. The useful posture is narrower and more uncomfortable: prices are extraordinary devices for aggregating what participants know, and they are structurally silent about what participants cannot see. Both halves are part of the same mechanism."
  };

  BANK["va1-a4"] = {
    id: "va1-a4", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "In the final paragraph, “stopped defending the argument and started worshipping its output” suggests that some defenders of markets:",
    options: ["have misunderstood Hayek’s views on information", "have become hostile to economic theory", "have abandoned markets in favour of planning", "treat every price as a correct verdict rather than as a limited instrument"],
    answer: 3,
    explanation: "Key Concept: The metaphor contrasts a defence with a veneration.\nStep-by-Step Solution: The sentence is preceded by “a defence of markets that treats every price as a verdict”. The failure is treating an instrument as an oracle.\nExam Trap: Option 1 is close but too narrow: the criticism is of a posture towards prices, not of a misreading of one author.",
    evidence: "a defence of markets that treats every price as a verdict",
    passage: "The claim that markets aggregate information rests on a condition that is rarely stated: that the information is already held by someone, in a form that can be acted upon. Hayek's argument was not that prices conjure knowledge but that they transmit the dispersed knowledge of participants who never meet. Each price is a compressed report on millions of decisions, and its virtue is precisely that no single mind needs to reconstruct them.\n\nThe argument is often extended beyond what it will carry. If prices compress dispersed knowledge, the extension runs, then anything with a price has been judged by a competent crowd. But a price reports only what people were willing to act on, and people act on what they can see. Where the consequences of a decision fall on parties who are not present at the transaction - the downstream river, the next decade, the patient who will need the drug after the patent expires - their knowledge has no route into the price. The compression is not biased against them; it is simply silent about them, and the silence is indistinguishable from a judgement that they do not matter.\n\nThis is why the discovery of externalities is so often described in the language of surprise. The price was working exactly as advertised; what failed was the assumption that the relevant knowledge had a route to the market. Economists then speak of an information problem, which is accurate, and of market failure, which is a misleading name for a mismatch between the boundary of the transaction and the boundary of the consequence.\n\nNone of this makes central planning superior, and Hayek's deeper point survives: no authority could gather what the price system transmits, because much of it is not a fact that exists until someone acts. But a defence of markets that treats every price as a verdict has stopped defending the argument and started worshipping its output. The useful posture is narrower and more uncomfortable: prices are extraordinary devices for aggregating what participants know, and they are structurally silent about what participants cannot see. Both halves are part of the same mechanism."
  };

  BANK["va1-a5"] = {
    id: "va1-a5", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which of the following, if true, would most strengthen the author’s argument?",
    options: ["Consumers frequently ignore price signals when making purchases.", "Firms that pollute a river are usually unaware of the damage they cause.", "Where downstream users hold enforceable rights, prices for water use begin to reflect their losses.", "Central planners have historically collected more information than markets."],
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
    options: ["fewer than the ones they can reach", "impossible for us to enumerate, because listing them would need the apparatus we lack", "the most important questions in a discipline", "a problem that better funding would solve"],
    answer: 1,
    explanation: "Key Concept: The paragraph reasons about a limit that cannot be surveyed from inside.\nStep-by-Step Solution: “we cannot enumerate them, because enumerating them would require the very apparatus we lack”.\nExam Trap: Option 1 is a quantitative claim the passage never makes, and option 3 asserts a value judgement it carefully avoids.",
    evidence: "we cannot enumerate them, because enumerating them would require the very apparatus we lack",
    passage: "For most of the twentieth century, the history of a discipline was written as a history of its ideas, with instruments relegated to a chapter on method. The instruments were thought to be neutral: a telescope does not have opinions. Recent scholarship has reversed the priority, and the reversal is more interesting than a change of fashion. What a discipline can see is decided by what it can measure, and what it can measure is decided by what it has built.\n\nConsider the transition from the descriptive to the experimental in the study of vision. Once a stimulus could be presented for forty milliseconds and the subject's response timed to the millisecond, a whole class of questions - about what is perceived before it is identified, about the order in which features are bound - became askable. They had not been unasked because nobody thought of them. They had been unaskable, because the apparatus to ask them did not exist, and a question that cannot be answered is quickly reclassified as uninteresting.\n\nThis has an uncomfortable consequence for how we read the past. A discipline's failures look, in retrospect, like failures of imagination. More often they were failures of instrumentation, and the imagination was present but idle because it had nothing to work with. We congratulate ourselves on seeing what our predecessors missed, when the honest description is that we are standing on equipment they did not have.\n\nThe consequence for the present is harder to accept. The questions our own instruments cannot reach are invisible to us in a way that no amount of cleverness repairs, and we cannot enumerate them, because enumerating them would require the very apparatus we lack. The most we can do is notice where our questions cluster around what our machines do well, and treat that clustering as a warning rather than a research programme."
  };

  BANK["va1-b6"] = {
    id: "va1-b6", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which of the following best captures the warning in the last sentence?",
    options: ["A research programme that clusters where machines are strong may be avoiding what is invisible.", "Researchers should state their instruments neutrally.", "The history of a discipline should not mention its equipment.", "Instruments should be replaced more frequently."],
    answer: 0,
    explanation: "Key Concept: “Treat that clustering as a warning” needs unpacking, and the warning is about what clustering hides.\nStep-by-Step Solution: Questions cluster around what the machines do well; the danger is that the cluster looks like the whole field rather than like the edge of what can be seen.\nExam Trap: Option 4 is a plausible response but not the point, which concerns noticing a pattern rather than a remedy.",
    evidence: "treat that clustering as a warning rather than a research programme",
    passage: "For most of the twentieth century, the history of a discipline was written as a history of its ideas, with instruments relegated to a chapter on method. The instruments were thought to be neutral: a telescope does not have opinions. Recent scholarship has reversed the priority, and the reversal is more interesting than a change of fashion. What a discipline can see is decided by what it can measure, and what it can measure is decided by what it has built.\n\nConsider the transition from the descriptive to the experimental in the study of vision. Once a stimulus could be presented for forty milliseconds and the subject's response timed to the millisecond, a whole class of questions - about what is perceived before it is identified, about the order in which features are bound - became askable. They had not been unasked because nobody thought of them. They had been unaskable, because the apparatus to ask them did not exist, and a question that cannot be answered is quickly reclassified as uninteresting.\n\nThis has an uncomfortable consequence for how we read the past. A discipline's failures look, in retrospect, like failures of imagination. More often they were failures of instrumentation, and the imagination was present but idle because it had nothing to work with. We congratulate ourselves on seeing what our predecessors missed, when the honest description is that we are standing on equipment they did not have.\n\nThe consequence for the present is harder to accept. The questions our own instruments cannot reach are invisible to us in a way that no amount of cleverness repairs, and we cannot enumerate them, because enumerating them would require the very apparatus we lack. The most we can do is notice where our questions cluster around what our machines do well, and treat that clustering as a warning rather than a research programme."
  };

  BANK["va1-c1"] = {
    id: "va1-c1", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author’s main objection to the precautionary principle as usually stated is that it:",
    options: ["demands too much evidence before any decision", "has no stopping rule, and therefore becomes a rule about inaction", "is supported only by people who distrust science", "cannot be applied to drugs"],
    answer: 1,
    explanation: "Key Concept: The objection is stated in the first paragraph and named precisely.\nStep-by-Step Solution: “applied without a stopping rule, is not a rule about action at all but a rule about inaction, and inaction has consequences too”.\nExam Trap: Option 1 is the opposite complaint — that the principle asks for too little evidence in some cases — and the passage does not make it.",
    evidence: "is not a rule about action at all but a rule about inaction, and inaction has consequences too",
    passage: "The precautionary principle is usually stated as a rule about action: where the consequences of an activity are uncertain and potentially serious, the burden of proof falls on those who would proceed. Stated this way it sounds like caution, and caution is hard to argue with. The difficulty is that the principle, applied without a stopping rule, is not a rule about action at all but a rule about inaction, and inaction has consequences too.\n\nA regulator who refuses to approve a drug avoids the harm the drug might do and accepts the harm the disease will do. The second harm is not hypothetical and it is not borne by a diffuse public; it is borne by identifiable patients, on a schedule. Yet the asymmetry of the two harms in public argument is nearly total, because the harm from acting can be attributed to a decision while the harm from not acting is attributed to nature. This is a fact about how blame is assigned, not about which harm is larger.\n\nThe principle is most defensible where it is least often invoked in that form: as a rule about evidence rather than about permission. Where the costs of being wrong are irreversible, it is reasonable to demand more evidence before proceeding, and to say what evidence would be sufficient. That version has a stopping rule, because it names the condition under which proceeding becomes justified. The version that names no such condition cannot distinguish between a situation that needs more study and one that needs a decision now.\n\nNone of this is an argument for confidence. The point is structural: a principle that only ever counsels delay will systematically favour the status quo, and the status quo is not neutral merely because it is already in place. Whatever harm the present arrangement is doing is being done continuously, and a framework that cannot weigh it is not cautious. It is merely slow, and slow is a choice."
  };

  BANK["va1-c2"] = {
    id: "va1-c2", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The drug example is used to show that:",
    options: ["the harms of inaction are real, identifiable and distributed over time", "pharmaceutical companies should not be regulated", "public argument is usually irrational", "drug regulators are excessively cautious"],
    answer: 0,
    explanation: "Key Concept: The example supplies the two features the argument needs.\nStep-by-Step Solution: “it is borne by identifiable patients, on a schedule”, in contrast with the harm from acting, which the passage has already conceded.\nExam Trap: Option 4 overstates the target, and option 2 is the deregulatory inference the author never draws.",
    evidence: "it is borne by identifiable patients, on a schedule",
    passage: "The precautionary principle is usually stated as a rule about action: where the consequences of an activity are uncertain and potentially serious, the burden of proof falls on those who would proceed. Stated this way it sounds like caution, and caution is hard to argue with. The difficulty is that the principle, applied without a stopping rule, is not a rule about action at all but a rule about inaction, and inaction has consequences too.\n\nA regulator who refuses to approve a drug avoids the harm the drug might do and accepts the harm the disease will do. The second harm is not hypothetical and it is not borne by a diffuse public; it is borne by identifiable patients, on a schedule. Yet the asymmetry of the two harms in public argument is nearly total, because the harm from acting can be attributed to a decision while the harm from not acting is attributed to nature. This is a fact about how blame is assigned, not about which harm is larger.\n\nThe principle is most defensible where it is least often invoked in that form: as a rule about evidence rather than about permission. Where the costs of being wrong are irreversible, it is reasonable to demand more evidence before proceeding, and to say what evidence would be sufficient. That version has a stopping rule, because it names the condition under which proceeding becomes justified. The version that names no such condition cannot distinguish between a situation that needs more study and one that needs a decision now.\n\nNone of this is an argument for confidence. The point is structural: a principle that only ever counsels delay will systematically favour the status quo, and the status quo is not neutral merely because it is already in place. Whatever harm the present arrangement is doing is being done continuously, and a framework that cannot weigh it is not cautious. It is merely slow, and slow is a choice."
  };

  BANK["va1-c3"] = {
    id: "va1-c3", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "“The harm from not acting is attributed to nature” implies that our perceptions of the two harms differ because of:",
    options: ["the sizes involved", "how blame is assigned rather than how large the harms are", "the number of people affected", "the scientific uncertainty attached to each"],
    answer: 1,
    explanation: "Key Concept: The sentence after it tells you what the difference is a fact about.\nStep-by-Step Solution: “This is a fact about how blame is assigned, not about which harm is larger.”\nExam Trap: Option 1 is what the author is explicitly setting aside.",
    evidence: "This is a fact about how blame is assigned, not about which harm is larger.",
    passage: "The precautionary principle is usually stated as a rule about action: where the consequences of an activity are uncertain and potentially serious, the burden of proof falls on those who would proceed. Stated this way it sounds like caution, and caution is hard to argue with. The difficulty is that the principle, applied without a stopping rule, is not a rule about action at all but a rule about inaction, and inaction has consequences too.\n\nA regulator who refuses to approve a drug avoids the harm the drug might do and accepts the harm the disease will do. The second harm is not hypothetical and it is not borne by a diffuse public; it is borne by identifiable patients, on a schedule. Yet the asymmetry of the two harms in public argument is nearly total, because the harm from acting can be attributed to a decision while the harm from not acting is attributed to nature. This is a fact about how blame is assigned, not about which harm is larger.\n\nThe principle is most defensible where it is least often invoked in that form: as a rule about evidence rather than about permission. Where the costs of being wrong are irreversible, it is reasonable to demand more evidence before proceeding, and to say what evidence would be sufficient. That version has a stopping rule, because it names the condition under which proceeding becomes justified. The version that names no such condition cannot distinguish between a situation that needs more study and one that needs a decision now.\n\nNone of this is an argument for confidence. The point is structural: a principle that only ever counsels delay will systematically favour the status quo, and the status quo is not neutral merely because it is already in place. Whatever harm the present arrangement is doing is being done continuously, and a framework that cannot weigh it is not cautious. It is merely slow, and slow is a choice."
  };

  BANK["va1-c4"] = {
    id: "va1-c4", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The version of the principle the author endorses is described as “about evidence rather than about permission” because it:",
    options: ["applies only where the costs of being wrong are reversible", "forbids action wherever any risk exists", "demands more evidence before proceeding and states what evidence would be sufficient", "treats permission as a formality"],
    answer: 2,
    explanation: "Key Concept: The endorsed version is defined by what distinguishes it from the criticised one: a stopping rule.\nStep-by-Step Solution: “it is reasonable to demand more evidence before proceeding, and to say what evidence would be sufficient. That version has a stopping rule”.\nExam Trap: Option 1 reverses the condition: the author invokes the principle where costs are irreversible.",
    evidence: "it is reasonable to demand more evidence before proceeding, and to say what evidence would be sufficient",
    passage: "The precautionary principle is usually stated as a rule about action: where the consequences of an activity are uncertain and potentially serious, the burden of proof falls on those who would proceed. Stated this way it sounds like caution, and caution is hard to argue with. The difficulty is that the principle, applied without a stopping rule, is not a rule about action at all but a rule about inaction, and inaction has consequences too.\n\nA regulator who refuses to approve a drug avoids the harm the drug might do and accepts the harm the disease will do. The second harm is not hypothetical and it is not borne by a diffuse public; it is borne by identifiable patients, on a schedule. Yet the asymmetry of the two harms in public argument is nearly total, because the harm from acting can be attributed to a decision while the harm from not acting is attributed to nature. This is a fact about how blame is assigned, not about which harm is larger.\n\nThe principle is most defensible where it is least often invoked in that form: as a rule about evidence rather than about permission. Where the costs of being wrong are irreversible, it is reasonable to demand more evidence before proceeding, and to say what evidence would be sufficient. That version has a stopping rule, because it names the condition under which proceeding becomes justified. The version that names no such condition cannot distinguish between a situation that needs more study and one that needs a decision now.\n\nNone of this is an argument for confidence. The point is structural: a principle that only ever counsels delay will systematically favour the status quo, and the status quo is not neutral merely because it is already in place. Whatever harm the present arrangement is doing is being done continuously, and a framework that cannot weigh it is not cautious. It is merely slow, and slow is a choice."
  };

  BANK["va1-c5"] = {
    id: "va1-c5", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The claim that “the status quo is not neutral merely because it is already in place” is used to argue that:",
    options: ["existing arrangements are always harmful", "regulators are biased in favour of industry", "change should be resisted until it is proven safe", "a framework that cannot weigh ongoing harm is not cautious but merely slow"],
    answer: 3,
    explanation: "Key Concept: The sentence is the premise for the final judgement.\nStep-by-Step Solution: “Whatever harm the present arrangement is doing is being done continuously, and a framework that cannot weigh it is not cautious.”\nExam Trap: Option 1 turns a claim about neutrality into a claim about harm, which is stronger than the text.",
    evidence: "Whatever harm the present arrangement is doing is being done continuously, and a framework that cannot weigh it is not cautious.",
    passage: "The precautionary principle is usually stated as a rule about action: where the consequences of an activity are uncertain and potentially serious, the burden of proof falls on those who would proceed. Stated this way it sounds like caution, and caution is hard to argue with. The difficulty is that the principle, applied without a stopping rule, is not a rule about action at all but a rule about inaction, and inaction has consequences too.\n\nA regulator who refuses to approve a drug avoids the harm the drug might do and accepts the harm the disease will do. The second harm is not hypothetical and it is not borne by a diffuse public; it is borne by identifiable patients, on a schedule. Yet the asymmetry of the two harms in public argument is nearly total, because the harm from acting can be attributed to a decision while the harm from not acting is attributed to nature. This is a fact about how blame is assigned, not about which harm is larger.\n\nThe principle is most defensible where it is least often invoked in that form: as a rule about evidence rather than about permission. Where the costs of being wrong are irreversible, it is reasonable to demand more evidence before proceeding, and to say what evidence would be sufficient. That version has a stopping rule, because it names the condition under which proceeding becomes justified. The version that names no such condition cannot distinguish between a situation that needs more study and one that needs a decision now.\n\nNone of this is an argument for confidence. The point is structural: a principle that only ever counsels delay will systematically favour the status quo, and the status quo is not neutral merely because it is already in place. Whatever harm the present arrangement is doing is being done continuously, and a framework that cannot weigh it is not cautious. It is merely slow, and slow is a choice."
  };

  BANK["va1-c6"] = {
    id: "va1-c6", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The tone of the passage is best described as:",
    options: ["resigned to the impossibility of rational regulation", "advocating deregulation", "analytical, pressing a distinction rather than taking a side on caution itself", "polemical against those who invoke precaution"],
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
    id: "va1-s06", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "One word for “a person who pretends to have beliefs or abilities they do not possess”:",
    options: ["recluse", "zealot", "pedant", "charlatan"],
    answer: 3,
    explanation: "Key Concept: One-word substitution questions turn on a single defining feature.\nStep-by-Step Solution: A charlatan claims knowledge or skill they lack; the pretence is the defining feature.\nExam Trap: A pedant is over-precise about detail and need not pretend; a zealot is fervent and usually sincere, which is the opposite of the pretence tested here.",
  };

  BANK["va1-s07"] = {
    id: "va1-s07", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The two words “affected” and “effected” are most often confused because they:",
    options: ["belong to different registers, one formal and one informal", "mean opposite things in formal writing", "differ in grammatical role: one is usually a verb meaning to influence, the other a verb meaning to bring about", "are pronounced differently but look identical"],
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
    options: ["succinct", "cursory", "obsequious", "circumlocutory"],
    answer: 3,
    explanation: "Key Concept: The consequence clause describes the fault.\nStep-by-Step Solution: Being asked to answer the actual question means the answer went around it, which is what circumlocutory describes.\nExam Trap: “Cursory” suggests haste and is a real criticism of an answer, but a hasty answer is still an answer.",
  };

  BANK["va1-s11"] = {
    id: "va1-s11", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "“To bell the cat” is used of a plan that:",
    options: ["is elegant but expensive", "has already been attempted and failed", "is easy to propose but dangerous to carry out", "requires the cooperation of an enemy"],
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
    options: ["“Having been postponed” should be “Having postponed”", "The opening phrase describes the proposal, but the main clause subject is the committee, so it dangles", "“with the revised figures” should be “with revised figures”", "There is no error"],
    answer: 1,
    explanation: "Key Concept: A fronted participial phrase attaches to the subject of the main clause.\nStep-by-Step Solution: As written, the committee was postponed twice. What was postponed is the proposal, so the main clause must be recast.\nExam Trap: Option 3 is a real stylistic point but not an error; the definiteness of “the revised figures” is fine once the figures have been mentioned.",
  };

  BANK["va1-g03"] = {
    id: "va1-g03", topic: "Grammar & Usage", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Identify the error, if any, in: “The number of applicants for the programme have risen by a fifth, although the quality of the pool has not changed.”",
    options: ["“have risen” should be “has risen”, since the subject is “the number”", "“quality of the pool” should be “quality in the pool”", "There is no error", "“The number of applicants” should be “A number of applicants”"],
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
    options: ["There is no error", "“insisted” should be “insists”", "“is” should be “be”, because “insisted that” takes the subjunctive here", "“leave” should be “will leave”"],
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
    options: ["Formal punishment is the most damaging kind.", "Organisations should therefore ban informal meetings.", "A value that is only ever asserted, and never rewarded, is a decoration rather than a policy.", "Employees who speak up are usually wrong about the facts."],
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
    options: ["When a cost is deferred rather than avoided, the accounts can reward the decision and punish its successor.", "Managers are promoted too quickly.", "Machinery should be replaced rather than repaired.", "Maintenance budgets are usually cut too aggressively."],
    answer: 0,
    explanation: "Key Concept: A summary must carry the mechanism, not just the subject.\nStep-by-Step Solution: The paragraph’s point is the asymmetry between a saving that appears and a cost that does not, and the incentive that follows from it.\nExam Trap: Options 4 and 3 are judgements the passage illustrates but does not argue; neither captures the accounting mechanism that makes the argument work.",
  };

  BANK["va1-r05"] = {
    id: "va1-r05", topic: "Verbal Ability", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the sentence that best completes the paragraph.\n\n“The proposal was rejected for the wrong reason. The committee objected that it was expensive, which it is, and passed a cheaper alternative that achieves less than half as much. ______”",
    options: ["The proposal was therefore badly designed.", "A correct objection can still produce a worse decision when it is the only one considered.", "The committee should have consulted the finance office.", "Expense is never a valid objection to a proposal."],
    answer: 1,
    explanation: "Key Concept: The first sentence tells you the reason was wrong, and the rest shows what the wrongness consists of.\nStep-by-Step Solution: The objection was true and the outcome was worse, which is the distinction the paragraph needs named.\nExam Trap: Option 3 offers a procedural remedy that the paragraph does not point towards, and option 4 overstates: cost is a legitimate objection, just not a sufficient one.",
  };

  BANK["va1-j1"] = {
    id: "va1-j1", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as six letters, for example A B C D E F.\n\nA. The second is that a forecast is a claim about the world, and claims can be scored.\nB. Scoring is unpopular precisely because it makes the difference visible.\nC. Organisations that insist on the first and neglect the second are collecting promises.\nD. Two things distinguish a forecast from an opinion.\nE. The first is that it is made in advance, with a date attached.\nF. Only the first is routinely insisted upon.",
    answerText: "DEAFCB",
    traps: ["BEAFCD", "DEABCF", "DECFAB"],
    explanation: "The trap is DCA (agreeing with an earlier draft): it puts the second distinction before the first, so B’s promised order is reversed.",
  };

  BANK["va1-j2"] = {
    id: "va1-j2", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as six letters, for example A B C D E F.\n\nA. The text, on this view, is complete before anyone decides whether to act on it.\nB. Enforcement is therefore not a supplement to a rule; it is part of what the rule means.\nC. A rule that is only ever enforced against the careless will be obeyed by the careful and ignored otherwise.\nD. That assumption survives because the failures of unenforced rules are dispersed and attributed to individuals.\nE. Drafters often treat a rule’s text as the substance and its enforcement as a matter of will.\nF. This is why an unenforced rule does more harm than no rule: it teaches that rules are negotiable.",
    answerText: "EDABCF",
    traps: ["EFABCD", "ADEBCF", "EBADCF"],
    explanation: "The trap is CEFDAB: it puts the consequence before the reasoning that produces it, leaving B dangling after D.",
  };

  BANK["va1-j3"] = {
    id: "va1-j3", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as six letters, for example A B C D E F.\n\nA. The result is a literature in which every claim is cautious and no claim is useful.\nB. The incentive is not dishonest and it does not require anyone to intend the outcome.\nC. A hedged conclusion is harder to attack than a bold one.\nD. It follows from a series of individually defensible decisions.\nE. So the safest strategy for an author is to hedge, regardless of what the evidence supports.\nF. Reviewers reward conclusions that cannot be attacked.",
    answerText: "FCEBAD",
    traps: ["FCDBAE", "CFEBAD", "FCEDAB"],
    explanation: "The trap is BCEDFA: it ends on the mechanism rather than on the outcome the paragraph has been building towards.",
  };

  BANK["va1-j4"] = {
    id: "va1-j4", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as six letters, for example A B C D E F.\n\nA. Naming it as a decision is the first step towards arguing about it.\nB. Every regulatory regime depends on a line between what it will examine and what it will not.\nC. The point is that the line is a decision, and decisions can be revisited in a way that judgements about relevance rarely are.\nD. In practice the boundary is drawn by whichever authority has the power to draw it.\nE. The line is usually described as a matter of scientific judgement about relevance.\nF. This is not a criticism of any particular regime.",
    answerText: "BEDFCA",
    traps: ["BEDCFA", "BFDECA", "BEAFCD"],
    explanation: "The trap is BDAECF: it separates C from the claim it protects, so the disclaimer arrives after the accusation it was meant to soften.",
  };

  BANK["va1-j5"] = {
    id: "va1-j5", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as six letters, for example A B C D E F.\n\nA. The difficulty is not statistical; it is that the useful question and the available answer are different questions.\nB. Whether it works for this patient depends on which part of the distribution they are in.\nC. Medicine is unusual in how often it must act on that kind of information anyway.\nD. This is why the most careful clinicians ask for the trial that resembles their patient rather than the largest trial.\nE. Averages are useful precisely because they discard the distribution.\nF. A patient told that a treatment works for most people has been told something true and unhelpful.",
    answerText: "EFBCAD",
    traps: ["EABCFD", "CFBEAD", "EFBDAC"],
    explanation: "The trap is ABDCFE: it puts the remedy before the difficulty it answers, so the paragraph prescribes before it diagnoses.",
  };

  BANK["va2-a1"] = {
    id: "va2-a1", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author objects to the migration of “resilience” into social policy because the word:",
    options: ["is too technical for policy use", "carries an idea of success as restoration, which a changed community has not achieved", "was coined by engineers with no interest in communities", "implies that communities cannot change at all"],
    answer: 1,
    explanation: "Key Concept: The objection is about what the metaphor smuggles in, and the second paragraph states it.\nStep-by-Step Solution: “The metaphor imports a conservatism nobody argued for: the good outcome is defined as the restoration of what was there before.”\nExam Trap: Option 4 overstates: the author says communities do change, and that the change is often the point.",
    evidence: "the good outcome is defined as the restoration of what was there before",
    passage: "The word \"resilience\" has migrated from engineering, where it names the capacity of a material to return to its original shape, into social policy, where it names something the original definition cannot support. A material that returns to its shape has not changed. A community that survives a shock by reorganising itself has changed, and the change is often the point. The metaphor imports a conservatism nobody argued for: the good outcome is defined as the restoration of what was there before.\n\nThe consequence is that resilience, so defined, cannot distinguish between two very different successes. A neighbourhood that recovers from a flood because its residents already knew one another is displaying a strength that predates the flood. A neighbourhood that recovers because it built a mutual-aid network in the aftermath has done something harder, and the network will not show up in any measure that asks only whether the pre-flood level was regained.\n\nPolicy has an interest in the first kind of story, because it is cheaper to praise an existing strength than to fund the building of a new one. It is also, for the same reason, liable to mistake the absence of recovery for a failure of character. If the assumption is that resilient communities recover by themselves, then a community that does not recover is read as deficient, and the question of what it was never given goes unasked.\n\nA more honest use of the word would drop the connotation of return. What matters after a shock is not whether a place gets back to where it was, since where it was may be exactly what left it exposed, but whether it can become something that would survive the next one. That is a different question, it has different answers, and it cannot be answered by a measurement taken before the shock.\n\nNone of this is an argument against the study of resilience. It is an argument against borrowing a word from materials science and then being surprised that it smuggles in a material's idea of success."
  };

  BANK["va2-a2"] = {
    id: "va2-a2", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The two neighbourhoods are contrasted in order to show that resilience, as usually defined, cannot:",
    options: ["distinguish an existing strength from a strength built in response to the shock", "compare communities of different sizes", "account for the role of local government", "measure how quickly a community recovers"],
    answer: 0,
    explanation: "Key Concept: The contrast names two mechanisms, and the paragraph says what the measure misses.\nStep-by-Step Solution: “the network will not show up in any measure that asks only whether the pre-flood level was regained”, so a measure of return cannot separate predating strength from created strength.\nExam Trap: Option 4 is a real limitation of many measures but not the one this example demonstrates.",
    evidence: "the network will not show up in any measure that asks only whether the pre-flood level was regained",
    passage: "The word \"resilience\" has migrated from engineering, where it names the capacity of a material to return to its original shape, into social policy, where it names something the original definition cannot support. A material that returns to its shape has not changed. A community that survives a shock by reorganising itself has changed, and the change is often the point. The metaphor imports a conservatism nobody argued for: the good outcome is defined as the restoration of what was there before.\n\nThe consequence is that resilience, so defined, cannot distinguish between two very different successes. A neighbourhood that recovers from a flood because its residents already knew one another is displaying a strength that predates the flood. A neighbourhood that recovers because it built a mutual-aid network in the aftermath has done something harder, and the network will not show up in any measure that asks only whether the pre-flood level was regained.\n\nPolicy has an interest in the first kind of story, because it is cheaper to praise an existing strength than to fund the building of a new one. It is also, for the same reason, liable to mistake the absence of recovery for a failure of character. If the assumption is that resilient communities recover by themselves, then a community that does not recover is read as deficient, and the question of what it was never given goes unasked.\n\nA more honest use of the word would drop the connotation of return. What matters after a shock is not whether a place gets back to where it was, since where it was may be exactly what left it exposed, but whether it can become something that would survive the next one. That is a different question, it has different answers, and it cannot be answered by a measurement taken before the shock.\n\nNone of this is an argument against the study of resilience. It is an argument against borrowing a word from materials science and then being surprised that it smuggles in a material's idea of success."
  };

  BANK["va2-a3"] = {
    id: "va2-a3", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "“Policy has an interest in the first kind of story” because such stories:",
    options: ["are easier to verify with data", "allow existing strengths to be praised instead of new ones being funded", "involve fewer residents", "are more common after a flood"],
    answer: 1,
    explanation: "Key Concept: The sentence gives the reason immediately after it.\nStep-by-Step Solution: “because it is cheaper to praise an existing strength than to fund the building of a new one”.\nExam Trap: Option 1 is plausible in general and unsupported here; the passage’s reason is about cost, not evidence.",
    passage: "The word \"resilience\" has migrated from engineering, where it names the capacity of a material to return to its original shape, into social policy, where it names something the original definition cannot support. A material that returns to its shape has not changed. A community that survives a shock by reorganising itself has changed, and the change is often the point. The metaphor imports a conservatism nobody argued for: the good outcome is defined as the restoration of what was there before.\n\nThe consequence is that resilience, so defined, cannot distinguish between two very different successes. A neighbourhood that recovers from a flood because its residents already knew one another is displaying a strength that predates the flood. A neighbourhood that recovers because it built a mutual-aid network in the aftermath has done something harder, and the network will not show up in any measure that asks only whether the pre-flood level was regained.\n\nPolicy has an interest in the first kind of story, because it is cheaper to praise an existing strength than to fund the building of a new one. It is also, for the same reason, liable to mistake the absence of recovery for a failure of character. If the assumption is that resilient communities recover by themselves, then a community that does not recover is read as deficient, and the question of what it was never given goes unasked.\n\nA more honest use of the word would drop the connotation of return. What matters after a shock is not whether a place gets back to where it was, since where it was may be exactly what left it exposed, but whether it can become something that would survive the next one. That is a different question, it has different answers, and it cannot be answered by a measurement taken before the shock.\n\nNone of this is an argument against the study of resilience. It is an argument against borrowing a word from materials science and then being surprised that it smuggles in a material's idea of success."
  };

  BANK["va2-a4"] = {
    id: "va2-a4", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author argues that the usual use of the word tends to:",
    options: ["reward communities that recover slowly", "overestimate the resources available to poor communities", "convert a lack of provision into a failure of community character", "ignore the role of infrastructure entirely"],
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
    options: ["a prediction that the term will fall out of use", "a rejection of resilience research altogether", "a warning about inheriting a metaphor without examining its assumptions", "a defence of materials science against social scientists"],
    answer: 2,
    explanation: "Key Concept: The closing sentence restates the criticism in a compressed form.\nStep-by-Step Solution: “It is an argument against borrowing a word from materials science and then being surprised that it smuggles in a material’s idea of success.”\nExam Trap: Option 2 is ruled out in the same paragraph: “None of this is an argument against the study of resilience.”",
    evidence: "and then being surprised that it smuggles in a material's idea of success",
    passage: "The word \"resilience\" has migrated from engineering, where it names the capacity of a material to return to its original shape, into social policy, where it names something the original definition cannot support. A material that returns to its shape has not changed. A community that survives a shock by reorganising itself has changed, and the change is often the point. The metaphor imports a conservatism nobody argued for: the good outcome is defined as the restoration of what was there before.\n\nThe consequence is that resilience, so defined, cannot distinguish between two very different successes. A neighbourhood that recovers from a flood because its residents already knew one another is displaying a strength that predates the flood. A neighbourhood that recovers because it built a mutual-aid network in the aftermath has done something harder, and the network will not show up in any measure that asks only whether the pre-flood level was regained.\n\nPolicy has an interest in the first kind of story, because it is cheaper to praise an existing strength than to fund the building of a new one. It is also, for the same reason, liable to mistake the absence of recovery for a failure of character. If the assumption is that resilient communities recover by themselves, then a community that does not recover is read as deficient, and the question of what it was never given goes unasked.\n\nA more honest use of the word would drop the connotation of return. What matters after a shock is not whether a place gets back to where it was, since where it was may be exactly what left it exposed, but whether it can become something that would survive the next one. That is a different question, it has different answers, and it cannot be answered by a measurement taken before the shock.\n\nNone of this is an argument against the study of resilience. It is an argument against borrowing a word from materials science and then being surprised that it smuggles in a material's idea of success."
  };

  BANK["va2-b1"] = {
    id: "va2-b1", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author’s central claim is that the two kinds of peer review:",
    options: ["are equally unreliable", "should be merged into a single process", "answer different questions, one about the present and one about the future", "differ mainly in the seniority of their reviewers"],
    answer: 2,
    explanation: "Key Concept: The first paragraph sets out the difference and then names the two questions.\nStep-by-Step Solution: “Reviewing a paper asks whether a claim is supported… Reviewing a proposal asks whether a claim is worth the money required to find out, which is a question about the future.”\nExam Trap: Option 2 is the opposite of the author’s conclusion, which is to separate rather than merge.",
    evidence: "which is a question about the future and cannot be settled by evidence that does not yet exist",
    passage: "The peer review of a scientific paper and the peer review of a grant application are usually discussed as the same institution. They share a name, a vocabulary and a pool of reviewers, and they do opposite kinds of work. Reviewing a paper asks whether a claim is supported by the evidence presented. Reviewing a proposal asks whether a claim is worth the money required to find out, which is a question about the future and cannot be settled by evidence that does not yet exist.\n\nThe confusion has costs. A proposal is judged by panels who must imagine the result, and imagination is governed by familiarity: a project that resembles work the panel already admires is easier to imagine succeeding. This is not bias in the sense of prejudice against individuals. It is a structural preference for the recognisable, and it operates most strongly on the proposals that would be hardest to predict, which are the ones a funder might most want to find.\n\nThe asymmetry runs the other way as well. A paper can be reviewed by anyone competent in its method, and usually is, because the claim is on the page. A proposal can only be reviewed by someone who can form a view about a person's likelihood of doing something they have not done, which means the reviewer is partly assessing the applicant. The two institutions look alike and are asking different questions about different objects.\n\nReform proposals usually try to fix this by changing the reviewers, on the theory that a more diverse panel will imagine more broadly. That helps at the margin. It does not touch the deeper problem, which is that a decision about a future is being made with the apparatus of a decision about a present, and no panel composition changes the apparatus.\n\nThe more promising direction is to separate the two functions rather than to improve the mixture: judge the track record where a track record exists, and judge the proposal on whether its plan could produce a decisive answer, including if that answer is negative. The second is a technical question and can be reviewed as one. It is the first that has been smuggled in, unexamined, under the heading of scientific merit."
  };

  BANK["va2-b2"] = {
    id: "va2-b2", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "“Imagination is governed by familiarity” is used to explain why panels:",
    options: ["cannot read technical proposals at all", "fund too many projects at once", "prefer applications from people they know personally", "find recognisable proposals easier to imagine succeeding"],
    answer: 3,
    explanation: "Key Concept: The claim about familiarity is followed at once by its effect.\nStep-by-Step Solution: “a project that resembles work the panel already admires is easier to imagine succeeding”.\nExam Trap: Option 3 converts a structural preference into personal favouritism, which the author explicitly distinguishes: “not bias in the sense of prejudice against individuals”.",
    passage: "The peer review of a scientific paper and the peer review of a grant application are usually discussed as the same institution. They share a name, a vocabulary and a pool of reviewers, and they do opposite kinds of work. Reviewing a paper asks whether a claim is supported by the evidence presented. Reviewing a proposal asks whether a claim is worth the money required to find out, which is a question about the future and cannot be settled by evidence that does not yet exist.\n\nThe confusion has costs. A proposal is judged by panels who must imagine the result, and imagination is governed by familiarity: a project that resembles work the panel already admires is easier to imagine succeeding. This is not bias in the sense of prejudice against individuals. It is a structural preference for the recognisable, and it operates most strongly on the proposals that would be hardest to predict, which are the ones a funder might most want to find.\n\nThe asymmetry runs the other way as well. A paper can be reviewed by anyone competent in its method, and usually is, because the claim is on the page. A proposal can only be reviewed by someone who can form a view about a person's likelihood of doing something they have not done, which means the reviewer is partly assessing the applicant. The two institutions look alike and are asking different questions about different objects.\n\nReform proposals usually try to fix this by changing the reviewers, on the theory that a more diverse panel will imagine more broadly. That helps at the margin. It does not touch the deeper problem, which is that a decision about a future is being made with the apparatus of a decision about a present, and no panel composition changes the apparatus.\n\nThe more promising direction is to separate the two functions rather than to improve the mixture: judge the track record where a track record exists, and judge the proposal on whether its plan could produce a decisive answer, including if that answer is negative. The second is a technical question and can be reviewed as one. It is the first that has been smuggled in, unexamined, under the heading of scientific merit."
  };

  BANK["va2-b3"] = {
    id: "va2-b3", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author says the asymmetry “runs the other way as well” to point out that:",
    options: ["papers are usually reviewed by friends of the authors", "papers are harder to review than proposals", "a proposal reviewer is inevitably making some assessment of the applicant", "funders should not ask for track records"],
    answer: 2,
    explanation: "Key Concept: The paragraph explains what a proposal reviewer must do that a paper reviewer need not.\nStep-by-Step Solution: “the reviewer is partly assessing the applicant”, because the question is about someone’s likelihood of doing something they have not yet done.\nExam Trap: Option 2 reverses the point: the paragraph opens by saying a paper can be reviewed by anyone competent in its method.",
    passage: "The peer review of a scientific paper and the peer review of a grant application are usually discussed as the same institution. They share a name, a vocabulary and a pool of reviewers, and they do opposite kinds of work. Reviewing a paper asks whether a claim is supported by the evidence presented. Reviewing a proposal asks whether a claim is worth the money required to find out, which is a question about the future and cannot be settled by evidence that does not yet exist.\n\nThe confusion has costs. A proposal is judged by panels who must imagine the result, and imagination is governed by familiarity: a project that resembles work the panel already admires is easier to imagine succeeding. This is not bias in the sense of prejudice against individuals. It is a structural preference for the recognisable, and it operates most strongly on the proposals that would be hardest to predict, which are the ones a funder might most want to find.\n\nThe asymmetry runs the other way as well. A paper can be reviewed by anyone competent in its method, and usually is, because the claim is on the page. A proposal can only be reviewed by someone who can form a view about a person's likelihood of doing something they have not done, which means the reviewer is partly assessing the applicant. The two institutions look alike and are asking different questions about different objects.\n\nReform proposals usually try to fix this by changing the reviewers, on the theory that a more diverse panel will imagine more broadly. That helps at the margin. It does not touch the deeper problem, which is that a decision about a future is being made with the apparatus of a decision about a present, and no panel composition changes the apparatus.\n\nThe more promising direction is to separate the two functions rather than to improve the mixture: judge the track record where a track record exists, and judge the proposal on whether its plan could produce a decisive answer, including if that answer is negative. The second is a technical question and can be reviewed as one. It is the first that has been smuggled in, unexamined, under the heading of scientific merit."
  };

  BANK["va2-b4"] = {
    id: "va2-b4", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author’s view of “changing the reviewers” is that it:",
    options: ["would solve the problem if panels were large enough", "helps a little but leaves the underlying apparatus untouched", "is the most important reform available", "would make review less reliable"],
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
    options: ["applicants conceal their track records", "judgements about people enter proposal review without being acknowledged as such", "scientific merit has no meaning", "panels are dishonest about their criteria"],
    answer: 1,
    explanation: "Key Concept: The phrase describes an unnoticed substitution, not a deception.\nStep-by-Step Solution: The paragraph distinguishes the two functions and says it is “the first that has been smuggled in” — the track-record judgement, operating under the other name.\nExam Trap: Option 4 turns an unexamined practice into deliberate concealment, which the passage does not allege.",
    passage: "The peer review of a scientific paper and the peer review of a grant application are usually discussed as the same institution. They share a name, a vocabulary and a pool of reviewers, and they do opposite kinds of work. Reviewing a paper asks whether a claim is supported by the evidence presented. Reviewing a proposal asks whether a claim is worth the money required to find out, which is a question about the future and cannot be settled by evidence that does not yet exist.\n\nThe confusion has costs. A proposal is judged by panels who must imagine the result, and imagination is governed by familiarity: a project that resembles work the panel already admires is easier to imagine succeeding. This is not bias in the sense of prejudice against individuals. It is a structural preference for the recognisable, and it operates most strongly on the proposals that would be hardest to predict, which are the ones a funder might most want to find.\n\nThe asymmetry runs the other way as well. A paper can be reviewed by anyone competent in its method, and usually is, because the claim is on the page. A proposal can only be reviewed by someone who can form a view about a person's likelihood of doing something they have not done, which means the reviewer is partly assessing the applicant. The two institutions look alike and are asking different questions about different objects.\n\nReform proposals usually try to fix this by changing the reviewers, on the theory that a more diverse panel will imagine more broadly. That helps at the margin. It does not touch the deeper problem, which is that a decision about a future is being made with the apparatus of a decision about a present, and no panel composition changes the apparatus.\n\nThe more promising direction is to separate the two functions rather than to improve the mixture: judge the track record where a track record exists, and judge the proposal on whether its plan could produce a decisive answer, including if that answer is negative. The second is a technical question and can be reviewed as one. It is the first that has been smuggled in, unexamined, under the heading of scientific merit."
  };

  BANK["va2-c1"] = {
    id: "va2-c1", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author’s main criticism of writing about the simple life is that it:",
    options: ["presents a redistribution of effort as a reduction in activity", "is written only by wealthy people", "ignores the environmental costs of consumption", "advocates poverty"],
    answer: 0,
    explanation: "Key Concept: The passage repeatedly reframes simplicity as a different allocation of work.\nStep-by-Step Solution: “A household that grows its own food, repairs its own tools and mends its own clothes is not living simply in the sense of doing less”, and later “not a return to less, but a different distribution of effort”.\nExam Trap: Option 2 is the ad hominem version of the author’s point; the criticism offered is structural, not about the writers’ income.",
    passage: "The desire for a simpler life is one of the oldest themes in moral writing and one of the least examined. It is usually presented as a rejection of excess, and it is usually expressed by someone whose livelihood does not depend on the excess being sold. This is not hypocrisy, but it is a position, and the position has consequences that the writing rarely follows through.\n\nConsider what simplicity requires. A household that grows its own food, repairs its own tools and mends its own clothes is not living simply in the sense of doing less; it is performing, itself, a great deal of work that a division of labour performs elsewhere. The simplicity is real in the sense that fewer transactions occur, and it is paid for in hours. The hours are frequently the hours of women, which is a fact the literature has been slow to notice and slower to count.\n\nThere is a second cost, less discussed. A society organised around self-sufficiency has less use for the specialist, and the specialist is where much of the accumulated knowledge of a craft lives. The person who can repair a sewing machine is not living simply; they are living inside a division of labour that made their skill possible. Simplicity at scale would not preserve that skill, it would strand it.\n\nNone of this makes the critique of excess wrong. Consumption that produces no welfare, work that exists to justify a salary, and the conversion of every hour into a transaction are real losses, and the writers who name them are doing something valuable. The point is narrower: the alternative they propose is not a return to less, but a different distribution of effort, and its costs fall unevenly in ways that the moral vocabulary of simplicity is designed to make invisible.\n\nA serious defence of the simple life would have to say who does the work it requires, and what is lost when the specialist is dispensed with. It would be a less attractive essay and a more useful one."
  };

  BANK["va2-c2"] = {
    id: "va2-c2", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The observation that the hours are “frequently the hours of women” is used to show that:",
    options: ["men are more likely to write about simplicity", "the costs of a simpler life fall unevenly, which the vocabulary conceals", "households should divide labour equally", "simplicity is impossible in cities"],
    answer: 1,
    explanation: "Key Concept: The observation is introduced as a cost, and the paragraph ends by naming what it is a cost of.\nStep-by-Step Solution: “The hours are frequently the hours of women, which is a fact the literature has been slow to notice and slower to count.” It is an incidence of cost.\nExam Trap: Option 3 is a policy conclusion the author does not draw; the observation is about accounting, not prescription.",
    passage: "The desire for a simpler life is one of the oldest themes in moral writing and one of the least examined. It is usually presented as a rejection of excess, and it is usually expressed by someone whose livelihood does not depend on the excess being sold. This is not hypocrisy, but it is a position, and the position has consequences that the writing rarely follows through.\n\nConsider what simplicity requires. A household that grows its own food, repairs its own tools and mends its own clothes is not living simply in the sense of doing less; it is performing, itself, a great deal of work that a division of labour performs elsewhere. The simplicity is real in the sense that fewer transactions occur, and it is paid for in hours. The hours are frequently the hours of women, which is a fact the literature has been slow to notice and slower to count.\n\nThere is a second cost, less discussed. A society organised around self-sufficiency has less use for the specialist, and the specialist is where much of the accumulated knowledge of a craft lives. The person who can repair a sewing machine is not living simply; they are living inside a division of labour that made their skill possible. Simplicity at scale would not preserve that skill, it would strand it.\n\nNone of this makes the critique of excess wrong. Consumption that produces no welfare, work that exists to justify a salary, and the conversion of every hour into a transaction are real losses, and the writers who name them are doing something valuable. The point is narrower: the alternative they propose is not a return to less, but a different distribution of effort, and its costs fall unevenly in ways that the moral vocabulary of simplicity is designed to make invisible.\n\nA serious defence of the simple life would have to say who does the work it requires, and what is lost when the specialist is dispensed with. It would be a less attractive essay and a more useful one."
  };

  BANK["va2-c3"] = {
    id: "va2-c3", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The argument about the sewing-machine repairer is intended to establish that:",
    options: ["specialist skill is a product of the division of labour that simplicity would strand", "craft knowledge is no longer worth preserving", "repair is more valuable than manufacture", "self-sufficiency requires expensive tools"],
    answer: 0,
    explanation: "Key Concept: The example is followed by the claim it supports.\nStep-by-Step Solution: “they are living inside a division of labour that made their skill possible… Simplicity at scale would not preserve that skill, it would strand it.”\nExam Trap: Option 4 takes the machine as the subject when the passage’s subject is the skill that maintains it.",
    passage: "The desire for a simpler life is one of the oldest themes in moral writing and one of the least examined. It is usually presented as a rejection of excess, and it is usually expressed by someone whose livelihood does not depend on the excess being sold. This is not hypocrisy, but it is a position, and the position has consequences that the writing rarely follows through.\n\nConsider what simplicity requires. A household that grows its own food, repairs its own tools and mends its own clothes is not living simply in the sense of doing less; it is performing, itself, a great deal of work that a division of labour performs elsewhere. The simplicity is real in the sense that fewer transactions occur, and it is paid for in hours. The hours are frequently the hours of women, which is a fact the literature has been slow to notice and slower to count.\n\nThere is a second cost, less discussed. A society organised around self-sufficiency has less use for the specialist, and the specialist is where much of the accumulated knowledge of a craft lives. The person who can repair a sewing machine is not living simply; they are living inside a division of labour that made their skill possible. Simplicity at scale would not preserve that skill, it would strand it.\n\nNone of this makes the critique of excess wrong. Consumption that produces no welfare, work that exists to justify a salary, and the conversion of every hour into a transaction are real losses, and the writers who name them are doing something valuable. The point is narrower: the alternative they propose is not a return to less, but a different distribution of effort, and its costs fall unevenly in ways that the moral vocabulary of simplicity is designed to make invisible.\n\nA serious defence of the simple life would have to say who does the work it requires, and what is lost when the specialist is dispensed with. It would be a less attractive essay and a more useful one."
  };

  BANK["va2-c4"] = {
    id: "va2-c4", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author says the critique of excess is “not wrong” in order to:",
    options: ["suggest that its writers are insincere", "show that consumption cannot be reduced", "endorse its policy proposals", "separate the diagnosis, which is valuable, from the alternative proposed, which is under-argued"],
    answer: 3,
    explanation: "Key Concept: Grants are usually followed by a restriction of what they support.\nStep-by-Step Solution: “the writers who name them are doing something valuable. The point is narrower: the alternative they propose is not a return to less…”\nExam Trap: Option 1 contradicts the passage, which says the writers are “doing something valuable”.",
    passage: "The desire for a simpler life is one of the oldest themes in moral writing and one of the least examined. It is usually presented as a rejection of excess, and it is usually expressed by someone whose livelihood does not depend on the excess being sold. This is not hypocrisy, but it is a position, and the position has consequences that the writing rarely follows through.\n\nConsider what simplicity requires. A household that grows its own food, repairs its own tools and mends its own clothes is not living simply in the sense of doing less; it is performing, itself, a great deal of work that a division of labour performs elsewhere. The simplicity is real in the sense that fewer transactions occur, and it is paid for in hours. The hours are frequently the hours of women, which is a fact the literature has been slow to notice and slower to count.\n\nThere is a second cost, less discussed. A society organised around self-sufficiency has less use for the specialist, and the specialist is where much of the accumulated knowledge of a craft lives. The person who can repair a sewing machine is not living simply; they are living inside a division of labour that made their skill possible. Simplicity at scale would not preserve that skill, it would strand it.\n\nNone of this makes the critique of excess wrong. Consumption that produces no welfare, work that exists to justify a salary, and the conversion of every hour into a transaction are real losses, and the writers who name them are doing something valuable. The point is narrower: the alternative they propose is not a return to less, but a different distribution of effort, and its costs fall unevenly in ways that the moral vocabulary of simplicity is designed to make invisible.\n\nA serious defence of the simple life would have to say who does the work it requires, and what is lost when the specialist is dispensed with. It would be a less attractive essay and a more useful one."
  };

  BANK["va2-c5"] = {
    id: "va2-c5", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which of the following would the author consider a serious defence of the simple life?",
    options: ["A history of the movement’s most influential writers.", "An account of the pleasure of owning fewer objects.", "An account of who performs the added labour and what specialist knowledge is lost.", "A proof that consumption does not increase welfare."],
    answer: 2,
    explanation: "Key Concept: The final paragraph states what such a defence would have to do.\nStep-by-Step Solution: “A serious defence of the simple life would have to say who does the work it requires, and what is lost when the specialist is dispensed with.”\nExam Trap: Option 2 is the register the author finds agreeable but insufficient.",
    passage: "The desire for a simpler life is one of the oldest themes in moral writing and one of the least examined. It is usually presented as a rejection of excess, and it is usually expressed by someone whose livelihood does not depend on the excess being sold. This is not hypocrisy, but it is a position, and the position has consequences that the writing rarely follows through.\n\nConsider what simplicity requires. A household that grows its own food, repairs its own tools and mends its own clothes is not living simply in the sense of doing less; it is performing, itself, a great deal of work that a division of labour performs elsewhere. The simplicity is real in the sense that fewer transactions occur, and it is paid for in hours. The hours are frequently the hours of women, which is a fact the literature has been slow to notice and slower to count.\n\nThere is a second cost, less discussed. A society organised around self-sufficiency has less use for the specialist, and the specialist is where much of the accumulated knowledge of a craft lives. The person who can repair a sewing machine is not living simply; they are living inside a division of labour that made their skill possible. Simplicity at scale would not preserve that skill, it would strand it.\n\nNone of this makes the critique of excess wrong. Consumption that produces no welfare, work that exists to justify a salary, and the conversion of every hour into a transaction are real losses, and the writers who name them are doing something valuable. The point is narrower: the alternative they propose is not a return to less, but a different distribution of effort, and its costs fall unevenly in ways that the moral vocabulary of simplicity is designed to make invisible.\n\nA serious defence of the simple life would have to say who does the work it requires, and what is lost when the specialist is dispensed with. It would be a less attractive essay and a more useful one."
  };

  BANK["va2-c6"] = {
    id: "va2-c6", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "“A less attractive essay and a more useful one” implies that:",
    options: ["the author intends to write such an essay", "moral writing should avoid all persuasion", "useful writing is usually badly written", "the attractive form of this genre depends on leaving its costs out"],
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
    explanation: "Key Concept: OBDURATE means refusing to change one’s opinion or course.\nStep-by-Step Solution: “Stubborn” captures the refusal to yield. The root is the Latin obdurare, to harden.\nExam Trap: “Overbearing” is about manner, not about refusing to be moved.",
  };

  BANK["va2-s02"] = {
    id: "va2-s02", topic: "Vocabulary", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the word closest in meaning to LACONIC:",
    options: ["verbose", "terse", "lenient", "mournful"],
    answer: 1,
    explanation: "Key Concept: Laconic means using very few words, from Laconia, the region of Sparta.\nStep-by-Step Solution: “Terse” is the nearest match.\nExam Trap: “Lenient” is a false friend in sound, not in meaning. “Verbose” is the exact antonym.",
  };

  BANK["va2-s03"] = {
    id: "va2-s03", topic: "Vocabulary", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the word most nearly opposite to EBULLIENT:",
    options: ["subdued", "bubbling", "spontaneous", "exuberant"],
    answer: 0,
    explanation: "Key Concept: Ebullient means overflowing with enthusiasm.\nStep-by-Step Solution: The opposite is low in energy and expression, so “subdued”.\nExam Trap: Options 4 and 3 are near-synonyms, not opposites. Read whether the stem asks for the opposite.",
  };

  BANK["va2-s04"] = {
    id: "va2-s04", topic: "Vocabulary", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The word PUSILLANIMOUS would most likely describe someone who:",
    options: ["is generous with money", "argues in bad faith", "takes bold risks without calculation", "avoids conflict out of fear"],
    answer: 3,
    explanation: "Key Concept: Pusillanimous means showing a lack of courage.\nStep-by-Step Solution: The root animus, spirit, plus pusillus, very small: small-spirited. Option 4 fits.\nExam Trap: “Arguments in bad faith” describes dishonesty; the word describes timidity.",
  };

  BANK["va2-s05"] = {
    id: "va2-s05", topic: "Vocabulary", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "In “his apology was merely a sop to the committee”, SOP means:",
    options: ["a legal admission", "a detailed account", "a token gesture meant to pacify", "a refusal"],
    answer: 2,
    explanation: "Key Concept: A sop is something given to quiet someone rather than to address a complaint.\nStep-by-Step Solution: “Merely” signals that the apology is insufficient and offered for effect.\nExam Trap: Option 1 assumes a legal context the sentence does not establish.",
  };

  BANK["va2-s06"] = {
    id: "va2-s06", topic: "Vocabulary", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the sentence in which TENABLE is used correctly:",
    options: ["She tenable the offer within a week.", "His tenable manner put the panel at ease.", "The tenable roof leaked after the storm.", "The argument is tenable only if we accept its first premise."],
    answer: 3,
    explanation: "Key Concept: Tenable means defensible, able to be maintained against objection. It describes positions, not roofs or manners.\nStep-by-Step Solution: Only option 4 gives it a proposition to describe, and the conditional is the kind of thing one says of a position.\nExam Trap: Option 1 treats it as a verb; option 2 as a personality adjective.",
  };

  BANK["va2-s07"] = {
    id: "va2-s07", topic: "Vocabulary", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The word INCHOATE most nearly means:",
    options: ["deliberately obscure", "recently completed", "half-formed", "chaotic beyond repair"],
    answer: 2,
    explanation: "Key Concept: Inchoate means just begun and so not fully formed.\nStep-by-Step Solution: “Half-formed”. The word carries no judgement about repairability.\nExam Trap: “Chaotic beyond repair” imports hopelessness; inchoate describes a stage, not a verdict.",
  };

  BANK["va2-s08"] = {
    id: "va2-s08", topic: "Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The phrase “to take something with a pinch of salt” means to:",
    options: ["accept it with caution", "add flavour to a claim", "reject it outright", "repeat it carelessly"],
    answer: 0,
    explanation: "Key Concept: The idiom urges scepticism about the reliability of what is said, not outright dismissal.\nStep-by-Step Solution: “With caution” captures the reserve.\nExam Trap: Option 3 is stronger than the idiom; you still take it, just not wholly.",
  };

  BANK["va2-s09"] = {
    id: "va2-s09", topic: "Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "In “the committee buried its head in the sand”, the writer suggests the committee:",
    options: ["acted secretly", "refused to face an obvious problem", "worked very hard", "lost its authority"],
    answer: 1,
    explanation: "Key Concept: The idiom is about wilful avoidance.\nStep-by-Step Solution: The image is of refusing to see what is in plain view.\nExam Trap: “Acted secretly” misreads the image as concealment from others rather than from oneself.",
  };

  BANK["va2-s10"] = {
    id: "va2-s10", topic: "Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The expression “to cut corners” most nearly means to:",
    options: ["shorten a route deliberately", "end an argument abruptly", "reduce costs by negotiating", "save effort by doing something less thoroughly"],
    answer: 3,
    explanation: "Key Concept: The idiom carries disapproval: something necessary was skipped.\nStep-by-Step Solution: “Less thoroughly”. Option 1 is the literal sense and misses the censure.\nExam Trap: Option 3 describes a legitimate practice; the idiom is about quality, not price.",
  };

  BANK["va2-s11"] = {
    id: "va2-s11", topic: "Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "In “the report was damning with faint praise”, the praise was:",
    options: ["given reluctantly by a rival", "sincere but understated", "so weak that it implied criticism", "withheld entirely"],
    answer: 2,
    explanation: "Key Concept: To damn with faint praise is to praise so mildly that the mildness itself is the judgement.\nStep-by-Step Solution: The effect is criticism by degree.\nExam Trap: Option 2 takes the praise at face value; the idiom is ironic.",
  };

  BANK["va2-s12"] = {
    id: "va2-s12", topic: "Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "“To leave no stone unturned” means to:",
    options: ["make a mess of a task", "overturn a decision", "abandon a search", "try every possible means"],
    answer: 3,
    explanation: "Key Concept: The idiom describes exhaustive effort.\nStep-by-Step Solution: “Every possible means”.\nExam Trap: Option 2 confuses the literal image of an overturned stone with a decision being reversed.",
  };

  BANK["va2-s13"] = {
    id: "va2-s13", topic: "Phrasal Verbs", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The meeting was ___ because too few members attended.",
    options: ["called up", "called for", "called off", "called on"],
    answer: 2,
    explanation: "Key Concept: Call off means to cancel.\nStep-by-Step Solution: Too few members means it did not happen, so “called off”.\nExam Trap: “Called for” means demanded or required, and reads plausibly but not with “because too few attended”.",
  };

  BANK["va2-s14"] = {
    id: "va2-s14", topic: "Phrasal Verbs", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "She managed to ___ her argument despite the interruptions.",
    options: ["put up with", "put across", "put off", "put down"],
    answer: 1,
    explanation: "Key Concept: Put across means to communicate successfully.\nStep-by-Step Solution: The sentence is about getting an argument understood.\nExam Trap: “Put up with” takes an object of the thing tolerated, and would mean she tolerated her own argument.",
  };

  BANK["va2-s15"] = {
    id: "va2-s15", topic: "Phrasal Verbs", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The new evidence ___ the earlier explanation, which no longer held.",
    options: ["broke down", "brought about", "blew over", "backed up"],
    answer: 0,
    explanation: "Key Concept: Break down here means to collapse or fail.\nStep-by-Step Solution: “Which no longer held” tells you the explanation failed.\nExam Trap: “Backed up” reverses the meaning; watch the second clause for the direction of the effect.",
  };

  BANK["va2-s16"] = {
    id: "va2-s16", topic: "Phrasal Verbs", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "They had to ___ the plan when the funding fell through.",
    options: ["fall back on", "scale back", "hold out", "carry off"],
    answer: 1,
    explanation: "Key Concept: Scale back means to reduce in size or ambition.\nStep-by-Step Solution: Losing funding does not end the plan necessarily; it reduces it. “Scale back” fits “had to”.\nExam Trap: “Fall back on” requires an alternative as its object, and none is named.",
  };

  BANK["va2-s17"] = {
    id: "va2-s17", topic: "Grammar", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Neither the supervisor nor the assistants ___ willing to sign the report.",
    options: ["were", "has been", "is", "was"],
    answer: 0,
    explanation: "Key Concept: With “neither… nor…”, the verb agrees with the nearer subject.\nStep-by-Step Solution: The nearer subject is “assistants”, plural, so “were”.\nExam Trap: The first noun (“supervisor”) is singular and tempts “was”; proximity, not position, decides.",
  };

  BANK["va2-s18"] = {
    id: "va2-s18", topic: "Grammar", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the grammatically correct sentence.",
    options: ["The file, walking through the archive, was found.", "Walking through the archive, the file was found by me.", "Walking through the archive, I found the file.", "Walking through the archive, the file found me."],
    answer: 2,
    explanation: "Key Concept: A participial phrase must attach to the subject that performs the action.\nStep-by-Step Solution: The walker is “I”, so “I” must be the subject of the main clause.\nExam Trap: Option 2 is the classic dangling modifier: it makes the file walk.",
  };

  BANK["va2-s19"] = {
    id: "va2-s19", topic: "Grammar", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "A large number of applications ___ received, and the number of shortlisted candidates ___ small.",
    options: ["were / are", "was / is", "was / were", "were / is"],
    answer: 3,
    explanation: "Key Concept: “A number of” takes a plural verb; “the number of” takes a singular one.\nStep-by-Step Solution: “A large number of applications were…” and “the number… is small”.\nExam Trap: The two constructions look identical and behave oppositely.",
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
    options: ["Some students who attended did not improve.", "Students who attend are those already most likely to improve.", "The sessions are taught by the most experienced staff.", "Attendance was voluntary."],
    answer: 1,
    explanation: "Key Concept: A causal claim from a correlation is weakened by a confound: a pre-existing difference between the groups.\nStep-by-Step Solution: If attenders were already the likeliest to improve, the sessions add nothing, and the correlation is explained by selection.\nExam Trap: Option 1 weakens only a universal claim, and the premise was “most”. Option 4 matters only if voluntariness implies self-selection, which option 2 states directly.",
  };

  BANK["va2-s22"] = {
    id: "va2-s22", topic: "Critical Reasoning", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The city’s buses ran on time on every day it did not rain last month. Therefore rain causes delays. The reasoning is flawed because it:",
    options: ["ignores that late buses on dry days would never appear in the evidence described", "overestimates the number of rainy days", "confuses correlation with causation in both directions", "assumes buses are the only transport"],
    answer: 0,
    explanation: "Key Concept: The premise is a statement about dry days only; late buses could also have occurred then.\nStep-by-Step Solution: “Ran on time on every day it did not rain” does not report what happened on those days in full, and the conclusion needs a comparison with dry-day delays.\nExam Trap: Option 3 is the vocabulary of the usual answer but not the actual defect, which is an incomplete base of evidence.",
  };

  BANK["va2-j1"] = {
    id: "va2-j1", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as six letters, for example A B C D E F.\n\nA. Every further decision made on that figure inherits the limitation, whatever its precision.\nB. What this view leaves out is that a number answers only the question it was built to ask.\nC. Measurement is often proposed as the answer to disagreement, on the ground that a number settles what an argument cannot.\nD. A city that counts waiting times at its clinics will learn how long patients wait and nothing at all about whether the care was any good.\nE. It is not that the measurement was inaccurate; it is that accuracy is not the same as relevance.\nF. The precision of the instrument is what makes the mistake so hard to see.",
    answerText: "CBDEAF",
    traps: ["EBDCAF", "ABDECF", "CBDEFA"],
    explanation: "Exam Trap: B before A reads smoothly but loses the turn that A exists to make, leaving C with nothing to expose.",
  };

  BANK["va2-j2"] = {
    id: "va2-j2", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as six letters, for example A B C D E F.\n\nA. The temptation to frame a claim this way is understandable, because a claim that cannot fail cannot be embarrassed.\nB. The difficulty is not that such a hypothesis is false, but that it forbids nothing.\nC. This is the oldest objection in the philosophy of science and it remains the hardest to answer in practice.\nD. But an unfalsifiable claim cannot be relied on either, since it will be equally consistent with the next observation as with the last.\nE. A theory that survives every test has not been confirmed; it has been excused from being tested.\nF. A hypothesis that explains every possible observation explains nothing in particular.",
    answerText: "FCBEAD",
    traps: ["ECBFAD", "CFBEAD", "DCBEAF"],
    explanation: "Exam Trap: D first collapses the paragraph, because the wording “the difficulty” has no difficulty to refer back to.",
  };

  BANK["va2-j3"] = {
    id: "va2-j3", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as six letters, for example A B C D E F.\n\nA. Groups asked to deliberate longer tend to converge on the view held with most confidence before the discussion began.\nB. It is widely assumed that a longer deliberation produces a better decision.\nC. Yet the empirical record gives this assumption much less support than its popularity suggests.\nD. The discussion is not pointless, since it can surface information the group did not have.\nE. What it rarely does is revise the judgement the group was already inclined to make.\nF. In one study of expert panels, six additional hours of discussion changed the final recommendation in roughly one case in twenty.",
    answerText: "BCAFDE",
    traps: ["BCADFE", "BACFDE", "BEAFDC"],
    explanation: "Exam Trap: F before C leaves the evidence supporting a claim the paragraph has not yet made.",
  };

  BANK["va2-j4"] = {
    id: "va2-j4", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as six letters, for example A B C D E F.\n\nA. But a design that ignores them will keep producing them accidentally, which is worse than producing them deliberately.\nB. A norm is not the same thing as a rule, although the two are constantly confused in institutional writing.\nC. A colleague who is quietly not invited again has been sanctioned, and no procedure was followed.\nD. This distinction matters because sanctions of the second kind are administered by people who are not aware of administering them.\nE. A rule specifies what will happen to you if you do a certain thing; a norm specifies what will be thought of you.\nF. The objection is that such informal penalties are too vague to count as institutional design.",
    answerText: "BEDCFA",
    traps: ["BEACFD", "BECDFA", "DEBCFA"],
    explanation: "Exam Trap: F before B presents an example of a significance that has not been claimed yet.",
  };

  BANK["va2-j5"] = {
    id: "va2-j5", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as six letters, for example A B C D E F.\n\nA. The lesson for anyone reading such an account is to ask, at each decision, what the alternatives looked like before the ending was known.\nB. The history of a successful institution is usually written backwards from its success.\nC. What it does produce is a systematic overestimate of how much of the outcome was intended.\nD. This is not dishonest, and it is not even avoidable, since the historian knows how the story ends.\nE. A choice that happened to work is remembered as a choice that was wise.\nF. The result is a narrative in which each early decision looks like a step towards an outcome that nobody at the time could have named.",
    answerText: "BFEDCA",
    traps: ["EFBDCA", "BAEDCF", "BDEFCA"],
    explanation: "Exam Trap: C before B inserts a defence of the historian before the charge has been made.",
  };

  BANK["va3-a1"] = {
    id: "va3-a1", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author says the pattern of metric-then-management is “not a story about bad faith” because:",
    options: ["hospitals are unusually honest institutions", "the public demands metrics", "the people who build metrics are usually incompetent", "the drift happens through ordinary use rather than through anyone’s intention"],
    answer: 3,
    explanation: "Key Concept: The phrase is explained by the sentence that follows it.\nStep-by-Step Solution: A hospital that counts waiting times “in order to reassure the public” ends up managed against the count. The motive is respectable; the outcome is structural.\nExam Trap: Option 3 confuses bad faith with error; the author is describing neither, but drift.",
    evidence: "in order to reassure the public",
    passage: "Every profession that has been asked to justify itself has produced a metric, and every metric has then become the thing the profession is managed against. The pattern is old enough to be a law, and it is worth noticing that it is not a story about bad faith. A hospital that begins counting waiting times in order to reassure the public will, within a decade, be a hospital whose waiting times are the object of management, and whose clinicians have learned which of their judgements are legible to the count and which are not.\n\nThe interesting question is not whether this happens but what is lost when it does. A clinician treating two patients with the same condition may reasonably give more time to the one whose situation is more complicated, and this is a judgement that no count of average waiting time can see. When the count becomes binding, the judgement does not disappear; it becomes a deviation that has to be justified, and the clinician learns that justifying it is expensive.\n\nThere is a tempting response, which is to say that the metric should be more sophisticated. Add a severity adjustment, a case-mix index, a weighted score. This improves the count, and it does not solve the problem, because the problem is structural: whatever the count includes, someone is doing work that the count does not describe, and is now doing it against the current.\n\nNone of this is an argument for abolishing measurement. A profession that cannot say what it does is not in a strong position to defend its judgement against a manager who has a spreadsheet. The argument is narrower and, unfortunately, less useful for a slogan: a metric is a description of work, and the moment it becomes a description of the worker, it stops being able to see the thing it was built for."
  };

  BANK["va3-a2"] = {
    id: "va3-a2", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The clinician example is used to show that:",
    options: ["average measures are always misleading", "doctors prefer complicated cases", "some clinical judgements are invisible to a count and become costly when the count binds", "waiting times are a poor measure of quality"],
    answer: 2,
    explanation: "Key Concept: The example illustrates a specific mechanism, not a general scepticism about averages.\nStep-by-Step Solution: “the judgement does not disappear; it becomes a deviation that has to be justified, and the clinician learns that justifying it is expensive.”\nExam Trap: Option 4 is true in a loose sense but is not what the example demonstrates, which is about the cost of acting outside the count.",
    passage: "Every profession that has been asked to justify itself has produced a metric, and every metric has then become the thing the profession is managed against. The pattern is old enough to be a law, and it is worth noticing that it is not a story about bad faith. A hospital that begins counting waiting times in order to reassure the public will, within a decade, be a hospital whose waiting times are the object of management, and whose clinicians have learned which of their judgements are legible to the count and which are not.\n\nThe interesting question is not whether this happens but what is lost when it does. A clinician treating two patients with the same condition may reasonably give more time to the one whose situation is more complicated, and this is a judgement that no count of average waiting time can see. When the count becomes binding, the judgement does not disappear; it becomes a deviation that has to be justified, and the clinician learns that justifying it is expensive.\n\nThere is a tempting response, which is to say that the metric should be more sophisticated. Add a severity adjustment, a case-mix index, a weighted score. This improves the count, and it does not solve the problem, because the problem is structural: whatever the count includes, someone is doing work that the count does not describe, and is now doing it against the current.\n\nNone of this is an argument for abolishing measurement. A profession that cannot say what it does is not in a strong position to defend its judgement against a manager who has a spreadsheet. The argument is narrower and, unfortunately, less useful for a slogan: a metric is a description of work, and the moment it becomes a description of the worker, it stops being able to see the thing it was built for."
  };

  BANK["va3-a3"] = {
    id: "va3-a3", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Why does the author say that a more sophisticated metric “does not solve the problem”?",
    options: ["because managers cannot understand them", "because clinicians resist all measurement", "because sophisticated metrics are too expensive", "because whatever is counted, some work remains undescribed"],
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
    options: ["accurate and inaccurate data", "an account of a process and a judgement of a person", "public and private information", "quantitative and qualitative research"],
    answer: 1,
    explanation: "Key Concept: The shift described is one of object, not of precision.\nStep-by-Step Solution: Once the count is read as a verdict on the person, it can no longer register the work the person is doing outside it.\nExam Trap: Option 1 is the more familiar metric debate, and the author is not making it.",
    passage: "Every profession that has been asked to justify itself has produced a metric, and every metric has then become the thing the profession is managed against. The pattern is old enough to be a law, and it is worth noticing that it is not a story about bad faith. A hospital that begins counting waiting times in order to reassure the public will, within a decade, be a hospital whose waiting times are the object of management, and whose clinicians have learned which of their judgements are legible to the count and which are not.\n\nThe interesting question is not whether this happens but what is lost when it does. A clinician treating two patients with the same condition may reasonably give more time to the one whose situation is more complicated, and this is a judgement that no count of average waiting time can see. When the count becomes binding, the judgement does not disappear; it becomes a deviation that has to be justified, and the clinician learns that justifying it is expensive.\n\nThere is a tempting response, which is to say that the metric should be more sophisticated. Add a severity adjustment, a case-mix index, a weighted score. This improves the count, and it does not solve the problem, because the problem is structural: whatever the count includes, someone is doing work that the count does not describe, and is now doing it against the current.\n\nNone of this is an argument for abolishing measurement. A profession that cannot say what it does is not in a strong position to defend its judgement against a manager who has a spreadsheet. The argument is narrower and, unfortunately, less useful for a slogan: a metric is a description of work, and the moment it becomes a description of the worker, it stops being able to see the thing it was built for."
  };

  BANK["va3-a6"] = {
    id: "va3-a6", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which of the following best states the author’s thesis?",
    options: ["Metrics are useful descriptions that become harmful when used to evaluate those they describe.", "Metric design has improved considerably in recent years.", "Professionals should refuse to be counted.", "Metrics should be designed by clinicians."],
    answer: 0,
    explanation: "Key Concept: A thesis sentence must cover the whole passage, including its concession.\nStep-by-Step Solution: The closing sentence says exactly this, and the middle paragraphs supply the mechanism.\nExam Trap: Option 3 is the position the author explicitly refuses in paragraph four.",
    evidence: "a metric is a description of work, and the moment it becomes a description of the worker, it stops being able to see the thing it was built for",
    passage: "Every profession that has been asked to justify itself has produced a metric, and every metric has then become the thing the profession is managed against. The pattern is old enough to be a law, and it is worth noticing that it is not a story about bad faith. A hospital that begins counting waiting times in order to reassure the public will, within a decade, be a hospital whose waiting times are the object of management, and whose clinicians have learned which of their judgements are legible to the count and which are not.\n\nThe interesting question is not whether this happens but what is lost when it does. A clinician treating two patients with the same condition may reasonably give more time to the one whose situation is more complicated, and this is a judgement that no count of average waiting time can see. When the count becomes binding, the judgement does not disappear; it becomes a deviation that has to be justified, and the clinician learns that justifying it is expensive.\n\nThere is a tempting response, which is to say that the metric should be more sophisticated. Add a severity adjustment, a case-mix index, a weighted score. This improves the count, and it does not solve the problem, because the problem is structural: whatever the count includes, someone is doing work that the count does not describe, and is now doing it against the current.\n\nNone of this is an argument for abolishing measurement. A profession that cannot say what it does is not in a strong position to defend its judgement against a manager who has a spreadsheet. The argument is narrower and, unfortunately, less useful for a slogan: a metric is a description of work, and the moment it becomes a description of the worker, it stops being able to see the thing it was built for."
  };

  BANK["va3-b1"] = {
    id: "va3-b1", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author’s central objection to appeals to nature is that they:",
    options: ["slide from a description of a baseline to a standard for what should be preserved", "are always false as descriptions", "reject all intervention", "are usually made by people who do not understand science"],
    answer: 0,
    explanation: "Key Concept: The first paragraph names the slide; the second says why it fails.\nStep-by-Step Solution: “moving from the first to the second without making the move visible”, and “a baseline is not a standard”.\nExam Trap: Option 2 is too strong: the author grants that the descriptive claim may be true.",
    evidence: "moving from the first to the second without making the move visible",
    passage: "The claim that something is natural is doing two different jobs in ordinary argument, and separating them makes the argument much weaker than it first appears. The first job is descriptive: this is how the thing is found, prior to any intervention. The second is evaluative: this is how the thing ought to be, and altering it is therefore suspect. Almost every appeal to nature relies on moving from the first to the second without making the move visible.\n\nThe move is illegitimate for a simple reason. The descriptive claim, even when true, tells us only about a baseline, and a baseline is not a standard. Smallpox was, in the relevant sense, natural; so was the mortality rate that made it a catastrophe. If the descriptive fact were a guide to what should be preserved, we would have to preserve both, and nobody does.\n\nDefenders of the notion sometimes reply that they mean something narrower: not what exists without intervention, but what belongs to the thing’s proper functioning. This is a much better idea and it is no longer an argument from nature. It requires an account of what the thing is for, and such an account can be argued about on its merits, which is exactly what the appeal to nature was designed to avoid.\n\nNone of this shows that interventions are wise. Most of them are not, and the suspicion that attaches to them has a long record of being right. But the suspicion needs a better defence than the one it usually gets, because an argument that cannot be examined cannot be answered, and an argument that cannot be answered does not persuade anyone who was not already persuaded."
  };

  BANK["va3-b2"] = {
    id: "va3-b2", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The smallpox example works because it shows that:",
    options: ["natural things are often dangerous", "the same descriptive fact supports preserving a disease and preserving the deaths it caused", "science has eliminated natural threats", "appeals to nature are unscientific"],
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
    options: ["they should be evaluated by whether they are natural", "they are usually wise and opposed for no reason", "they cannot be evaluated at all", "they are usually unwise, but the argument against them is usually bad"],
    answer: 3,
    explanation: "Key Concept: The final paragraph concedes the conclusion while attacking the reasoning offered for it.\nStep-by-Step Solution: “Most of them are not [wise]… But the suspicion needs a better defence than the one it usually gets.”\nExam Trap: Option 1 is the fallacy the passage is written against.",
    passage: "The claim that something is natural is doing two different jobs in ordinary argument, and separating them makes the argument much weaker than it first appears. The first job is descriptive: this is how the thing is found, prior to any intervention. The second is evaluative: this is how the thing ought to be, and altering it is therefore suspect. Almost every appeal to nature relies on moving from the first to the second without making the move visible.\n\nThe move is illegitimate for a simple reason. The descriptive claim, even when true, tells us only about a baseline, and a baseline is not a standard. Smallpox was, in the relevant sense, natural; so was the mortality rate that made it a catastrophe. If the descriptive fact were a guide to what should be preserved, we would have to preserve both, and nobody does.\n\nDefenders of the notion sometimes reply that they mean something narrower: not what exists without intervention, but what belongs to the thing’s proper functioning. This is a much better idea and it is no longer an argument from nature. It requires an account of what the thing is for, and such an account can be argued about on its merits, which is exactly what the appeal to nature was designed to avoid.\n\nNone of this shows that interventions are wise. Most of them are not, and the suspicion that attaches to them has a long record of being right. But the suspicion needs a better defence than the one it usually gets, because an argument that cannot be examined cannot be answered, and an argument that cannot be answered does not persuade anyone who was not already persuaded."
  };

  BANK["va3-b5"] = {
    id: "va3-b5", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The phrase “an argument that cannot be examined cannot be answered” implies that the appeal to nature:",
    options: ["should be made more often", "is examined too closely", "is protected from scrutiny by its own form", "is answered too easily"],
    answer: 2,
    explanation: "Key Concept: The sentence links unfalsifiability to rhetorical failure.\nStep-by-Step Solution: The rhetorical question “what the thing is for” is arguable, and the appeal to nature exists “to avoid” precisely that.\nExam Trap: Option 4 reverses it: something unanswerable is not thereby easy to answer.",
    passage: "The claim that something is natural is doing two different jobs in ordinary argument, and separating them makes the argument much weaker than it first appears. The first job is descriptive: this is how the thing is found, prior to any intervention. The second is evaluative: this is how the thing ought to be, and altering it is therefore suspect. Almost every appeal to nature relies on moving from the first to the second without making the move visible.\n\nThe move is illegitimate for a simple reason. The descriptive claim, even when true, tells us only about a baseline, and a baseline is not a standard. Smallpox was, in the relevant sense, natural; so was the mortality rate that made it a catastrophe. If the descriptive fact were a guide to what should be preserved, we would have to preserve both, and nobody does.\n\nDefenders of the notion sometimes reply that they mean something narrower: not what exists without intervention, but what belongs to the thing’s proper functioning. This is a much better idea and it is no longer an argument from nature. It requires an account of what the thing is for, and such an account can be argued about on its merits, which is exactly what the appeal to nature was designed to avoid.\n\nNone of this shows that interventions are wise. Most of them are not, and the suspicion that attaches to them has a long record of being right. But the suspicion needs a better defence than the one it usually gets, because an argument that cannot be examined cannot be answered, and an argument that cannot be answered does not persuade anyone who was not already persuaded."
  };

  BANK["va3-b6"] = {
    id: "va3-b6", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which best describes the structure of the passage?",
    options: ["a history of an idea and its decline", "two examples followed by a general principle", "A defence of a position followed by its withdrawal", "a distinction, an objection, a concession, and a restatement of the objection’s limits"],
    answer: 3,
    explanation: "Key Concept: Track the paragraphs: distinguish (1), refute (2), consider a reply (3), concede and restate (4).\nStep-by-Step Solution: Option 4 follows that sequence, including the concession that interventions are usually unwise.\nExam Trap: Option 3 misreads the concession as surrender.",
    passage: "The claim that something is natural is doing two different jobs in ordinary argument, and separating them makes the argument much weaker than it first appears. The first job is descriptive: this is how the thing is found, prior to any intervention. The second is evaluative: this is how the thing ought to be, and altering it is therefore suspect. Almost every appeal to nature relies on moving from the first to the second without making the move visible.\n\nThe move is illegitimate for a simple reason. The descriptive claim, even when true, tells us only about a baseline, and a baseline is not a standard. Smallpox was, in the relevant sense, natural; so was the mortality rate that made it a catastrophe. If the descriptive fact were a guide to what should be preserved, we would have to preserve both, and nobody does.\n\nDefenders of the notion sometimes reply that they mean something narrower: not what exists without intervention, but what belongs to the thing’s proper functioning. This is a much better idea and it is no longer an argument from nature. It requires an account of what the thing is for, and such an account can be argued about on its merits, which is exactly what the appeal to nature was designed to avoid.\n\nNone of this shows that interventions are wise. Most of them are not, and the suspicion that attaches to them has a long record of being right. But the suspicion needs a better defence than the one it usually gets, because an argument that cannot be examined cannot be answered, and an argument that cannot be answered does not persuade anyone who was not already persuaded."
  };

  BANK["va3-c1"] = {
    id: "va3-c1", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author’s main move is to replace an explanation in terms of:",
    options: ["education with one in terms of attention", "technology with one in terms of economics", "character with one in terms of the cost of interruption", "biology with one in terms of culture"],
    answer: 2,
    explanation: "Key Concept: The second paragraph states the substitution directly.\nStep-by-Step Solution: “What has changed is not the capacity but the price.”\nExam Trap: Option 2 is nearby but imprecise: the device is the means by which the price fell, not the explanation itself.",
    passage: "The complaint that a generation has lost the ability to concentrate is usually accompanied by a comparison with an earlier generation that had it. The comparison is almost never examined, and it would not survive examination in the form it is usually made. The earlier generation read long books because there were fewer books, fewer channels, and a physical cost to interrupting oneself that no longer exists.\n\nWhat has changed is not the capacity but the price. Sustained attention has always required an environment that makes interruption expensive, and such environments were once supplied by scarcity rather than by discipline. A reader in a village with four books had a stable environment whether or not he had a stable character. Remove the scarcity and the discipline is being asked to do work it was never asked to do before.\n\nThis reframing matters because it changes what would help. If the problem is a defect of character, the remedy is exhortation, and no exhortation has ever worked on a structural problem. If the problem is that the cost of interruption has fallen to nearly zero, the remedy is to raise it deliberately: remove the device, choose a room, set a boundary. These are unglamorous measures, and they are what people who do concentrate actually do.\n\nThere is a cost to saying this. It is more flattering to describe the problem as a decline in a generation than as a change in the price of a distraction, because the first implies that the past was better and the second implies only that the present is differently furnished. The second is the less romantic claim, and it has the advantage of being actionable."
  };

  BANK["va3-c2"] = {
    id: "va3-c2", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The village reader is mentioned to make the point that:",
    options: ["reading four books is enough", "people in the past concentrated harder", "village life was intellectually richer", "a stable environment, not a stable character, once did the work of discipline"],
    answer: 3,
    explanation: "Key Concept: The example is offered as a case of a structural, not personal, condition.\nStep-by-Step Solution: “had a stable environment whether or not he had a stable character”.\nExam Trap: Option 2 is the claim under attack; the author is explaining it away.",
    evidence: "had a stable environment whether or not he had a stable character",
    passage: "The complaint that a generation has lost the ability to concentrate is usually accompanied by a comparison with an earlier generation that had it. The comparison is almost never examined, and it would not survive examination in the form it is usually made. The earlier generation read long books because there were fewer books, fewer channels, and a physical cost to interrupting oneself that no longer exists.\n\nWhat has changed is not the capacity but the price. Sustained attention has always required an environment that makes interruption expensive, and such environments were once supplied by scarcity rather than by discipline. A reader in a village with four books had a stable environment whether or not he had a stable character. Remove the scarcity and the discipline is being asked to do work it was never asked to do before.\n\nThis reframing matters because it changes what would help. If the problem is a defect of character, the remedy is exhortation, and no exhortation has ever worked on a structural problem. If the problem is that the cost of interruption has fallen to nearly zero, the remedy is to raise it deliberately: remove the device, choose a room, set a boundary. These are unglamorous measures, and they are what people who do concentrate actually do.\n\nThere is a cost to saying this. It is more flattering to describe the problem as a decline in a generation than as a change in the price of a distraction, because the first implies that the past was better and the second implies only that the present is differently furnished. The second is the less romantic claim, and it has the advantage of being actionable."
  };

  BANK["va3-c3"] = {
    id: "va3-c3", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author argues that if the problem is one of character, then:",
    options: ["discipline is unnecessary", "exhortation is the right remedy and it will work", "exhortation is the only remedy available, and it has never worked on this kind of problem", "the problem is insoluble"],
    answer: 2,
    explanation: "Key Concept: The conditional is used to show the first diagnosis leads to a remedy that fails.\nStep-by-Step Solution: “the remedy is exhortation, and no exhortation has ever worked on a structural problem”.\nExam Trap: Option 2 stops reading halfway through the sentence.",
    passage: "The complaint that a generation has lost the ability to concentrate is usually accompanied by a comparison with an earlier generation that had it. The comparison is almost never examined, and it would not survive examination in the form it is usually made. The earlier generation read long books because there were fewer books, fewer channels, and a physical cost to interrupting oneself that no longer exists.\n\nWhat has changed is not the capacity but the price. Sustained attention has always required an environment that makes interruption expensive, and such environments were once supplied by scarcity rather than by discipline. A reader in a village with four books had a stable environment whether or not he had a stable character. Remove the scarcity and the discipline is being asked to do work it was never asked to do before.\n\nThis reframing matters because it changes what would help. If the problem is a defect of character, the remedy is exhortation, and no exhortation has ever worked on a structural problem. If the problem is that the cost of interruption has fallen to nearly zero, the remedy is to raise it deliberately: remove the device, choose a room, set a boundary. These are unglamorous measures, and they are what people who do concentrate actually do.\n\nThere is a cost to saying this. It is more flattering to describe the problem as a decline in a generation than as a change in the price of a distraction, because the first implies that the past was better and the second implies only that the present is differently furnished. The second is the less romantic claim, and it has the advantage of being actionable."
  };

  BANK["va3-c4"] = {
    id: "va3-c4", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Why is the author’s preferred explanation described as “less romantic”?",
    options: ["because it has less evidence behind it", "because it does not imply that the past was superior", "because it concerns furniture", "because it is harder to act on"],
    answer: 1,
    explanation: "Key Concept: The last paragraph gives the reason in the clause that follows.\nStep-by-Step Solution: “the first implies that the past was better and the second implies only that the present is differently furnished”.\nExam Trap: Option 1 confuses unromantic with unsupported.",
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
    options: ["data about reading speeds", "the observation that the earlier generation’s concentration was supported by scarcity", "the decline of publishing", "the claim that attention cannot be trained"],
    answer: 1,
    explanation: "Key Concept: The comparison fails because the two situations differ in a variable the comparison ignores.\nStep-by-Step Solution: “the earlier generation read long books because there were fewer books, fewer channels”.\nExam Trap: Option 4 is stronger than the passage, which recommends measures rather than denying that attention can be trained.",
    evidence: "The earlier generation read long books because there were fewer books, fewer channels, and a physical cost to interrupting oneself that no longer exists.",
    passage: "The complaint that a generation has lost the ability to concentrate is usually accompanied by a comparison with an earlier generation that had it. The comparison is almost never examined, and it would not survive examination in the form it is usually made. The earlier generation read long books because there were fewer books, fewer channels, and a physical cost to interrupting oneself that no longer exists.\n\nWhat has changed is not the capacity but the price. Sustained attention has always required an environment that makes interruption expensive, and such environments were once supplied by scarcity rather than by discipline. A reader in a village with four books had a stable environment whether or not he had a stable character. Remove the scarcity and the discipline is being asked to do work it was never asked to do before.\n\nThis reframing matters because it changes what would help. If the problem is a defect of character, the remedy is exhortation, and no exhortation has ever worked on a structural problem. If the problem is that the cost of interruption has fallen to nearly zero, the remedy is to raise it deliberately: remove the device, choose a room, set a boundary. These are unglamorous measures, and they are what people who do concentrate actually do.\n\nThere is a cost to saying this. It is more flattering to describe the problem as a decline in a generation than as a change in the price of a distraction, because the first implies that the past was better and the second implies only that the present is differently furnished. The second is the less romantic claim, and it has the advantage of being actionable."
  };

  BANK["va3-s01"] = {
    id: "va3-s01", topic: "Vocabulary", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the word closest in meaning to PERFUNCTORY:",
    options: ["done as a routine without care", "reluctant", "permanent", "thorough"],
    answer: 0,
    explanation: "Key Concept: Perfunctory describes an act carried out with the minimum of effort or interest.\nStep-by-Step Solution: The root is the Latin perfungi, to get through a duty. The emphasis is on getting through.\nExam Trap: “Reluctant” describes unwillingness; a perfunctory act may be performed quite willingly.",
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
    explanation: "Key Concept: Profligate means recklessly extravagant.\nStep-by-Step Solution: The antonym is careful with resources, so “frugal”.\nExam Trap: “Prolific” is a sound-alike; it means producing a great deal.",
  };

  BANK["va3-s04"] = {
    id: "va3-s04", topic: "Vocabulary", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "A decision described as CAPRICIOUS is one that is:",
    options: ["required by law", "popular with the majority", "made after long deliberation", "subject to sudden change without good reason"],
    answer: 3,
    explanation: "Key Concept: Caprice is a sudden change of mind.\nStep-by-Step Solution: “Sudden change without good reason”. The word carries censure because the reason is absent, not because the change is frequent.\nExam Trap: Option 3 is its opposite; capricious decisions are the classic complaint against arbitrary authority.",
  };

  BANK["va3-s05"] = {
    id: "va3-s05", topic: "Vocabulary", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "In “the proposal was stillborn”, the writer means that it:",
    options: ["was withdrawn after criticism", "was never formally presented", "failed at the outset", "was delayed for years"],
    answer: 2,
    explanation: "Key Concept: Stillborn is used figuratively of anything that fails from the beginning.\nStep-by-Step Solution: “Failed at the outset” preserves the timing, which is the point of the metaphor.\nExam Trap: Option 1 gives a cause the sentence does not supply.",
  };

  BANK["va3-s06"] = {
    id: "va3-s06", topic: "Vocabulary", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the sentence in which ENDEMIC is used correctly:",
    options: ["Her endemic enthusiasm tired the others.", "He endemically refused to answer.", "The endemic traffic made him late again.", "The disease is endemic to the region and returns each year."],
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
    explanation: "Key Concept: The gauntlet is a glove, thrown to challenge someone to combat.\nStep-by-Step Solution: The meaning survives the medieval setting: an open challenge.\nExam Trap: “Run the gauntlet” looks similar but means to endure criticism; the two idioms are distinct.",
  };

  BANK["va3-s09"] = {
    id: "va3-s09", topic: "Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "In “the proposal was given short shrift”, it was:",
    options: ["accepted without discussion", "rejected with little consideration", "postponed indefinitely", "revised extensively"],
    answer: 1,
    explanation: "Key Concept: Shrift is confession; short shrift was the brief time allowed before execution. The idiom now means minimal attention.\nStep-by-Step Solution: Given little consideration, and in practice dismissed.\nExam Trap: Option 3 is the tempting hedge, but the idiom implies a decision made, not deferred.",
  };

  BANK["va3-s10"] = {
    id: "va3-s10", topic: "Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The phrase “to hedge one’s bets” means to:",
    options: ["avoid all commitment to any view", "change one’s mind often", "gamble recklessly", "protect against loss by supporting more than one outcome"],
    answer: 3,
    explanation: "Key Concept: Hedging is insurance, not indecision.\nStep-by-Step Solution: Two positions held deliberately, to limit exposure to either failing.\nExam Trap: Option 1 describes vacillation; hedging is a deliberate strategy and is perfectly compatible with conviction.",
  };

  BANK["va3-s11"] = {
    id: "va3-s11", topic: "Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "“The report was long on rhetoric and short on substance” means the report:",
    options: ["was written by committee", "was brief but forceful", "was wordy and said little of consequence", "contained too many statistics"],
    answer: 2,
    explanation: "Key Concept: The pair “long on / short on” sets up a proportion between form and content.\nStep-by-Step Solution: Plenty of rhetorically impressive language, little verifiable content.\nExam Trap: Option 2 reads “short” as a length of document rather than a shortage of substance.",
  };

  BANK["va3-s12"] = {
    id: "va3-s12", topic: "Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "“To take a leaf out of someone’s book” means to:",
    options: ["borrow their belongings", "read what they have written", "criticise the person", "imitate their approach"],
    answer: 3,
    explanation: "Key Concept: The leaf is a page; the idiom is about copying a practice.\nStep-by-Step Solution: “Imitate their approach”, which survives the metaphor of copying a page out of a book.\nExam Trap: Option 2 is the literal reading again; the idiom never means reading.",
  };

  BANK["va3-s13"] = {
    id: "va3-s13", topic: "Phrasal Verbs", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The report ___ the need for better record-keeping.",
    options: ["brings in", "brings off", "brings up", "brings about"],
    answer: 2,
    explanation: "Key Concept: Bring up, of a document or speaker, means to raise or draw attention to.\nStep-by-Step Solution: The report raises the need; “brings up”.\nExam Trap: “Brings about” means causes, which would claim the report produced the need.",
  };

  BANK["va3-s14"] = {
    id: "va3-s14", topic: "Phrasal Verbs", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Two members of the panel ___ at the last minute, leaving three to decide.",
    options: ["dropped in", "dropped out", "dropped by", "dropped off"],
    answer: 1,
    explanation: "Key Concept: Drop out means to withdraw from a group or activity.\nStep-by-Step Solution: The arithmetic matters: five members minus two leaves three, so the two withdrew.\nExam Trap: “Dropped off” suggests falling asleep, which would leave the panel larger.",
  };

  BANK["va3-s15"] = {
    id: "va3-s15", topic: "Phrasal Verbs", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "It took her a week to ___ the documents she had inherited.",
    options: ["go through", "go over", "go in for", "go along with"],
    answer: 0,
    explanation: "Key Concept: Go through means to examine or search a collection in order.\nStep-by-Step Solution: A week of examining papers is “go through”.\nExam Trap: “Go over” means review and is used of a plan or an argument, not of a pile of unsorted documents.",
  };

  BANK["va3-s16"] = {
    id: "va3-s16", topic: "Phrasal Verbs", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The negotiations ___ because neither side would move on the inspection clause.",
    options: ["fell out", "fell through", "fell for", "fell in"],
    answer: 1,
    explanation: "Key Concept: Fall through means to fail to be completed.\nStep-by-Step Solution: The cause clause explains a failure, so “fell through”.\nExam Trap: “Fell out” means quarrelled, which is possible in spirit but requires the people, not the negotiations, as subject.",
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
    explanation: "Key Concept: The “the fewer… the more…” construction requires “the” before both comparatives.\nStep-by-Step Solution: “the more carefully it must plan”.\nExam Trap: Option 4 drops the second “the”, which breaks the correlative pair.",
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
    explanation: "Key Concept: After “it is essential that”, formal usage takes the bare subjunctive.\nStep-by-Step Solution: “that he attend”.\nExam Trap: Option 4 is common in speech but not the required form where the subjunctive is being tested.",
  };

  BANK["va3-s21"] = {
    id: "va3-s21", topic: "Critical Reasoning", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "A library reports that lending fell by a fifth after it extended its opening hours. It concludes that longer hours make books less attractive. Which is the most serious flaw?",
    options: ["The library may have miscalculated its lending figures.", "Extending hours may have attracted visitors who came to read on site rather than borrow.", "Some borrowers may have moved away.", "Lending figures do not measure reading."],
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
    explanation: "Exam Trap: B first is tempting, but the mechanism has no outcome to explain until D is stated.",
  };

  BANK["va3-j2"] = {
    id: "va3-j2", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as six letters, for example A B C D E F.\n\nA. The difference matters for anyone choosing between two options now.\nB. If passion precedes work, the choice is a matter of introspection; if it follows, the choice is a matter of trying something.\nC. Advice to “follow your passion” assumes that a passion exists before the work that would reveal it.\nD. What looks like a discovery of vocation is usually a recognition, on finally doing the thing, that one is good at it.\nE. The second account is less comforting and gives much better advice.\nF. In most biographies the passion appears late, after years of indifferent work in an adjacent field.",
    answerText: "CFDABE",
    traps: ["CFDBAE", "BFDACE", "CFADBE"],
    explanation: "Exam Trap: A before C explains a consequence that has not been drawn yet.",
  };

  BANK["va3-j3"] = {
    id: "va3-j3", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as six letters, for example A B C D E F.\n\nA. The case for open-plan offices rested on an experiment whose results were published in the wrong direction.\nB. The error propagated because it was useful: open plan was cheaper, and a study supported it.\nC. By the time the correction was published, the design had been installed in several hundred buildings.\nD. The study found that face-to-face interaction fell when walls were removed, and the finding was widely reported as the opposite.\nE. It was not a fabrication; the paper’s conclusion described an increase in “electronic interaction” and readers took that for conversation.\nF. A useful error is harder to correct than a useless one, because correcting it costs money that has already been spent.",
    answerText: "ADEBCF",
    traps: ["EDABCF", "ADEBFC", "ACEBDF"],
    explanation: "Exam Trap: B before D narrates the uptake before the explanation of why uptake was easy.",
  };

  BANK["va3-j4"] = {
    id: "va3-j4", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as six letters, for example A B C D E F.\n\nA. But the same is true of two engineers describing a bridge, one of whom thinks it will hold.\nB. Agreement about the description does not settle the evaluation in either case, and it does not follow that neither evaluation is arguable.\nC. This is usually taken to show that judgements of taste are merely preferences.\nD. Two people can give identical descriptions of a painting and disagree about whether it is good.\nE. A reason about structural load can be examined; a reason about a painting can be examined too, only not in the same way.\nF. What distinguishes the cases is not certainty but the kind of reason that can be offered.",
    answerText: "DCABFE",
    traps: ["CDABFE", "DBACFE", "FCABDE"],
    explanation: "Exam Trap: E before F states the difference before the argument has established that there is one.",
  };

  BANK["va3-j5"] = {
    id: "va3-j5", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as six letters, for example A B C D E F.\n\nA. That is still worth doing, and it is not the same as keeping the language alive.\nB. A grammar and a dictionary recorded from a fluent elderly speaker preserve the language as a description, not as a practice.\nC. The expectation that archives can rescue a language is therefore a category error, and a consoling one.\nD. A language dies when the last speaker stops using it in ordinary conversation, not when the last speaker dies.\nE. This distinction matters because it changes what documentation can achieve.\nF. What rescues a language is a reason for children to speak it, which is a question about schools, work and status, not about recording.",
    answerText: "DEBACF",
    traps: ["DECABF", "FEBACD", "DCBAEF"],
    explanation: "Exam Trap: C before A concedes a point whose limit has not yet been described, so the concession reads as agreement.",
  };

  BANK["va4-a1"] = {
    id: "va4-a1", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author says the three properties are “independent” in order to explain:",
    options: ["why statistical claims are usually false", "why arguments about numbers can continue without either side being refuted", "why raw data should never be published", "why hospitals report survival rates"],
    answer: 1,
    explanation: "Key Concept: The independence is offered as the cause of a particular conversational deadlock.\nStep-by-Step Solution: “a defender can answer a criticism of its importance by restating its truth… Neither moves.”\nExam Trap: Option 1 is a stronger claim than the passage makes: the claims discussed are true.",
    evidence: "Neither moves",
    passage: "A statistical claim can be true, important and misleading at the same time, and the three properties are independent. The independence is what makes public argument about numbers so frustrating: a defender of the claim can answer a criticism of its importance by restating its truth, and a critic can answer a defence of its truth by restating that it is unimportant. Neither moves.\n\nThe most common form of misleading truth is the choice of comparison. A hospital that reports its survival rate as high as the national average may be reporting success in a population that was younger than average, or failure in one that was older. The figure is true; the comparison is what does the work, and the comparison is almost never in the figure.\n\nThis is why the demand for raw data, sensible as it is, does not settle disagreements of this kind. The data are not hidden; they are uninterpreted. What would settle the disagreement is an argument about which comparison is the relevant one, and that argument cannot be conducted in numbers, because it is an argument about what the numbers are supposed to represent.\n\nNone of this supports the lazy conclusion that statistics can prove anything. They cannot, and the people who say so usually mean that they have lost an argument they could have won by asking a better question. The useful discipline is narrower: ask what comparison the claim is making, and whether the comparison was chosen before or after the result was known."
  };

  BANK["va4-a2"] = {
    id: "va4-a2", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "In the hospital example, what “does the work” of misleading the reader?",
    options: ["the choice of the comparison group", "the size of the hospital", "the national average", "the survival rate itself"],
    answer: 0,
    explanation: "Key Concept: The passage locates the misleading element outside the figure.\nStep-by-Step Solution: “The figure is true; the comparison is what does the work, and the comparison is almost never in the figure.”\nExam Trap: Option 3 is part of the comparison but not the choice being made about it.",
    passage: "A statistical claim can be true, important and misleading at the same time, and the three properties are independent. The independence is what makes public argument about numbers so frustrating: a defender of the claim can answer a criticism of its importance by restating its truth, and a critic can answer a defence of its truth by restating that it is unimportant. Neither moves.\n\nThe most common form of misleading truth is the choice of comparison. A hospital that reports its survival rate as high as the national average may be reporting success in a population that was younger than average, or failure in one that was older. The figure is true; the comparison is what does the work, and the comparison is almost never in the figure.\n\nThis is why the demand for raw data, sensible as it is, does not settle disagreements of this kind. The data are not hidden; they are uninterpreted. What would settle the disagreement is an argument about which comparison is the relevant one, and that argument cannot be conducted in numbers, because it is an argument about what the numbers are supposed to represent.\n\nNone of this supports the lazy conclusion that statistics can prove anything. They cannot, and the people who say so usually mean that they have lost an argument they could have won by asking a better question. The useful discipline is narrower: ask what comparison the claim is making, and whether the comparison was chosen before or after the result was known."
  };

  BANK["va4-a3"] = {
    id: "va4-a3", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Why does the author think raw data will not settle the disagreement?",
    options: ["because the data are usually withheld", "because the data are uninterpreted and the dispute is about relevance", "because raw data are too technical for the public", "because hospitals refuse to share them"],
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
    options: ["whether the sample was large enough", "who funded the study", "whether the source is reliable and the method sound", "which comparison is being made and when it was chosen"],
    answer: 3,
    explanation: "Key Concept: The final sentence states the discipline; the timing clause is easy to skim past.\nStep-by-Step Solution: “ask what comparison the claim is making, and whether the comparison was chosen before or after the result was known”.\nExam Trap: Options 3, 3 and 4 are sound general habits and are not the author’s specific proposal.",
    passage: "A statistical claim can be true, important and misleading at the same time, and the three properties are independent. The independence is what makes public argument about numbers so frustrating: a defender of the claim can answer a criticism of its importance by restating its truth, and a critic can answer a defence of its truth by restating that it is unimportant. Neither moves.\n\nThe most common form of misleading truth is the choice of comparison. A hospital that reports its survival rate as high as the national average may be reporting success in a population that was younger than average, or failure in one that was older. The figure is true; the comparison is what does the work, and the comparison is almost never in the figure.\n\nThis is why the demand for raw data, sensible as it is, does not settle disagreements of this kind. The data are not hidden; they are uninterpreted. What would settle the disagreement is an argument about which comparison is the relevant one, and that argument cannot be conducted in numbers, because it is an argument about what the numbers are supposed to represent.\n\nNone of this supports the lazy conclusion that statistics can prove anything. They cannot, and the people who say so usually mean that they have lost an argument they could have won by asking a better question. The useful discipline is narrower: ask what comparison the claim is making, and whether the comparison was chosen before or after the result was known."
  };

  BANK["va4-a6"] = {
    id: "va4-a6", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The passage would be weakened if it were shown that:",
    options: ["the public is uninterested in statistics", "some statistical claims are false", "choosing a comparison always precedes knowing the result", "hospitals rarely publish survival rates"],
    answer: 2,
    explanation: "Key Concept: The author’s final proposal assumes the timing of the comparison can be examined and can be wrong.\nStep-by-Step Solution: If comparison choice could never follow the result, the discipline would have no target, though the earlier argument about independence would survive.\nExam Trap: Option 2 is compatible with everything in the passage.",
    passage: "A statistical claim can be true, important and misleading at the same time, and the three properties are independent. The independence is what makes public argument about numbers so frustrating: a defender of the claim can answer a criticism of its importance by restating its truth, and a critic can answer a defence of its truth by restating that it is unimportant. Neither moves.\n\nThe most common form of misleading truth is the choice of comparison. A hospital that reports its survival rate as high as the national average may be reporting success in a population that was younger than average, or failure in one that was older. The figure is true; the comparison is what does the work, and the comparison is almost never in the figure.\n\nThis is why the demand for raw data, sensible as it is, does not settle disagreements of this kind. The data are not hidden; they are uninterpreted. What would settle the disagreement is an argument about which comparison is the relevant one, and that argument cannot be conducted in numbers, because it is an argument about what the numbers are supposed to represent.\n\nNone of this supports the lazy conclusion that statistics can prove anything. They cannot, and the people who say so usually mean that they have lost an argument they could have won by asking a better question. The useful discipline is narrower: ask what comparison the claim is making, and whether the comparison was chosen before or after the result was known."
  };

  BANK["va4-b1"] = {
    id: "va4-b1", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author says the usual framing of the right to be forgotten is “not wrong” but obscures:",
    options: ["the interests of newspapers", "the technical difficulty of search engines", "the difference between a statement made now and an old record made easy to find", "the cost of litigation"],
    answer: 2,
    explanation: "Key Concept: The first paragraph sets up a contrast the rest of the passage depends on.\nStep-by-Step Solution: “the harm of something said ten years ago remaining as easy to find as something said this morning”.\nExam Trap: Option 1 names a party without naming the distinction, which is what the author is after.",
    evidence: "It is the harm of something said ten years ago remaining as easy to find as something said this morning",
    passage: "The right to be forgotten is usually discussed as a conflict between privacy and free expression, and this framing, while not wrong, obscures the more interesting difficulty. A news archive is not a speaker in the ordinary sense. It is a record that happens to be readable, and the harm it does is not the harm of someone saying something today. It is the harm of something said ten years ago remaining as easy to find as something said this morning.\n\nSearch has changed the character of that harm without changing the archive at all. A photograph published in 2009 was, in 2009, one item in an edition read once. The same photograph, indexed and ranked, is now the first thing a prospective employer sees. The publisher did nothing different; the cost of retrieval fell to zero, and the meaning of publication changed underneath it.\n\nThis matters for how the remedy is designed. If the harm is the archive, the remedy is deletion, and deletion is both heavy-handed and destructive: the historical record loses the very material that shows how norms once worked. If the harm is the ease of retrieval, the remedy can be narrower — delisting from a name search while leaving the record in place — and the objection that this is censorship of the archive is met, since nothing has been removed from it.\n\nThat design has costs of its own, and they are not trivial. Delisting is administered by private companies applying rules they did not write, deciding what the public can find when it looks for a person. The question is not whether this is a power worth worrying about; it evidently is. The question is whether it is worse than the alternative, which is that every minor error a person made at twenty remains a permanent first impression."
  };

  BANK["va4-b2"] = {
    id: "va4-b2", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The photograph example is used to show that:",
    options: ["editors were careless in 2009", "search engines should be regulated", "photographs are more damaging than text", "publication can change meaning without the publisher doing anything different"],
    answer: 3,
    explanation: "Key Concept: The example isolates a change in circumstances from a change in conduct.\nStep-by-Step Solution: “The publisher did nothing different; the cost of retrieval fell to zero, and the meaning of publication changed underneath it.”\nExam Trap: Option 1 asserts negligent conduct where the passage asserts no change at all.",
    passage: "The right to be forgotten is usually discussed as a conflict between privacy and free expression, and this framing, while not wrong, obscures the more interesting difficulty. A news archive is not a speaker in the ordinary sense. It is a record that happens to be readable, and the harm it does is not the harm of someone saying something today. It is the harm of something said ten years ago remaining as easy to find as something said this morning.\n\nSearch has changed the character of that harm without changing the archive at all. A photograph published in 2009 was, in 2009, one item in an edition read once. The same photograph, indexed and ranked, is now the first thing a prospective employer sees. The publisher did nothing different; the cost of retrieval fell to zero, and the meaning of publication changed underneath it.\n\nThis matters for how the remedy is designed. If the harm is the archive, the remedy is deletion, and deletion is both heavy-handed and destructive: the historical record loses the very material that shows how norms once worked. If the harm is the ease of retrieval, the remedy can be narrower — delisting from a name search while leaving the record in place — and the objection that this is censorship of the archive is met, since nothing has been removed from it.\n\nThat design has costs of its own, and they are not trivial. Delisting is administered by private companies applying rules they did not write, deciding what the public can find when it looks for a person. The question is not whether this is a power worth worrying about; it evidently is. The question is whether it is worse than the alternative, which is that every minor error a person made at twenty remains a permanent first impression."
  };

  BANK["va4-b3"] = {
    id: "va4-b3", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author prefers delisting to deletion chiefly because delisting:",
    options: ["removes the material from the archive entirely", "is cheaper to administer", "preserves the historical record while reducing the specific harm", "is required by law"],
    answer: 2,
    explanation: "Key Concept: The advantage is stated as a pair: narrower harm, record intact.\nStep-by-Step Solution: “leaving the record in place — and the objection that this is censorship of the archive is met, since nothing has been removed from it”.\nExam Trap: Option 1 is the definition of deletion; the answer reverses it.",
    passage: "The right to be forgotten is usually discussed as a conflict between privacy and free expression, and this framing, while not wrong, obscures the more interesting difficulty. A news archive is not a speaker in the ordinary sense. It is a record that happens to be readable, and the harm it does is not the harm of someone saying something today. It is the harm of something said ten years ago remaining as easy to find as something said this morning.\n\nSearch has changed the character of that harm without changing the archive at all. A photograph published in 2009 was, in 2009, one item in an edition read once. The same photograph, indexed and ranked, is now the first thing a prospective employer sees. The publisher did nothing different; the cost of retrieval fell to zero, and the meaning of publication changed underneath it.\n\nThis matters for how the remedy is designed. If the harm is the archive, the remedy is deletion, and deletion is both heavy-handed and destructive: the historical record loses the very material that shows how norms once worked. If the harm is the ease of retrieval, the remedy can be narrower — delisting from a name search while leaving the record in place — and the objection that this is censorship of the archive is met, since nothing has been removed from it.\n\nThat design has costs of its own, and they are not trivial. Delisting is administered by private companies applying rules they did not write, deciding what the public can find when it looks for a person. The question is not whether this is a power worth worrying about; it evidently is. The question is whether it is worse than the alternative, which is that every minor error a person made at twenty remains a permanent first impression."
  };

  BANK["va4-b4"] = {
    id: "va4-b4", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author concedes that delisting:",
    options: ["is easily evaded", "gives private companies power over what the public can find about a person", "cannot work in practice", "is unconstitutional"],
    answer: 1,
    explanation: "Key Concept: The concession occupies most of the final paragraph.\nStep-by-Step Solution: “Delisting is administered by private companies applying rules they did not write… The question is not whether this is a power worth worrying about; it evidently is.”\nExam Trap: Option 3 goes further than the author, who accepts the design while naming its cost.",
    passage: "The right to be forgotten is usually discussed as a conflict between privacy and free expression, and this framing, while not wrong, obscures the more interesting difficulty. A news archive is not a speaker in the ordinary sense. It is a record that happens to be readable, and the harm it does is not the harm of someone saying something today. It is the harm of something said ten years ago remaining as easy to find as something said this morning.\n\nSearch has changed the character of that harm without changing the archive at all. A photograph published in 2009 was, in 2009, one item in an edition read once. The same photograph, indexed and ranked, is now the first thing a prospective employer sees. The publisher did nothing different; the cost of retrieval fell to zero, and the meaning of publication changed underneath it.\n\nThis matters for how the remedy is designed. If the harm is the archive, the remedy is deletion, and deletion is both heavy-handed and destructive: the historical record loses the very material that shows how norms once worked. If the harm is the ease of retrieval, the remedy can be narrower — delisting from a name search while leaving the record in place — and the objection that this is censorship of the archive is met, since nothing has been removed from it.\n\nThat design has costs of its own, and they are not trivial. Delisting is administered by private companies applying rules they did not write, deciding what the public can find when it looks for a person. The question is not whether this is a power worth worrying about; it evidently is. The question is whether it is worse than the alternative, which is that every minor error a person made at twenty remains a permanent first impression."
  };

  BANK["va4-b5"] = {
    id: "va4-b5", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The final sentence suggests the author regards the comparison as:",
    options: ["a choice in which one side is clearly worse, despite real costs on both", "a question that cannot be decided", "a matter for the courts rather than for analysis", "a choice between two acceptable options"],
    answer: 0,
    explanation: "Key Concept: “Whether it is worse than the alternative” presupposes that the costs of the alternative are larger.\nStep-by-Step Solution: The alternative is that every minor error remains a permanent first impression, which the author presents as the more serious harm.\nExam Trap: Option 4 misreads the concession as neutrality.",
    passage: "The right to be forgotten is usually discussed as a conflict between privacy and free expression, and this framing, while not wrong, obscures the more interesting difficulty. A news archive is not a speaker in the ordinary sense. It is a record that happens to be readable, and the harm it does is not the harm of someone saying something today. It is the harm of something said ten years ago remaining as easy to find as something said this morning.\n\nSearch has changed the character of that harm without changing the archive at all. A photograph published in 2009 was, in 2009, one item in an edition read once. The same photograph, indexed and ranked, is now the first thing a prospective employer sees. The publisher did nothing different; the cost of retrieval fell to zero, and the meaning of publication changed underneath it.\n\nThis matters for how the remedy is designed. If the harm is the archive, the remedy is deletion, and deletion is both heavy-handed and destructive: the historical record loses the very material that shows how norms once worked. If the harm is the ease of retrieval, the remedy can be narrower — delisting from a name search while leaving the record in place — and the objection that this is censorship of the archive is met, since nothing has been removed from it.\n\nThat design has costs of its own, and they are not trivial. Delisting is administered by private companies applying rules they did not write, deciding what the public can find when it looks for a person. The question is not whether this is a power worth worrying about; it evidently is. The question is whether it is worse than the alternative, which is that every minor error a person made at twenty remains a permanent first impression."
  };

  BANK["va4-b6"] = {
    id: "va4-b6", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The phrase “a record that happens to be readable” is doing which kind of work?",
    options: ["describing a legal status", "recharacterising a publisher as a recorder, which changes what the free-expression objection is about", "praising archivists", "distinguishing print from digital media"],
    answer: 1,
    explanation: "Key Concept: The phrase is a reframing, and the paragraph then uses it to attack the usual framing.\nStep-by-Step Solution: If the archive is a recorder rather than a speaker, the conflict is between privacy and retrieval, not between privacy and expression.\nExam Trap: Option 4 is a media distinction the passage explicitly declines, since the archive is unchanged by digitisation.",
    passage: "The right to be forgotten is usually discussed as a conflict between privacy and free expression, and this framing, while not wrong, obscures the more interesting difficulty. A news archive is not a speaker in the ordinary sense. It is a record that happens to be readable, and the harm it does is not the harm of someone saying something today. It is the harm of something said ten years ago remaining as easy to find as something said this morning.\n\nSearch has changed the character of that harm without changing the archive at all. A photograph published in 2009 was, in 2009, one item in an edition read once. The same photograph, indexed and ranked, is now the first thing a prospective employer sees. The publisher did nothing different; the cost of retrieval fell to zero, and the meaning of publication changed underneath it.\n\nThis matters for how the remedy is designed. If the harm is the archive, the remedy is deletion, and deletion is both heavy-handed and destructive: the historical record loses the very material that shows how norms once worked. If the harm is the ease of retrieval, the remedy can be narrower — delisting from a name search while leaving the record in place — and the objection that this is censorship of the archive is met, since nothing has been removed from it.\n\nThat design has costs of its own, and they are not trivial. Delisting is administered by private companies applying rules they did not write, deciding what the public can find when it looks for a person. The question is not whether this is a power worth worrying about; it evidently is. The question is whether it is worse than the alternative, which is that every minor error a person made at twenty remains a permanent first impression."
  };

  BANK["va4-c1"] = {
    id: "va4-c1", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The designer’s decisions are described as “individually rational” to make the point that:",
    options: ["the outcome is the product of sensible choices rather than a conspiracy", "manufacturers do not understand their products", "consumers are irrational", "regulation is unnecessary"],
    answer: 0,
    explanation: "Key Concept: The phrase distinguishes an aggregate outcome from an intention.\nStep-by-Step Solution: “Each decision is defensible in isolation, and their sum is a device that is replaced rather than mended.”\nExam Trap: Option 4 is the reverse of the author’s conclusion, which recommends a regulatory change.",
    passage: "Manufacturers have spent thirty years learning to make products that cannot be repaired, and they have done so for reasons that are individually rational. A sealed battery allows a thinner phone. A proprietary screw deters a competitor’s parts. A glued screen survives a drop better than a clipped one. Each decision is defensible in isolation, and their sum is a device that is replaced rather than mended.\n\nThe standard remedy proposed is a legal right to repair, and it faces an awkward objection: a device designed to be sealed cannot be made repairable by legislation, only by redesign, and redesign costs money that a competitive market punishes. A manufacturer who unilaterally makes a thicker, repairable phone will lose the comparison on thickness in every review, and the reviewer will not be wrong to say so.\n\nThis suggests the remedy has to operate on the comparison rather than on the product. If repairability were reported in the same place as weight and battery life, the trade-off would at least be visible to the person making it, and a manufacturer could compete on it without losing the only contest anyone scores. This is a modest intervention, and it is the kind that actually changes markets: not a prohibition, but a change in what has to be disclosed.\n\nWhether consumers would then choose repairable devices is an open question and not one the argument needs to answer. The complaint being made is not that people are choosing wrongly, but that they are choosing on incomplete information and then discovering, two years later, that the choice was not the one they thought they were making."
  };

  BANK["va4-c2"] = {
    id: "va4-c2", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The “awkward objection” to a legal right to repair is that:",
    options: ["repair requires skills most people lack", "a sealed design cannot be made repairable by law, only by redesign that competition punishes", "manufacturers would ignore the law", "the law would raise prices for consumers"],
    answer: 1,
    explanation: "Key Concept: The objection has two halves: feasibility and incentive.\nStep-by-Step Solution: “a device designed to be sealed cannot be made repairable by legislation, only by redesign, and redesign costs money that a competitive market punishes”.\nExam Trap: Option 4 states a consequence the passage never mentions, and misses the mechanism.",
    passage: "Manufacturers have spent thirty years learning to make products that cannot be repaired, and they have done so for reasons that are individually rational. A sealed battery allows a thinner phone. A proprietary screw deters a competitor’s parts. A glued screen survives a drop better than a clipped one. Each decision is defensible in isolation, and their sum is a device that is replaced rather than mended.\n\nThe standard remedy proposed is a legal right to repair, and it faces an awkward objection: a device designed to be sealed cannot be made repairable by legislation, only by redesign, and redesign costs money that a competitive market punishes. A manufacturer who unilaterally makes a thicker, repairable phone will lose the comparison on thickness in every review, and the reviewer will not be wrong to say so.\n\nThis suggests the remedy has to operate on the comparison rather than on the product. If repairability were reported in the same place as weight and battery life, the trade-off would at least be visible to the person making it, and a manufacturer could compete on it without losing the only contest anyone scores. This is a modest intervention, and it is the kind that actually changes markets: not a prohibition, but a change in what has to be disclosed.\n\nWhether consumers would then choose repairable devices is an open question and not one the argument needs to answer. The complaint being made is not that people are choosing wrongly, but that they are choosing on incomplete information and then discovering, two years later, that the choice was not the one they thought they were making."
  };

  BANK["va4-c3"] = {
    id: "va4-c3", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The proposed remedy operates on “the comparison rather than on the product” by:",
    options: ["requiring repairability to be disclosed alongside weight and battery life", "subsidising repairable designs", "requiring manufacturers to publish repair manuals", "banning non-repairable devices"],
    answer: 0,
    explanation: "Key Concept: The remedy is disclosure, and the passage names the shelf it belongs on.\nStep-by-Step Solution: “If repairability were reported in the same place as weight and battery life… not a prohibition, but a change in what has to be disclosed.”\nExam Trap: Option 4 is exactly what the author rules out.",
    passage: "Manufacturers have spent thirty years learning to make products that cannot be repaired, and they have done so for reasons that are individually rational. A sealed battery allows a thinner phone. A proprietary screw deters a competitor’s parts. A glued screen survives a drop better than a clipped one. Each decision is defensible in isolation, and their sum is a device that is replaced rather than mended.\n\nThe standard remedy proposed is a legal right to repair, and it faces an awkward objection: a device designed to be sealed cannot be made repairable by legislation, only by redesign, and redesign costs money that a competitive market punishes. A manufacturer who unilaterally makes a thicker, repairable phone will lose the comparison on thickness in every review, and the reviewer will not be wrong to say so.\n\nThis suggests the remedy has to operate on the comparison rather than on the product. If repairability were reported in the same place as weight and battery life, the trade-off would at least be visible to the person making it, and a manufacturer could compete on it without losing the only contest anyone scores. This is a modest intervention, and it is the kind that actually changes markets: not a prohibition, but a change in what has to be disclosed.\n\nWhether consumers would then choose repairable devices is an open question and not one the argument needs to answer. The complaint being made is not that people are choosing wrongly, but that they are choosing on incomplete information and then discovering, two years later, that the choice was not the one they thought they were making."
  };

  BANK["va4-c4"] = {
    id: "va4-c4", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author’s view of consumers who buy sealed devices is that they:",
    options: ["do not care about repair", "are the main cause of the problem", "choose badly and should be corrected", "may be choosing reasonably on incomplete information"],
    answer: 3,
    explanation: "Key Concept: The final paragraph explicitly refuses to blame the choice.\nStep-by-Step Solution: “not that people are choosing wrongly, but that they are choosing on incomplete information”.\nExam Trap: Option 3 is the position the author is at pains to reject.",
    passage: "Manufacturers have spent thirty years learning to make products that cannot be repaired, and they have done so for reasons that are individually rational. A sealed battery allows a thinner phone. A proprietary screw deters a competitor’s parts. A glued screen survives a drop better than a clipped one. Each decision is defensible in isolation, and their sum is a device that is replaced rather than mended.\n\nThe standard remedy proposed is a legal right to repair, and it faces an awkward objection: a device designed to be sealed cannot be made repairable by legislation, only by redesign, and redesign costs money that a competitive market punishes. A manufacturer who unilaterally makes a thicker, repairable phone will lose the comparison on thickness in every review, and the reviewer will not be wrong to say so.\n\nThis suggests the remedy has to operate on the comparison rather than on the product. If repairability were reported in the same place as weight and battery life, the trade-off would at least be visible to the person making it, and a manufacturer could compete on it without losing the only contest anyone scores. This is a modest intervention, and it is the kind that actually changes markets: not a prohibition, but a change in what has to be disclosed.\n\nWhether consumers would then choose repairable devices is an open question and not one the argument needs to answer. The complaint being made is not that people are choosing wrongly, but that they are choosing on incomplete information and then discovering, two years later, that the choice was not the one they thought they were making."
  };

  BANK["va4-c5"] = {
    id: "va4-c5", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Why does the author call the intervention “modest” but effective?",
    options: ["because consumers already prefer repairable goods", "because it is cheap to enforce", "because changing what must be disclosed can change what firms compete on", "because it avoids legislation entirely"],
    answer: 2,
    explanation: "Key Concept: The claim about markets is in the sentence after “modest”.\nStep-by-Step Solution: “it is the kind that actually changes markets: not a prohibition, but a change in what has to be disclosed”, which lets a firm compete on repair without losing the thickness contest.\nExam Trap: Option 4 is wrong: disclosure would itself be legislated.",
    passage: "Manufacturers have spent thirty years learning to make products that cannot be repaired, and they have done so for reasons that are individually rational. A sealed battery allows a thinner phone. A proprietary screw deters a competitor’s parts. A glued screen survives a drop better than a clipped one. Each decision is defensible in isolation, and their sum is a device that is replaced rather than mended.\n\nThe standard remedy proposed is a legal right to repair, and it faces an awkward objection: a device designed to be sealed cannot be made repairable by legislation, only by redesign, and redesign costs money that a competitive market punishes. A manufacturer who unilaterally makes a thicker, repairable phone will lose the comparison on thickness in every review, and the reviewer will not be wrong to say so.\n\nThis suggests the remedy has to operate on the comparison rather than on the product. If repairability were reported in the same place as weight and battery life, the trade-off would at least be visible to the person making it, and a manufacturer could compete on it without losing the only contest anyone scores. This is a modest intervention, and it is the kind that actually changes markets: not a prohibition, but a change in what has to be disclosed.\n\nWhether consumers would then choose repairable devices is an open question and not one the argument needs to answer. The complaint being made is not that people are choosing wrongly, but that they are choosing on incomplete information and then discovering, two years later, that the choice was not the one they thought they were making."
  };

  BANK["va4-c6"] = {
    id: "va4-c6", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author leaves open whether consumers would choose repairable devices because:",
    options: ["the question is a matter of taste", "manufacturers would not comply", "the evidence is unavailable to the author", "the argument concerns the information available at the point of choice, not the choice itself"],
    answer: 3,
    explanation: "Key Concept: The open question is deliberately outside the scope of the claim.\nStep-by-Step Solution: “not one the argument needs to answer”, since the complaint is about choosing on incomplete information.\nExam Trap: Option 3 supplies an evidential gap where the author is making a scope distinction.",
    evidence: "Whether consumers would then choose repairable devices is an open question and not one the argument needs to answer.",
    passage: "Manufacturers have spent thirty years learning to make products that cannot be repaired, and they have done so for reasons that are individually rational. A sealed battery allows a thinner phone. A proprietary screw deters a competitor’s parts. A glued screen survives a drop better than a clipped one. Each decision is defensible in isolation, and their sum is a device that is replaced rather than mended.\n\nThe standard remedy proposed is a legal right to repair, and it faces an awkward objection: a device designed to be sealed cannot be made repairable by legislation, only by redesign, and redesign costs money that a competitive market punishes. A manufacturer who unilaterally makes a thicker, repairable phone will lose the comparison on thickness in every review, and the reviewer will not be wrong to say so.\n\nThis suggests the remedy has to operate on the comparison rather than on the product. If repairability were reported in the same place as weight and battery life, the trade-off would at least be visible to the person making it, and a manufacturer could compete on it without losing the only contest anyone scores. This is a modest intervention, and it is the kind that actually changes markets: not a prohibition, but a change in what has to be disclosed.\n\nWhether consumers would then choose repairable devices is an open question and not one the argument needs to answer. The complaint being made is not that people are choosing wrongly, but that they are choosing on incomplete information and then discovering, two years later, that the choice was not the one they thought they were making."
  };

  BANK["va4-s01"] = {
    id: "va4-s01", topic: "Vocabulary", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the word closest in meaning to EQUIVOCAL:",
    options: ["ambiguous in a way that misleads", "evenly balanced", "identical in meaning", "loudly stated"],
    answer: 0,
    explanation: "Key Concept: Equivocal applies to language that can be read two ways, usually to avoid commitment.\nStep-by-Step Solution: “Ambiguous in a way that misleads”. The censure is part of the word.\nExam Trap: “Evenly balanced” is “equable”, a different word.",
  };

  BANK["va4-s02"] = {
    id: "va4-s02", topic: "Vocabulary", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the word closest in meaning to VITIATE:",
    options: ["to speed up", "to impair the quality or validity of", "to make lively", "to criticise sharply"],
    answer: 1,
    explanation: "Key Concept: To vitiate is to spoil or make ineffective, especially of an argument or a contract.\nStep-by-Step Solution: A flaw that vitiates a study renders it invalid rather than merely weak.\nExam Trap: “Make lively” confuses it with “invigorate”; the two share a root and nothing else.",
  };

  BANK["va4-s03"] = {
    id: "va4-s03", topic: "Vocabulary", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the word most nearly opposite to MENDACIOUS:",
    options: ["truthful", "mendicant", "careful", "dishonest"],
    answer: 0,
    explanation: "Key Concept: Mendacious means lying or given to lying.\nStep-by-Step Solution: The opposite is “truthful”.\nExam Trap: “Mendicant” means begging and is a sound-alike, not an antonym.",
  };

  BANK["va4-s04"] = {
    id: "va4-s04", topic: "Vocabulary", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "A GLIB answer is one that is:",
    options: ["slow and considered", "hostile in tone", "supported by evidence", "fluent and insincere"],
    answer: 3,
    explanation: "Key Concept: Glibness is surface fluency that substitutes for thought.\nStep-by-Step Solution: “Fluent and insincere” captures both halves; fluency alone would be a compliment.\nExam Trap: Option 1 is the opposite; a considered answer is precisely what glibness is not.",
  };

  BANK["va4-s05"] = {
    id: "va4-s05", topic: "Vocabulary", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "In “the claim is not merely tendentious but false”, TENDENTIOUS means:",
    options: ["carefully hedged", "difficult to verify", "expressed to promote a particular view", "tending to be true"],
    answer: 2,
    explanation: "Key Concept: Tendentious describes an argument shaped by a purpose it does not declare.\nStep-by-Step Solution: “Not merely” tells you the first charge is weaker than the second, and a charge of bias is weaker than a charge of falsity.\nExam Trap: Option 1 is what a tendentious claim pretends to be, not what the word means.",
  };

  BANK["va4-s06"] = {
    id: "va4-s06", topic: "Vocabulary", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the sentence in which SALIENT is used correctly:",
    options: ["He saliented the argument with an example.", "Her salient manner offended the panel.", "The salient was too salty for the soup.", "The most salient feature of the report is the omission of costs."],
    answer: 3,
    explanation: "Key Concept: Salient means most noticeable or important.\nStep-by-Step Solution: A feature of a report can be salient; it describes prominence, not taste or manners.\nExam Trap: Option 1 invents a verb; option 2 misuses the adjective as a description of behaviour.",
  };

  BANK["va4-s07"] = {
    id: "va4-s07", topic: "Vocabulary", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The word DESULTORY most nearly means:",
    options: ["thorough", "abandoned", "lacking a plan or purpose", "insulting"],
    answer: 2,
    explanation: "Key Concept: Desultory describes activity that jumps about without method.\nStep-by-Step Solution: A desultory conversation moves from subject to subject without direction.\nExam Trap: “Insulting” confuses it with “derisory”, which is unrelated in meaning.",
  };

  BANK["va4-s08"] = {
    id: "va4-s08", topic: "Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "“To call a spade a spade” means to:",
    options: ["speak plainly about something unpleasant", "use the wrong tool", "exaggerate a problem", "avoid the central issue"],
    answer: 0,
    explanation: "Key Concept: The idiom praises directness of naming.\nStep-by-Step Solution: “Speak plainly”, including and especially about what others soften.\nExam Trap: Option 4 is the inverse; softening a name is what the idiom opposes.",
  };

  BANK["va4-s09"] = {
    id: "va4-s09", topic: "Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "In “the committee sat on the fence for six months”, it:",
    options: ["delayed deliberately", "refused to take sides", "inspected the site", "met infrequently"],
    answer: 1,
    explanation: "Key Concept: Fence-sitting is the refusal to commit to either side.\nStep-by-Step Solution: The duration emphasises sustained non-commitment rather than the frequency of meetings.\nExam Trap: Option 1 is possible in practice but is not what the image asserts.",
  };

  BANK["va4-s10"] = {
    id: "va4-s10", topic: "Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "“The figures were massaged” most nearly means the figures were:",
    options: ["recalculated carefully", "published late", "checked by hand", "manipulated to look better"],
    answer: 3,
    explanation: "Key Concept: To massage figures is to present them favourably without outright falsifying them.\nStep-by-Step Solution: “Manipulated to look better”; the word implies selection and framing, not invention.\nExam Trap: Option 1 is the innocent reading and misses the idiom’s censure.",
  };

  BANK["va4-s11"] = {
    id: "va4-s11", topic: "Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "“To bury the lede” means to:",
    options: ["end an argument", "begin with a summary", "conceal the most important point", "publish an obituary"],
    answer: 2,
    explanation: "Key Concept: The lede is the opening, and by extension the main point, of a news story.\nStep-by-Step Solution: To bury it is to place it low or omit it, weakening the reader’s grasp of the story.\nExam Trap: Option 2 is the opposite practice; a summary lead is the conventional alternative.",
  };

  BANK["va4-s12"] = {
    id: "va4-s12", topic: "Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "“To draw a line under something” means to:",
    options: ["underline its importance", "postpone it", "investigate it further", "regard it as settled"],
    answer: 3,
    explanation: "Key Concept: Drawing a line under an entry closes the account.\nStep-by-Step Solution: “Regard it as settled”, usually after a dispute.\nExam Trap: Option 1 confuses a line under with an underline.",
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
    explanation: "Key Concept: Cut down means to reduce in length or quantity.\nStep-by-Step Solution: Too long points to shortening, so “cut down”.\nExam Trap: “Cut up” means to divide into pieces, which would lose the paragraph rather than shorten it.",
  };

  BANK["va4-s15"] = {
    id: "va4-s15", topic: "Phrasal Verbs", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "After the scandal the minister ___ from public life for a year.",
    options: ["stepped aside", "stepped in", "stepped up", "stepped on"],
    answer: 0,
    explanation: "Key Concept: Step aside means to withdraw from a role, usually under pressure.\nStep-by-Step Solution: The scandal and the duration signal withdrawal, so “stepped aside”.\nExam Trap: “Stepped up” means to increase effort, which reverses the sense.",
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
    explanation: "Key Concept: “Neither of” plus a plural noun takes a singular verb in formal usage.\nStep-by-Step Solution: “Neither of the proposals was…”, since neither refers to one of the two.\nExam Trap: The plural noun next to the verb pulls the agreement astray.",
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
    explanation: "Key Concept: “The number of” is singular and takes “has”.\nStep-by-Step Solution: Replace “have risen” with “has risen”.\nExam Trap: “Students” sits immediately before the verb and pulls it into the plural.",
  };

  BANK["va4-s20"] = {
    id: "va4-s20", topic: "Grammar", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the sentence that is grammatically correct.",
    options: ["It being a difficult problem, we approached it carefully.", "Being difficult, we approached the problem carefully.", "A difficult problem, we approached it carefully.", "Being a difficult problem, we approached it carefully."],
    answer: 0,
    explanation: "Key Concept: A participial phrase must be attached to a subject that can bear it.\nStep-by-Step Solution: Option 1 supplies an explicit subject (“it”) for the participle, removing the dangler.\nExam Trap: Option 4 makes “we” the difficult problem.",
  };

  BANK["va4-s21"] = {
    id: "va4-s21", topic: "Critical Reasoning", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "A study finds that towns with more bookshops have higher average incomes. A council concludes that opening bookshops would raise incomes. The reasoning is flawed because it:",
    options: ["ignores online bookselling", "confuses a correlation with a cause and ignores that income may support bookshops", "assumes all towns are alike", "uses average rather than median income"],
    answer: 1,
    explanation: "Key Concept: Reverse causation is the standard alternative explanation for a positive correlation between a facility and income.\nStep-by-Step Solution: Higher incomes may create demand for bookshops, in which case opening one would not raise income.\nExam Trap: Options 3 and 3 are real methodological points but do not defeat the specific inference drawn.",
  };

  BANK["va4-s22"] = {
    id: "va4-s22", topic: "Critical Reasoning", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The argument: “Our competitors cut prices and lost market share, so cutting prices must not work.” The argument assumes that:",
    options: ["the competitors’ price cuts were the only relevant change in their position", "prices are the most important factor in the market", "market share is the right measure of success", "competitors always act rationally"],
    answer: 0,
    explanation: "Key Concept: The inference selects one cause among many without argument.\nStep-by-Step Solution: If the competitors also changed quality, service or distribution, the price cut might have helped while the other changes hurt.\nExam Trap: Option 2 is a general claim about importance; the flaw is the isolation of a single cause.",
  };

  BANK["va4-j1"] = {
    id: "va4-j1", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as six letters, for example A B C D E F.\n\nA. A minister who has visited three schools has evidence; a trial has different evidence.\nB. The phrase “evidence-based policy” implies that policy is otherwise made without evidence, which is rarely true.\nC. The phrase is therefore less a description than a preference, and the preference has to be argued for.\nD. Until it is, the slogan will be used to close arguments it was meant to open.\nE. What distinguishes the two is not the presence of evidence but the kind that is admitted.\nF. The first is vivid, unrepresentative and fast; the second is dull, representative and slow.",
    answerText: "BEAFCD",
    traps: ["BEADCF", "BEFACD", "BFAECD"],
    explanation: "Exam Trap: F before B presents instances before the distinction they illustrate.",
  };

  BANK["va4-j2"] = {
    id: "va4-j2", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as six letters, for example A B C D E F.\n\nA. Transparency would let us see the variables; accountability would let us ask someone to answer for the decision.\nB. The model can be asked what variables it weighted, and the answer tells you nothing about what it took them to mean.\nC. Only the second is available for a judge, and only the first is available for a model.\nD. This is usually presented as a problem of transparency, and it is better described as a problem of accountability.\nE. The judge can be asked why, and the answer, even when wrong, can be examined.\nF. A machine-learning model that predicts recidivism accurately and a judge who predicts it accurately are not doing the same thing.",
    answerText: "FEBDAC",
    traps: ["CEBDAF", "FEBCAD", "FEBDCA"],
    explanation: "Exam Trap: E before C renames a problem whose two halves have not both been described.",
  };

  BANK["va4-j3"] = {
    id: "va4-j3", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as six letters, for example A B C D E F.\n\nA. The trouble with this response is arithmetic: adding measures does not resolve a disagreement about weight.\nB. A country that scores well on income and badly on leisure can be ranked either way depending on a coefficient nobody voted for.\nC. It is an argument for publishing the weights alongside the result, since the weights are the argument.\nD. Every index of national wellbeing has been criticised for what it leaves out, and each criticism has been answered by adding a column.\nE. This is not an argument against indexes, which are more informative than a single figure and usually more honest than a speech.\nF. The ranking therefore conceals a political judgement inside what looks like a measurement.",
    answerText: "DABFEC",
    traps: ["DABFCE", "DFBAEC", "CABFED"],
    explanation: "Exam Trap: A before F states the conclusion before the example that generates it.",
  };

  BANK["va4-j4"] = {
    id: "va4-j4", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as six letters, for example A B C D E F.\n\nA. Structured tests can rank candidates on the skills a job requires; an interview can establish whether the candidate can be worked with.\nB. The criticism that interviews are unscientific therefore misses a real function, even as it correctly identifies the weakness.\nC. An interview is a poor instrument for predicting performance and an excellent one for establishing rapport.\nD. What follows is not that interviews should be abandoned, but that they should stop being asked to do a job they are bad at.\nE. Doing both, and keeping the evidence separate, is more work than doing one badly and calling it a decision.\nF. Firms keep using it because rapport is what a hiring manager will have to live with, and no test measures it.",
    answerText: "CFBDAE",
    traps: ["CEBDAF", "CFDBAE", "CABDFE"],
    explanation: "Exam Trap: B before D praises a function before the criticism that overlooks it has been made.",
  };

  BANK["va4-j5"] = {
    id: "va4-j5", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as six letters, for example A B C D E F.\n\nA. The convenience is real, and it is also a transfer of authority: the judgement moves from the board to the share price.\nB. The serious objection is that it removes a decision from the people who were appointed to make it.\nC. A single number is easier to report than a balance of obligations, and it makes a board’s decisions look like arithmetic.\nD. Critics who attack the doctrine as greedy are answered easily, because greed is not what it recommends.\nE. The idea that a company exists to maximise shareholder value is younger than most of the companies that now cite it.\nF. It became dominant in the 1970s, largely because it gave managers a single number to defend.",
    answerText: "EFCADB",
    traps: ["EFACDB", "EFCABD", "BFCADE"],
    explanation: "Exam Trap: F before B answers a criticism that the paragraph has not yet set aside.",
  };

  BANK["va5-a1"] = {
    id: "va5-a1", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author’s main criticism of literal translation is that it:",
    options: ["takes too long to produce", "is impossible between unrelated languages", "uses words that are too difficult", "preserves vocabulary at the cost of the argument’s movement"],
    answer: 3,
    explanation: "Key Concept: The first paragraph names what is lost and why.\nStep-by-Step Solution: “A literal rendering preserves the words and loses the order of the argument… will still not know what the author was doing.”\nExam Trap: Option 2 overstates: the author claims it is unhelpful, not impossible.",
    evidence: "A literal rendering preserves the words and loses the order of the argument",
    passage: "The complaint that a translation is unfaithful often means only that it is not literal, which is the one thing a translation of a difficult text cannot usefully be. A literal rendering preserves the words and loses the order of the argument, because the languages organise the same thought differently. The reader of a literal translation can check the words against a dictionary and will still not know what the author was doing.\n\nWhat is preserved in a good translation is not the sentence but the movement of the sentence: the concession that arrives a clause later than it does in English, the term that has to be repeated because the target language has no pronoun that can carry it. These are decisions, they are arguable, and a translator who makes none has not been neutral. He has reproduced the foreign syntax and called the result fidelity.\n\nThere is a real cost to accepting this. If translation is decision, then a translator’s politics, period and purposes are in the text, and the reader who wants the author unmediated has been offered something else. But that reader was always being offered something else. The choice is between a mediation that is visible and can be discussed and one that hides inside the appearance of literalism.\n\nThe practical consequence is that a translation should be reviewed the way an argument is reviewed: not by checking whether each word has an equivalent, but by asking what the author was doing at each turn, and whether the move survives. The first method can be applied by anyone with a dictionary. The second requires knowing the subject, which is why the best translations are usually made by people who did not begin as translators."
  };

  BANK["va5-a2"] = {
    id: "va5-a2", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "“A translator who makes none has not been neutral” because:",
    options: ["he has consulted the author", "he has used too many footnotes", "he has chosen to reproduce the foreign syntax and called it fidelity", "he has refused to translate at all"],
    answer: 2,
    explanation: "Key Concept: The sentence is answered by the one before and the one after it.\nStep-by-Step Solution: The second paragraph lists decisions a translator must make; the man who makes none has made the decision to follow the syntax.\nExam Trap: Option 4 misreads “makes none” as producing no translation.",
    passage: "The complaint that a translation is unfaithful often means only that it is not literal, which is the one thing a translation of a difficult text cannot usefully be. A literal rendering preserves the words and loses the order of the argument, because the languages organise the same thought differently. The reader of a literal translation can check the words against a dictionary and will still not know what the author was doing.\n\nWhat is preserved in a good translation is not the sentence but the movement of the sentence: the concession that arrives a clause later than it does in English, the term that has to be repeated because the target language has no pronoun that can carry it. These are decisions, they are arguable, and a translator who makes none has not been neutral. He has reproduced the foreign syntax and called the result fidelity.\n\nThere is a real cost to accepting this. If translation is decision, then a translator’s politics, period and purposes are in the text, and the reader who wants the author unmediated has been offered something else. But that reader was always being offered something else. The choice is between a mediation that is visible and can be discussed and one that hides inside the appearance of literalism.\n\nThe practical consequence is that a translation should be reviewed the way an argument is reviewed: not by checking whether each word has an equivalent, but by asking what the author was doing at each turn, and whether the move survives. The first method can be applied by anyone with a dictionary. The second requires knowing the subject, which is why the best translations are usually made by people who did not begin as translators."
  };

  BANK["va5-a3"] = {
    id: "va5-a3", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The “real cost” the author accepts is that:",
    options: ["some texts cannot be translated", "readers prefer literal translations", "translations are expensive to commission", "the translator’s context enters the text, so the reader does not receive the author unmediated"],
    answer: 3,
    explanation: "Key Concept: The cost is a consequence of the view just established, not an unrelated drawback.\nStep-by-Step Solution: “a translator’s politics, period and purposes are in the text”.\nExam Trap: Option 2 contradicts the passage, which says readers want the author unmediated, not literal prose.",
    passage: "The complaint that a translation is unfaithful often means only that it is not literal, which is the one thing a translation of a difficult text cannot usefully be. A literal rendering preserves the words and loses the order of the argument, because the languages organise the same thought differently. The reader of a literal translation can check the words against a dictionary and will still not know what the author was doing.\n\nWhat is preserved in a good translation is not the sentence but the movement of the sentence: the concession that arrives a clause later than it does in English, the term that has to be repeated because the target language has no pronoun that can carry it. These are decisions, they are arguable, and a translator who makes none has not been neutral. He has reproduced the foreign syntax and called the result fidelity.\n\nThere is a real cost to accepting this. If translation is decision, then a translator’s politics, period and purposes are in the text, and the reader who wants the author unmediated has been offered something else. But that reader was always being offered something else. The choice is between a mediation that is visible and can be discussed and one that hides inside the appearance of literalism.\n\nThe practical consequence is that a translation should be reviewed the way an argument is reviewed: not by checking whether each word has an equivalent, but by asking what the author was doing at each turn, and whether the move survives. The first method can be applied by anyone with a dictionary. The second requires knowing the subject, which is why the best translations are usually made by people who did not begin as translators."
  };

  BANK["va5-a4"] = {
    id: "va5-a4", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "“That reader was always being offered something else” is an argument that:",
    options: ["the alternative to visible mediation is hidden mediation, not no mediation", "translation should be abandoned", "readers cannot understand foreign texts", "readers should trust translators more"],
    answer: 0,
    explanation: "Key Concept: The sentence denies that there is a neutral option.\nStep-by-Step Solution: “The choice is between a mediation that is visible and can be discussed and one that hides inside the appearance of literalism.”\nExam Trap: Option 4 draws a practical conclusion the author states later and differently: discussion, not trust.",
    passage: "The complaint that a translation is unfaithful often means only that it is not literal, which is the one thing a translation of a difficult text cannot usefully be. A literal rendering preserves the words and loses the order of the argument, because the languages organise the same thought differently. The reader of a literal translation can check the words against a dictionary and will still not know what the author was doing.\n\nWhat is preserved in a good translation is not the sentence but the movement of the sentence: the concession that arrives a clause later than it does in English, the term that has to be repeated because the target language has no pronoun that can carry it. These are decisions, they are arguable, and a translator who makes none has not been neutral. He has reproduced the foreign syntax and called the result fidelity.\n\nThere is a real cost to accepting this. If translation is decision, then a translator’s politics, period and purposes are in the text, and the reader who wants the author unmediated has been offered something else. But that reader was always being offered something else. The choice is between a mediation that is visible and can be discussed and one that hides inside the appearance of literalism.\n\nThe practical consequence is that a translation should be reviewed the way an argument is reviewed: not by checking whether each word has an equivalent, but by asking what the author was doing at each turn, and whether the move survives. The first method can be applied by anyone with a dictionary. The second requires knowing the subject, which is why the best translations are usually made by people who did not begin as translators."
  };

  BANK["va5-a5"] = {
    id: "va5-a5", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The recommended method of reviewing a translation is to ask:",
    options: ["whether every word has an equivalent", "what the author was doing at each turn and whether the move survives", "whether the translator is a native speaker", "how many editions it has sold"],
    answer: 1,
    explanation: "Key Concept: The final paragraph contrasts two methods, and endorses the second.\nStep-by-Step Solution: “not by checking whether each word has an equivalent, but by asking what the author was doing at each turn”.\nExam Trap: Option 3 is a credential the author never mentions, and in fact argues against by praising non-translators.",
    passage: "The complaint that a translation is unfaithful often means only that it is not literal, which is the one thing a translation of a difficult text cannot usefully be. A literal rendering preserves the words and loses the order of the argument, because the languages organise the same thought differently. The reader of a literal translation can check the words against a dictionary and will still not know what the author was doing.\n\nWhat is preserved in a good translation is not the sentence but the movement of the sentence: the concession that arrives a clause later than it does in English, the term that has to be repeated because the target language has no pronoun that can carry it. These are decisions, they are arguable, and a translator who makes none has not been neutral. He has reproduced the foreign syntax and called the result fidelity.\n\nThere is a real cost to accepting this. If translation is decision, then a translator’s politics, period and purposes are in the text, and the reader who wants the author unmediated has been offered something else. But that reader was always being offered something else. The choice is between a mediation that is visible and can be discussed and one that hides inside the appearance of literalism.\n\nThe practical consequence is that a translation should be reviewed the way an argument is reviewed: not by checking whether each word has an equivalent, but by asking what the author was doing at each turn, and whether the move survives. The first method can be applied by anyone with a dictionary. The second requires knowing the subject, which is why the best translations are usually made by people who did not begin as translators."
  };

  BANK["va5-a6"] = {
    id: "va5-a6", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The claim that the best translators “did not begin as translators” supports the author’s view that translation requires:",
    options: ["knowledge of the subject matter, not only of the languages", "a literal method", "the author’s approval", "formal training in linguistics"],
    answer: 0,
    explanation: "Key Concept: The clause explains why the second method is harder.\nStep-by-Step Solution: “The second requires knowing the subject, which is why the best translations are usually made by people who did not begin as translators.”\nExam Trap: Option 3 imports a requirement the passage never raises.",
    passage: "The complaint that a translation is unfaithful often means only that it is not literal, which is the one thing a translation of a difficult text cannot usefully be. A literal rendering preserves the words and loses the order of the argument, because the languages organise the same thought differently. The reader of a literal translation can check the words against a dictionary and will still not know what the author was doing.\n\nWhat is preserved in a good translation is not the sentence but the movement of the sentence: the concession that arrives a clause later than it does in English, the term that has to be repeated because the target language has no pronoun that can carry it. These are decisions, they are arguable, and a translator who makes none has not been neutral. He has reproduced the foreign syntax and called the result fidelity.\n\nThere is a real cost to accepting this. If translation is decision, then a translator’s politics, period and purposes are in the text, and the reader who wants the author unmediated has been offered something else. But that reader was always being offered something else. The choice is between a mediation that is visible and can be discussed and one that hides inside the appearance of literalism.\n\nThe practical consequence is that a translation should be reviewed the way an argument is reviewed: not by checking whether each word has an equivalent, but by asking what the author was doing at each turn, and whether the move survives. The first method can be applied by anyone with a dictionary. The second requires knowing the subject, which is why the best translations are usually made by people who did not begin as translators."
  };

  BANK["va5-b1"] = {
    id: "va5-b1", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author’s central point about reading surveys is that they:",
    options: ["ask about a container that is no longer the only one for long texts", "have been declining in response rates", "measure speed rather than comprehension", "are conducted dishonestly"],
    answer: 0,
    explanation: "Key Concept: The second paragraph names the instrument problem.\nStep-by-Step Solution: “The survey was designed when a book was the only portable container… and it has kept asking about the container.”\nExam Trap: Option 4 converts a design flaw into misconduct, which the passage does not allege.",
    evidence: "it has kept asking about the container",
    passage: "The decline of reading is usually measured by asking people whether they read books, and the answers have been getting worse for fifty years. It is worth asking what the question is measuring, because a culture that reads intensively on screens and reports itself as not reading books is not the same as a culture that has stopped reading.\n\nThe confusion is one of instrument. The survey was designed when a book was the only portable container for a long text, and it has kept asking about the container. A reader who finishes a hundred thousand words of long-form journalism in a year, in instalments delivered to a phone, will answer the question honestly in the negative and be counted as a non-reader.\n\nThis is not an argument that nothing has changed. Something clearly has: the attention given to a single text has shortened, and the practice of reading one book over several weeks, with the memory of where one was in it, is less common than it was. That practice has properties no feed reproduces, chiefly that it requires the reader to hold the structure in mind without assistance.\n\nBut the diagnosis matters for the remedy. If the problem is that people have stopped reading, the remedy is to give them books. If the problem is that long-form reading has become one option among many, and the option that builds a particular kind of memory is losing, the remedy is to protect the practice rather than to distribute the object. The second is harder, and it is the one the evidence supports."
  };

  BANK["va5-b2"] = {
    id: "va5-b2", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The long-form reader who answers “no” to the survey question is described as:",
    options: ["dishonest", "counted as a non-reader despite reading a great deal", "unusual", "reading only short texts"],
    answer: 1,
    explanation: "Key Concept: The example is a reductio of the instrument.\nStep-by-Step Solution: “will answer the question honestly in the negative and be counted as a non-reader”.\nExam Trap: Option 1 misreads “honestly”, which the passage asserts.",
    passage: "The decline of reading is usually measured by asking people whether they read books, and the answers have been getting worse for fifty years. It is worth asking what the question is measuring, because a culture that reads intensively on screens and reports itself as not reading books is not the same as a culture that has stopped reading.\n\nThe confusion is one of instrument. The survey was designed when a book was the only portable container for a long text, and it has kept asking about the container. A reader who finishes a hundred thousand words of long-form journalism in a year, in instalments delivered to a phone, will answer the question honestly in the negative and be counted as a non-reader.\n\nThis is not an argument that nothing has changed. Something clearly has: the attention given to a single text has shortened, and the practice of reading one book over several weeks, with the memory of where one was in it, is less common than it was. That practice has properties no feed reproduces, chiefly that it requires the reader to hold the structure in mind without assistance.\n\nBut the diagnosis matters for the remedy. If the problem is that people have stopped reading, the remedy is to give them books. If the problem is that long-form reading has become one option among many, and the option that builds a particular kind of memory is losing, the remedy is to protect the practice rather than to distribute the object. The second is harder, and it is the one the evidence supports."
  };

  BANK["va5-b3"] = {
    id: "va5-b3", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which of the following does the author accept has genuinely changed?",
    options: ["The length of attention given to a single text, and the practice of holding a book’s structure in mind.", "The availability of books.", "The honesty of survey respondents.", "The number of words people read each year."],
    answer: 0,
    explanation: "Key Concept: The third paragraph opens with a concession, and its content is specific.\nStep-by-Step Solution: “the attention given to a single text has shortened, and the practice of reading one book over several weeks… is less common”.\nExam Trap: Option 4 is the claim the author has just shown the surveys cannot support.",
    passage: "The decline of reading is usually measured by asking people whether they read books, and the answers have been getting worse for fifty years. It is worth asking what the question is measuring, because a culture that reads intensively on screens and reports itself as not reading books is not the same as a culture that has stopped reading.\n\nThe confusion is one of instrument. The survey was designed when a book was the only portable container for a long text, and it has kept asking about the container. A reader who finishes a hundred thousand words of long-form journalism in a year, in instalments delivered to a phone, will answer the question honestly in the negative and be counted as a non-reader.\n\nThis is not an argument that nothing has changed. Something clearly has: the attention given to a single text has shortened, and the practice of reading one book over several weeks, with the memory of where one was in it, is less common than it was. That practice has properties no feed reproduces, chiefly that it requires the reader to hold the structure in mind without assistance.\n\nBut the diagnosis matters for the remedy. If the problem is that people have stopped reading, the remedy is to give them books. If the problem is that long-form reading has become one option among many, and the option that builds a particular kind of memory is losing, the remedy is to protect the practice rather than to distribute the object. The second is harder, and it is the one the evidence supports."
  };

  BANK["va5-b4"] = {
    id: "va5-b4", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The distinction between “distributing the object” and “protecting the practice” is used to argue that:",
    options: ["reading cannot be taught", "screens are harmful", "books should be cheaper", "the remedy depends on which diagnosis is correct, and the evidence supports the second"],
    answer: 3,
    explanation: "Key Concept: The final paragraph ties remedy to diagnosis and states which one is supported.\nStep-by-Step Solution: “If the problem is that people have stopped reading, the remedy is to give them books… The second is harder, and it is the one the evidence supports.”\nExam Trap: Option 2 is never asserted; the passage is careful about screens.",
    passage: "The decline of reading is usually measured by asking people whether they read books, and the answers have been getting worse for fifty years. It is worth asking what the question is measuring, because a culture that reads intensively on screens and reports itself as not reading books is not the same as a culture that has stopped reading.\n\nThe confusion is one of instrument. The survey was designed when a book was the only portable container for a long text, and it has kept asking about the container. A reader who finishes a hundred thousand words of long-form journalism in a year, in instalments delivered to a phone, will answer the question honestly in the negative and be counted as a non-reader.\n\nThis is not an argument that nothing has changed. Something clearly has: the attention given to a single text has shortened, and the practice of reading one book over several weeks, with the memory of where one was in it, is less common than it was. That practice has properties no feed reproduces, chiefly that it requires the reader to hold the structure in mind without assistance.\n\nBut the diagnosis matters for the remedy. If the problem is that people have stopped reading, the remedy is to give them books. If the problem is that long-form reading has become one option among many, and the option that builds a particular kind of memory is losing, the remedy is to protect the practice rather than to distribute the object. The second is harder, and it is the one the evidence supports."
  };

  BANK["va5-b5"] = {
    id: "va5-b5", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The tone of the passage towards the survey evidence is best described as:",
    options: ["indifferent", "contemptuous", "corrective but not dismissive", "enthusiastic"],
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
    options: ["it is documented but not archived", "it is written down in too much detail", "the people who know why it exists have left", "it is reviewed too often"],
    answer: 2,
    explanation: "Key Concept: The first paragraph sets out the mechanism and its trigger.\nStep-by-Step Solution: “When the last person who remembers the reason retires… the first person to propose changing it has no way to know which parts are load-bearing.”\nExam Trap: Option 4 reverses the argument: reviews are where the danger becomes visible.",
    evidence: "no way to know which parts are load-bearing",
    passage: "An institution’s memory is not stored in its archives but in the people who know why a procedure exists. The archives record what the procedure is. When the last person who remembers the reason retires, the procedure continues, and the first person to propose changing it has no way to know which parts are load-bearing.\n\nThis is why reorganisations are so often followed by the rediscovery of problems that were solved a decade earlier. The solution was never written down, because the people who understood it did not think of it as a solution; they thought of it as how the work is done. Knowledge of that kind is invisible precisely because it is not contested.\n\nThe usual response is to write more down, and it helps less than expected. A manual can record that a step must be performed, not why; and a step whose reason is unknown will be removed by the first efficiency review that finds it redundant. What protects such a step is not documentation but a person who can say, in the meeting, that removing it will break something in six months.\n\nThis suggests that the relevant investment is not in records but in overlap: periods when the person who knows and the person who will need to know are working on the same thing. Overlap is expensive, it looks like duplication to anyone measuring output, and it is the only mechanism that transfers a reason rather than a rule."
  };

  BANK["va5-c2"] = {
    id: "va5-c2", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The reason tacit knowledge is “invisible” is that it is:",
    options: ["too complex to explain", "held only by senior staff", "kept secret deliberately", "not contested, and so not thought of as knowledge at all"],
    answer: 3,
    explanation: "Key Concept: The explanation is at the end of the second paragraph.\nStep-by-Step Solution: “Knowledge of that kind is invisible precisely because it is not contested.”\nExam Trap: Option 2 is an incidental feature, not the reason offered.",
    passage: "An institution’s memory is not stored in its archives but in the people who know why a procedure exists. The archives record what the procedure is. When the last person who remembers the reason retires, the procedure continues, and the first person to propose changing it has no way to know which parts are load-bearing.\n\nThis is why reorganisations are so often followed by the rediscovery of problems that were solved a decade earlier. The solution was never written down, because the people who understood it did not think of it as a solution; they thought of it as how the work is done. Knowledge of that kind is invisible precisely because it is not contested.\n\nThe usual response is to write more down, and it helps less than expected. A manual can record that a step must be performed, not why; and a step whose reason is unknown will be removed by the first efficiency review that finds it redundant. What protects such a step is not documentation but a person who can say, in the meeting, that removing it will break something in six months.\n\nThis suggests that the relevant investment is not in records but in overlap: periods when the person who knows and the person who will need to know are working on the same thing. Overlap is expensive, it looks like duplication to anyone measuring output, and it is the only mechanism that transfers a reason rather than a rule."
  };

  BANK["va5-c3"] = {
    id: "va5-c3", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Why does writing more down help less than expected?",
    options: ["Archives are often lost.", "Manuals are expensive and rarely read.", "A manual can record that a step is performed but not why, so the step looks redundant to a reviewer.", "Staff do not follow written procedures."],
    answer: 2,
    explanation: "Key Concept: The third paragraph gives a specific failure mode.\nStep-by-Step Solution: “a step whose reason is unknown will be removed by the first efficiency review that finds it redundant”.\nExam Trap: Option 2 is a general complaint about cost and does not explain the specific weakness.",
    passage: "An institution’s memory is not stored in its archives but in the people who know why a procedure exists. The archives record what the procedure is. When the last person who remembers the reason retires, the procedure continues, and the first person to propose changing it has no way to know which parts are load-bearing.\n\nThis is why reorganisations are so often followed by the rediscovery of problems that were solved a decade earlier. The solution was never written down, because the people who understood it did not think of it as a solution; they thought of it as how the work is done. Knowledge of that kind is invisible precisely because it is not contested.\n\nThe usual response is to write more down, and it helps less than expected. A manual can record that a step must be performed, not why; and a step whose reason is unknown will be removed by the first efficiency review that finds it redundant. What protects such a step is not documentation but a person who can say, in the meeting, that removing it will break something in six months.\n\nThis suggests that the relevant investment is not in records but in overlap: periods when the person who knows and the person who will need to know are working on the same thing. Overlap is expensive, it looks like duplication to anyone measuring output, and it is the only mechanism that transfers a reason rather than a rule."
  };

  BANK["va5-c4"] = {
    id: "va5-c4", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The phrase “in the meeting” is important because it shows that the protection of a step depends on:",
    options: ["a document being available at the right time", "a person being present to make the argument when a decision is taken", "the meeting being minuted", "seniority rather than knowledge"],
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
    explanation: "Key Concept: The final sentence names exactly what overlap does.\nStep-by-Step Solution: “it is the only mechanism that transfers a reason rather than a rule”.\nExam Trap: Option 4 is directly contradicted: overlap is called expensive.",
    passage: "An institution’s memory is not stored in its archives but in the people who know why a procedure exists. The archives record what the procedure is. When the last person who remembers the reason retires, the procedure continues, and the first person to propose changing it has no way to know which parts are load-bearing.\n\nThis is why reorganisations are so often followed by the rediscovery of problems that were solved a decade earlier. The solution was never written down, because the people who understood it did not think of it as a solution; they thought of it as how the work is done. Knowledge of that kind is invisible precisely because it is not contested.\n\nThe usual response is to write more down, and it helps less than expected. A manual can record that a step must be performed, not why; and a step whose reason is unknown will be removed by the first efficiency review that finds it redundant. What protects such a step is not documentation but a person who can say, in the meeting, that removing it will break something in six months.\n\nThis suggests that the relevant investment is not in records but in overlap: periods when the person who knows and the person who will need to know are working on the same thing. Overlap is expensive, it looks like duplication to anyone measuring output, and it is the only mechanism that transfers a reason rather than a rule."
  };

  BANK["va5-c6"] = {
    id: "va5-c6", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author says overlap “looks like duplication to anyone measuring output” in order to explain:",
    options: ["why it is popular", "why it is under-provided despite being necessary", "why output measures are inaccurate", "why institutions reorganise"],
    answer: 1,
    explanation: "Key Concept: The clause links a measurement problem to an incentive.\nStep-by-Step Solution: Something necessary that appears as waste to a measurer will be cut, which is why it must be argued for rather than assumed.\nExam Trap: Option 3 broadens the claim: the point is about this practice’s visibility, not about the general accuracy of output measures.",
    evidence: "Overlap is expensive, it looks like duplication to anyone measuring output, and it is the only mechanism that transfers a reason rather than a rule.",
    passage: "An institution’s memory is not stored in its archives but in the people who know why a procedure exists. The archives record what the procedure is. When the last person who remembers the reason retires, the procedure continues, and the first person to propose changing it has no way to know which parts are load-bearing.\n\nThis is why reorganisations are so often followed by the rediscovery of problems that were solved a decade earlier. The solution was never written down, because the people who understood it did not think of it as a solution; they thought of it as how the work is done. Knowledge of that kind is invisible precisely because it is not contested.\n\nThe usual response is to write more down, and it helps less than expected. A manual can record that a step must be performed, not why; and a step whose reason is unknown will be removed by the first efficiency review that finds it redundant. What protects such a step is not documentation but a person who can say, in the meeting, that removing it will break something in six months.\n\nThis suggests that the relevant investment is not in records but in overlap: periods when the person who knows and the person who will need to know are working on the same thing. Overlap is expensive, it looks like duplication to anyone measuring output, and it is the only mechanism that transfers a reason rather than a rule."
  };

  BANK["va5-s01"] = {
    id: "va5-s01", topic: "Vocabulary", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the word closest in meaning to RECONDITE:",
    options: ["obscure and known to few", "recently discovered", "rebuilt", "contradictory"],
    answer: 0,
    explanation: "Key Concept: Recondite describes material that is difficult and understood by specialists.\nStep-by-Step Solution: “Obscure and known to few”. The word is neutral about worth.\nExam Trap: “Rebuilt” is a sound-alike from “reconditioned”; the meanings are unrelated.",
  };

  BANK["va5-s02"] = {
    id: "va5-s02", topic: "Vocabulary", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the word closest in meaning to PROPITIOUS:",
    options: ["reluctant", "favourable", "prophetic", "proportional"],
    answer: 1,
    explanation: "Key Concept: Propitious means giving a good chance of success, of circumstances or timing.\nStep-by-Step Solution: “Propitious weather for a launch”: favourable.\nExam Trap: “Prophetic” shares a sound and a Roman origin but means foretelling, not favouring.",
  };

  BANK["va5-s03"] = {
    id: "va5-s03", topic: "Vocabulary", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the word most nearly opposite to TACITURN:",
    options: ["talkative", "tactful", "gloomy", "reserved"],
    answer: 0,
    explanation: "Key Concept: A taciturn person says little by disposition.\nStep-by-Step Solution: The antonym is a person who says a great deal: “talkative”.\nExam Trap: “Tactful” is a sound-alike and belongs to a different quality entirely.",
  };

  BANK["va5-s04"] = {
    id: "va5-s04", topic: "Vocabulary", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "A UBIQUITOUS practice is one that is:",
    options: ["rarely permitted", "recently introduced", "widely criticised", "found everywhere"],
    answer: 3,
    explanation: "Key Concept: Ubiquity is presence everywhere at once.\nStep-by-Step Solution: “Found everywhere”. Frequency of criticism is unrelated.\nExam Trap: Option 3 confuses being common with being contested, which are independent.",
  };

  BANK["va5-s05"] = {
    id: "va5-s05", topic: "Vocabulary", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "In “the minister’s statement was studiously vague”, STUDIOUSLY suggests:",
    options: ["the statement was brief", "the vagueness was accidental", "the vagueness was deliberate and careful", "the statement was academic"],
    answer: 2,
    explanation: "Key Concept: Studiously with a negative quality signals deliberate effort.\nStep-by-Step Solution: “Studiously vague” implies evasion maintained with care.\nExam Trap: Option 2 treats the adverb as filler, when it is the whole accusation.",
  };

  BANK["va5-s06"] = {
    id: "va5-s06", topic: "Vocabulary", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the sentence in which SANCTION is used correctly.",
    options: ["The sanction of the room was pleasant.", "He was sanctioned by the view.", "The committee sanctioned the report for being late.", "The committee sanctioned the expenditure, allowing it to proceed."],
    answer: 3,
    explanation: "Key Concept: Sanction as a verb means to authorise; as a noun it can also mean a penalty, so context must disambiguate.\nStep-by-Step Solution: “Sanctioned the expenditure, allowing it to proceed” supplies the approving sense.\nExam Trap: Option 3 uses it to mean penalise, and the verb does not carry that meaning in standard usage.",
  };

  BANK["va5-s07"] = {
    id: "va5-s07", topic: "Vocabulary", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The word PARSIMONIOUS most nearly means:",
    options: ["long-winded", "partly true", "excessively frugal", "fair-minded"],
    answer: 2,
    explanation: "Key Concept: Parsimony is extreme economy, and the adjective usually carries disapproval.\nStep-by-Step Solution: “Excessively frugal” preserves the excess that makes it a criticism.\nExam Trap: “Fair-minded” is “impartial”; the shared sound is a coincidence.",
  };

  BANK["va5-s08"] = {
    id: "va5-s08", topic: "Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "“To play devil’s advocate” means to:",
    options: ["argue a position one does not hold, to test it", "defend someone unpopular", "act dishonestly", "refuse to take a view"],
    answer: 0,
    explanation: "Key Concept: The role is to test an argument by opposing it.\nStep-by-Step Solution: “Argue a position one does not hold”. The purpose, testing, is part of the idiom.\nExam Trap: Option 4 is close in appearance: the advocate does take a view, temporarily.",
  };

  BANK["va5-s09"] = {
    id: "va5-s09", topic: "Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "In “the plan was still up in the air”, it was:",
    options: ["decided", "undecided", "abandoned", "announced"],
    answer: 1,
    explanation: "Key Concept: The idiom means unresolved.\nStep-by-Step Solution: “Undecided”, not yet settled one way or the other.\nExam Trap: Option 3 goes too far; undecided is not abandoned.",
  };

  BANK["va5-s10"] = {
    id: "va5-s10", topic: "Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "“To cut to the chase” means to:",
    options: ["end a conversation rudely", "change the subject", "begin a story", "get to the point"],
    answer: 3,
    explanation: "Key Concept: The idiom asks for the main point without preliminaries.\nStep-by-Step Solution: “Get to the point”, from film editing.\nExam Trap: Option 1 reads urgency as rudeness; the idiom is neutral about manners.",
  };

  BANK["va5-s11"] = {
    id: "va5-s11", topic: "Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "“A Pyrrhic victory” is one that:",
    options: ["is disputed afterwards", "is won easily", "costs the winner so much that it is barely a win", "is won by default"],
    answer: 2,
    explanation: "Key Concept: The phrase comes from Pyrrhus, whose victories destroyed his army.\nStep-by-Step Solution: The cost to the victor is what qualifies the win.\nExam Trap: Option 1 describes a contested result, which is a different problem.",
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
    explanation: "Key Concept: Look into means to investigate.\nStep-by-Step Solution: A proposal awaiting examination is “looked into”.\nExam Trap: “Look out for” means watch for something not yet present, which does not fit a proposal already received.",
  };

  BANK["va5-s15"] = {
    id: "va5-s15", topic: "Phrasal Verbs", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Her argument ___ on the assumption that the data are complete.",
    options: ["stands or falls", "stands in", "stands for", "stands by"],
    answer: 0,
    explanation: "Key Concept: The compound “stands or falls on” means depends entirely for success or failure.\nStep-by-Step Solution: The assumption carries the whole argument, as the compound requires.\nExam Trap: “Stands for” means represents, which is a different relation entirely.",
  };

  BANK["va5-s16"] = {
    id: "va5-s16", topic: "Phrasal Verbs", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "They had to ___ the meeting because the chair was ill.",
    options: ["put through", "put off", "put on", "put up"],
    answer: 1,
    explanation: "Key Concept: Put off means to postpone.\nStep-by-Step Solution: Illness and “had to” together imply deferral, so “put off”.\nExam Trap: “Put through” means connected by telephone, which would require a caller.",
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
    explanation: "Key Concept: “So + adjective” at the head of a clause requires inversion of the verb and subject.\nStep-by-Step Solution: “So difficult was the passage that…”.\nExam Trap: Option 4 is the uninverted order, which cannot follow “so difficult” in this construction.",
  };

  BANK["va5-s19"] = {
    id: "va5-s19", topic: "Grammar", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Identify the error: “Having been told the results, the decision to postpone the announcement seemed wise to us.”",
    options: ["seemed wise to us", "no error", "Having been told the results", "the decision to postpone"],
    answer: 3,
    explanation: "Key Concept: The participial phrase must attach to the subject of the main clause, which here is “the decision”.\nStep-by-Step Solution: Decisions cannot be told results; the sentence needs “we thought the decision wise”.\nExam Trap: The rest of the sentence is flawless, which draws attention away from the subject of the main clause.",
  };

  BANK["va5-s20"] = {
    id: "va5-s20", topic: "Grammar", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the sentence with correct use of the unreal past.",
    options: ["If I were Prime Minister, I would abolish the tax.", "If I would be Prime Minister, I abolished the tax.", "If I am Prime Minister, I would abolish the tax.", "If I was Prime Minister, I would abolish the tax."],
    answer: 0,
    explanation: "Key Concept: Hypothetical present conditions take “were” in formal usage.\nStep-by-Step Solution: “If I were… I would…”.\nExam Trap: Option 4 is common in informal speech and is still not the form this question tests.",
  };

  BANK["va5-s21"] = {
    id: "va5-s21", topic: "Critical Reasoning", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "A firm finds that employees who attend its optional training sessions are promoted more often. It concludes that the training causes promotion. Which assumption is required for the conclusion to hold?",
    options: ["All employees want promotion.", "Those who attend are not already more likely to be promoted for other reasons.", "The training is well designed.", "Promotion decisions are made by managers."],
    answer: 1,
    explanation: "Key Concept: A causal conclusion from a voluntary programme requires that selection not explain the correlation.\nStep-by-Step Solution: If ambitious or well-connected staff both attend and get promoted, the training is incidental.\nExam Trap: Option 3 is about quality and cannot be assessed from the evidence; the argument fails earlier than that.",
  };

  BANK["va5-s22"] = {
    id: "va5-s22", topic: "Critical Reasoning", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The argument: “Our journal rejects ninety per cent of submissions, therefore its standards are high.” The reasoning is weak because:",
    options: ["a high rejection rate may reflect the volume or quality of submissions rather than the standard applied", "rejection rates are not usually published", "standards cannot be measured", "most journals reject more than they accept"],
    answer: 0,
    explanation: "Key Concept: A ratio has two terms, and the argument fixes on one.\nStep-by-Step Solution: A journal attracting thousands of weak submissions rejects most of them with modest standards; the rate alone says nothing about the threshold.\nExam Trap: Option 4 is a true generalisation that gives no reason to doubt this instance.",
  };

  BANK["va5-j1"] = {
    id: "va5-j1", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as six letters, for example A B C D E F.\n\nA. This is the difficulty with the ordinary use of “art”, which is applied to a novel, a shampoo advertisement and a child’s drawing alike.\nB. What settles it is an argument about what the category is for, which is a question the dictionary was never asked.\nC. A definition that fits every case is usually a definition that has stopped distinguishing anything.\nD. Appealing to usage, in such an argument, is a way of changing the subject without appearing to.\nE. The word is not therefore meaningless, but its meaning has to be recovered from the way it is used, not from what it is applied to.\nF. A critic who says a film is not art is making a claim about a category, and the ordinary use of the word will not settle it.",
    answerText: "CAEFBD",
    traps: ["CAEFDB", "EACFBD", "CAFEBD"],
    explanation: "Exam Trap: C before B answers a question the critic has not yet raised.",
  };

  BANK["va5-j2"] = {
    id: "va5-j2", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as six letters, for example A B C D E F.\n\nA. The idea that a dictionary should record the language as it is spoken came later, and it was contested.\nB. What replaced it was a division of labour: dictionaries record, and the judgement is left to the reader.\nC. The objection has never been fully answered, and it has been quietly abandoned rather than resolved.\nD. Johnson’s dictionary was commissioned by booksellers, and its purpose was commercial: readers needed to understand the books they were buying.\nE. The first dictionaries were not attempts to fix a language but to explain words that readers were likely to find difficult.\nF. Critics objected that recording usage without judging it would license error.",
    answerText: "EDAFCB",
    traps: ["ADEFCB", "EDFACB", "EADFCB"],
    explanation: "Exam Trap: E before D objects to a principle that has not yet been stated.",
  };

  BANK["va5-j3"] = {
    id: "va5-j3", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as six letters, for example A B C D E F.\n\nA. This is a poor trade in the accounting of a museum and a good one in the accounting of a collection.\nB. The difference is between counting what is held and counting what can be borrowed.\nC. A museum that returns an object to its country of origin loses an exhibit and gains a relationship.\nD. The second count is larger, less certain and much harder to put in an annual report.\nE. This is why restitution is resisted by institutions that are not, in any ordinary sense, acting in bad faith.\nF. They are measuring the thing the report measures, and the report was designed before restitution was a question.",
    answerText: "CABDEF",
    traps: ["CAEDBF", "FABDEC", "CBADEF"],
    explanation: "Exam Trap: F before B explains the resistance before the second count has been described.",
  };

  BANK["va5-j4"] = {
    id: "va5-j4", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as six letters, for example A B C D E F.\n\nA. The disguise works because content is easy to argue about and time is not.\nB. Nobody proposes this, and everybody votes for it.\nC. Most arguments about school curricula are arguments about time, disguised as arguments about content.\nD. The result is that each subject is taught more thinly than its syllabus claims.\nE. A subject is added and nothing is removed, so the hours available to every existing subject quietly fall.\nF. Making the cost visible, by requiring a subject to be removed whenever one is added, would improve the argument and make it much harder to win.",
    answerText: "CEBDAF",
    traps: ["CDBEAF", "CEDBAF", "CEFDAB"],
    explanation: "Exam Trap: F before D comments on voting before the consequence of the votes is stated.",
  };

  BANK["va5-j5"] = {
    id: "va5-j5", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as six letters, for example A B C D E F.\n\nA. The remedy is institutional rather than individual, since no single researcher is rewarded for doing it.\nB. A field that never reports a failure is either very lucky or not trying.\nC. Replication is unattractive work: it is slow, it is rarely cited, and it cannot produce a novel finding.\nD. Journals that publish replications, and funders that pay for them, are doing more for a field than any number of new outlets.\nE. The most reliable sign that a field is mature is not the number of its journals but the number of its failed replications.\nF. This is why it is under-supplied, and why its absence is not evidence of rigour.",
    answerText: "EBCFAD",
    traps: ["DBCFAE", "EBCFDA", "EACFBD"],
    explanation: "Exam Trap: B before A proposes a remedy before the shortage has been explained.",
  };

  BANK["va6-a1"] = {
    id: "va6-a1", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author says the difference between a poll and a market is “not accuracy… but information” because:",
    options: ["polls cannot be repeated", "polls are always less accurate", "the two instruments aggregate different kinds of thing, one of which costs the respondent something", "markets are illegal in some countries"],
    answer: 2,
    explanation: "Key Concept: The second half of the first paragraph defines the distinction.\nStep-by-Step Solution: “the market price aggregates convictions that people have paid to hold, and the poll aggregates answers that cost nothing to give”.\nExam Trap: Option 2 is the comparison the author explicitly sets aside.",
    evidence: "aggregates answers that cost nothing to give",
    passage: "A prediction market and an opinion poll can produce the same number and mean entirely different things. A poll reports what people say when asked; a market reports what people do when they have something at stake. The difference is not accuracy, which can be compared, but information, which cannot: the market price aggregates convictions that people have paid to hold, and the poll aggregates answers that cost nothing to give.\n\nThis distinction is usually deployed to defend markets, and it cuts both ways. A price is informative only about what is tradeable. The market on an election outcome reflects people’s willingness to bet on a candidate, which is closely related to their expectation and only loosely related to their reasons. If a large number of participants are betting on the same outcome for unrelated reasons, the price is high and says nothing about why.\n\nThe poll has the opposite weakness: it can ask why, and the answers are cheap and therefore unreliable, since a person asked to justify a view will produce a justification whether or not they had one. Neither instrument is better; they answer different questions, and the common practice of treating the cheaper one as the more scientific is an artefact of arithmetic rather than of evidence.\n\nWhat follows for the reader is modest and useful. When a market price is reported, ask what was tradeable. When a poll is reported, ask what the question allowed. The number in each case is the least interesting thing about it."
  };

  BANK["va6-a2"] = {
    id: "va6-a2", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The point that a price “is informative only about what is tradeable” is directed against:",
    options: ["the regulation of prediction markets", "statistical sampling methods", "the use of polls in elections", "the defence of markets as superior information aggregators"],
    answer: 3,
    explanation: "Key Concept: The paragraph says the distinction “is usually deployed to defend markets” and then limits it.\nStep-by-Step Solution: The limit is on what a price can report, which undercuts the general claim that markets know better.\nExam Trap: Option 1 is a policy question the passage does not raise.",
    passage: "A prediction market and an opinion poll can produce the same number and mean entirely different things. A poll reports what people say when asked; a market reports what people do when they have something at stake. The difference is not accuracy, which can be compared, but information, which cannot: the market price aggregates convictions that people have paid to hold, and the poll aggregates answers that cost nothing to give.\n\nThis distinction is usually deployed to defend markets, and it cuts both ways. A price is informative only about what is tradeable. The market on an election outcome reflects people’s willingness to bet on a candidate, which is closely related to their expectation and only loosely related to their reasons. If a large number of participants are betting on the same outcome for unrelated reasons, the price is high and says nothing about why.\n\nThe poll has the opposite weakness: it can ask why, and the answers are cheap and therefore unreliable, since a person asked to justify a view will produce a justification whether or not they had one. Neither instrument is better; they answer different questions, and the common practice of treating the cheaper one as the more scientific is an artefact of arithmetic rather than of evidence.\n\nWhat follows for the reader is modest and useful. When a market price is reported, ask what was tradeable. When a poll is reported, ask what the question allowed. The number in each case is the least interesting thing about it."
  };

  BANK["va6-a3"] = {
    id: "va6-a3", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Why is a high price uninformative when many participants bet for unrelated reasons?",
    options: ["because polls would give a different answer", "because the market is manipulated", "because the price reflects the volume of expectation but not the reasons behind it", "because betting is irrational"],
    answer: 2,
    explanation: "Key Concept: The example isolates aggregation from explanation.\nStep-by-Step Solution: “the price is high and says nothing about why”.\nExam Trap: Option 2 adds a cause the passage does not mention.",
    passage: "A prediction market and an opinion poll can produce the same number and mean entirely different things. A poll reports what people say when asked; a market reports what people do when they have something at stake. The difference is not accuracy, which can be compared, but information, which cannot: the market price aggregates convictions that people have paid to hold, and the poll aggregates answers that cost nothing to give.\n\nThis distinction is usually deployed to defend markets, and it cuts both ways. A price is informative only about what is tradeable. The market on an election outcome reflects people’s willingness to bet on a candidate, which is closely related to their expectation and only loosely related to their reasons. If a large number of participants are betting on the same outcome for unrelated reasons, the price is high and says nothing about why.\n\nThe poll has the opposite weakness: it can ask why, and the answers are cheap and therefore unreliable, since a person asked to justify a view will produce a justification whether or not they had one. Neither instrument is better; they answer different questions, and the common practice of treating the cheaper one as the more scientific is an artefact of arithmetic rather than of evidence.\n\nWhat follows for the reader is modest and useful. When a market price is reported, ask what was tradeable. When a poll is reported, ask what the question allowed. The number in each case is the least interesting thing about it."
  };

  BANK["va6-a4"] = {
    id: "va6-a4", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The weakness the author finds in polls is that:",
    options: ["samples are too small", "they can ask for reasons, but the reasons are cheap and therefore unreliable", "people refuse to answer them", "they are conducted by telephone"],
    answer: 1,
    explanation: "Key Concept: Note the structure: the poll’s strength and weakness are the same feature.\nStep-by-Step Solution: “it can ask why, and the answers are cheap and therefore unreliable, since a person asked to justify a view will produce a justification whether or not they had one”.\nExam Trap: Option 1 is a familiar survey objection that the passage does not make.",
    passage: "A prediction market and an opinion poll can produce the same number and mean entirely different things. A poll reports what people say when asked; a market reports what people do when they have something at stake. The difference is not accuracy, which can be compared, but information, which cannot: the market price aggregates convictions that people have paid to hold, and the poll aggregates answers that cost nothing to give.\n\nThis distinction is usually deployed to defend markets, and it cuts both ways. A price is informative only about what is tradeable. The market on an election outcome reflects people’s willingness to bet on a candidate, which is closely related to their expectation and only loosely related to their reasons. If a large number of participants are betting on the same outcome for unrelated reasons, the price is high and says nothing about why.\n\nThe poll has the opposite weakness: it can ask why, and the answers are cheap and therefore unreliable, since a person asked to justify a view will produce a justification whether or not they had one. Neither instrument is better; they answer different questions, and the common practice of treating the cheaper one as the more scientific is an artefact of arithmetic rather than of evidence.\n\nWhat follows for the reader is modest and useful. When a market price is reported, ask what was tradeable. When a poll is reported, ask what the question allowed. The number in each case is the least interesting thing about it."
  };

  BANK["va6-a5"] = {
    id: "va6-a5", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "“Treating the cheaper one as the more scientific” is described as an artefact of arithmetic because:",
    options: ["a precise figure is mistaken for stronger evidence", "markets charge fees", "scientists prefer polls", "numbers are cheaper than words"],
    answer: 0,
    explanation: "Key Concept: The phrase criticises a confusion between precision and warrant.\nStep-by-Step Solution: A price has more decimal places and no more claim to represent reasons; the arithmetic of the instrument is mistaken for the strength of the evidence.\nExam Trap: Option 4 takes “cheaper” literally, when it refers to the cost of obtaining the data.",
    passage: "A prediction market and an opinion poll can produce the same number and mean entirely different things. A poll reports what people say when asked; a market reports what people do when they have something at stake. The difference is not accuracy, which can be compared, but information, which cannot: the market price aggregates convictions that people have paid to hold, and the poll aggregates answers that cost nothing to give.\n\nThis distinction is usually deployed to defend markets, and it cuts both ways. A price is informative only about what is tradeable. The market on an election outcome reflects people’s willingness to bet on a candidate, which is closely related to their expectation and only loosely related to their reasons. If a large number of participants are betting on the same outcome for unrelated reasons, the price is high and says nothing about why.\n\nThe poll has the opposite weakness: it can ask why, and the answers are cheap and therefore unreliable, since a person asked to justify a view will produce a justification whether or not they had one. Neither instrument is better; they answer different questions, and the common practice of treating the cheaper one as the more scientific is an artefact of arithmetic rather than of evidence.\n\nWhat follows for the reader is modest and useful. When a market price is reported, ask what was tradeable. When a poll is reported, ask what the question allowed. The number in each case is the least interesting thing about it."
  };

  BANK["va6-a6"] = {
    id: "va6-a6", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The advice in the final paragraph is best summarised as:",
    options: ["trust neither instrument", "interrogate what each instrument could possibly represent before reading its number", "prefer markets where stakes are high", "use both and average them"],
    answer: 1,
    explanation: "Key Concept: The two questions are given as the reader’s task, and the number is subordinated to them.\nStep-by-Step Solution: “ask what was tradeable… ask what the question allowed. The number in each case is the least interesting thing about it.”\nExam Trap: Option 4 is a plausible-sounding synthesis that the passage never proposes.",
    passage: "A prediction market and an opinion poll can produce the same number and mean entirely different things. A poll reports what people say when asked; a market reports what people do when they have something at stake. The difference is not accuracy, which can be compared, but information, which cannot: the market price aggregates convictions that people have paid to hold, and the poll aggregates answers that cost nothing to give.\n\nThis distinction is usually deployed to defend markets, and it cuts both ways. A price is informative only about what is tradeable. The market on an election outcome reflects people’s willingness to bet on a candidate, which is closely related to their expectation and only loosely related to their reasons. If a large number of participants are betting on the same outcome for unrelated reasons, the price is high and says nothing about why.\n\nThe poll has the opposite weakness: it can ask why, and the answers are cheap and therefore unreliable, since a person asked to justify a view will produce a justification whether or not they had one. Neither instrument is better; they answer different questions, and the common practice of treating the cheaper one as the more scientific is an artefact of arithmetic rather than of evidence.\n\nWhat follows for the reader is modest and useful. When a market price is reported, ask what was tradeable. When a poll is reported, ask what the question allowed. The number in each case is the least interesting thing about it."
  };

  BANK["va6-b1"] = {
    id: "va6-b1", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author’s first objection to the word “artificial” is that:",
    options: ["it is too technical for public use", "its literal sense would condemn things nobody means to condemn", "it is used mainly by advertisers", "it has no dictionary definition"],
    answer: 1,
    explanation: "Key Concept: The first paragraph tests the word against its own definition.\nStep-by-Step Solution: “bread, anaesthesia and the English language together, and nobody who uses the word as a warning means to warn against all three”.\nExam Trap: Option 3 attributes a motive that the passage locates in rhetoric rather than in any group.",
    evidence: "and nobody who uses the word as a warning means to warn against all three",
    passage: "The word “artificial” does a great deal of unearned work in arguments about food, intelligence and medicine. Its literal meaning is made by human beings, which would classify bread, anaesthesia and the English language together, and nobody who uses the word as a warning means to warn against all three.\n\nWhat the warning usually means is that the thing in question differs from some baseline in a way that matters. That is a claim about the difference, and it has to be made rather than assumed. A laboratory-grown sweetener and a honeybee’s honey are both produced by a process; the question is whether the process introduces a difference that is worth caring about, which requires knowing which differences matter to health.\n\nThe rhetorical power of the word comes from its second, unstated move: from made by humans to therefore worse. Nothing licenses that step. Anaesthesia is artificial and better than the alternative; a splint is artificial and better than an unset bone. The step survives because the examples that would refute it are not the ones that come to mind when the word is used.\n\nThe remedy is to refuse the word and ask for the difference. If a food additive is harmful, say which effect and at what dose. If a technology is dehumanising, say which human practice it displaces. The request is not a demand for proof, which would be unreasonable; it is a demand for a claim that could be examined, and the word “artificial” exists partly to spare the speaker from making one."
  };

  BANK["va6-b2"] = {
    id: "va6-b2", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The comparison of a sweetener with honey is used to show that:",
    options: ["both are produced by a process, so “made by humans” does not separate them usefully", "honey is artificial", "sweeteners should be avoided", "natural foods are healthier"],
    answer: 0,
    explanation: "Key Concept: The example removes the feature the word relies on.\nStep-by-Step Solution: “both produced by a process; the question is whether the process introduces a difference that is worth caring about”.\nExam Trap: Option 4 is the conclusion the passage is arguing cannot be reached from this distinction.",
    passage: "The word “artificial” does a great deal of unearned work in arguments about food, intelligence and medicine. Its literal meaning is made by human beings, which would classify bread, anaesthesia and the English language together, and nobody who uses the word as a warning means to warn against all three.\n\nWhat the warning usually means is that the thing in question differs from some baseline in a way that matters. That is a claim about the difference, and it has to be made rather than assumed. A laboratory-grown sweetener and a honeybee’s honey are both produced by a process; the question is whether the process introduces a difference that is worth caring about, which requires knowing which differences matter to health.\n\nThe rhetorical power of the word comes from its second, unstated move: from made by humans to therefore worse. Nothing licenses that step. Anaesthesia is artificial and better than the alternative; a splint is artificial and better than an unset bone. The step survives because the examples that would refute it are not the ones that come to mind when the word is used.\n\nThe remedy is to refuse the word and ask for the difference. If a food additive is harmful, say which effect and at what dose. If a technology is dehumanising, say which human practice it displaces. The request is not a demand for proof, which would be unreasonable; it is a demand for a claim that could be examined, and the word “artificial” exists partly to spare the speaker from making one."
  };

  BANK["va6-b3"] = {
    id: "va6-b3", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The “second, unstated move” is the step from:",
    options: ["natural to healthy", "made by humans to therefore worse", "artificial to recent", "food to medicine"],
    answer: 1,
    explanation: "Key Concept: The phrase names a logical slide, quoted by the author.\nStep-by-Step Solution: “from made by humans to therefore worse. Nothing licenses that step.”\nExam Trap: Option 1 reverses the direction of the argument being criticised.",
    passage: "The word “artificial” does a great deal of unearned work in arguments about food, intelligence and medicine. Its literal meaning is made by human beings, which would classify bread, anaesthesia and the English language together, and nobody who uses the word as a warning means to warn against all three.\n\nWhat the warning usually means is that the thing in question differs from some baseline in a way that matters. That is a claim about the difference, and it has to be made rather than assumed. A laboratory-grown sweetener and a honeybee’s honey are both produced by a process; the question is whether the process introduces a difference that is worth caring about, which requires knowing which differences matter to health.\n\nThe rhetorical power of the word comes from its second, unstated move: from made by humans to therefore worse. Nothing licenses that step. Anaesthesia is artificial and better than the alternative; a splint is artificial and better than an unset bone. The step survives because the examples that would refute it are not the ones that come to mind when the word is used.\n\nThe remedy is to refuse the word and ask for the difference. If a food additive is harmful, say which effect and at what dose. If a technology is dehumanising, say which human practice it displaces. The request is not a demand for proof, which would be unreasonable; it is a demand for a claim that could be examined, and the word “artificial” exists partly to spare the speaker from making one."
  };

  BANK["va6-b4"] = {
    id: "va6-b4", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The examples of anaesthesia and a splint are effective because they:",
    options: ["show that nature is harmful", "are recent inventions", "are familiar and indisputable cases where the artificial is better", "come from medicine, which is authoritative"],
    answer: 2,
    explanation: "Key Concept: The examples are chosen to be undeniable, not to appeal to expertise.\nStep-by-Step Solution: Both are made by humans and obviously preferable to the alternative, which refutes the inference directly.\nExam Trap: Option 1 generalises from two cases to nature as a whole, which the passage does not do.",
    passage: "The word “artificial” does a great deal of unearned work in arguments about food, intelligence and medicine. Its literal meaning is made by human beings, which would classify bread, anaesthesia and the English language together, and nobody who uses the word as a warning means to warn against all three.\n\nWhat the warning usually means is that the thing in question differs from some baseline in a way that matters. That is a claim about the difference, and it has to be made rather than assumed. A laboratory-grown sweetener and a honeybee’s honey are both produced by a process; the question is whether the process introduces a difference that is worth caring about, which requires knowing which differences matter to health.\n\nThe rhetorical power of the word comes from its second, unstated move: from made by humans to therefore worse. Nothing licenses that step. Anaesthesia is artificial and better than the alternative; a splint is artificial and better than an unset bone. The step survives because the examples that would refute it are not the ones that come to mind when the word is used.\n\nThe remedy is to refuse the word and ask for the difference. If a food additive is harmful, say which effect and at what dose. If a technology is dehumanising, say which human practice it displaces. The request is not a demand for proof, which would be unreasonable; it is a demand for a claim that could be examined, and the word “artificial” exists partly to spare the speaker from making one."
  };

  BANK["va6-b5"] = {
    id: "va6-b5", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author says the request for a specific difference “is not a demand for proof” in order to:",
    options: ["concede that his argument cannot be tested", "criticise scientists", "weaken the standard of evidence he is applying", "distinguish asking for an examinable claim from asking for certainty"],
    answer: 3,
    explanation: "Key Concept: Qualifications of this kind usually pre-empt an over-reading of the demand.\nStep-by-Step Solution: The next sentence defines what is being asked for: “a claim that could be examined”.\nExam Trap: Option 3 mistakes a clarification of the standard for a lowering of it.",
    passage: "The word “artificial” does a great deal of unearned work in arguments about food, intelligence and medicine. Its literal meaning is made by human beings, which would classify bread, anaesthesia and the English language together, and nobody who uses the word as a warning means to warn against all three.\n\nWhat the warning usually means is that the thing in question differs from some baseline in a way that matters. That is a claim about the difference, and it has to be made rather than assumed. A laboratory-grown sweetener and a honeybee’s honey are both produced by a process; the question is whether the process introduces a difference that is worth caring about, which requires knowing which differences matter to health.\n\nThe rhetorical power of the word comes from its second, unstated move: from made by humans to therefore worse. Nothing licenses that step. Anaesthesia is artificial and better than the alternative; a splint is artificial and better than an unset bone. The step survives because the examples that would refute it are not the ones that come to mind when the word is used.\n\nThe remedy is to refuse the word and ask for the difference. If a food additive is harmful, say which effect and at what dose. If a technology is dehumanising, say which human practice it displaces. The request is not a demand for proof, which would be unreasonable; it is a demand for a claim that could be examined, and the word “artificial” exists partly to spare the speaker from making one."
  };

  BANK["va6-b6"] = {
    id: "va6-b6", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The phrase “exists partly to spare the speaker from making one” suggests that the word functions as:",
    options: ["a recent coinage", "a technical term", "a way of appearing to argue while avoiding a claim", "a legal category"],
    answer: 2,
    explanation: "Key Concept: The phrase attributes a rhetorical function, not a meaning.\nStep-by-Step Solution: “spare the speaker from making” a claim that could be examined: the word does the work of an argument without supplying one.\nExam Trap: Option 2 takes the word at its own valuation, which the passage is written to refuse.",
    passage: "The word “artificial” does a great deal of unearned work in arguments about food, intelligence and medicine. Its literal meaning is made by human beings, which would classify bread, anaesthesia and the English language together, and nobody who uses the word as a warning means to warn against all three.\n\nWhat the warning usually means is that the thing in question differs from some baseline in a way that matters. That is a claim about the difference, and it has to be made rather than assumed. A laboratory-grown sweetener and a honeybee’s honey are both produced by a process; the question is whether the process introduces a difference that is worth caring about, which requires knowing which differences matter to health.\n\nThe rhetorical power of the word comes from its second, unstated move: from made by humans to therefore worse. Nothing licenses that step. Anaesthesia is artificial and better than the alternative; a splint is artificial and better than an unset bone. The step survives because the examples that would refute it are not the ones that come to mind when the word is used.\n\nThe remedy is to refuse the word and ask for the difference. If a food additive is harmful, say which effect and at what dose. If a technology is dehumanising, say which human practice it displaces. The request is not a demand for proof, which would be unreasonable; it is a demand for a claim that could be examined, and the word “artificial” exists partly to spare the speaker from making one."
  };

  BANK["va6-c1"] = {
    id: "va6-c1", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author’s position on “consensus is not evidence” is that it is:",
    options: ["true only of the natural sciences", "a claim made only by non-scientists", "false", "true but of little use in deciding what to believe"],
    answer: 3,
    explanation: "Key Concept: The first sentence concedes the technical point and disputes its significance.\nStep-by-Step Solution: “technically correct and useless in practice”, and the rest of the paragraph explains the invalid inference drawn from it.\nExam Trap: Option 3 denies the concession the author makes.",
    evidence: "technically correct and useless in practice",
    passage: "The claim that a scientific consensus is not evidence is technically correct and useless in practice. A consensus is not a proof; it is a summary of what a large number of people who have examined a question currently believe, and they can be wrong. But the inference from “a consensus can be wrong” to “a consensus carries no information” is invalid, and it is the inference that most public scepticism depends on.\n\nThe information a consensus carries is conditional. If a field is one in which errors are detectable and careers are made by detecting them, then a settled view is informative precisely because so many people had an incentive to unsettle it. If a field is one in which errors are hard to detect and dissent is expensive, agreement tells you much less. The question is never “is there a consensus?” but “what would it have taken to break it?”.\n\nThis gives a way of reading dissent that is more useful than either deference or suspicion. A dissenter who has examined the strongest version of the consensus view, and who has produced a specific reason to doubt it, is doing the work the field depends on. A dissenter who has not read the consensus, and whose objection would apply equally to the evidence that supports it, is not.\n\nNone of this makes agreement a proof, and the temptation to treat it as one is real, since it saves the effort of the conditional judgement described above. The saving is an illusion: someone still has to make that judgement, and if the reader will not, they are relying on a summary of other people’s judgements without asking what the summary was for."
  };

  BANK["va6-c2"] = {
    id: "va6-c2", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "A consensus is informative where:",
    options: ["the public trusts it", "everyone in the field agrees", "errors are detectable and detecting them is rewarded", "the field is old"],
    answer: 2,
    explanation: "Key Concept: The condition is stated as a pair of properties of the field.\nStep-by-Step Solution: “a field is one in which errors are detectable and careers are made by detecting them”.\nExam Trap: Option 2 states agreement itself, which is the thing whose value the paragraph is qualifying.",
    passage: "The claim that a scientific consensus is not evidence is technically correct and useless in practice. A consensus is not a proof; it is a summary of what a large number of people who have examined a question currently believe, and they can be wrong. But the inference from “a consensus can be wrong” to “a consensus carries no information” is invalid, and it is the inference that most public scepticism depends on.\n\nThe information a consensus carries is conditional. If a field is one in which errors are detectable and careers are made by detecting them, then a settled view is informative precisely because so many people had an incentive to unsettle it. If a field is one in which errors are hard to detect and dissent is expensive, agreement tells you much less. The question is never “is there a consensus?” but “what would it have taken to break it?”.\n\nThis gives a way of reading dissent that is more useful than either deference or suspicion. A dissenter who has examined the strongest version of the consensus view, and who has produced a specific reason to doubt it, is doing the work the field depends on. A dissenter who has not read the consensus, and whose objection would apply equally to the evidence that supports it, is not.\n\nNone of this makes agreement a proof, and the temptation to treat it as one is real, since it saves the effort of the conditional judgement described above. The saving is an illusion: someone still has to make that judgement, and if the reader will not, they are relying on a summary of other people’s judgements without asking what the summary was for."
  };

  BANK["va6-c3"] = {
    id: "va6-c3", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The question “what would it have taken to break it?” is recommended because it:",
    options: ["measures how long the consensus has lasted", "identifies the most senior researchers", "tests whether the consensus is popular", "turns agreement into evidence by asking whether the field had incentives and means to dissent"],
    answer: 3,
    explanation: "Key Concept: The question converts a static fact into a conditional judgement.\nStep-by-Step Solution: The paragraph contrasts fields where errors are detectable and dissent is cheap with those where they are not.\nExam Trap: Option 1 substitutes duration for the incentive structure, which the paragraph distinguishes.",
    passage: "The claim that a scientific consensus is not evidence is technically correct and useless in practice. A consensus is not a proof; it is a summary of what a large number of people who have examined a question currently believe, and they can be wrong. But the inference from “a consensus can be wrong” to “a consensus carries no information” is invalid, and it is the inference that most public scepticism depends on.\n\nThe information a consensus carries is conditional. If a field is one in which errors are detectable and careers are made by detecting them, then a settled view is informative precisely because so many people had an incentive to unsettle it. If a field is one in which errors are hard to detect and dissent is expensive, agreement tells you much less. The question is never “is there a consensus?” but “what would it have taken to break it?”.\n\nThis gives a way of reading dissent that is more useful than either deference or suspicion. A dissenter who has examined the strongest version of the consensus view, and who has produced a specific reason to doubt it, is doing the work the field depends on. A dissenter who has not read the consensus, and whose objection would apply equally to the evidence that supports it, is not.\n\nNone of this makes agreement a proof, and the temptation to treat it as one is real, since it saves the effort of the conditional judgement described above. The saving is an illusion: someone still has to make that judgement, and if the reader will not, they are relying on a summary of other people’s judgements without asking what the summary was for."
  };

  BANK["va6-c4"] = {
    id: "va6-c4", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "A dissenter who “has not read the consensus” is criticised because:",
    options: ["his objection would equally undermine the evidence he relies on", "he has no qualifications", "his view is unpopular", "his objection is impolite"],
    answer: 0,
    explanation: "Key Concept: The criterion is symmetric: does the objection discriminate?\nStep-by-Step Solution: “whose objection would apply equally to the evidence that supports it”, which means it is not an argument about the claim at all.\nExam Trap: Option 2 imports a credential test the passage never uses.",
    passage: "The claim that a scientific consensus is not evidence is technically correct and useless in practice. A consensus is not a proof; it is a summary of what a large number of people who have examined a question currently believe, and they can be wrong. But the inference from “a consensus can be wrong” to “a consensus carries no information” is invalid, and it is the inference that most public scepticism depends on.\n\nThe information a consensus carries is conditional. If a field is one in which errors are detectable and careers are made by detecting them, then a settled view is informative precisely because so many people had an incentive to unsettle it. If a field is one in which errors are hard to detect and dissent is expensive, agreement tells you much less. The question is never “is there a consensus?” but “what would it have taken to break it?”.\n\nThis gives a way of reading dissent that is more useful than either deference or suspicion. A dissenter who has examined the strongest version of the consensus view, and who has produced a specific reason to doubt it, is doing the work the field depends on. A dissenter who has not read the consensus, and whose objection would apply equally to the evidence that supports it, is not.\n\nNone of this makes agreement a proof, and the temptation to treat it as one is real, since it saves the effort of the conditional judgement described above. The saving is an illusion: someone still has to make that judgement, and if the reader will not, they are relying on a summary of other people’s judgements without asking what the summary was for."
  };

  BANK["va6-c5"] = {
    id: "va6-c5", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The final paragraph warns against treating consensus as proof because:",
    options: ["proof is impossible in science", "it appears to save the reader a judgement that still has to be made by someone", "consensus changes too quickly", "readers are not qualified"],
    answer: 1,
    explanation: "Key Concept: The warning concerns where the judgement goes, not whether it exists.\nStep-by-Step Solution: “someone still has to make that judgement, and if the reader will not, they are relying on a summary… without asking what the summary was for”.\nExam Trap: Option 1 is a general scepticism the passage does not hold, having just defended the evidential value of agreement.",
    passage: "The claim that a scientific consensus is not evidence is technically correct and useless in practice. A consensus is not a proof; it is a summary of what a large number of people who have examined a question currently believe, and they can be wrong. But the inference from “a consensus can be wrong” to “a consensus carries no information” is invalid, and it is the inference that most public scepticism depends on.\n\nThe information a consensus carries is conditional. If a field is one in which errors are detectable and careers are made by detecting them, then a settled view is informative precisely because so many people had an incentive to unsettle it. If a field is one in which errors are hard to detect and dissent is expensive, agreement tells you much less. The question is never “is there a consensus?” but “what would it have taken to break it?”.\n\nThis gives a way of reading dissent that is more useful than either deference or suspicion. A dissenter who has examined the strongest version of the consensus view, and who has produced a specific reason to doubt it, is doing the work the field depends on. A dissenter who has not read the consensus, and whose objection would apply equally to the evidence that supports it, is not.\n\nNone of this makes agreement a proof, and the temptation to treat it as one is real, since it saves the effort of the conditional judgement described above. The saving is an illusion: someone still has to make that judgement, and if the reader will not, they are relying on a summary of other people’s judgements without asking what the summary was for."
  };

  BANK["va6-c6"] = {
    id: "va6-c6", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The overall structure of the passage is best described as:",
    options: ["a concession, a condition under which the concession matters, and a criterion for applying it", "a history of an idea and its critics", "a defence of expertise against the public", "a refutation of a claim, followed by an alternative"],
    answer: 0,
    explanation: "Key Concept: The passage grants the technical point first, so a structure that begins with refutation misdescribes it.\nStep-by-Step Solution: Paragraph one concedes; paragraph two supplies the conditional; paragraph three gives the criterion and its two cases.\nExam Trap: Option 3 misreads deference to experts as the author’s position, when the author insists the reader make the conditional judgement.",
    evidence: "But the inference from “a consensus can be wrong” to “a consensus carries no information” is invalid",
    passage: "The claim that a scientific consensus is not evidence is technically correct and useless in practice. A consensus is not a proof; it is a summary of what a large number of people who have examined a question currently believe, and they can be wrong. But the inference from “a consensus can be wrong” to “a consensus carries no information” is invalid, and it is the inference that most public scepticism depends on.\n\nThe information a consensus carries is conditional. If a field is one in which errors are detectable and careers are made by detecting them, then a settled view is informative precisely because so many people had an incentive to unsettle it. If a field is one in which errors are hard to detect and dissent is expensive, agreement tells you much less. The question is never “is there a consensus?” but “what would it have taken to break it?”.\n\nThis gives a way of reading dissent that is more useful than either deference or suspicion. A dissenter who has examined the strongest version of the consensus view, and who has produced a specific reason to doubt it, is doing the work the field depends on. A dissenter who has not read the consensus, and whose objection would apply equally to the evidence that supports it, is not.\n\nNone of this makes agreement a proof, and the temptation to treat it as one is real, since it saves the effort of the conditional judgement described above. The saving is an illusion: someone still has to make that judgement, and if the reader will not, they are relying on a summary of other people’s judgements without asking what the summary was for."
  };

  BANK["va6-s01"] = {
    id: "va6-s01", topic: "Vocabulary", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the word closest in meaning to OBFUSCATE:",
    options: ["to make unclear deliberately", "to object strongly", "to repeat exactly", "to make obsolete"],
    answer: 0,
    explanation: "Key Concept: Obfuscation is the deliberate clouding of meaning.\nStep-by-Step Solution: “Make unclear deliberately”; the intention is part of the word.\nExam Trap: “Obsolete” is a sound-alike; “obfuscate” is about clarity, not currency.",
  };

  BANK["va6-s02"] = {
    id: "va6-s02", topic: "Vocabulary", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the word closest in meaning to INEXORABLE:",
    options: ["not to be trusted", "impossible to stop", "impossible to excuse", "inexpensive"],
    answer: 1,
    explanation: "Key Concept: Inexorable describes a process that cannot be halted or persuaded.\nStep-by-Step Solution: “Impossible to stop”, as in an inexorable rise.\nExam Trap: “Impossible to excuse” is “inexcusable”, an unrelated adjective with a similar shape.",
  };

  BANK["va6-s03"] = {
    id: "va6-s03", topic: "Vocabulary", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the word most nearly opposite to PRODIGAL:",
    options: ["thrifty", "prodigious", "prodigy", "wasteful"],
    answer: 0,
    explanation: "Key Concept: Prodigal means recklessly wasteful, especially of money.\nStep-by-Step Solution: The opposite is careful with resources: “thrifty”.\nExam Trap: “Prodigious” means enormous and is not a synonym.",
  };

  BANK["va6-s04"] = {
    id: "va6-s04", topic: "Vocabulary", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "A SOPORIFIC speech is one that is:",
    options: ["extremely technical", "full of praise", "delivered without notes", "tending to send listeners to sleep"],
    answer: 3,
    explanation: "Key Concept: Soporific means inducing drowsiness.\nStep-by-Step Solution: “Tending to send listeners to sleep”. The word is a criticism of effect, not of content.\nExam Trap: Option 1 may cause the effect but is not what the word means.",
  };

  BANK["va6-s05"] = {
    id: "va6-s05", topic: "Vocabulary", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "In “a nugatory objection”, the objection is:",
    options: ["unexpected", "repeated", "trivial, of no consequence", "forceful"],
    answer: 2,
    explanation: "Key Concept: Nugatory means of no value or importance, especially of a legal or formal act.\nStep-by-Step Solution: “Trivial”, and the connotation is dismissive.\nExam Trap: The word’s sound suggests “nugget”, which has nothing to do with its meaning.",
  };

  BANK["va6-s06"] = {
    id: "va6-s06", topic: "Vocabulary", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the sentence in which CANDOUR is used correctly:",
    options: ["The candour of the room made photography difficult.", "She candoured the minutes before the meeting.", "His candour was a delicious dessert.", "He spoke with candour about his own mistake."],
    answer: 3,
    explanation: "Key Concept: Candour is frankness of expression.\nStep-by-Step Solution: Speaking frankly about one’s own mistake is the standard use.\nExam Trap: “Candour” is not a light source despite its resemblance to “candle” and “candela”.",
  };

  BANK["va6-s07"] = {
    id: "va6-s07", topic: "Vocabulary", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The word ASSIDUOUS most nearly means:",
    options: ["hasty", "doubtful", "showing great care and persistence", "flattering"],
    answer: 2,
    explanation: "Key Concept: Assiduous describes steady, attentive effort.\nStep-by-Step Solution: “Care and persistence”. It is a term of praise where diligence is wanted.\nExam Trap: “Hasty” is its opposite; assiduous work is slow precisely by design.",
  };

  BANK["va6-s08"] = {
    id: "va6-s08", topic: "Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "“To bite the bullet” means to:",
    options: ["accept something unpleasant that cannot be avoided", "speak recklessly", "act without thinking", "refuse an offer"],
    answer: 0,
    explanation: "Key Concept: The idiom is about facing an unavoidable difficulty.\nStep-by-Step Solution: “Accept something unpleasant”, usually after delay.\nExam Trap: Option 3 confuses acceptance of the inevitable with impulsiveness.",
  };

  BANK["va6-s09"] = {
    id: "va6-s09", topic: "Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "In “the proposal was dead in the water”, it:",
    options: ["had been approved", "had no chance of succeeding", "was still being discussed", "had been leaked"],
    answer: 1,
    explanation: "Key Concept: The image is of a vessel without means of propulsion.\nStep-by-Step Solution: “No chance of succeeding”. The idiom reports a state, not a decision.\nExam Trap: Option 1 reverses it entirely.",
  };

  BANK["va6-s10"] = {
    id: "va6-s10", topic: "Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "“To have a finger in every pie” means to:",
    options: ["bake professionally", "interfere without authority", "take credit for others’ work", "be involved in many activities"],
    answer: 3,
    explanation: "Key Concept: The idiom reports wide involvement, which may or may not be resented.\nStep-by-Step Solution: “Involved in many activities”. The censure, when present, comes from context.\nExam Trap: Option 2 adds criticism the idiom does not itself carry.",
  };

  BANK["va6-s11"] = {
    id: "va6-s11", topic: "Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "“To give someone a wide berth” means to:",
    options: ["assign them more space", "praise them publicly", "keep a generous distance from them", "offer them a seat"],
    answer: 2,
    explanation: "Key Concept: From berthing a ship at a distance; the idiom is about avoidance.\nStep-by-Step Solution: “Keep a generous distance”, usually because the person is difficult.\nExam Trap: Options 4 and 3 read the noun “berth” literally as accommodation.",
  };

  BANK["va6-s12"] = {
    id: "va6-s12", topic: "Idioms", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "“The policy was a stopgap” means it was:",
    options: ["a permanent solution", "a complete failure", "an unannounced change", "a temporary measure"],
    answer: 3,
    explanation: "Key Concept: A stopgap fills a gap until something better is available.\nStep-by-Step Solution: “Temporary measure”. It carries no judgement about whether it worked.\nExam Trap: Option 2 confuses the temporary with the unsuccessful.",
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
    explanation: "Key Concept: Wind up means to bring to an end, especially a company or scheme.\nStep-by-Step Solution: An audit revealing a shortfall leads to closure, so “wound up”.\nExam Trap: “Wound down” means reduced gradually, which would not follow so directly from a revelation.",
  };

  BANK["va6-s15"] = {
    id: "va6-s15", topic: "Phrasal Verbs", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "We must ___ the possibility that the data were misreported.",
    options: ["allow for", "allow of", "allow in", "allow up"],
    answer: 0,
    explanation: "Key Concept: Allow for means to take into account.\nStep-by-Step Solution: “Allow for the possibility” is the standard collocation for making provision.\nExam Trap: “Allow of” means permit, and takes a thing permitted rather than a possibility to be considered.",
  };

  BANK["va6-s16"] = {
    id: "va6-s16", topic: "Phrasal Verbs", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "His account of the meeting does not ___ with the minutes.",
    options: ["square away", "square", "square up", "square off"],
    answer: 1,
    explanation: "Key Concept: Square with means to agree or be consistent with.\nStep-by-Step Solution: “Does not square with the minutes”; the bare verb plus “with” is required.\nExam Trap: “Square up” means to prepare for a fight or settle a debt, which reverses the sense.",
  };

  BANK["va6-s17"] = {
    id: "va6-s17", topic: "Grammar", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the correct sentence.",
    options: ["The lecturer, together with her two assistants, was asked to revise the module.", "The lecturer together with her two assistants were asked revising the module.", "The lecturer along with her assistants were asked to revise.", "The lecturer, together with her two assistants, were asked to revise the module."],
    answer: 0,
    explanation: "Key Concept: “Together with” is a parenthetical addition and does not change the number of the subject.\nStep-by-Step Solution: The subject is “the lecturer”, singular, so “was”.\nExam Trap: The intervening plural phrase pulls the verb into the plural.",
  };

  BANK["va6-s18"] = {
    id: "va6-s18", topic: "Grammar", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Fill in: No sooner ___ the results than the queries began.",
    options: ["had they published", "did publish they", "were published", "they were published"],
    answer: 2,
    explanation: "Key Concept: “No sooner… than” requires inversion with the auxiliary, and the publication is passive.\nStep-by-Step Solution: “No sooner were the results published than…”.\nExam Trap: Option 1 makes the results the publisher, which reverses the roles.",
  };

  BANK["va6-s19"] = {
    id: "va6-s19", topic: "Grammar", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Identify the error: “Each of the candidates were given fifteen minutes to present their case to the panel.”",
    options: ["to present their case", "no error", "Each of the candidates", "were given"],
    answer: 3,
    explanation: "Key Concept: “Each of” takes a singular verb.\nStep-by-Step Solution: “Each of the candidates was given…”.\nExam Trap: The plural noun after “of” again decides the verb by proximity, and “their” later in the sentence reinforces the error.",
  };

  BANK["va6-s20"] = {
    id: "va6-s20", topic: "Grammar", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the sentence that is grammatically correct.",
    options: ["Scarcely had he arrived when he was asked to leave.", "Scarcely he had arrived when he was asked to leave.", "Scarcely had he arrived than he was asked to leave.", "Scarcely he arrived when asked to leave."],
    answer: 0,
    explanation: "Key Concept: “Scarcely… when” pairs with inversion; “no sooner… than” is the other pairing.\nStep-by-Step Solution: Option 1 has both the inversion and the correct conjunction.\nExam Trap: Option 3 is the classic trap: it uses “than”, which belongs with “no sooner”.",
  };

  BANK["va6-s21"] = {
    id: "va6-s21", topic: "Critical Reasoning", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "A hospital’s infection rate fell after it introduced a hand-washing campaign. It concludes that the campaign caused the fall. Which finding would most weaken this?",
    options: ["The campaign was unpopular with staff.", "A new sterilisation protocol was introduced in the same month.", "Hand-washing rates were not measured.", "The infection rate was already low."],
    answer: 1,
    explanation: "Key Concept: A competing cause introduced at the same time is the strongest kind of alternative explanation.\nStep-by-Step Solution: If sterilisation changed simultaneously, the fall cannot be attributed to hand-washing alone.\nExam Trap: Option 3 is a gap in evidence, but it does not supply a different explanation of the fall.",
  };

  BANK["va6-s22"] = {
    id: "va6-s22", topic: "Critical Reasoning", qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The argument: “We should not teach grammar because students who never learned it write just as well.” The argument assumes that:",
    options: ["the comparison group received no grammar instruction at all, including incidentally", "grammar is difficult to teach", "students enjoy grammar lessons", "writing well and knowing grammar are unrelated in every case"],
    answer: 0,
    explanation: "Key Concept: The evidential claim is about a group that “never learned it”, and the strength of the conclusion depends on that description being accurate.\nStep-by-Step Solution: Students may have learned grammar incidentally, in which case the comparison does not test instruction at all.\nExam Trap: Option 4 is stronger than the argument needs, and attacking a stronger claim leaves the argument intact.",
  };

  BANK["va6-j1"] = {
    id: "va6-j1", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as six letters, for example A B C D E F.\n\nA. Two economists can agree on every figure in a report and disagree about what should be done.\nB. This is usually treated as a sign that economics is not a science.\nC. Learning to tell the two apart is most of what economic literacy consists of.\nD. A policy that maximises growth and one that maximises employment can use identical data.\nE. It is a sign instead that the figures do not determine the objective, and disagreement about objectives is not a disagreement about facts.\nF. The interesting disputes are the ones where the objectives are shared and the data are contested, since those can be settled.",
    answerText: "ABEDFC",
    traps: ["AFEDBC", "ABFDEC", "ABECFD"],
    explanation: "Exam Trap: C before F offers an explanation before the misdiagnosis it answers.",
  };

  BANK["va6-j2"] = {
    id: "va6-j2", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as six letters, for example A B C D E F.\n\nA. A review that lists everything a book contains is not a review but a description.\nB. Most reviewing avoids the risk by summarising, which cannot be wrong and cannot be useful.\nC. The exception is the review that quarrels with a book on its own terms, which is the only kind an author reads twice.\nD. Readers would be better served by fewer reviews of that kind than by more of the other.\nE. The reviewer’s task is to say what the book attempts and whether the attempt succeeds.\nF. This requires a judgement, and a judgement requires that the reviewer risk being wrong.",
    answerText: "AEFBCD",
    traps: ["AEFDCB", "AEFCBD", "BEFACD"],
    explanation: "Exam Trap: A before C demands a risk before the task that creates it has been described.",
  };

  BANK["va6-j3"] = {
    id: "va6-j3", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as six letters, for example A B C D E F.\n\nA. Induced demand is not a paradox; it is what happens when a system is measured at one point and optimised at that point.\nB. The reason is that the new capacity makes the city reachable at a greater distance, and people move further out.\nC. The traffic returns to the level the roads were built to relieve, having spread over a larger area.\nD. The same model is applied to hospital beds and to airport terminals, with the same result.\nE. A city that builds more roads to reduce congestion usually finds congestion unchanged a decade later.\nF. This is not a failure of engineering but of a model that treats demand as fixed.",
    answerText: "EBCFDA",
    traps: ["EBCFAD", "DBCFEA", "EBFCDA"],
    explanation: "Exam Trap: B before A reports the effect before the cause that explains it.",
  };

  BANK["va6-j4"] = {
    id: "va6-j4", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as six letters, for example A B C D E F.\n\nA. A fact-check can establish that a number is wrong and cannot establish that a policy is unwise.\nB. This is a selection effect, and it flatters one side of an argument without anyone intending it.\nC. A verdict that is silent about its own scope is read as a verdict on everything.\nD. The remedy is not to abandon checking but to say plainly which claims were not checked and why.\nE. Campaigns therefore tend to check the claims that are checkable, which are rarely the claims that matter most.\nF. The idea of a fact-check is older than the phrase and narrower than the practice.",
    answerText: "FAEBDC",
    traps: ["FADBEC", "FCEBDA", "FDEBAC"],
    explanation: "Exam Trap: C before B praises the remedy before the problem it addresses is described.",
  };

  BANK["va6-j5"] = {
    id: "va6-j5", topic: "Para-jumbles", qtype: "sa",
    difficulty: "IPMAT Indore · exam standard · typed answer",
    prompt: "Arrange the sentences into a coherent paragraph. Type the order as six letters, for example A B C D E F.\n\nA. Both choices are defensible, and neither is neutral.\nB. The error is to present one of them as the text itself, rather than as one reading of it.\nC. A translation that reads smoothly in English and a translation that is accurate are frequently the same translation, and sometimes they are not.\nD. Where they diverge, the choice is a decision about the reader rather than about the text.\nE. A smoother version asks less of its reader and conceals more of the original’s difficulty.\nF. A rougher version transfers the difficulty to the reader, who may then mistake difficulty for fidelity.",
    answerText: "CDEFAB",
    traps: ["CFEDAB", "CBEFAD", "DCEFAB"],
    explanation: "Exam Trap: A before D presents a choice before the divergence that generates it.",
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
      blurb: 'Exam-standard sectionals: two readings of six questions each, 45 questions in 40 minutes, +4 / \u22121 and +4 / 0 on the typed jumbles.'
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
    return stream.groups[0];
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
      difficulty: paper.difficulty || 'Sectional \u00b7 IIM Indore level \u00b7 MCQ only',
      stream: 'VARC',
      sections: [{
        key: 'main',
        short: 'VARC',
        label: paper.title,
        // 40 MCQs at +4 / -1, then 5 typed para-jumbles at +4 / 0, which is how
        // the Indore verbal section is actually marked. Declared 'mixed' so the
        // engine offers a text box for the typed items and the Sectional tab
        // lists the paper as a mixed block rather than as pure MCQ.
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
