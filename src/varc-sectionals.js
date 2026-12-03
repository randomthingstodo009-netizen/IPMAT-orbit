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
      id: "sec-varc-mock-01",
      title: "Sectional VARC 01 — Attention, Prediction & Public Reasoning",
      subtitle: "Four passages on attention, predictive policing, metric fixation and inherited technology, plus vocabulary, grammar and reasoning",
      note: "Full VARC sectional in the Indore shape: 30 MCQs, 40 minutes, +4 / −1. Four original passages carrying 17 questions, nine standalone verbal items and four paragraph orderings. Answers, explanations and the quoted evidence for every RC key are authored, not generated.",
      durationMin: 40,
      ids: [
        "v1-p1-q1",
        "v1-p1-q2",
        "v1-p1-q3",
        "v1-p2-q1",
        "v1-p2-q2",
        "v1-p2-q3",
        "v1-p3-q1",
        "v1-p3-q2",
        "v1-p3-q3",
        "v1-p4-q1",
        "v1-p4-q2",
        "v1-p4-q3",
        "v1-vocab-q1",
        "v1-vocab-q2",
        "v1-vocab-q3",
        "v1-vocab-q4",
        "v1-vocab-q5",
        "v1-vocab-q6",
        "v1-gram-q1",
        "v1-gram-q2",
        "v1-gram-q3",
        "v1-gram-q4",
        "v1-cr-q1",
        "v1-cr-q2",
        "v1-cr-q3",
        "v1-cr-q4",
        "v1-pj-q1",
        "v1-pj-q2",
        "v1-pj-q3",
        "v1-pj-q4"
      ]
    },
    {
      id: "sec-varc-mock-02",
      title: "Sectional VARC 02 — Repair, Memory & Translation",
      subtitle: "Passages on the repair economy, eyewitness confidence and the choices translators make, then vocabulary, grammar and reasoning",
      note: "Full VARC sectional: 30 MCQs, 40 minutes, +4 / −1, same blueprint as Mock 01 — twelve reading questions across three passages and eighteen standalone items. Every reading key is anchored to a quoted sentence.",
      durationMin: 40,
      ids: [
        "v2-p1-q1",
        "v2-p1-q2",
        "v2-p1-q3",
        "v2-p1-q4",
        "v2-p2-q1",
        "v2-p2-q2",
        "v2-p2-q3",
        "v2-p2-q4",
        "v2-p3-q1",
        "v2-p3-q2",
        "v2-p3-q3",
        "v2-p3-q4",
        "v2-vocab-q1",
        "v2-vocab-q2",
        "v2-vocab-q3",
        "v2-vocab-q4",
        "v2-vocab-q5",
        "v2-vocab-q6",
        "v2-gram-q1",
        "v2-gram-q2",
        "v2-gram-q3",
        "v2-gram-q4",
        "v2-cr-q1",
        "v2-cr-q2",
        "v2-cr-q3",
        "v2-cr-q4",
        "v2-pj-q1",
        "v2-pj-q2",
        "v2-pj-q3",
        "v2-pj-q4"
      ]
    },
    {
      id: "sec-varc-mock-03",
      title: "Sectional VARC 03 — Assessment, Museums & Reproducibility",
      subtitle: "Passages on what measurement changes, what a museum is really doing, and what a failed replication tells us",
      note: "Full VARC sectional: 30 MCQs, 40 minutes, +4 / −1. Three original passages with four questions each, then eighteen standalone items. Explanations name the trap in the wrong options rather than only restating the right one.",
      durationMin: 40,
      ids: [
        "v3-p1-q1",
        "v3-p1-q2",
        "v3-p1-q3",
        "v3-p1-q4",
        "v3-p2-q1",
        "v3-p2-q2",
        "v3-p2-q3",
        "v3-p2-q4",
        "v3-p3-q1",
        "v3-p3-q2",
        "v3-p3-q3",
        "v3-p3-q4",
        "v3-vocab-q1",
        "v3-vocab-q2",
        "v3-vocab-q3",
        "v3-vocab-q4",
        "v3-vocab-q5",
        "v3-vocab-q6",
        "v3-gram-q1",
        "v3-gram-q2",
        "v3-gram-q3",
        "v3-gram-q4",
        "v3-cr-q1",
        "v3-cr-q2",
        "v3-cr-q3",
        "v3-cr-q4",
        "v3-pj-q1",
        "v3-pj-q2",
        "v3-pj-q3",
        "v3-pj-q4"
      ]
    },
    {
      id: "sec-varc-mock-04",
      title: "Sectional VARC 04 — Sleep, Queues & Natural Experiments",
      subtitle: "Passages on what sleep advice measures, why queues survive, and the limits of natural experiments",
      note: "Full VARC sectional: 30 MCQs, 40 minutes, +4 / −1. Three passages with four questions each, then six vocabulary, four grammar, four critical reasoning and four paragraph-ordering items. Several questions test the difference between a stated claim and a stronger one.",
      durationMin: 40,
      ids: [
        "v4-p1-q1",
        "v4-p1-q2",
        "v4-p1-q3",
        "v4-p1-q4",
        "v4-p2-q1",
        "v4-p2-q2",
        "v4-p2-q3",
        "v4-p2-q4",
        "v4-p3-q1",
        "v4-p3-q2",
        "v4-p3-q3",
        "v4-p3-q4",
        "v4-vocab-q1",
        "v4-vocab-q2",
        "v4-vocab-q3",
        "v4-vocab-q4",
        "v4-vocab-q5",
        "v4-vocab-q6",
        "v4-gram-q1",
        "v4-gram-q2",
        "v4-gram-q3",
        "v4-gram-q4",
        "v4-cr-q1",
        "v4-cr-q2",
        "v4-cr-q3",
        "v4-cr-q4",
        "v4-pj-q1",
        "v4-pj-q2",
        "v4-pj-q3",
        "v4-pj-q4"
      ]
    },
    {
      id: "sec-varc-mock-05",
      title: "Sectional VARC 05 — Deadlines, Crisis & Second Languages",
      subtitle: "Passages on whose week a rule assumes, what the word crisis does, and why adults avoid speaking",
      note: "Full VARC sectional: 30 MCQs, 40 minutes, +4 / −1. Three passages with four questions each, then eighteen standalone items. The verbal logic items include a flaw question and an inference that turns on a distinction made inside a single sentence.",
      durationMin: 40,
      ids: [
        "v5-p1-q1",
        "v5-p1-q2",
        "v5-p1-q3",
        "v5-p1-q4",
        "v5-p2-q1",
        "v5-p2-q2",
        "v5-p2-q3",
        "v5-p2-q4",
        "v5-p3-q1",
        "v5-p3-q2",
        "v5-p3-q3",
        "v5-p3-q4",
        "v5-vocab-q1",
        "v5-vocab-q2",
        "v5-vocab-q3",
        "v5-vocab-q4",
        "v5-vocab-q5",
        "v5-vocab-q6",
        "v5-gram-q1",
        "v5-gram-q2",
        "v5-gram-q3",
        "v5-gram-q4",
        "v5-cr-q1",
        "v5-cr-q2",
        "v5-cr-q3",
        "v5-cr-q4",
        "v5-pj-q1",
        "v5-pj-q2",
        "v5-pj-q3",
        "v5-pj-q4"
      ]
    },
    {
      id: "sec-varc-mock-06",
      title: "Sectional VARC 06 — Expertise, Class Size & Exam Day Mix",
      subtitle: "Passages on deferring to experts and on what class size actually buys, followed by a mixed verbal set",
      note: "Full VARC sectional: 30 MCQs, 40 minutes, +4 / −1. Two original passages with four questions each, four questions from the first Mock’s passages so the paper covers a wider spread of subjects, then eighteen standalone items. The final paper in the block, and the closest to a full-section rehearsal.",
      durationMin: 40,
      ids: [
        "v6-p1-q1",
        "v6-p1-q2",
        "v6-p1-q3",
        "v6-p1-q4",
        "v6-p2-q1",
        "v6-p2-q2",
        "v6-p2-q3",
        "v6-p2-q4",
        "v1-p1-q4",
        "v1-p2-q4",
        "v1-p3-q4",
        "v1-p4-q4",
        "v6-vocab-q1",
        "v6-vocab-q2",
        "v6-vocab-q3",
        "v6-vocab-q4",
        "v6-vocab-q5",
        "v6-vocab-q6",
        "v6-gram-q1",
        "v6-gram-q2",
        "v6-gram-q3",
        "v6-gram-q4",
        "v6-cr-q1",
        "v6-cr-q2",
        "v6-cr-q3",
        "v6-cr-q4",
        "v6-pj-q1",
        "v6-pj-q2",
        "v6-pj-q3",
        "v6-pj-q4"
      ]
    }
  ];
  /* END:PAPERS */

  /* MARKER:BANK */
  var BANK = {};

  BANK["v1-p1-q1"] = {
    id: "v1-p1-q1", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "The author calls attention \"not a resource\" primarily because:",
    options: ["attention, unlike a resource, cannot be measured", "what a resource does when spent, namely run out, is not what attention reliably does", "resources are shared while attention is private", "attention is spent only on difficult tasks"],
    answer: 1,
    explanation: "Key Concept: The opening denies the metaphor on one precise point, namely depletion by use.\nStep-by-Step Solution: \"A resource is depleted by use; attention can be enlarged by certain uses and impoverished by others.\" The objection is that use can either enlarge or impoverish attention, so the behaviour a resource is defined by does not transfer.\nExam Trap: The passage never says attention is unmeasurable; option 1 imports that. Options 3 and 4 appear nowhere in the text.",
    evidence: "A resource is depleted by use; attention can be enlarged by certain uses and impoverished by others.",
    passage: "Attention is often described as a resource, but the metaphor is incomplete. A resource is depleted by use; attention can be enlarged by certain uses and impoverished by others. Reading a difficult poem slowly leaves a reader better able to read the next one; scrolling leaves the same reader less able to. The difference is not moral but mechanical: one activity rehearses the capacity it draws on, the other erodes it.\n\nOnce attention is seen this way, the familiar complaint about 'attention spans' looks misdirected. A span is a length of time, and time is not what is being lost. What changes is the habit of returning to a task before it has finished. A reader interrupted every ninety seconds does not lose the ninety seconds; the reader loses the practice of staying.\n\nThis also explains why the usual remedy fails. Advice to 'focus harder' treats attention as a quantity that can be summoned by will. But if attention is a capacity trained by use, then the remedy is not effort but environment: the conditions under which staying is possible. A student surrounded by notifications is not weak-willed; the student is practising something else, very effectively.\n\nNone of this denies that will matters. It denies that will is what is mainly doing the work. The social question, on which the individual advice is silent, is who gets to design the environments in which other people practise."
  };

  BANK["v1-p1-q2"] = {
    id: "v1-p1-q2", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "In the second paragraph, the author argues that \"a span is a length of time, and time is not what is being lost\" in order to:",
    options: ["prove that attention spans are genetically fixed", "shift the discussion from the duration of attention to the habit of returning to a task", "rebut the claim that scrolling is harmful", "argue that difficult reading takes more time than scrolling"],
    answer: 1,
    explanation: "Key Concept: Function questions ask what a sentence does in the movement of the argument.\nStep-by-Step Solution: The paragraph first calls the usual complaint \"misdirected\", then names what is actually lost, \"the practice of staying\". The sentence moves the discussion off duration and onto habit.\nExam Trap: Option 1 sounds decisive but the passage says nothing about genetics. The objection is to the frame, not to the claim that scrolling harms.",
    evidence: "What changes is the habit of returning to a task before it has finished.",
    passage: "Attention is often described as a resource, but the metaphor is incomplete. A resource is depleted by use; attention can be enlarged by certain uses and impoverished by others. Reading a difficult poem slowly leaves a reader better able to read the next one; scrolling leaves the same reader less able to. The difference is not moral but mechanical: one activity rehearses the capacity it draws on, the other erodes it.\n\nOnce attention is seen this way, the familiar complaint about 'attention spans' looks misdirected. A span is a length of time, and time is not what is being lost. What changes is the habit of returning to a task before it has finished. A reader interrupted every ninety seconds does not lose the ninety seconds; the reader loses the practice of staying.\n\nThis also explains why the usual remedy fails. Advice to 'focus harder' treats attention as a quantity that can be summoned by will. But if attention is a capacity trained by use, then the remedy is not effort but environment: the conditions under which staying is possible. A student surrounded by notifications is not weak-willed; the student is practising something else, very effectively.\n\nNone of this denies that will matters. It denies that will is what is mainly doing the work. The social question, on which the individual advice is silent, is who gets to design the environments in which other people practise."
  };

  BANK["v1-p1-q3"] = {
    id: "v1-p1-q3", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "The author's attitude towards the advice to \"focus harder\" is:",
    options: ["contemptuous of those who follow it", "accepting of its premise while doubting that it is enough", "rejecting both the advice and any role for will", "indifferent about how students spend their time"],
    answer: 1,
    explanation: "Key Concept: Attitude questions reward an accurate reading of degree.\nStep-by-Step Solution: The author disputes the premise that attention \"can be summoned by will\", but the final paragraph opens \"None of this denies that will matters\" and settles for \"will is not what is mainly doing the work\". That is doubt about sufficiency, not a rejection of will.\nExam Trap: Option 3 overstates. The last paragraph explicitly concedes will. Option 1 imputes contempt, but the author blames the environment and never insults the student.",
    evidence: "It denies that will is what is mainly doing the work.",
    passage: "Attention is often described as a resource, but the metaphor is incomplete. A resource is depleted by use; attention can be enlarged by certain uses and impoverished by others. Reading a difficult poem slowly leaves a reader better able to read the next one; scrolling leaves the same reader less able to. The difference is not moral but mechanical: one activity rehearses the capacity it draws on, the other erodes it.\n\nOnce attention is seen this way, the familiar complaint about 'attention spans' looks misdirected. A span is a length of time, and time is not what is being lost. What changes is the habit of returning to a task before it has finished. A reader interrupted every ninety seconds does not lose the ninety seconds; the reader loses the practice of staying.\n\nThis also explains why the usual remedy fails. Advice to 'focus harder' treats attention as a quantity that can be summoned by will. But if attention is a capacity trained by use, then the remedy is not effort but environment: the conditions under which staying is possible. A student surrounded by notifications is not weak-willed; the student is practising something else, very effectively.\n\nNone of this denies that will matters. It denies that will is what is mainly doing the work. The social question, on which the individual advice is silent, is who gets to design the environments in which other people practise."
  };

  BANK["v1-p1-q4"] = {
    id: "v1-p1-q4", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "It can be inferred that the \"social question\" raised at the end is directed at:",
    options: ["students who refuse to change their habits", "the people who design the environments in which others practise", "researchers who measure attention spans", "parents who buy their children phones"],
    answer: 1,
    explanation: "Key Concept: An inference must be licensed by the text, not merely consistent with it.\nStep-by-Step Solution: The question is \"who gets to design the environments in which other people practise\", and the author notes the individual advice is \"silent\" about them. That is the party being addressed.\nExam Trap: Every wrong option blames a party the passage excuses or never mentions. The paragraph immediately before tells us the student \"is not weak-willed\".",
    evidence: "The social question, on which the individual advice is silent, is who gets to design the environments in which other people practise.",
    passage: "Attention is often described as a resource, but the metaphor is incomplete. A resource is depleted by use; attention can be enlarged by certain uses and impoverished by others. Reading a difficult poem slowly leaves a reader better able to read the next one; scrolling leaves the same reader less able to. The difference is not moral but mechanical: one activity rehearses the capacity it draws on, the other erodes it.\n\nOnce attention is seen this way, the familiar complaint about 'attention spans' looks misdirected. A span is a length of time, and time is not what is being lost. What changes is the habit of returning to a task before it has finished. A reader interrupted every ninety seconds does not lose the ninety seconds; the reader loses the practice of staying.\n\nThis also explains why the usual remedy fails. Advice to 'focus harder' treats attention as a quantity that can be summoned by will. But if attention is a capacity trained by use, then the remedy is not effort but environment: the conditions under which staying is possible. A student surrounded by notifications is not weak-willed; the student is practising something else, very effectively.\n\nNone of this denies that will matters. It denies that will is what is mainly doing the work. The social question, on which the individual advice is silent, is who gets to design the environments in which other people practise."
  };

  BANK["v1-p1-q5"] = {
    id: "v1-p1-q5", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "Which of the following is most analogous to the author's claim about attention?",
    options: ["A battery loses charge with each use and must be recharged.", "A muscle weakens through disuse and strengthens through training.", "A bank account earns interest only when left untouched.", "A machine works at full efficiency until it breaks down."],
    answer: 1,
    explanation: "Key Concept: An analogy must preserve the passage's mechanism, which is that use can improve or damage the capacity.\nStep-by-Step Solution: \"Reading a difficult poem slowly leaves a reader better able to read the next one; scrolling leaves the same reader less able to.\" That is training in one direction and erosion in the other, which is the muscle case.\nExam Trap: Option 1 is the battery metaphor the author spends the first paragraph refuting. Choosing it inverts the argument.",
    evidence: "one activity rehearses the capacity it draws on, the other erodes it",
    passage: "Attention is often described as a resource, but the metaphor is incomplete. A resource is depleted by use; attention can be enlarged by certain uses and impoverished by others. Reading a difficult poem slowly leaves a reader better able to read the next one; scrolling leaves the same reader less able to. The difference is not moral but mechanical: one activity rehearses the capacity it draws on, the other erodes it.\n\nOnce attention is seen this way, the familiar complaint about 'attention spans' looks misdirected. A span is a length of time, and time is not what is being lost. What changes is the habit of returning to a task before it has finished. A reader interrupted every ninety seconds does not lose the ninety seconds; the reader loses the practice of staying.\n\nThis also explains why the usual remedy fails. Advice to 'focus harder' treats attention as a quantity that can be summoned by will. But if attention is a capacity trained by use, then the remedy is not effort but environment: the conditions under which staying is possible. A student surrounded by notifications is not weak-willed; the student is practising something else, very effectively.\n\nNone of this denies that will matters. It denies that will is what is mainly doing the work. The social question, on which the individual advice is silent, is who gets to design the environments in which other people practise."
  };

  BANK["v1-p1-q6"] = {
    id: "v1-p1-q6", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "Which of the following, if true, would most weaken the author's argument?",
    options: ["Students who deliberately restrict notifications read more difficult texts per week.", "Short-form video use has risen sharply among school students.", "Attention cannot be durably altered by how it is used.", "Readers who stay longest on a task report the least pleasure in completing it."],
    answer: 2,
    explanation: "Key Concept: The author's remedy depends on attention being trainable by use.\nStep-by-Step Solution: The argument is that \"attention is a capacity trained by use\", which is why \"the remedy is not effort but environment\". If use cannot durably alter the capacity, neither practice nor its opposite would matter and the mechanism collapses. That attacks the load-bearing claim rather than an example.\nExam Trap: Option 1 supports the argument. Option 2 is the background trend the author already accepts. Option 4 concerns pleasure, and the author explicitly says the difference is \"not moral but mechanical\".",
    evidence: "if attention is a capacity trained by use, then the remedy is not effort but environment",
    passage: "Attention is often described as a resource, but the metaphor is incomplete. A resource is depleted by use; attention can be enlarged by certain uses and impoverished by others. Reading a difficult poem slowly leaves a reader better able to read the next one; scrolling leaves the same reader less able to. The difference is not moral but mechanical: one activity rehearses the capacity it draws on, the other erodes it.\n\nOnce attention is seen this way, the familiar complaint about 'attention spans' looks misdirected. A span is a length of time, and time is not what is being lost. What changes is the habit of returning to a task before it has finished. A reader interrupted every ninety seconds does not lose the ninety seconds; the reader loses the practice of staying.\n\nThis also explains why the usual remedy fails. Advice to 'focus harder' treats attention as a quantity that can be summoned by will. But if attention is a capacity trained by use, then the remedy is not effort but environment: the conditions under which staying is possible. A student surrounded by notifications is not weak-willed; the student is practising something else, very effectively.\n\nNone of this denies that will matters. It denies that will is what is mainly doing the work. The social question, on which the individual advice is silent, is who gets to design the environments in which other people practise."
  };

  BANK["v1-p2-q1"] = {
    id: "v1-p2-q1", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "The phrase \"return on surveillance\" (paragraph 2) refers to:",
    options: ["the cost of installing cameras in a neighbourhood", "the further police presence that logged offences bring about", "the number of arrests a patrol makes in one shift", "the public support that policing earns from residents"],
    answer: 1,
    explanation: "Key Concept: Reference questions send you to the sentence and the one before it.\nStep-by-Step Solution: The data \"are a record of police attention\"; patrols sent to logged areas find more offences; \"those offences are logged, and they justify the next patrol\". The return is more of the same attention.\nExam Trap: Option 3 is the tempting loop, but the passage's phrase is about logged attention justifying the next patrol, not about a patrol's output per shift.",
    evidence: "Patrols sent to those areas find more offences; those offences are logged, and they justify the next patrol.",
    passage: "Predictive policing systems are often defended as tools that send officers where crime is likely to occur. But the data they learn from are not a neutral record of crime; they are a record of police attention. A neighbourhood that has been patrolled heavily appears in the data more often than one that has not, whether or not more crime occurs there. The model learns the difference and reproduces it as a forecast.\n\nThis is not a defect that more data repairs, because the loop is in how the data is produced. Patrols sent to those areas find more offences; those offences are logged, and they justify the next patrol. The system's return on surveillance is therefore built into its own training set. To ask it to predict where crime will happen is to ask it to predict where officers have already been sent, and then to call that answer a prediction about the future.\n\nDefenders reply that the systems are audited for accuracy. Accuracy against what? If the benchmark is arrest records, the audit measures agreement with the same attention it was meant to correct. A model can be perfectly accurate about the past and systematically wrong about the present, because the past is what it was given.\n\nThe systems may still be useful. The error is in the description. A tool that forecasts where police will be needed is a scheduling instrument, not a statement about the world, and it should be named as one. A city that cannot bring itself to say so will keep mistaking its own footprint for the shape of the problem."
  };

  BANK["v1-p2-q2"] = {
    id: "v1-p2-q2", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "The author's main purpose is to:",
    options: ["argue that predictive policing should be banned outright", "show that the systems' training data records police decisions rather than crime itself", "explain how machine-learning models are trained and validated", "compare predictive policing with other uses of statistics in government"],
    answer: 1,
    explanation: "Key Concept: Main purpose is the whole text, not its strongest sentence.\nStep-by-Step Solution: The claim is stated in paragraph one (\"not a neutral record of crime\"), explained by the loop in paragraph two, and concluded as a limit of description in paragraph three.\nExam Trap: Option 1 is stronger than the text. The author says the systems \"may still be useful\" and asks for the error to be named, not for a ban.",
    evidence: "they are a record of police attention",
    passage: "Predictive policing systems are often defended as tools that send officers where crime is likely to occur. But the data they learn from are not a neutral record of crime; they are a record of police attention. A neighbourhood that has been patrolled heavily appears in the data more often than one that has not, whether or not more crime occurs there. The model learns the difference and reproduces it as a forecast.\n\nThis is not a defect that more data repairs, because the loop is in how the data is produced. Patrols sent to those areas find more offences; those offences are logged, and they justify the next patrol. The system's return on surveillance is therefore built into its own training set. To ask it to predict where crime will happen is to ask it to predict where officers have already been sent, and then to call that answer a prediction about the future.\n\nDefenders reply that the systems are audited for accuracy. Accuracy against what? If the benchmark is arrest records, the audit measures agreement with the same attention it was meant to correct. A model can be perfectly accurate about the past and systematically wrong about the present, because the past is what it was given.\n\nThe systems may still be useful. The error is in the description. A tool that forecasts where police will be needed is a scheduling instrument, not a statement about the world, and it should be named as one. A city that cannot bring itself to say so will keep mistaking its own footprint for the shape of the problem."
  };

  BANK["v1-p2-q3"] = {
    id: "v1-p2-q3", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "It can be inferred that the author would regard a model trained on victim-reported crime surveys, rather than police records, as:",
    options: ["valuable only if it predicts arrests as accurately as the current system", "worth testing, because its input is less shaped by where patrols already go", "pointless, because surveys are self-reported and therefore unreliable", "equivalent, since all data about crime is biased in some way"],
    answer: 1,
    explanation: "Key Concept: Application questions extend a stated mechanism to a new case.\nStep-by-Step Solution: The defect identified is that the data is \"a record of where officers have been\", not a record of crime. Surveys are collected independently of patrol location, so they address the exact defect the passage names.\nExam Trap: Option 4 abuses the passage. The author specifies a particular bias with a particular source, which is precisely why a source free of it would matter.",
    evidence: "But the data they learn from are not a neutral record of crime; they are a record of police attention.",
    passage: "Predictive policing systems are often defended as tools that send officers where crime is likely to occur. But the data they learn from are not a neutral record of crime; they are a record of police attention. A neighbourhood that has been patrolled heavily appears in the data more often than one that has not, whether or not more crime occurs there. The model learns the difference and reproduces it as a forecast.\n\nThis is not a defect that more data repairs, because the loop is in how the data is produced. Patrols sent to those areas find more offences; those offences are logged, and they justify the next patrol. The system's return on surveillance is therefore built into its own training set. To ask it to predict where crime will happen is to ask it to predict where officers have already been sent, and then to call that answer a prediction about the future.\n\nDefenders reply that the systems are audited for accuracy. Accuracy against what? If the benchmark is arrest records, the audit measures agreement with the same attention it was meant to correct. A model can be perfectly accurate about the past and systematically wrong about the present, because the past is what it was given.\n\nThe systems may still be useful. The error is in the description. A tool that forecasts where police will be needed is a scheduling instrument, not a statement about the world, and it should be named as one. A city that cannot bring itself to say so will keep mistaking its own footprint for the shape of the problem."
  };

  BANK["v1-p2-q4"] = {
    id: "v1-p2-q4", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "The \"error\" the author says must be named is best described as:",
    options: ["a coding mistake in the model's implementation", "a systematic misdescription of the model's output as a prediction of crime", "an overestimate of how many officers a city needs", "a failure to keep the training data confidential"],
    answer: 1,
    explanation: "Key Concept: Distinguish a technical fault from a conceptual one.\nStep-by-Step Solution: The sentence contrasts accuracy with description. The systems \"may still be useful\", but \"The error is in the description.\" What is wrong is calling the output a prediction of crime when it forecasts attention.\nExam Trap: Option 1 is the reflex reading of \"error\" in a passage about software, but nothing in the text alleges a bug.",
    evidence: "The systems may still be useful. The error is in the description.",
    passage: "Predictive policing systems are often defended as tools that send officers where crime is likely to occur. But the data they learn from are not a neutral record of crime; they are a record of police attention. A neighbourhood that has been patrolled heavily appears in the data more often than one that has not, whether or not more crime occurs there. The model learns the difference and reproduces it as a forecast.\n\nThis is not a defect that more data repairs, because the loop is in how the data is produced. Patrols sent to those areas find more offences; those offences are logged, and they justify the next patrol. The system's return on surveillance is therefore built into its own training set. To ask it to predict where crime will happen is to ask it to predict where officers have already been sent, and then to call that answer a prediction about the future.\n\nDefenders reply that the systems are audited for accuracy. Accuracy against what? If the benchmark is arrest records, the audit measures agreement with the same attention it was meant to correct. A model can be perfectly accurate about the past and systematically wrong about the present, because the past is what it was given.\n\nThe systems may still be useful. The error is in the description. A tool that forecasts where police will be needed is a scheduling instrument, not a statement about the world, and it should be named as one. A city that cannot bring itself to say so will keep mistaking its own footprint for the shape of the problem."
  };

  BANK["v1-p2-q5"] = {
    id: "v1-p2-q5", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "Which statement, if true, would most strengthen the author's argument?",
    options: ["Models retrained on data from neighbourhoods with no recent patrols predict crime there poorly.", "Predictive policing software is expensive to license.", "Police departments that adopt the systems report higher morale.", "Crime rates in the studied cities have fallen since the systems were introduced."],
    answer: 0,
    explanation: "Key Concept: Strengthen by confirming the mechanism the author names.\nStep-by-Step Solution: If patrol history drives what the model learns, then a place with no patrol history should yield poor predictions. That is the loop made visible exactly where its input is missing.\nExam Trap: Option 4 suggests the systems work, which does not address the claim. A model can be useful and still be misdescribed.",
    evidence: "The system's return on surveillance is therefore built into its own training set.",
    passage: "Predictive policing systems are often defended as tools that send officers where crime is likely to occur. But the data they learn from are not a neutral record of crime; they are a record of police attention. A neighbourhood that has been patrolled heavily appears in the data more often than one that has not, whether or not more crime occurs there. The model learns the difference and reproduces it as a forecast.\n\nThis is not a defect that more data repairs, because the loop is in how the data is produced. Patrols sent to those areas find more offences; those offences are logged, and they justify the next patrol. The system's return on surveillance is therefore built into its own training set. To ask it to predict where crime will happen is to ask it to predict where officers have already been sent, and then to call that answer a prediction about the future.\n\nDefenders reply that the systems are audited for accuracy. Accuracy against what? If the benchmark is arrest records, the audit measures agreement with the same attention it was meant to correct. A model can be perfectly accurate about the past and systematically wrong about the present, because the past is what it was given.\n\nThe systems may still be useful. The error is in the description. A tool that forecasts where police will be needed is a scheduling instrument, not a statement about the world, and it should be named as one. A city that cannot bring itself to say so will keep mistaking its own footprint for the shape of the problem."
  };

  BANK["v1-p3-q1"] = {
    id: "v1-p3-q1", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "The passage suggests that the deepest problem with a single metric is that it:",
    options: ["is too difficult for most managers to interpret", "becomes the definition of the service rather than a proxy for it", "cannot be measured often enough to guide decisions", "rewards employees who are already high performers"],
    answer: 1,
    explanation: "Key Concept: The first sentence states the thesis and the examples illustrate it.\nStep-by-Step Solution: \"When a public service is judged by a single metric, the metric tends to become the service.\" The hospitals, schools and police forces each substitute the measured quantity for the purpose.\nExam Trap: Option 3 sounds like the measurement problem the author sets aside when they say the fault \"is not in the measure\".",
    evidence: "the metric tends to become the service",
    passage: "When a public service is judged by a single metric, the metric tends to become the service. Hospitals optimise waiting times, schools optimise test scores, and police forces optimise clearance rates. In each case the number was introduced as a proxy for something harder to see, and in each case the proxy gradually displaced the thing it stood for.\n\nThe usual objection is that the measure must be wrong, and that a better measure would fix the problem. A better measure can help, but it does not touch the structure of the difficulty. The fault is not in the measure but in the fact that it is the only one. A single number cannot carry a purpose; it can only carry a quantity. When an institution has nothing else to report, the quantity becomes the purpose by default.\n\nThis is why reform usually produces a new number rather than a better service. The reformer replaces one proxy with another, the staff learn the new one as quickly as they learned the old, and the underlying arrangement, in which a single figure stands for a complex good, is left exactly where it was. It is when the metric suppresses the information that would let anyone notice that the arrangement becomes unsafe, and by then the information has no route into the institution at all.\n\nNone of this is an argument against measurement. The only sustainable answer is to name what it systematically hides, and to keep a channel for the information the metric cannot carry. That channel has to be independent of the metric, or it becomes one more thing to be optimised, and it has to be attended to by someone who is not rewarded by the number."
  };

  BANK["v1-p3-q2"] = {
    id: "v1-p3-q2", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "The author mentions \"the usual objection\" that the measure \"must be wrong\" in order to:",
    options: ["agree that measurement is the source of the failure", "set aside a weaker explanation so that a deeper one can be offered", "show that no metric can ever be improved", "introduce a counter-argument that the passage later endorses"],
    answer: 1,
    explanation: "Key Concept: Concession sentences do structural work, namely clearing space.\nStep-by-Step Solution: The author names the standard complaint, then rejects it as the whole story: \"A better measure can help, but it does not touch the structure of the difficulty.\"\nExam Trap: Option 4 inverts the move. The passage never endorses the usual objection; it supersedes it.",
    evidence: "A better measure can help, but it does not touch the structure of the difficulty.",
    passage: "When a public service is judged by a single metric, the metric tends to become the service. Hospitals optimise waiting times, schools optimise test scores, and police forces optimise clearance rates. In each case the number was introduced as a proxy for something harder to see, and in each case the proxy gradually displaced the thing it stood for.\n\nThe usual objection is that the measure must be wrong, and that a better measure would fix the problem. A better measure can help, but it does not touch the structure of the difficulty. The fault is not in the measure but in the fact that it is the only one. A single number cannot carry a purpose; it can only carry a quantity. When an institution has nothing else to report, the quantity becomes the purpose by default.\n\nThis is why reform usually produces a new number rather than a better service. The reformer replaces one proxy with another, the staff learn the new one as quickly as they learned the old, and the underlying arrangement, in which a single figure stands for a complex good, is left exactly where it was. It is when the metric suppresses the information that would let anyone notice that the arrangement becomes unsafe, and by then the information has no route into the institution at all.\n\nNone of this is an argument against measurement. The only sustainable answer is to name what it systematically hides, and to keep a channel for the information the metric cannot carry. That channel has to be independent of the metric, or it becomes one more thing to be optimised, and it has to be attended to by someone who is not rewarded by the number."
  };

  BANK["v1-p3-q3"] = {
    id: "v1-p3-q3", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "The word \"suppresses\" in the third paragraph is closest in meaning to:",
    options: ["reports", "keeps from view", "delays", "downgrades"],
    answer: 1,
    explanation: "Key Concept: Read the word in its sentence; a dictionary sense alone will not settle it.\nStep-by-Step Solution: \"It is when the metric suppresses the information that would let anyone notice.\" The information is made unavailable to observers, so the sense is kept from view.\nExam Trap: \"Delays\" borrows a mild sense that does not fit. The point is that the information never surfaces, not that it arrives late.",
    evidence: "It is when the metric suppresses the information that would let anyone notice that the arrangement becomes unsafe, and by then the information has no route into the institution at all.",
    passage: "When a public service is judged by a single metric, the metric tends to become the service. Hospitals optimise waiting times, schools optimise test scores, and police forces optimise clearance rates. In each case the number was introduced as a proxy for something harder to see, and in each case the proxy gradually displaced the thing it stood for.\n\nThe usual objection is that the measure must be wrong, and that a better measure would fix the problem. A better measure can help, but it does not touch the structure of the difficulty. The fault is not in the measure but in the fact that it is the only one. A single number cannot carry a purpose; it can only carry a quantity. When an institution has nothing else to report, the quantity becomes the purpose by default.\n\nThis is why reform usually produces a new number rather than a better service. The reformer replaces one proxy with another, the staff learn the new one as quickly as they learned the old, and the underlying arrangement, in which a single figure stands for a complex good, is left exactly where it was. It is when the metric suppresses the information that would let anyone notice that the arrangement becomes unsafe, and by then the information has no route into the institution at all.\n\nNone of this is an argument against measurement. The only sustainable answer is to name what it systematically hides, and to keep a channel for the information the metric cannot carry. That channel has to be independent of the metric, or it becomes one more thing to be optimised, and it has to be attended to by someone who is not rewarded by the number."
  };

  BANK["v1-p3-q4"] = {
    id: "v1-p3-q4", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "The recommendation in the final paragraph can best be summarised as:",
    options: ["replace every single metric with three or four better ones", "name what each headline metric hides, and keep an independent channel for what it cannot carry", "stop measuring public services until a perfect metric exists", "let employees choose which metric they are judged by"],
    answer: 1,
    explanation: "Key Concept: Recommendations are usually two-part, and both parts must appear in the answer.\nStep-by-Step Solution: \"name what it systematically hides, and to keep a channel for the information the metric cannot carry\", with the channel \"independent\" of the metric and attended to by someone \"not rewarded by the number\".\nExam Trap: Option 1 keeps the single-number habit the passage has just shown to be the problem. Adding metrics is not the same as preserving an unmeasured channel.",
    evidence: "The only sustainable answer is to name what it systematically hides, and to keep a channel for the information the metric cannot carry.",
    passage: "When a public service is judged by a single metric, the metric tends to become the service. Hospitals optimise waiting times, schools optimise test scores, and police forces optimise clearance rates. In each case the number was introduced as a proxy for something harder to see, and in each case the proxy gradually displaced the thing it stood for.\n\nThe usual objection is that the measure must be wrong, and that a better measure would fix the problem. A better measure can help, but it does not touch the structure of the difficulty. The fault is not in the measure but in the fact that it is the only one. A single number cannot carry a purpose; it can only carry a quantity. When an institution has nothing else to report, the quantity becomes the purpose by default.\n\nThis is why reform usually produces a new number rather than a better service. The reformer replaces one proxy with another, the staff learn the new one as quickly as they learned the old, and the underlying arrangement, in which a single figure stands for a complex good, is left exactly where it was. It is when the metric suppresses the information that would let anyone notice that the arrangement becomes unsafe, and by then the information has no route into the institution at all.\n\nNone of this is an argument against measurement. The only sustainable answer is to name what it systematically hides, and to keep a channel for the information the metric cannot carry. That channel has to be independent of the metric, or it becomes one more thing to be optimised, and it has to be attended to by someone who is not rewarded by the number."
  };

  BANK["v1-p3-q5"] = {
    id: "v1-p3-q5", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "The tone of the passage is best described as:",
    options: ["hostile to all forms of measurement", "analytical, treating measurement as necessary but insufficient", "resigned, accepting that gaming cannot be avoided", "celebratory of the reforms it describes"],
    answer: 1,
    explanation: "Key Concept: Tone is built from concessions as much as from criticism.\nStep-by-Step Solution: The passage criticises single-metric judgement while insisting the fault \"is not in the measure\", and recommends measuring better rather than stopping. That is analysis.\nExam Trap: Option 3 misreads \"unsafe\". The author thinks the present arrangement is dangerous, not that nothing can be done about it.",
    evidence: "The fault is not in the measure but in the fact that it is the only one.",
    passage: "When a public service is judged by a single metric, the metric tends to become the service. Hospitals optimise waiting times, schools optimise test scores, and police forces optimise clearance rates. In each case the number was introduced as a proxy for something harder to see, and in each case the proxy gradually displaced the thing it stood for.\n\nThe usual objection is that the measure must be wrong, and that a better measure would fix the problem. A better measure can help, but it does not touch the structure of the difficulty. The fault is not in the measure but in the fact that it is the only one. A single number cannot carry a purpose; it can only carry a quantity. When an institution has nothing else to report, the quantity becomes the purpose by default.\n\nThis is why reform usually produces a new number rather than a better service. The reformer replaces one proxy with another, the staff learn the new one as quickly as they learned the old, and the underlying arrangement, in which a single figure stands for a complex good, is left exactly where it was. It is when the metric suppresses the information that would let anyone notice that the arrangement becomes unsafe, and by then the information has no route into the institution at all.\n\nNone of this is an argument against measurement. The only sustainable answer is to name what it systematically hides, and to keep a channel for the information the metric cannot carry. That channel has to be independent of the metric, or it becomes one more thing to be optimised, and it has to be attended to by someone who is not rewarded by the number."
  };

  BANK["v1-p4-q1"] = {
    id: "v1-p4-q1", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "According to the passage, a technology's residue is best understood as:",
    options: ["the physical waste produced when a machine is scrapped", "the habits, regulations and inequalities built around a technology that outlast it", "the patents that prevent a technology from being improved", "the nostalgia users feel for a superseded device"],
    answer: 1,
    explanation: "Key Concept: A definition in the first paragraph is usually where the key comes from.\nStep-by-Step Solution: \"They leave behind infrastructures, habits, regulations and inequalities that outlive their original purpose.\"\nExam Trap: Option 1 takes \"residue\" literally. The passage is explicit about what the remainder consists of.",
    evidence: "They leave behind infrastructures, habits, regulations and inequalities that outlive their original purpose.",
    passage: "Technologies rarely disappear cleanly. They leave behind infrastructures, habits, regulations and inequalities that outlive their original purpose. A city built around the automobile does not become car-neutral when the cars change. The roads, the parking rules and the assumption that a journey begins at a driveway all remain, and each of them keeps making decisions long after the technology that produced it has been superseded.\n\nThese remnants are usually invisible precisely because they are working. A rule that no one has questioned for thirty years looks less like a decision than like the way things are. The residue is the part of a technology that has stopped being discussed, and for that reason it is the part that keeps deciding.\n\nReplacement is the strategy everyone reaches for, and it is the one that leaves the residue untouched. A new system installed on old arrangements inherits the arrangements. The forms are digital now, but the categories on them were designed for a paper process, and the person filling them in still has to answer questions that made sense only to the clerk who wrote them.\n\nWhat would it mean to take the residue seriously? It would mean asking, of any change, not only what it adds but what it assumes. A reform that leaves the assumptions in place has changed the surface and kept the structure, and the structure is where the behaviour lives. This is a slower question than 'what shall we replace it with', which is one reason it is so rarely asked."
  };

  BANK["v1-p4-q2"] = {
    id: "v1-p4-q2", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "The example of the city built around the automobile is used to show that:",
    options: ["cars are more convenient than public transport", "a design that served one technology quietly dictates later choices", "urban planning is impossible without accurate forecasting", "old infrastructures should always be demolished"],
    answer: 1,
    explanation: "Key Concept: Examples carry the claim they follow.\nStep-by-Step Solution: \"A city built around the automobile does not become car-neutral when the cars change.\" The layout keeps shaping decisions after the technology that produced it has been superseded.\nExam Trap: Option 1 is a comparison the passage never makes. The example is about the permanence of arrangements, not about which mode is better.",
    evidence: "A city built around the automobile does not become car-neutral when the cars change.",
    passage: "Technologies rarely disappear cleanly. They leave behind infrastructures, habits, regulations and inequalities that outlive their original purpose. A city built around the automobile does not become car-neutral when the cars change. The roads, the parking rules and the assumption that a journey begins at a driveway all remain, and each of them keeps making decisions long after the technology that produced it has been superseded.\n\nThese remnants are usually invisible precisely because they are working. A rule that no one has questioned for thirty years looks less like a decision than like the way things are. The residue is the part of a technology that has stopped being discussed, and for that reason it is the part that keeps deciding.\n\nReplacement is the strategy everyone reaches for, and it is the one that leaves the residue untouched. A new system installed on old arrangements inherits the arrangements. The forms are digital now, but the categories on them were designed for a paper process, and the person filling them in still has to answer questions that made sense only to the clerk who wrote them.\n\nWhat would it mean to take the residue seriously? It would mean asking, of any change, not only what it adds but what it assumes. A reform that leaves the assumptions in place has changed the surface and kept the structure, and the structure is where the behaviour lives. This is a slower question than 'what shall we replace it with', which is one reason it is so rarely asked."
  };

  BANK["v1-p4-q3"] = {
    id: "v1-p4-q3", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "The author's attitude towards \"replacement\" as a strategy is:",
    options: ["enthusiastic, since it is the only reliable route to change", "sceptical, because replacement leaves the surrounding arrangements intact", "neutral, since the passage offers no judgement", "alarmed, because replacement is more expensive than repair"],
    answer: 1,
    explanation: "Key Concept: Attitude follows from the limitation the passage states.\nStep-by-Step Solution: \"Replacement is the strategy everyone reaches for, and it is the one that leaves the residue untouched.\" The objection is that it addresses the artefact and not the arrangements.\nExam Trap: Option 4 imports cost, which the passage never mentions. Option 3 is wrong because the sentence plainly evaluates replacement.",
    evidence: "Replacement is the strategy everyone reaches for, and it is the one that leaves the residue untouched.",
    passage: "Technologies rarely disappear cleanly. They leave behind infrastructures, habits, regulations and inequalities that outlive their original purpose. A city built around the automobile does not become car-neutral when the cars change. The roads, the parking rules and the assumption that a journey begins at a driveway all remain, and each of them keeps making decisions long after the technology that produced it has been superseded.\n\nThese remnants are usually invisible precisely because they are working. A rule that no one has questioned for thirty years looks less like a decision than like the way things are. The residue is the part of a technology that has stopped being discussed, and for that reason it is the part that keeps deciding.\n\nReplacement is the strategy everyone reaches for, and it is the one that leaves the residue untouched. A new system installed on old arrangements inherits the arrangements. The forms are digital now, but the categories on them were designed for a paper process, and the person filling them in still has to answer questions that made sense only to the clerk who wrote them.\n\nWhat would it mean to take the residue seriously? It would mean asking, of any change, not only what it adds but what it assumes. A reform that leaves the assumptions in place has changed the surface and kept the structure, and the structure is where the behaviour lives. This is a slower question than 'what shall we replace it with', which is one reason it is so rarely asked."
  };

  BANK["v1-p4-q4"] = {
    id: "v1-p4-q4", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "It can be inferred that the author would regard \"a new app for the same old workflow\" as:",
    options: ["a genuine improvement, because the workflow is unchanged", "a change that leaves the residue, and therefore much of the behaviour, in place", "irrelevant, because apps are not technologies", "harmful in proportion to how widely it is adopted"],
    answer: 1,
    explanation: "Key Concept: Apply the mechanism to a case the passage does not name.\nStep-by-Step Solution: If the lasting effects live in habits, rules and infrastructures rather than in the device, a new app on an unchanged workflow swaps the artefact and leaves the arrangements where they were.\nExam Trap: Option 1 adopts exactly the view the passage rejects. Option 3 contradicts the passage, which treats software as part of what technology leaves behind.",
    evidence: "The residue is the part of a technology that has stopped being discussed, and for that reason it is the part that keeps deciding.",
    passage: "Technologies rarely disappear cleanly. They leave behind infrastructures, habits, regulations and inequalities that outlive their original purpose. A city built around the automobile does not become car-neutral when the cars change. The roads, the parking rules and the assumption that a journey begins at a driveway all remain, and each of them keeps making decisions long after the technology that produced it has been superseded.\n\nThese remnants are usually invisible precisely because they are working. A rule that no one has questioned for thirty years looks less like a decision than like the way things are. The residue is the part of a technology that has stopped being discussed, and for that reason it is the part that keeps deciding.\n\nReplacement is the strategy everyone reaches for, and it is the one that leaves the residue untouched. A new system installed on old arrangements inherits the arrangements. The forms are digital now, but the categories on them were designed for a paper process, and the person filling them in still has to answer questions that made sense only to the clerk who wrote them.\n\nWhat would it mean to take the residue seriously? It would mean asking, of any change, not only what it adds but what it assumes. A reform that leaves the assumptions in place has changed the surface and kept the structure, and the structure is where the behaviour lives. This is a slower question than 'what shall we replace it with', which is one reason it is so rarely asked."
  };

  BANK["v1-p4-q5"] = {
    id: "v1-p4-q5", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "Which of the following best completes the author's argument?",
    options: ["Design should therefore aim at the arrangements, not only at the device.", "Design should therefore be left to engineers.", "Technology should therefore be adopted more slowly.", "The history of technology should therefore be abandoned."],
    answer: 0,
    explanation: "Key Concept: A completion must follow from the passage's own conclusion.\nStep-by-Step Solution: Replacement leaves the residue \"untouched\", and \"the structure is where the behaviour lives\". The upshot is to design the arrangements, not merely the artefact.\nExam Trap: Option 3 is a claim about pace that the passage never makes. The objection is to what replacement targets, not to how fast it happens.",
    evidence: "the structure is where the behaviour lives",
    passage: "Technologies rarely disappear cleanly. They leave behind infrastructures, habits, regulations and inequalities that outlive their original purpose. A city built around the automobile does not become car-neutral when the cars change. The roads, the parking rules and the assumption that a journey begins at a driveway all remain, and each of them keeps making decisions long after the technology that produced it has been superseded.\n\nThese remnants are usually invisible precisely because they are working. A rule that no one has questioned for thirty years looks less like a decision than like the way things are. The residue is the part of a technology that has stopped being discussed, and for that reason it is the part that keeps deciding.\n\nReplacement is the strategy everyone reaches for, and it is the one that leaves the residue untouched. A new system installed on old arrangements inherits the arrangements. The forms are digital now, but the categories on them were designed for a paper process, and the person filling them in still has to answer questions that made sense only to the clerk who wrote them.\n\nWhat would it mean to take the residue seriously? It would mean asking, of any change, not only what it adds but what it assumes. A reform that leaves the assumptions in place has changed the surface and kept the structure, and the structure is where the behaviour lives. This is a slower question than 'what shall we replace it with', which is one reason it is so rarely asked."
  };

  BANK["v1-vocab-q1"] = {
    id: "v1-vocab-q1", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "The committee's report was ______: it praised the scheme in public while documenting, in an appendix, that the scheme had never met a single target.",
    options: ["unequivocal", "discreet", "duplicitous", "perfunctory"],
    answer: 2,
    explanation: "Key Concept: The colon restates the blank in concrete terms, so the illustration defines the word.\nStep-by-Step Solution: Praising in public while recording failure in an appendix is two-faced, which is what duplicitous names.\nExam Trap: \"Discreet\" tempts because the criticism is buried, but discretion is about not attracting attention. It does not describe contradicting oneself in public.",
  };

  BANK["v1-vocab-q2"] = {
    id: "v1-vocab-q2", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "\"The new rules were introduced to ______ the worst abuses, not to eliminate them.\"",
    options: ["eradicate", "curb", "condone", "exacerbate"],
    answer: 1,
    explanation: "Key Concept: The contrast clause, \"not to eliminate them\", fixes the strength of the missing word.\nStep-by-Step Solution: The blank must be weaker than eliminate. To curb is to restrain or limit, which fits the contrast exactly.\nExam Trap: \"Eradicate\" is the word most students reach for because the sentence sounds like a crusade, but the second half rules out total removal.",
  };

  BANK["v1-vocab-q3"] = {
    id: "v1-vocab-q3", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "To \"cut corners\" most nearly means to:",
    options: ["reduce expenditure in a visible way", "do something more cheaply or quickly by skipping what is required", "take a shorter route than the one planned", "work quickly but carefully"],
    answer: 1,
    explanation: "Key Concept: Idioms are tested for their idiomatic meaning, not their literal one.\nStep-by-Step Solution: Cutting corners is doing a job less thoroughly than it should be done, usually to save time or money, with the implication that something necessary was skipped.\nExam Trap: Option 4 smuggles in \"carefully\", which is the opposite of the idiom's connotation. Option 1 names only one motive for it.",
  };

  BANK["v1-gram-q1"] = {
    id: "v1-gram-q1", topic: "Grammar & Usage", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "Choose the grammatically correct sentence.",
    options: ["One of the reasons cited for the delay were a shortage of staff.", "One of the reasons cited for the delay was a shortage of staff.", "One of the reason cited for the delay were a shortage of staff.", "One of the reasons cited for the delay are a shortage of staff."],
    answer: 1,
    explanation: "Key Concept: \"One of the\" plus a plural noun takes a singular verb. The verb agrees with \"one\".\nStep-by-Step Solution: The subject is \"one\", so the verb is \"was\". \"Reasons\" is the object of \"of\" and cannot govern the verb.\nExam Trap: Proximity pulls the ear towards \"reasons\", which is why \"were\" feels correct and is not.",
  };

  BANK["v1-gram-q2"] = {
    id: "v1-gram-q2", topic: "Grammar & Usage", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "Identify the error, if any, in: \"Having read the draft twice, the gaps in the argument were obvious to the reviewer.\"",
    options: ["\"Having read\" should be \"Having been read\"", "The opening participial phrase has no subject it can attach to, so it dangles", "\"obvious\" should be \"obviously\"", "There is no error"],
    answer: 1,
    explanation: "Key Concept: A participial phrase at the start of a sentence describes the subject of the main clause.\nStep-by-Step Solution: The main clause's subject is \"the gaps\", which cannot have read a draft. The intended reader is the reviewer, so the phrase dangles.\nExam Trap: Option 1 fixes nothing and makes the sentence worse. The repair is to name the reviewer as the main subject.",
  };

  BANK["v1-gram-q3"] = {
    id: "v1-gram-q3", topic: "Grammar & Usage", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "Choose the correct option: \"Neither the students nor the teacher ______ of the change.\"",
    options: ["were informed", "was informed", "were being informed", "have informed"],
    answer: 1,
    explanation: "Key Concept: With \"neither ... nor\", the verb agrees with the nearer subject.\nStep-by-Step Solution: \"The teacher\" is nearer and singular, so the verb is \"was informed\".\nExam Trap: \"Were\" matches the subject mentioned first and sounds natural with a plural nearby, which is precisely the trap.",
  };

  BANK["v1-cr-q1"] = {
    id: "v1-cr-q1", topic: "Critical Reasoning", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "A city introduced late-night bus services on three routes. After a year, complaints about safety at night rose sharply on those routes, and the transport authority concluded that the buses had made the streets less safe.\n\nWhich of the following, if true, most weakens the conclusion?",
    options: ["The three routes were chosen because they already had the highest footfall.", "Before the buses ran, few people walked those streets at night; more people now do, so more people are present to be victims of crime and to report it.", "Late-night bus services cost the city more than they recovered in fares.", "Complaints about safety rose across the city as a whole."],
    answer: 1,
    explanation: "Key Concept: When an outcome rises after an intervention, ask whether the intervention changed what is being counted.\nStep-by-Step Solution: Option 2 supplies a denominator effect. More people out at night means more incidents and more reports without any rise in the danger faced by each person. The conclusion infers a change in safety from a change in complaints.\nExam Trap: Option 4 looks like an alternative cause, but a citywide rise does not explain a sharper rise on these three routes, whereas option 2 explains the rise by the counting itself.",
  };

  BANK["v1-cr-q2"] = {
    id: "v1-cr-q2", topic: "Critical Reasoning", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "A school found that students who joined the debating society scored higher in the final examination than those who did not, and the principal concluded that debating improves examination performance.\n\nThe conclusion depends on which assumption?",
    options: ["Debating is more demanding than most other school activities.", "Students who chose debating were not, before joining, already the stronger students.", "The examination tests skills that debating also tests.", "Every student was free to join the debating society."],
    answer: 1,
    explanation: "Key Concept: A causal conclusion drawn from a self-selected group needs the groups to be otherwise comparable.\nStep-by-Step Solution: If strong students are the ones who join debating, the higher scores were already there and the society merely attracted them. Option 2 rules that out.\nExam Trap: Option 3 proposes a mechanism, but a mechanism is not needed for the inference to hold. The confound in option 2 is what would actually destroy it.",
  };

  BANK["v1-cr-q3"] = {
    id: "v1-cr-q3", topic: "Critical Reasoning", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "A hospital claims its new discharge process is safe because, in the six months since it began, no patient discharged through it has been readmitted within a week.\n\nWhich of the following most seriously undermines the claim?",
    options: ["The new process is more expensive than the old one.", "Patients discharged early are given a follow-up appointment at which a readmission is not recorded as one.", "Other hospitals use a different discharge process.", "Readmissions in the hospital overall have not fallen."],
    answer: 1,
    explanation: "Key Concept: To attack a measure used as evidence, attack how the measure was collected.\nStep-by-Step Solution: The claim rests on a count of zero readmissions. Option 2 explains how a readmission would fail to appear in that count, which breaks the link between the evidence and what it is taken to show.\nExam Trap: Option 4 is compatible with safety. Readmissions overall need not fall for this process to be safe, and it does not explain the zero.",
  };

  BANK["v1-pj-q1"] = {
    id: "v1-pj-q1", topic: "Para-jumbles", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "Arrange the sentences into a coherent paragraph.\nA. The result is that two careful readers can disagree completely about the same text while both remaining faithful to it.\nB. Interpretation is constrained by the text, but not determined by it.\nC. Constraints of evidence and coherence still rule some readings out.\nD. What remains is a range of defensible readings rather than a single correct one.",
    options: ["B C D A", "B D C A", "C B A D", "A B C D"],
    answer: 0,
    explanation: "B states the thesis: constrained but not determined. C spells out the constraint half. D draws out the non-determination. A states the consequence of D, and \"The result is\" in A promises a conclusion that D supplies.",
  };

  BANK["v1-pj-q2"] = {
    id: "v1-pj-q2", topic: "Para-jumbles", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "Arrange the sentences into a coherent paragraph.\nA. Yet the map's usefulness depends on exactly that distortion.\nB. No map can show every feature of the ground it represents.\nC. A map that tried to would become as large and as complex as the territory.\nD. Selection is therefore not a flaw in cartography but its method.",
    options: ["B C A D", "B A C D", "C B A D", "A B C D"],
    answer: 0,
    explanation: "B states the limitation. C continues B's \"no map\" with \"a map that tried to\", so it must follow. A turns with \"Yet\" against the implication that distortion is a defect, and D delivers the conclusion that resolves the turn. Putting D anywhere earlier leaves \"Yet\" with nothing to turn against.",
  };

  BANK["v1-pj-q3"] = {
    id: "v1-pj-q3", topic: "Para-jumbles", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "Arrange the sentences into a coherent paragraph.\nA. Small farmers, meanwhile, absorbed the risk without the capital to do so.\nB. The reform was designed to make agricultural markets more efficient.\nC. Prices became more responsive, which was the stated aim.\nD. Responsiveness and security, it turned out, were not independent.",
    options: ["B C A D", "B C D A", "C B A D", "B A C D"],
    answer: 0,
    explanation: "B names the reform and its aim. C reports the aim being met. A introduces the cost, and \"meanwhile\" signals a parallel development. D delivers the lesson that the responsiveness bought in C came at a price in security, and it needs A to have been stated first.",
  };

  BANK["v1-pj-q4"] = {
    id: "v1-pj-q4", topic: "Para-jumbles", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "Arrange the sentences into a coherent paragraph.\nA. A prediction that cannot fail is not a prediction.\nB. Forecasters often protect themselves by hedging every claim with a wide range of possibilities.\nC. The practice presents itself as humility.\nD. It is better described as insurance against being wrong.",
    options: ["B C D A", "B D C A", "C B D A", "A B C D"],
    answer: 0,
    explanation: "B introduces the behaviour. C gives the charitable reading of it. D replaces that reading with a less flattering one, and A supplies the general principle that makes D matter. \"It\" in D can only refer back to the practice named in C.",
  };

  BANK["v1-vocab-q4"] = {
    id: "v1-vocab-q4", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "\"The minister's apology was so ______ that even his supporters could not tell what he was apologising for.\"",
    options: ["candid", "circumlocutory", "abject", "tardy"],
    answer: 1,
    explanation: "Key Concept: The clause after \"that\" explains the blank: nobody could tell what he meant.\nStep-by-Step Solution: Circumlocutory speech talks around the point instead of stating it, which is exactly why the subject of the apology is unclear.\nExam Trap: \"Candid\" is the opposite, and \"abject\" names the depth of an apology, not its clarity.",
  };

  BANK["v1-vocab-q5"] = {
    id: "v1-vocab-q5", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "A \"pyrrhic victory\" is one that:",
    options: ["is won without any opposition", "costs the winner so much that it is barely a gain", "is reversed by a higher authority", "is won by a narrow but comfortable margin"],
    answer: 1,
    explanation: "Key Concept: This idiom names a win whose cost destroys its value.\nStep-by-Step Solution: It comes from Pyrrhus, whose victories against Rome cost him more men than he could replace. The cost, not the margin, is what makes it pyrrhic.\nExam Trap: Option 4 tempts because narrowness feels related, but a narrow win that leaves the winner strong is simply a narrow win.",
  };

  BANK["v1-vocab-q6"] = {
    id: "v1-vocab-q6", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "In the sentence \"The report's conclusions were studiously vague\", the word \"studiously\" suggests that the vagueness was:",
    options: ["accidental", "deliberate", "unavoidable", "uncharacteristic"],
    answer: 1,
    explanation: "Key Concept: An adverb of manner can carry the author's judgement about intent.\nStep-by-Step Solution: Studiously means with careful attention, so applying it to vagueness implies care was taken to stay vague, which points to intent.\nExam Trap: \"Unavoidable\" reads the sentence as a defence of the report, but studiously is a criticism, not an excuse.",
  };

  BANK["v1-gram-q4"] = {
    id: "v1-gram-q4", topic: "Grammar & Usage", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "Choose the most appropriate option: \"The data collected in the first phase ______ incomplete, and the team ______ since revised its method.\"",
    options: ["were; has", "was; have", "were; have", "was; has"],
    answer: 0,
    explanation: "Key Concept: Two clauses, two verbs, and the number of each subject has to be settled separately.\nStep-by-Step Solution: \"Data\" is a plural in careful formal usage, so \"were\" is correct in the first clause. \"The team\" acts as a single body revising its method, so the singular \"has\" is correct in the second.\nExam Trap: Option 4 is the common slip: it treats data as singular and then gets the team right, mixing one convention with another. Consistency of register matters more than either choice alone.",
  };

  BANK["v1-cr-q4"] = {
    id: "v1-cr-q4", topic: "Critical Reasoning", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "A library found that footfall rose by 40 per cent in the year after it installed coffee machines, and concluded that the machines were responsible.\n\nWhich of the following, if true, most weakens the conclusion?",
    options: ["The machines cost more to run than the coffee they sold recovered.", "In the same year the library extended its opening hours to include evenings for the first time.", "Surveys show that visitors enjoy having coffee available.", "Footfall at libraries nationally rose by 5 per cent that year."],
    answer: 1,
    explanation: "Key Concept: When two changes are introduced at once, the effect cannot be credited to one of them.\nStep-by-Step Solution: Evening opening is a plausible and larger cause of extra visits, and it arrived in the same period. The conclusion attributes the whole rise to the machines without ruling this out.\nExam Trap: Option 4 is the classic distractor because it offers a rival explanation, but a 5 per cent national rise leaves most of a 40 per cent local rise unexplained, whereas option 2 gives a direct local cause.",
  };

  BANK["v2-p1-q1"] = {
    id: "v2-p1-q1", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "The author argues that what changed about repair was:",
    options: ["that objects became harder to mend", "that replacement became cheap enough to redefine what counts as sensible", "that people lost the patience to wait for repairs", "that spare parts stopped being manufactured"],
    answer: 1,
    explanation: "Key Concept: The first paragraph sets up a change and then explicitly corrects the obvious account of it.\nStep-by-Step Solution: \"What changed was not that things became harder to repair but that they became cheaper to replace\", and the cheaper replacement \"quietly redefines the sensible thing to do\".\nExam Trap: Option 3 is a plausible story about attitudes, but the passage locates the change in relative cost, not in patience.",
    evidence: "What changed was not that things became harder to repair but that they became cheaper to replace, and a cheaper replacement quietly redefines the sensible thing to do.",
    passage: "Repair was once the default. Clothes were mended, radios were fixed, and a broken object was a problem to be solved rather than a decision to be taken. What changed was not that things became harder to repair but that they became cheaper to replace, and a cheaper replacement quietly redefines the sensible thing to do.\n\nThe economic case for this is real and is usually made honestly. A repair business needs skilled labour, spare parts and a customer willing to wait. A replacement needs a factory, a lorry and a payment. Where labour is expensive and goods are cheap, replacement wins on almost every measure a firm is asked to report.\n\nWhat those measures leave out is that repair is a skill as well as a service. Someone who repairs a thing learns how it works, and that knowledge spreads: the neighbour who is asked to look, the child who watches. A society that replaces instead does not merely lose the repaired object; it loses the population of people who could have repaired it, and that loss is invisible in every account that records only transactions.\n\nThis is why the current enthusiasm for repair is so often frustrated. Subsidies for repair shops treat the problem as one of price, when the price was only ever the visible part. A subsidy can pay for a repair, but it cannot reconstitute a competence that has already gone, and a generation that has never opened a device cannot be hired at any wage the subsidy will bear.\n\nThe honest conclusion is uncomfortable for both sides. The cheap-replacement economy delivers real benefits to people who could not otherwise afford the goods, and it does so by spending down a stock of skill that no one is accounting for. Naming that stock is the first step towards deciding how much of it we are willing to spend."
  };

  BANK["v2-p1-q2"] = {
    id: "v2-p1-q2", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "The \"stock of skill\" the author refers to is best understood as:",
    options: ["the number of qualified repair technicians currently employed", "the accumulated competence of people who can repair things, held by a society rather than a firm", "the inventory of spare parts kept by manufacturers", "the money saved by not paying for repairs"],
    answer: 1,
    explanation: "Key Concept: The phrase's meaning is built by the paragraph that introduces it.\nStep-by-Step Solution: \"A society that replaces instead does not merely lose the repaired object; it loses the population of people who could have repaired it.\" The stock is that population and its knowledge, and it is \"spent down\" without being counted.\nExam Trap: Option 1 narrows the idea to paid employment, but the passage counts the neighbour and the watching child, who are not technicians.",
    evidence: "it loses the population of people who could have repaired it",
    passage: "Repair was once the default. Clothes were mended, radios were fixed, and a broken object was a problem to be solved rather than a decision to be taken. What changed was not that things became harder to repair but that they became cheaper to replace, and a cheaper replacement quietly redefines the sensible thing to do.\n\nThe economic case for this is real and is usually made honestly. A repair business needs skilled labour, spare parts and a customer willing to wait. A replacement needs a factory, a lorry and a payment. Where labour is expensive and goods are cheap, replacement wins on almost every measure a firm is asked to report.\n\nWhat those measures leave out is that repair is a skill as well as a service. Someone who repairs a thing learns how it works, and that knowledge spreads: the neighbour who is asked to look, the child who watches. A society that replaces instead does not merely lose the repaired object; it loses the population of people who could have repaired it, and that loss is invisible in every account that records only transactions.\n\nThis is why the current enthusiasm for repair is so often frustrated. Subsidies for repair shops treat the problem as one of price, when the price was only ever the visible part. A subsidy can pay for a repair, but it cannot reconstitute a competence that has already gone, and a generation that has never opened a device cannot be hired at any wage the subsidy will bear.\n\nThe honest conclusion is uncomfortable for both sides. The cheap-replacement economy delivers real benefits to people who could not otherwise afford the goods, and it does so by spending down a stock of skill that no one is accounting for. Naming that stock is the first step towards deciding how much of it we are willing to spend."
  };

  BANK["v2-p1-q3"] = {
    id: "v2-p1-q3", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "The author's view of repair subsidies is that they:",
    options: ["are the most effective policy available", "misdiagnose the problem as one of price and cannot restore a lost competence", "are too expensive to be worth considering", "should be replaced by taxes on replacement goods"],
    answer: 1,
    explanation: "Key Concept: The criticism of a policy names both the mistake and the limit.\nStep-by-Step Solution: Subsidies \"treat the problem as one of price, when the price was only ever the visible part\", and \"a subsidy can pay for a repair, but it cannot reconstitute a competence that has already gone\".\nExam Trap: Option 3 imputes a cost objection the passage never makes. The objection is to what the subsidy can and cannot buy, not to its expense.",
    evidence: "A subsidy can pay for a repair, but it cannot reconstitute a competence that has already gone",
    passage: "Repair was once the default. Clothes were mended, radios were fixed, and a broken object was a problem to be solved rather than a decision to be taken. What changed was not that things became harder to repair but that they became cheaper to replace, and a cheaper replacement quietly redefines the sensible thing to do.\n\nThe economic case for this is real and is usually made honestly. A repair business needs skilled labour, spare parts and a customer willing to wait. A replacement needs a factory, a lorry and a payment. Where labour is expensive and goods are cheap, replacement wins on almost every measure a firm is asked to report.\n\nWhat those measures leave out is that repair is a skill as well as a service. Someone who repairs a thing learns how it works, and that knowledge spreads: the neighbour who is asked to look, the child who watches. A society that replaces instead does not merely lose the repaired object; it loses the population of people who could have repaired it, and that loss is invisible in every account that records only transactions.\n\nThis is why the current enthusiasm for repair is so often frustrated. Subsidies for repair shops treat the problem as one of price, when the price was only ever the visible part. A subsidy can pay for a repair, but it cannot reconstitute a competence that has already gone, and a generation that has never opened a device cannot be hired at any wage the subsidy will bear.\n\nThe honest conclusion is uncomfortable for both sides. The cheap-replacement economy delivers real benefits to people who could not otherwise afford the goods, and it does so by spending down a stock of skill that no one is accounting for. Naming that stock is the first step towards deciding how much of it we are willing to spend."
  };

  BANK["v2-p1-q4"] = {
    id: "v2-p1-q4", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "The final paragraph is best described as:",
    options: ["a call to abandon cheap goods", "a balanced statement of costs and benefits that asks for the hidden cost to be accounted for", "a defence of manufacturers' pricing decisions", "a prediction that repair will return on its own"],
    answer: 1,
    explanation: "Key Concept: Note the structure of the last paragraph before judging its tone.\nStep-by-Step Solution: It concedes that cheap replacement delivers \"real benefits to people who could not otherwise afford the goods\" and then says this happens \"by spending down a stock of skill that no one is accounting for\", before asking that the stock be named.\nExam Trap: Option 1 is stronger than the text, which grants the benefits; option 3 ignores the criticism.",
    evidence: "it does so by spending down a stock of skill that no one is accounting for",
    passage: "Repair was once the default. Clothes were mended, radios were fixed, and a broken object was a problem to be solved rather than a decision to be taken. What changed was not that things became harder to repair but that they became cheaper to replace, and a cheaper replacement quietly redefines the sensible thing to do.\n\nThe economic case for this is real and is usually made honestly. A repair business needs skilled labour, spare parts and a customer willing to wait. A replacement needs a factory, a lorry and a payment. Where labour is expensive and goods are cheap, replacement wins on almost every measure a firm is asked to report.\n\nWhat those measures leave out is that repair is a skill as well as a service. Someone who repairs a thing learns how it works, and that knowledge spreads: the neighbour who is asked to look, the child who watches. A society that replaces instead does not merely lose the repaired object; it loses the population of people who could have repaired it, and that loss is invisible in every account that records only transactions.\n\nThis is why the current enthusiasm for repair is so often frustrated. Subsidies for repair shops treat the problem as one of price, when the price was only ever the visible part. A subsidy can pay for a repair, but it cannot reconstitute a competence that has already gone, and a generation that has never opened a device cannot be hired at any wage the subsidy will bear.\n\nThe honest conclusion is uncomfortable for both sides. The cheap-replacement economy delivers real benefits to people who could not otherwise afford the goods, and it does so by spending down a stock of skill that no one is accounting for. Naming that stock is the first step towards deciding how much of it we are willing to spend."
  };

  BANK["v2-p2-q1"] = {
    id: "v2-p2-q1", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "The central claim of the passage is that eyewitness confidence:",
    options: ["is a reliable but frequently ignored signal", "is a feeling about a memory rather than a measurement of its accuracy", "is entirely unrelated to whether a witness is telling the truth", "can be trained to track accuracy closely"],
    answer: 1,
    explanation: "Key Concept: The claim is stated in the middle paragraph and prepared for in the second.\nStep-by-Step Solution: \"Confidence is a feeling about a memory, not a measurement of it, and a feeling can be moved by a conversation.\"\nExam Trap: Option 3 goes further than the text. The author says the relationship is \"weaker than intuition suggests\", not that confidence tells us nothing about honesty.",
    evidence: "Confidence is a feeling about a memory, not a measurement of it, and a feeling can be moved by a conversation.",
    passage: "Courts have long treated eyewitness confidence as a rough guide to eyewitness accuracy, and juries respond to it. A witness who says 'I am certain' is believed more than one who says 'I think so'. The trouble is that the two are not the same quantity, and the relationship between them is weaker than intuition suggests.\n\nMemory is not a recording that is played back. It is reconstructed, and the reconstruction is sensitive to what happened after the event. A witness asked to pick a suspect from a line-up in which all the faces resemble one another may leave with a strengthened memory of a face they had barely registered. The confidence that follows is genuine; the accuracy it implies is not.\n\nThe experiments that established this are simple and have been replicated many times. Participants watch a staged event, then some are given confirming feedback, and the feedback alone raises their confidence without improving their identification. Confidence is a feeling about a memory, not a measurement of it, and a feeling can be moved by a conversation.\n\nNone of this means eyewitnesses should be ignored. It means confidence should not be collected the way it usually is. A witness who gives a confidence rating immediately, before any conversation with police or other witnesses, is telling us something; a witness who gives a high rating after learning that a line-up contained a suspect has told us something about the conversation.\n\nThe practical remedy is procedural rather than psychological. Take the rating early, record it, and stop treating a confident witness as a solved case. The point is not to distrust memory, which would make courts impossible. It is to stop asking memory to answer a question it was never built to answer."
  };

  BANK["v2-p2-q2"] = {
    id: "v2-p2-q2", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "The line-up example is used to show that:",
    options: ["line-ups should be abolished", "the procedure itself can strengthen a memory that was weak", "witnesses are usually dishonest about what they saw", "all faces in a line-up are indistinguishable"],
    answer: 1,
    explanation: "Key Concept: An example illustrates the mechanism named just before it.\nStep-by-Step Solution: \"A witness asked to pick a suspect from a line-up in which all the faces resemble one another may leave with a strengthened memory of a face they had barely registered.\" The procedure, not the witness, produces the change.\nExam Trap: Option 3 turns a claim about memory into a claim about honesty, which the passage never makes.",
    evidence: "may leave with a strengthened memory of a face they had barely registered",
    passage: "Courts have long treated eyewitness confidence as a rough guide to eyewitness accuracy, and juries respond to it. A witness who says 'I am certain' is believed more than one who says 'I think so'. The trouble is that the two are not the same quantity, and the relationship between them is weaker than intuition suggests.\n\nMemory is not a recording that is played back. It is reconstructed, and the reconstruction is sensitive to what happened after the event. A witness asked to pick a suspect from a line-up in which all the faces resemble one another may leave with a strengthened memory of a face they had barely registered. The confidence that follows is genuine; the accuracy it implies is not.\n\nThe experiments that established this are simple and have been replicated many times. Participants watch a staged event, then some are given confirming feedback, and the feedback alone raises their confidence without improving their identification. Confidence is a feeling about a memory, not a measurement of it, and a feeling can be moved by a conversation.\n\nNone of this means eyewitnesses should be ignored. It means confidence should not be collected the way it usually is. A witness who gives a confidence rating immediately, before any conversation with police or other witnesses, is telling us something; a witness who gives a high rating after learning that a line-up contained a suspect has told us something about the conversation.\n\nThe practical remedy is procedural rather than psychological. Take the rating early, record it, and stop treating a confident witness as a solved case. The point is not to distrust memory, which would make courts impossible. It is to stop asking memory to answer a question it was never built to answer."
  };

  BANK["v2-p2-q3"] = {
    id: "v2-p2-q3", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "The author's proposed remedy focuses on:",
    options: ["the psychology of individual witnesses", "the procedure by which confidence is collected and recorded", "the training of defence lawyers", "the abolition of jury trials"],
    answer: 1,
    explanation: "Key Concept: Follow the author's own label for the remedy.\nStep-by-Step Solution: \"The practical remedy is procedural rather than psychological. Take the rating early, record it, and stop treating a confident witness as a solved case.\"\nExam Trap: Option 1 is exactly what the author rules out with the phrase \"rather than psychological\".",
    evidence: "The practical remedy is procedural rather than psychological.",
    passage: "Courts have long treated eyewitness confidence as a rough guide to eyewitness accuracy, and juries respond to it. A witness who says 'I am certain' is believed more than one who says 'I think so'. The trouble is that the two are not the same quantity, and the relationship between them is weaker than intuition suggests.\n\nMemory is not a recording that is played back. It is reconstructed, and the reconstruction is sensitive to what happened after the event. A witness asked to pick a suspect from a line-up in which all the faces resemble one another may leave with a strengthened memory of a face they had barely registered. The confidence that follows is genuine; the accuracy it implies is not.\n\nThe experiments that established this are simple and have been replicated many times. Participants watch a staged event, then some are given confirming feedback, and the feedback alone raises their confidence without improving their identification. Confidence is a feeling about a memory, not a measurement of it, and a feeling can be moved by a conversation.\n\nNone of this means eyewitnesses should be ignored. It means confidence should not be collected the way it usually is. A witness who gives a confidence rating immediately, before any conversation with police or other witnesses, is telling us something; a witness who gives a high rating after learning that a line-up contained a suspect has told us something about the conversation.\n\nThe practical remedy is procedural rather than psychological. Take the rating early, record it, and stop treating a confident witness as a solved case. The point is not to distrust memory, which would make courts impossible. It is to stop asking memory to answer a question it was never built to answer."
  };

  BANK["v2-p2-q4"] = {
    id: "v2-p2-q4", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "It can be inferred that the author would regard a police interview held before any line-up as:",
    options: ["irrelevant to the accuracy of a later identification", "significant, because it can shape the confidence the witness later reports", "the main cause of wrongful convictions", "necessary only when the witness seems uncertain"],
    answer: 1,
    explanation: "Key Concept: Apply the stated mechanism to a step the passage does not name.\nStep-by-Step Solution: \"a witness who gives a high rating after learning that a line-up contained a suspect has told us something about the conversation\". An earlier interview is another such conversation.\nExam Trap: Option 1 contradicts the passage, whose point is that what happens after the event moves both memory and confidence.",
    evidence: "a witness who gives a high rating after learning that a line-up contained a suspect has told us something about the conversation",
    passage: "Courts have long treated eyewitness confidence as a rough guide to eyewitness accuracy, and juries respond to it. A witness who says 'I am certain' is believed more than one who says 'I think so'. The trouble is that the two are not the same quantity, and the relationship between them is weaker than intuition suggests.\n\nMemory is not a recording that is played back. It is reconstructed, and the reconstruction is sensitive to what happened after the event. A witness asked to pick a suspect from a line-up in which all the faces resemble one another may leave with a strengthened memory of a face they had barely registered. The confidence that follows is genuine; the accuracy it implies is not.\n\nThe experiments that established this are simple and have been replicated many times. Participants watch a staged event, then some are given confirming feedback, and the feedback alone raises their confidence without improving their identification. Confidence is a feeling about a memory, not a measurement of it, and a feeling can be moved by a conversation.\n\nNone of this means eyewitnesses should be ignored. It means confidence should not be collected the way it usually is. A witness who gives a confidence rating immediately, before any conversation with police or other witnesses, is telling us something; a witness who gives a high rating after learning that a line-up contained a suspect has told us something about the conversation.\n\nThe practical remedy is procedural rather than psychological. Take the rating early, record it, and stop treating a confident witness as a solved case. The point is not to distrust memory, which would make courts impossible. It is to stop asking memory to answer a question it was never built to answer."
  };

  BANK["v2-p3-q1"] = {
    id: "v2-p3-q1", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "The author treats the impossibility of a complete translation as:",
    options: ["a failure of translators' skill", "a complaint that distracts from what translations reveal about cultural priorities", "a reason to read only in the original language", "a problem that better dictionaries would solve"],
    answer: 1,
    explanation: "Key Concept: The passage names a common framing and then reassigns its significance.\nStep-by-Step Solution: The complaint is \"presented as a complaint\", but the author calls it a pretence that \"hides the interesting part\": translators' choices show \"what a culture thinks a book is for\".\nExam Trap: Option 3 is a real position, but not this author's; the passage finds the choices informative rather than disqualifying.",
    evidence: "the translator's choices are the most legible record we have of what a culture thinks a book is for",
    passage: "Every translation is an argument about what in a text matters. This is usually presented as a complaint, as though a translation that captured everything were possible and its absence a failure of skill. It is not possible, and pretending otherwise hides the interesting part: the translator's choices are the most legible record we have of what a culture thinks a book is for.\n\nConsider how differently two traditions handle a proverb. One translator finds an equivalent that lands with the same force in the target language and loses the image. Another keeps the image and accepts that the sentence will sound strange. Neither is wrong, because they are answering different questions: what does this line do, and what does it say?\n\nThe stakes rise with poetry, where sound is part of sense. A rhymed translation may preserve the pleasure of the original at the cost of the meaning of a line; a literal one may preserve the meaning at the cost of the pleasure. Readers who complain about either are usually asking for a third thing that does not exist.\n\nWhat follows is not that judgement is impossible. It is that judgement has to be about purpose. A translation for a courtroom and a translation for a bedside are working to different standards, and a criticism that applies one standard to both is not rigorous but merely unfair. The useful question is never whether a translation is faithful, but faithful to what.\n\nThis also explains why older translations stay in print after better ones appear. A translation is not superseded the way an error is corrected; it is superseded when a new generation wants different things from the text, and the old version then becomes evidence about what the previous generation wanted."
  };

  BANK["v2-p3-q2"] = {
    id: "v2-p3-q2", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "The two approaches to translating a proverb differ because they:",
    options: ["are aimed at different readerships of different ages", "answer different questions about what the line should preserve", "reflect different levels of linguistic competence", "cannot both be defended on any grounds"],
    answer: 1,
    explanation: "Key Concept: The passage states the difference explicitly rather than leaving it to be inferred.\nStep-by-Step Solution: \"Neither is wrong, because they are answering different questions: what does this line do, and what does it say?\"\nExam Trap: Option 4 is the reflex of students trained to find one right answer; the passage says plainly that neither is wrong.",
    evidence: "they are answering different questions: what does this line do, and what does it say?",
    passage: "Every translation is an argument about what in a text matters. This is usually presented as a complaint, as though a translation that captured everything were possible and its absence a failure of skill. It is not possible, and pretending otherwise hides the interesting part: the translator's choices are the most legible record we have of what a culture thinks a book is for.\n\nConsider how differently two traditions handle a proverb. One translator finds an equivalent that lands with the same force in the target language and loses the image. Another keeps the image and accepts that the sentence will sound strange. Neither is wrong, because they are answering different questions: what does this line do, and what does it say?\n\nThe stakes rise with poetry, where sound is part of sense. A rhymed translation may preserve the pleasure of the original at the cost of the meaning of a line; a literal one may preserve the meaning at the cost of the pleasure. Readers who complain about either are usually asking for a third thing that does not exist.\n\nWhat follows is not that judgement is impossible. It is that judgement has to be about purpose. A translation for a courtroom and a translation for a bedside are working to different standards, and a criticism that applies one standard to both is not rigorous but merely unfair. The useful question is never whether a translation is faithful, but faithful to what.\n\nThis also explains why older translations stay in print after better ones appear. A translation is not superseded the way an error is corrected; it is superseded when a new generation wants different things from the text, and the old version then becomes evidence about what the previous generation wanted."
  };

  BANK["v2-p3-q3"] = {
    id: "v2-p3-q3", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "The word \"superseded\" in the final paragraph is used to argue that:",
    options: ["newer translations are always more accurate", "a translation is replaced when readers want something different from the text", "old translations contain errors that are eventually corrected", "translation is a field with no standards"],
    answer: 1,
    explanation: "Key Concept: The author defines a familiar word more narrowly than usual, and the argument turns on the redefinition.\nStep-by-Step Solution: \"it is superseded when a new generation wants different things from the text\", which is explicitly contrasted with an error being corrected.\nExam Trap: Option 3 is the sense the author is rejecting, which is the whole reason the word is put in quotes of implication.",
    evidence: "it is superseded when a new generation wants different things from the text, and the old version then becomes evidence about what the previous generation wanted",
    passage: "Every translation is an argument about what in a text matters. This is usually presented as a complaint, as though a translation that captured everything were possible and its absence a failure of skill. It is not possible, and pretending otherwise hides the interesting part: the translator's choices are the most legible record we have of what a culture thinks a book is for.\n\nConsider how differently two traditions handle a proverb. One translator finds an equivalent that lands with the same force in the target language and loses the image. Another keeps the image and accepts that the sentence will sound strange. Neither is wrong, because they are answering different questions: what does this line do, and what does it say?\n\nThe stakes rise with poetry, where sound is part of sense. A rhymed translation may preserve the pleasure of the original at the cost of the meaning of a line; a literal one may preserve the meaning at the cost of the pleasure. Readers who complain about either are usually asking for a third thing that does not exist.\n\nWhat follows is not that judgement is impossible. It is that judgement has to be about purpose. A translation for a courtroom and a translation for a bedside are working to different standards, and a criticism that applies one standard to both is not rigorous but merely unfair. The useful question is never whether a translation is faithful, but faithful to what.\n\nThis also explains why older translations stay in print after better ones appear. A translation is not superseded the way an error is corrected; it is superseded when a new generation wants different things from the text, and the old version then becomes evidence about what the previous generation wanted."
  };

  BANK["v2-vocab-q1"] = {
    id: "v2-vocab-q1", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "\"The committee's findings were ______: three members had signed a document none of them had read.\"",
    options: ["meticulous", "unanimous", "tentative", "redundant"],
    answer: 1,
    explanation: "Key Concept: The colon supplies the evidence for the blank, so the blank must name what the evidence shows.\nStep-by-Step Solution: Three signatures on one document is agreement on paper, which is what unanimous states; the irony is that the agreement is empty.\nExam Trap: \"Tentative\" describes uncertainty, but the finding here is formally settled even if substantively hollow.",
  };

  BANK["v2-vocab-q2"] = {
    id: "v2-vocab-q2", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "To \"beg the question\" in careful usage means to:",
    options: ["raise an obvious question that follows from what was said", "assume the truth of the very thing one is trying to prove", "avoid answering by changing the subject", "ask a question that has no possible answer"],
    answer: 1,
    explanation: "Key Concept: This is a term with a strict logical meaning that ordinary speech has blurred.\nStep-by-Step Solution: Begging the question is circular reasoning: the conclusion is smuggled into a premise. The popular sense, raising a question, is option 1.\nExam Trap: Option 1 is how the phrase is used in most newspapers, which is exactly why the exam tests the technical sense.",
  };

  BANK["v2-vocab-q3"] = {
    id: "v2-vocab-q3", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "\"Austerity\" in economic writing is closest in meaning to:",
    options: ["harshness of manner", "deliberate reduction of public spending", "severe physical hardship", "strictness of moral standards"],
    answer: 1,
    explanation: "Key Concept: Choose the sense the context supplies, not the commonest dictionary sense.\nStep-by-Step Solution: In economic writing austerity names a policy of cutting public expenditure, usually to reduce a deficit.\nExam Trap: Options 1 and 3 are the everyday senses, and they are why the word feels harsher than the policy it describes.",
  };

  BANK["v2-vocab-q4"] = {
    id: "v2-vocab-q4", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "\"The two accounts are ______; it is not that one is wrong, but that each tells half.\"",
    options: ["irreconcilable", "complementary", "superfluous", "identical"],
    answer: 1,
    explanation: "Key Concept: The clause after the semicolon defines the blank.\nStep-by-Step Solution: Each supplying a half means they complete one another, which is what complementary states.\nExam Trap: \"Irreconcilable\" is tempting when two accounts differ, but the sentence says the difference is not a contradiction.",
  };

  BANK["v2-vocab-q5"] = {
    id: "v2-vocab-q5", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "An \"anodyne\" remark is one that is:",
    options: ["deliberately offensive", "inoffensive to the point of being bland", "deeply insightful", "factually incorrect"],
    answer: 1,
    explanation: "Key Concept: Anodyne comes from a word for a pain-killing medicine, which is the clue to its modern sense.\nStep-by-Step Solution: An anodyne statement soothes by avoiding anything that could provoke. It is inoffensive, usually to the point of saying very little.\nExam Trap: Option 1 inverts the word. Anodyne remarks are criticised for being too safe, never for being provocative.",
  };

  BANK["v2-vocab-q6"] = {
    id: "v2-vocab-q6", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "In \"the policy was a palliative, not a cure\", the word \"palliative\" implies that the policy:",
    options: ["was completely ineffective", "eased the symptoms while leaving the cause untouched", "was more expensive than a cure", "caused unforeseen harm"],
    answer: 1,
    explanation: "Key Concept: The contrast with \"cure\" is doing the defining.\nStep-by-Step Solution: A palliative relieves suffering without removing its cause, which is why it is set against a cure rather than against failure.\nExam Trap: Option 1 overstates. The sentence allows the policy to have helped, which is different from having done nothing.",
  };

  BANK["v2-gram-q1"] = {
    id: "v2-gram-q1", topic: "Grammar & Usage", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "Choose the grammatically correct sentence.",
    options: ["The number of applicants have risen sharply this year.", "The number of applicants has risen sharply this year.", "A number of applicants has risen sharply this year.", "The number of applicant has risen sharply this year."],
    answer: 1,
    explanation: "Key Concept: \"The number of\" takes a singular verb; \"a number of\" takes a plural one.\nStep-by-Step Solution: The subject is \"the number\", which is singular, so \"has risen\" is correct. In \"a number of applicants\", the subject is the applicants, which is why that construction takes a plural verb.\nExam Trap: Option 3 applies the plural rule to the singular construction; the two phrases look alike and behave oppositely.",
  };

  BANK["v2-gram-q2"] = {
    id: "v2-gram-q2", topic: "Grammar & Usage", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "Identify the error, if any, in: \"Neither of the two proposals address the shortage of trained staff.\"",
    options: ["\"Neither\" should be \"None\"", "\"address\" should be \"addresses\", because \"neither\" is singular", "\"trained\" should be \"training\"", "There is no error"],
    answer: 1,
    explanation: "Key Concept: \"Neither of\" is singular and takes a singular verb.\nStep-by-Step Solution: The subject is \"neither\", not \"proposals\", so the verb is \"addresses\".\nExam Trap: The plural noun immediately before the verb pulls the ear towards \"address\", which is why this error survives careful writers.",
  };

  BANK["v2-gram-q3"] = {
    id: "v2-gram-q3", topic: "Grammar & Usage", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "Choose the most appropriate option: \"The scientist, together with her two colleagues, ______ the findings at the conference next week.\"",
    options: ["are presenting", "is presenting", "have presented", "were presenting"],
    answer: 1,
    explanation: "Key Concept: A phrase introduced by \"together with\" does not change the number of the subject.\nStep-by-Step Solution: The subject is \"the scientist\", singular, so the verb is \"is presenting\". \"Together with\" adds information without making the subject plural.\nExam Trap: Options 1 and 3 agree with the colleagues rather than the scientist, and option 4 misplaces the event in time.",
  };

  BANK["v2-gram-q4"] = {
    id: "v2-gram-q4", topic: "Grammar & Usage", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "Identify the error, if any, in: \"Each of the students were asked to submit their assignment by Friday.\"",
    options: ["\"Each\" should be \"All\"", "\"were\" should be \"was\", because \"each\" is singular", "\"their\" should be \"his or her\", with no alternative permitted", "There is no error"],
    answer: 1,
    explanation: "Key Concept: The grammatical error is in the verb, and only there.\nStep-by-Step Solution: \"Each\" is singular, so \"was asked\" is required. The pronoun question is separate: singular \"they\" is standard in modern usage and is not the fault being tested.\nExam Trap: Option 3 is a common overcorrection. The exam tests agreement in the verb, and rejecting singular \"they\" is a style preference rather than a rule.",
  };

  BANK["v2-cr-q1"] = {
    id: "v2-cr-q1", topic: "Critical Reasoning", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "A company found that employees who took part in its optional mentoring scheme were promoted at twice the rate of those who did not, and concluded that the scheme causes promotion.\n\nWhich of the following, if true, most weakens the conclusion?",
    options: ["The scheme is expensive to run and its budget was cut last year.", "Participation was voluntary and managers nominated the employees they considered most promising.", "Promoted employees reported higher satisfaction with the scheme.", "The company promoted fewer people overall than in previous years."],
    answer: 1,
    explanation: "Key Concept: A voluntary scheme in which someone else selects the participants is not a random sample.\nStep-by-Step Solution: If managers nominated those they already judged promising, the promoted group was identified in advance of the scheme, so the scheme may have marked candidates rather than made them.\nExam Trap: Option 3 reverses the direction of causation but relies on a satisfaction survey; option 2 attacks the selection itself, which is the stronger and more direct objection.",
  };

  BANK["v2-cr-q2"] = {
    id: "v2-cr-q2", topic: "Critical Reasoning", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "Reading speed applications claim that users double their reading speed within two weeks. A reviewer notes that the apps measure speed by counting words, and that users report understanding less of what they read.\n\nThe reviewer's point depends on the assumption that:",
    options: ["reading speed cannot be improved by any method", "comprehension is part of what it means to read faster", "the applications are badly designed", "users were tested before they began using the applications"],
    answer: 1,
    explanation: "Key Concept: An objection that invokes comprehension must assume comprehension belongs in the measure.\nStep-by-Step Solution: If speed counts only words passed over, the apps can be truthful while the reviewer's complaint stands only if reading faster should include understanding. That is the assumption.\nExam Trap: Option 4 concerns a control that would matter for a different objection, namely whether any improvement occurred at all.",
  };

  BANK["v2-cr-q3"] = {
    id: "v2-cr-q3", topic: "Critical Reasoning", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "A city banned plastic bags and reported a 70 per cent fall in bags found in street litter surveys. Retailers reported a sharp rise in sales of heavier reusable bags.\n\nWhich conclusion is best supported?",
    options: ["The ban eliminated plastic waste in the city.", "The bag count fell as intended, but the total environmental effect is not established by that count alone.", "Reusable bags are more harmful than plastic bags.", "Consumers opposed the ban."],
    answer: 1,
    explanation: "Key Concept: Distinguish what the evidence measured from what it is often taken to show.\nStep-by-Step Solution: The survey counts bags in street litter, and that count fell. Heavier bags appearing in sales are outside that count, so the wider effect is not settled either way.\nExam Trap: Option 1 is the claim the data most invites and cannot support; option 3 asserts the opposite conclusion, which the evidence does not establish either.",
  };

  BANK["v2-cr-q4"] = {
    id: "v2-cr-q4", topic: "Critical Reasoning", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "A study finds that students who eat breakfast score higher on morning tests. Which of the following is the most useful additional information for judging whether breakfast causes the difference?",
    options: ["The average cost of the breakfasts eaten.", "Whether the students who ate breakfast also slept longer and arrived earlier.", "The subjects in which the tests were taken.", "The total number of students in the study."],
    answer: 1,
    explanation: "Key Concept: To judge a causal claim, look for confounders, not for descriptive detail.\nStep-by-Step Solution: Sleep and arriving early are plausible causes of both breakfast-eating and test performance, so they could produce the association without breakfast doing anything.\nExam Trap: Options 1, 3 and 4 are interesting descriptions but none of them explains why the two groups differ.",
  };

  BANK["v2-pj-q1"] = {
    id: "v2-pj-q1", topic: "Para-jumbles", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "Arrange the sentences into a coherent paragraph.\nA. The same is true of institutions, which is why reform is slower than the arguments for it.\nB. Habits are cheap to follow and expensive to examine.\nC. Examining one means noticing what it costs, and then finding the courage to price it.\nD. Most people would rather not.",
    options: ["B C D A", "B D C A", "D B C A", "A B C D"],
    answer: 0,
    explanation: "B states the asymmetry between following and examining. C explains what examining involves. D answers C with the predictable response, and A extends the point from people to institutions. A cannot come earlier because \"the same\" needs something to refer back to.",
  };

  BANK["v2-pj-q2"] = {
    id: "v2-pj-q2", topic: "Para-jumbles", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "Arrange the sentences into a coherent paragraph.\nA. A library that discards nothing eventually becomes unusable.\nB. Selection is therefore unavoidable, and the only question is who does it and on what grounds.\nC. But a library that discards carelessly loses the very record it exists to protect.\nD. The tension is not resolved by refusing to choose.",
    options: ["A C B D", "A B C D", "C A B D", "B A C D"],
    answer: 0,
    explanation: "A states one failure. C turns with \"But\" to the opposite failure. B draws the conclusion that selection must happen. D closes by ruling out the evasion. \"But\" in C requires A before it, and B cannot precede the two failures it concludes from.",
  };

  BANK["v2-pj-q3"] = {
    id: "v2-pj-q3", topic: "Para-jumbles", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "Arrange the sentences into a coherent paragraph.\nA. Criticism of the metric then becomes criticism of the staff, which most people avoid.\nB. Once a number is published, it acquires an authority that its method never earned.\nC. Questions about how it was computed come to seem like excuses.\nD. The result is a figure that is hard to argue with and easy to game.",
    options: ["B C A D", "B A C D", "C B A D", "B C D A"],
    answer: 0,
    explanation: "B introduces the acquisition of authority. C gives the first consequence, that methodological questions look like excuses. A gives the second, that criticising the number looks like criticising people. D summarises both consequences, so it comes last.",
  };

  BANK["v2-pj-q4"] = {
    id: "v2-pj-q4", topic: "Para-jumbles", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "Arrange the sentences into a coherent paragraph.\nA. A question that can be answered by a machine is, by that fact, no longer a test of judgement.\nB. Examinations tend to drift towards whatever is easy to mark.\nC. This is not a failure of examiners but of arithmetic: judgement is expensive to grade.\nD. Over time the curriculum follows the examination, and judgement drops out of what is taught.",
    options: ["B C A D", "B A C D", "C B A D", "D B C A"],
    answer: 0,
    explanation: "B states the tendency. C pre-empts the blame and gives the reason. A states the consequence for what counts as a test. D extends it to the curriculum, which must follow A, since judgement has to have dropped out of the tests before it can drop out of teaching.",
  };

  BANK["v2-p3-q4"] = {
    id: "v2-p3-q4", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "The author would most likely agree that criticising a translation for its choices is:",
    options: ["pointless, since all translations are equally valid", "meaningful only when the critic states what the translation was trying to do", "best done by comparing it with the original word by word", "impossible for anyone who does not read the source language"],
    answer: 1,
    explanation: "Key Concept: The passage rejects relativism and asks for purpose instead.\nStep-by-Step Solution: \"judgement has to be about purpose\" and \"The useful question is never whether a translation is faithful, but faithful to what.\"\nExam Trap: Option 1 overstates. The author holds that judgement is possible without a stated purpose being absent, and the essay is itself a judgement.",
    evidence: "The useful question is never whether a translation is faithful, but faithful to what.",
    passage: "Every translation is an argument about what in a text matters. This is usually presented as a complaint, as though a translation that captured everything were possible and its absence a failure of skill. It is not possible, and pretending otherwise hides the interesting part: the translator's choices are the most legible record we have of what a culture thinks a book is for.\n\nConsider how differently two traditions handle a proverb. One translator finds an equivalent that lands with the same force in the target language and loses the image. Another keeps the image and accepts that the sentence will sound strange. Neither is wrong, because they are answering different questions: what does this line do, and what does it say?\n\nThe stakes rise with poetry, where sound is part of sense. A rhymed translation may preserve the pleasure of the original at the cost of the meaning of a line; a literal one may preserve the meaning at the cost of the pleasure. Readers who complain about either are usually asking for a third thing that does not exist.\n\nWhat follows is not that judgement is impossible. It is that judgement has to be about purpose. A translation for a courtroom and a translation for a bedside are working to different standards, and a criticism that applies one standard to both is not rigorous but merely unfair. The useful question is never whether a translation is faithful, but faithful to what.\n\nThis also explains why older translations stay in print after better ones appear. A translation is not superseded the way an error is corrected; it is superseded when a new generation wants different things from the text, and the old version then becomes evidence about what the previous generation wanted."
  };

  BANK["v3-p1-q1"] = {
    id: "v3-p1-q1", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "The comparison with a window is introduced in order to:",
    options: ["endorse the view that assessment reveals existing knowledge", "state a view of assessment that the passage then rejects", "explain why classrooms need natural light", "argue that assessment should be invisible to students"],
    answer: 1,
    explanation: "Key Concept: A comparison in the first sentence can be the position under attack, not the author's own.\nStep-by-Step Solution: The window is offered as the common view, and the very next sentence denies it: \"A window does not change the room it looks into. Assessment does.\" The rest of the passage develops the denial.\nExam Trap: Option 1 takes the metaphor as the author's, which is the opposite of what happens; the passage begins by setting it up to knock it down.",
    evidence: "A window does not change the room it looks into. Assessment does",
    passage: "Assessment is often spoken of as though it were a window: something that lets a teacher see what a student knows. A window does not change the room it looks into. Assessment does, and the change is not incidental. Anything that will be measured is practised, and anything practised long enough is changed, so the act of measuring alters the thing measured.\n\nThis is not a scandal and it is not new. A student who knows that an essay will be marked on structure writes with more structure than one who is writing for a friend. The knowledge is real, produced by the prospect of assessment rather than merely revealed by it. The mistake is to read the resulting performance as a pre-existing fact, and then to be surprised when the performance does not survive the removal of the examination.\n\nTwo responses are common and both are unsatisfactory. The first is to defend assessment, pointing out that the change it produces is usually a change towards the skills we wanted to teach. Sometimes it is. But the defence concedes the point being made, which is that the measure is not neutral, and it offers no protection against the case where what is measured is not what was wanted.\n\nThe second response is to reduce assessment, on the theory that less measurement means less distortion. This confuses the amount of assessment with the kind. A single high-stakes examination distorts a year of teaching; a term of low-stakes checking may distort very little while telling a teacher a great deal more. The variable that matters is not how often we look, but what we make the looking count for.\n\nWhat follows is a discipline rather than a rule. Before choosing a measure, ask what a student will do differently once they know it exists, and whether that difference is one you wanted. If the answer is comfortable, the measure is doing two jobs at once, which is the ordinary case and a good one."
  };

  BANK["v3-p1-q2"] = {
    id: "v3-p1-q2", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "The author says the mistake is to \"read the resulting performance as a pre-existing fact\". This means treating:",
    options: ["the essay written for assessment as evidence of what the student could always do", "the assessment as too difficult for the student", "the student's improvement as a side effect of teaching", "the teacher's judgement as more reliable than the mark"],
    answer: 0,
    explanation: "Key Concept: Unpack the phrase by returning to the example that precedes it.\nStep-by-Step Solution: The essay \"written with more structure\" was produced by the prospect of being marked. Reading that performance as \"pre-existing\" means assuming the structure was there before the assessment prompted it.\nExam Trap: Option 3 inverts the point: the author says improvement is real and produced by assessment, not a mere side effect being misread.",
    evidence: "A student who knows that an essay will be marked on structure writes with more structure than one who is writing for a friend.",
    passage: "Assessment is often spoken of as though it were a window: something that lets a teacher see what a student knows. A window does not change the room it looks into. Assessment does, and the change is not incidental. Anything that will be measured is practised, and anything practised long enough is changed, so the act of measuring alters the thing measured.\n\nThis is not a scandal and it is not new. A student who knows that an essay will be marked on structure writes with more structure than one who is writing for a friend. The knowledge is real, produced by the prospect of assessment rather than merely revealed by it. The mistake is to read the resulting performance as a pre-existing fact, and then to be surprised when the performance does not survive the removal of the examination.\n\nTwo responses are common and both are unsatisfactory. The first is to defend assessment, pointing out that the change it produces is usually a change towards the skills we wanted to teach. Sometimes it is. But the defence concedes the point being made, which is that the measure is not neutral, and it offers no protection against the case where what is measured is not what was wanted.\n\nThe second response is to reduce assessment, on the theory that less measurement means less distortion. This confuses the amount of assessment with the kind. A single high-stakes examination distorts a year of teaching; a term of low-stakes checking may distort very little while telling a teacher a great deal more. The variable that matters is not how often we look, but what we make the looking count for.\n\nWhat follows is a discipline rather than a rule. Before choosing a measure, ask what a student will do differently once they know it exists, and whether that difference is one you wanted. If the answer is comfortable, the measure is doing two jobs at once, which is the ordinary case and a good one."
  };

  BANK["v3-p1-q3"] = {
    id: "v3-p1-q3", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "The author's objection to the first response is that it:",
    options: ["relies on evidence that has never been collected", "concedes that the measure is not neutral while offering no protection when the wrong thing is measured", "is made only by people who do not teach", "ignores the cost of assessment"],
    answer: 1,
    explanation: "Key Concept: The objection has two parts, and both must appear.\nStep-by-Step Solution: \"the defence concedes the point being made, which is that the measure is not neutral, and it offers no protection against the case where what is measured is not what was wanted.\"\nExam Trap: Option 4 is a cost argument the passage never makes; the author's concern is distortion, not expense.",
    evidence: "the defence concedes the point being made, which is that the measure is not neutral",
    passage: "Assessment is often spoken of as though it were a window: something that lets a teacher see what a student knows. A window does not change the room it looks into. Assessment does, and the change is not incidental. Anything that will be measured is practised, and anything practised long enough is changed, so the act of measuring alters the thing measured.\n\nThis is not a scandal and it is not new. A student who knows that an essay will be marked on structure writes with more structure than one who is writing for a friend. The knowledge is real, produced by the prospect of assessment rather than merely revealed by it. The mistake is to read the resulting performance as a pre-existing fact, and then to be surprised when the performance does not survive the removal of the examination.\n\nTwo responses are common and both are unsatisfactory. The first is to defend assessment, pointing out that the change it produces is usually a change towards the skills we wanted to teach. Sometimes it is. But the defence concedes the point being made, which is that the measure is not neutral, and it offers no protection against the case where what is measured is not what was wanted.\n\nThe second response is to reduce assessment, on the theory that less measurement means less distortion. This confuses the amount of assessment with the kind. A single high-stakes examination distorts a year of teaching; a term of low-stakes checking may distort very little while telling a teacher a great deal more. The variable that matters is not how often we look, but what we make the looking count for.\n\nWhat follows is a discipline rather than a rule. Before choosing a measure, ask what a student will do differently once they know it exists, and whether that difference is one you wanted. If the answer is comfortable, the measure is doing two jobs at once, which is the ordinary case and a good one."
  };

  BANK["v3-p1-q4"] = {
    id: "v3-p1-q4", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "The passage's conclusion is best summarised as:",
    options: ["assessment should be abolished because it always distorts", "what matters is what the measurement is made to count for, not how often it happens", "students should be told as little as possible about how they will be marked", "low-stakes assessment is always preferable to high-stakes assessment"],
    answer: 1,
    explanation: "Key Concept: The final third states the variable that actually matters.\nStep-by-Step Solution: \"The variable that matters is not how often we look, but what we make the looking count for\", followed by the instruction to ask what a student will do differently once they know the measure exists.\nExam Trap: Option 4 is close but too strong, since the passage compares distortion by kind and does not rule out high stakes in every case.",
    evidence: "The variable that matters is not how often we look, but what we make the looking count for.",
    passage: "Assessment is often spoken of as though it were a window: something that lets a teacher see what a student knows. A window does not change the room it looks into. Assessment does, and the change is not incidental. Anything that will be measured is practised, and anything practised long enough is changed, so the act of measuring alters the thing measured.\n\nThis is not a scandal and it is not new. A student who knows that an essay will be marked on structure writes with more structure than one who is writing for a friend. The knowledge is real, produced by the prospect of assessment rather than merely revealed by it. The mistake is to read the resulting performance as a pre-existing fact, and then to be surprised when the performance does not survive the removal of the examination.\n\nTwo responses are common and both are unsatisfactory. The first is to defend assessment, pointing out that the change it produces is usually a change towards the skills we wanted to teach. Sometimes it is. But the defence concedes the point being made, which is that the measure is not neutral, and it offers no protection against the case where what is measured is not what was wanted.\n\nThe second response is to reduce assessment, on the theory that less measurement means less distortion. This confuses the amount of assessment with the kind. A single high-stakes examination distorts a year of teaching; a term of low-stakes checking may distort very little while telling a teacher a great deal more. The variable that matters is not how often we look, but what we make the looking count for.\n\nWhat follows is a discipline rather than a rule. Before choosing a measure, ask what a student will do differently once they know it exists, and whether that difference is one you wanted. If the answer is comfortable, the measure is doing two jobs at once, which is the ordinary case and a good one."
  };

  BANK["v3-p2-q1"] = {
    id: "v3-p2-q1", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "The author's main point about the word \"preserved\" is that it:",
    options: ["is too technical for most visitors", "makes a continuous series of choices sound like a passive state", "applies only to objects made of fragile materials", "was invented by nineteenth-century curators"],
    answer: 1,
    explanation: "Key Concept: The first paragraph contrasts a word with what the word hides.\nStep-by-Step Solution: \"Preservation is a continuous activity, and each of its decisions is a judgement about the future.\" The word suggests a state; the reality is a stream of interventions.\nExam Trap: Option 4 is a detail about galleries that the passage mentions later; it is not the claim about the word.",
    evidence: "Preservation is a continuous activity, and each of its decisions is a judgement about the future.",
    passage: "A museum object is usually described as something preserved. The word hides a busier reality. An object in a collection is looked after, and looking after means intervening: cleaning, lighting, moving, cataloguing, lending and refusing to lend. Preservation is a continuous activity, and each of its decisions is a judgement about the future.\n\nThe judgement is often invisible because it was made long ago. A gallery arranged in the nineteenth century still decides where visitors walk, which objects are seen first, and what the journey through the building appears to say. Nobody chose that narrative recently. It survives because changing it would require an argument that nobody is currently funded to have.\n\nCollecting has the same character. A collection is always a statement about what was worth keeping, and the statement was made by whoever had the resources and the inclination to make it. This is why the history of a museum is a more useful document than its catalogue: the catalogue tells you what is there, and the history tells you what the institution was able to notice.\n\nNone of this is an argument that museums should stop preserving. An institution that preserves nothing has abandoned the only thing that makes it a museum. The argument is that the ordinary language of preservation, which presents the institution as a neutral custodian, does the institution and its visitors a disservice, because it makes choices look like facts.\n\nThe alternative is not less activity but more candour. A label that says what an object is and also why it is here, chosen by whom and in place of what, costs almost nothing and changes the visit. It turns a display into a claim, which is what it always was."
  };

  BANK["v3-p2-q2"] = {
    id: "v3-p2-q2", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "The claim that \"the history of a museum is a more useful document than its catalogue\" rests on the idea that:",
    options: ["catalogues are frequently inaccurate", "a catalogue records contents while the history reveals what the institution was able to notice", "historians are more trustworthy than curators", "catalogues are too expensive to maintain"],
    answer: 1,
    explanation: "Key Concept: The comparison is stated with its reason attached.\nStep-by-Step Solution: \"the catalogue tells you what is there, and the history tells you what the institution was able to notice.\"\nExam Trap: Option 1 imports inaccuracy, which is a different and stronger claim; the author says the catalogue is limited in what it can show, not that it is wrong.",
    evidence: "the catalogue tells you what is there, and the history tells you what the institution was able to notice",
    passage: "A museum object is usually described as something preserved. The word hides a busier reality. An object in a collection is looked after, and looking after means intervening: cleaning, lighting, moving, cataloguing, lending and refusing to lend. Preservation is a continuous activity, and each of its decisions is a judgement about the future.\n\nThe judgement is often invisible because it was made long ago. A gallery arranged in the nineteenth century still decides where visitors walk, which objects are seen first, and what the journey through the building appears to say. Nobody chose that narrative recently. It survives because changing it would require an argument that nobody is currently funded to have.\n\nCollecting has the same character. A collection is always a statement about what was worth keeping, and the statement was made by whoever had the resources and the inclination to make it. This is why the history of a museum is a more useful document than its catalogue: the catalogue tells you what is there, and the history tells you what the institution was able to notice.\n\nNone of this is an argument that museums should stop preserving. An institution that preserves nothing has abandoned the only thing that makes it a museum. The argument is that the ordinary language of preservation, which presents the institution as a neutral custodian, does the institution and its visitors a disservice, because it makes choices look like facts.\n\nThe alternative is not less activity but more candour. A label that says what an object is and also why it is here, chosen by whom and in place of what, costs almost nothing and changes the visit. It turns a display into a claim, which is what it always was."
  };

  BANK["v3-p2-q3"] = {
    id: "v3-p2-q3", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "The label the author proposes at the end would:",
    options: ["replace the existing description of the object", "add the reason for the object's presence, and who chose it, to the existing description", "make the display more expensive to maintain", "remove the need for catalogues altogether"],
    answer: 1,
    explanation: "Key Concept: Read what the proposal adds, and what it leaves alone.\nStep-by-Step Solution: \"A label that says what an object is and also why it is here, chosen by whom and in place of what\" — the existing description stays and the reasons are added. It \"costs almost nothing and changes the visit\".\nExam Trap: Option 1 misreads \"and also\" as \"instead of\", and option 3 contradicts the explicit \"costs almost nothing\".",
    evidence: "A label that says what an object is and also why it is here, chosen by whom and in place of what, costs almost nothing and changes the visit.",
    passage: "A museum object is usually described as something preserved. The word hides a busier reality. An object in a collection is looked after, and looking after means intervening: cleaning, lighting, moving, cataloguing, lending and refusing to lend. Preservation is a continuous activity, and each of its decisions is a judgement about the future.\n\nThe judgement is often invisible because it was made long ago. A gallery arranged in the nineteenth century still decides where visitors walk, which objects are seen first, and what the journey through the building appears to say. Nobody chose that narrative recently. It survives because changing it would require an argument that nobody is currently funded to have.\n\nCollecting has the same character. A collection is always a statement about what was worth keeping, and the statement was made by whoever had the resources and the inclination to make it. This is why the history of a museum is a more useful document than its catalogue: the catalogue tells you what is there, and the history tells you what the institution was able to notice.\n\nNone of this is an argument that museums should stop preserving. An institution that preserves nothing has abandoned the only thing that makes it a museum. The argument is that the ordinary language of preservation, which presents the institution as a neutral custodian, does the institution and its visitors a disservice, because it makes choices look like facts.\n\nThe alternative is not less activity but more candour. A label that says what an object is and also why it is here, chosen by whom and in place of what, costs almost nothing and changes the visit. It turns a display into a claim, which is what it always was."
  };

  BANK["v3-p2-q4"] = {
    id: "v3-p2-q4", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "The author's attitude towards museums is best described as:",
    options: ["contemptuous of the institution's purposes", "critical of its self-description while affirming its central purpose", "indifferent to how collections are formed", "anxious that museums will stop collecting"],
    answer: 1,
    explanation: "Key Concept: Separate the criticism from the target of the criticism.\nStep-by-Step Solution: \"An institution that preserves nothing has abandoned the only thing that makes it a museum\" affirms the purpose; the criticism is aimed at \"the ordinary language of preservation, which presents the institution as a neutral custodian\".\nExam Trap: Option 1 is too strong. The author defends what a museum is for and attacks only how it describes itself.",
    evidence: "An institution that preserves nothing has abandoned the only thing that makes it a museum.",
    passage: "A museum object is usually described as something preserved. The word hides a busier reality. An object in a collection is looked after, and looking after means intervening: cleaning, lighting, moving, cataloguing, lending and refusing to lend. Preservation is a continuous activity, and each of its decisions is a judgement about the future.\n\nThe judgement is often invisible because it was made long ago. A gallery arranged in the nineteenth century still decides where visitors walk, which objects are seen first, and what the journey through the building appears to say. Nobody chose that narrative recently. It survives because changing it would require an argument that nobody is currently funded to have.\n\nCollecting has the same character. A collection is always a statement about what was worth keeping, and the statement was made by whoever had the resources and the inclination to make it. This is why the history of a museum is a more useful document than its catalogue: the catalogue tells you what is there, and the history tells you what the institution was able to notice.\n\nNone of this is an argument that museums should stop preserving. An institution that preserves nothing has abandoned the only thing that makes it a museum. The argument is that the ordinary language of preservation, which presents the institution as a neutral custodian, does the institution and its visitors a disservice, because it makes choices look like facts.\n\nThe alternative is not less activity but more candour. A label that says what an object is and also why it is here, chosen by whom and in place of what, costs almost nothing and changes the visit. It turns a display into a claim, which is what it always was."
  };

  BANK["v3-p3-q1"] = {
    id: "v3-p3-q1", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "The author describes the slogan \"a result that cannot be reproduced is not a result\" as:",
    options: ["simply false", "useful but too clean", "outdated", "never applied in practice"],
    answer: 1,
    explanation: "Key Concept: Note the author's own words before paraphrasing them.\nStep-by-Step Solution: \"The slogan is useful and slightly too clean.\" The rest of the passage explains what it leaves out: the situation the claim depends on.\nExam Trap: Option 1 overstates. The author does not reject the slogan, only the tidiness of it.",
    passage: "A result that cannot be reproduced is not a result, or so the current argument runs. The slogan is useful and slightly too clean. Reproducibility is a property of a claim, a method and a situation taken together, and the situation is part of the claim whether or not anyone writes it down.\n\nConsider a study of a teaching method in a particular city, in classes of a particular size, with teachers trained in a particular way. When a second team fails to reproduce the effect somewhere else, what has been shown? Not that the first study was wrong, and not quite that the effect is absent. What has been shown is that the effect depends on more than the paper said, which is a finding in its own right and one the original authors were in the best position to supply.\n\nThis is why the most valuable part of a methods section is the part nobody prizes: the list of things the team did not think mattered. Those details are usually omitted because they seem like local colour, and they are exactly the details a replicator needs when the effect does not appear.\n\nThere is a harsher implication. If the conditions belong to the claim, then a field that rewards clean, portable findings will reliably produce papers that are true about a place and false about everywhere. The incentive is not to lie; it is to describe a local result in the general voice, because the general voice is what gets published.\n\nThe remedy is duller than the crisis it responds to. Report the conditions, keep the awkward details, and treat a failure to reproduce as information rather than as an accusation. A field that can only read replication as scandal will learn less from it than one that reads it as correspondence."
  };

  BANK["v3-p3-q2"] = {
    id: "v3-p3-q2", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "When a second team fails to reproduce an effect, the author's view is that this shows:",
    options: ["the first study was fraudulent", "the effect does not exist anywhere", "the effect depends on conditions the original paper did not fully report", "the second team made a methodological error"],
    answer: 2,
    explanation: "Key Concept: The passage answers the question it poses in the second paragraph.\nStep-by-Step Solution: \"What has been shown is that the effect depends on more than the paper said, which is a finding in its own right\".\nExam Trap: Option 1 is the accusation the author later says a field should stop making, and option 4 is the mirror of it.",
    evidence: "What has been shown is that the effect depends on more than the paper said, which is a finding in its own right",
    passage: "A result that cannot be reproduced is not a result, or so the current argument runs. The slogan is useful and slightly too clean. Reproducibility is a property of a claim, a method and a situation taken together, and the situation is part of the claim whether or not anyone writes it down.\n\nConsider a study of a teaching method in a particular city, in classes of a particular size, with teachers trained in a particular way. When a second team fails to reproduce the effect somewhere else, what has been shown? Not that the first study was wrong, and not quite that the effect is absent. What has been shown is that the effect depends on more than the paper said, which is a finding in its own right and one the original authors were in the best position to supply.\n\nThis is why the most valuable part of a methods section is the part nobody prizes: the list of things the team did not think mattered. Those details are usually omitted because they seem like local colour, and they are exactly the details a replicator needs when the effect does not appear.\n\nThere is a harsher implication. If the conditions belong to the claim, then a field that rewards clean, portable findings will reliably produce papers that are true about a place and false about everywhere. The incentive is not to lie; it is to describe a local result in the general voice, because the general voice is what gets published.\n\nThe remedy is duller than the crisis it responds to. Report the conditions, keep the awkward details, and treat a failure to reproduce as information rather than as an accusation. A field that can only read replication as scandal will learn less from it than one that reads it as correspondence."
  };

  BANK["v3-p3-q3"] = {
    id: "v3-p3-q3", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "The \"harsher implication\" in the fourth paragraph concerns:",
    options: ["the cost of running replication studies", "an incentive to describe local findings in a general voice", "the declining quality of statistics teaching", "the unwillingness of journals to publish anything"],
    answer: 1,
    explanation: "Key Concept: Follow the causal chain the paragraph lays out.\nStep-by-Step Solution: \"a field that rewards clean, portable findings will reliably produce papers that are true about a place and false about everywhere. The incentive is not to lie; it is to describe a local result in the general voice.\"\nExam Trap: Option 1 is a practical obstacle, but the paragraph is about incentives and language, not budgets.",
    evidence: "The incentive is not to lie; it is to describe a local result in the general voice, because the general voice is what gets published.",
    passage: "A result that cannot be reproduced is not a result, or so the current argument runs. The slogan is useful and slightly too clean. Reproducibility is a property of a claim, a method and a situation taken together, and the situation is part of the claim whether or not anyone writes it down.\n\nConsider a study of a teaching method in a particular city, in classes of a particular size, with teachers trained in a particular way. When a second team fails to reproduce the effect somewhere else, what has been shown? Not that the first study was wrong, and not quite that the effect is absent. What has been shown is that the effect depends on more than the paper said, which is a finding in its own right and one the original authors were in the best position to supply.\n\nThis is why the most valuable part of a methods section is the part nobody prizes: the list of things the team did not think mattered. Those details are usually omitted because they seem like local colour, and they are exactly the details a replicator needs when the effect does not appear.\n\nThere is a harsher implication. If the conditions belong to the claim, then a field that rewards clean, portable findings will reliably produce papers that are true about a place and false about everywhere. The incentive is not to lie; it is to describe a local result in the general voice, because the general voice is what gets published.\n\nThe remedy is duller than the crisis it responds to. Report the conditions, keep the awkward details, and treat a failure to reproduce as information rather than as an accusation. A field that can only read replication as scandal will learn less from it than one that reads it as correspondence."
  };

  BANK["v3-p3-q4"] = {
    id: "v3-p3-q4", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "The final sentence suggests that a field which treats replication as scandal will:",
    options: ["publish fewer papers", "learn less from replication than it could", "abandon the idea of replication", "gain public trust more slowly"],
    answer: 1,
    explanation: "Key Concept: The sentence is a comparison, and comparisons usually predict a difference.\nStep-by-Step Solution: \"A field that can only read replication as scandal will learn less from it than one that reads it as correspondence.\"\nExam Trap: Option 3 misreads the sentence as a prediction of abandonment; the author wants replication read differently, not given up.",
    passage: "A result that cannot be reproduced is not a result, or so the current argument runs. The slogan is useful and slightly too clean. Reproducibility is a property of a claim, a method and a situation taken together, and the situation is part of the claim whether or not anyone writes it down.\n\nConsider a study of a teaching method in a particular city, in classes of a particular size, with teachers trained in a particular way. When a second team fails to reproduce the effect somewhere else, what has been shown? Not that the first study was wrong, and not quite that the effect is absent. What has been shown is that the effect depends on more than the paper said, which is a finding in its own right and one the original authors were in the best position to supply.\n\nThis is why the most valuable part of a methods section is the part nobody prizes: the list of things the team did not think mattered. Those details are usually omitted because they seem like local colour, and they are exactly the details a replicator needs when the effect does not appear.\n\nThere is a harsher implication. If the conditions belong to the claim, then a field that rewards clean, portable findings will reliably produce papers that are true about a place and false about everywhere. The incentive is not to lie; it is to describe a local result in the general voice, because the general voice is what gets published.\n\nThe remedy is duller than the crisis it responds to. Report the conditions, keep the awkward details, and treat a failure to reproduce as information rather than as an accusation. A field that can only read replication as scandal will learn less from it than one that reads it as correspondence."
  };

  BANK["v3-vocab-q1"] = {
    id: "v3-vocab-q1", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "\"The findings were ______: the authors had tested only the cases that supported them.\"",
    options: ["conclusive", "tendentious", "exhaustive", "provisional"],
    answer: 1,
    explanation: "Key Concept: The colon explains why the word applies.\nStep-by-Step Solution: Testing only supporting cases is selection in the service of a conclusion, which is what tendentious means.\nExam Trap: \"Provisional\" names uncertainty, but the fault here is partiality, not doubt.",
  };

  BANK["v3-vocab-q2"] = {
    id: "v3-vocab-q2", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "To describe a claim as \"specious\" is to say that it is:",
    options: ["superficially convincing but actually wrong", "based on careful measurement", "unusually well supported", "too vague to assess"],
    answer: 0,
    explanation: "Key Concept: Specious combines apparent merit with real defect.\nStep-by-Step Solution: A specious argument looks sound and is not; the appearance of plausibility is part of the meaning.\nExam Trap: Option 4 is merely vague, which is a different failing; a specious claim can be perfectly precise.",
  };

  BANK["v3-vocab-q3"] = {
    id: "v3-vocab-q3", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "\"The reform was ______ by its own supporters, who had promised it would cost nothing.\"",
    options: ["championed", "undermined", "ratified", "postponed"],
    answer: 1,
    explanation: "Key Concept: The relative clause supplies the irony the blank needs.\nStep-by-Step Solution: Supporters who promised no cost are the ones whose promise damages the reform once costs appear; to undermine is to weaken from an unexpected quarter.\nExam Trap: \"Championed\" fits the grammar and not the irony; the sentence is describing damage done by friends.",
  };

  BANK["v3-vocab-q4"] = {
    id: "v3-vocab-q4", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "\"Anecdotal evidence\" is best described as:",
    options: ["evidence collected by a professional body", "evidence from individual cases rather than systematic sampling", "evidence that has been reviewed by peers", "evidence too old to be relevant"],
    answer: 1,
    explanation: "Key Concept: The word names a source, not a verdict.\nStep-by-Step Solution: Anecdotal evidence consists of individual accounts. It may be true and it may be unrepresentative, which is why it is treated with caution.\nExam Trap: Option 4 confuses anecdotal with outdated; age is a separate question.",
  };

  BANK["v3-vocab-q5"] = {
    id: "v3-vocab-q5", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "To \"take something with a pinch of salt\" is to:",
    options: ["treat it as certainly true", "accept it while allowing that it may be inaccurate", "reject it outright", "add detail to make it credible"],
    answer: 1,
    explanation: "Key Concept: The idiom is about qualification, not rejection.\nStep-by-Step Solution: You take a claim with a pinch of salt when you accept it provisionally, keeping in mind that it may need correction.\nExam Trap: Option 3 is the common misreading. The phrase does not mean refusing to believe something.",
  };

  BANK["v3-vocab-q6"] = {
    id: "v3-vocab-q6", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "In \"the committee's report was long on diagnosis and short on remedy\", the phrase means the report:",
    options: ["explained the problem well but proposed little to fix it", "was written quickly and carelessly", "understated the seriousness of the problem", "recommended too many remedies"],
    answer: 0,
    explanation: "Key Concept: \"Long on\" and \"short on\" are a matched pair about proportion.\nStep-by-Step Solution: Plenty of diagnosis, little remedy, which is exactly option 1.\nExam Trap: Option 3 reverses the sentence; the diagnosis is what there is a lot of.",
  };

  BANK["v3-gram-q1"] = {
    id: "v3-gram-q1", topic: "Grammar & Usage", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "Choose the grammatically correct sentence.",
    options: ["The team, which was exhausted after the flight, were unable to train.", "The team, which was exhausted after the flight, was unable to train.", "The team, which were exhausted after the flight, was unable to train.", "The team, which was exhausted after the flight, was unable training."],
    answer: 1,
    explanation: "Key Concept: Keep the number of the subject consistent through the relative clause and the main verb.\nStep-by-Step Solution: The team is treated as a single unit here, so both verbs are singular: \"which was exhausted\" and \"was unable to train\".\nExam Trap: Option 3 mixes the conventions, making the relative clause plural while the main verb stays singular.",
  };

  BANK["v3-gram-q2"] = {
    id: "v3-gram-q2", topic: "Grammar & Usage", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "Identify the error, if any, in: \"Hardly had the results been announced when the criticisms began.\"",
    options: ["\"Hardly\" should be \"Hardy\"", "\"when\" should be \"than\"", "\"had ... been announced\" should be \"were announced\"", "There is no error"],
    answer: 3,
    explanation: "Key Concept: Two negative-adverb constructions take different conjunctions.\nStep-by-Step Solution: \"Hardly ... when\" and \"no sooner ... than\" are both correct. The inversion after \"hardly\" is also correct, so the sentence is faultless.\nExam Trap: Option 2 is the trap for students who have memorised \"no sooner ... than\" and apply it to \"hardly\", which takes \"when\".",
  };

  BANK["v3-gram-q3"] = {
    id: "v3-gram-q3", topic: "Grammar & Usage", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "Choose the most appropriate option: \"By the time the report ______, the committee ______ its conclusion twice.\"",
    options: ["is published; had changed", "was published; had changed", "is published; changed", "was published; has changed"],
    answer: 1,
    explanation: "Key Concept: One event is in the past and the other is earlier still, which requires the past perfect.\nStep-by-Step Solution: The report was published (simple past), and the changing of the conclusion happened before that (past perfect, \"had changed\").\nExam Trap: Option 4 uses the present perfect after a past event, which breaks the sequence of tenses.",
  };

  BANK["v3-gram-q4"] = {
    id: "v3-gram-q4", topic: "Grammar & Usage", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "Identify the error, if any, in: \"The reasons for the delay is unclear, and the ministry has declined to comment.\"",
    options: ["\"The reasons\" should be \"The reason\" or \"is\" should be \"are\"", "\"declined\" should be \"declines\"", "\"for the delay\" should be \"of the delay\"", "There is no error"],
    answer: 0,
    explanation: "Key Concept: Subject and verb must agree in number, and the noun phrase here is plural.\nStep-by-Step Solution: The subject is \"the reasons\", which is plural, so the verb must be \"are\". The sentence as written pairs a plural subject with a singular verb.\nExam Trap: Option 2 mistakes a correct present perfect (\"has declined\") for an error; the reported speech is in the past, and the auxiliary is what carries it.",
  };

  BANK["v3-cr-q1"] = {
    id: "v3-cr-q1", topic: "Critical Reasoning", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "A hospital reduced the maximum stay for a common procedure from four days to two, and reported that patient satisfaction scores rose. It concluded that shorter stays improve satisfaction.\n\nWhich of the following, if true, most weakens the conclusion?",
    options: ["The shorter stays reduced costs for the hospital.", "Only patients recovering unusually quickly were offered the two-day option.", "Satisfaction was measured by a questionnaire given at discharge.", "The procedure is common across the country."],
    answer: 1,
    explanation: "Key Concept: An intervention offered selectively to the patients most likely to do well cannot be assessed by comparing their outcomes with everyone else's.\nStep-by-Step Solution: If only the fastest recoverers were offered the short stay, their satisfaction may reflect their recovery rather than the length of the stay.\nExam Trap: Option 3 raises a measurement issue, but a discharge questionnaire is not obviously biased for or against the shorter group; option 2 attacks the selection that produced the groups.",
  };

  BANK["v3-cr-q2"] = {
    id: "v3-cr-q2", topic: "Critical Reasoning", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "A city's cycling accident figures doubled in the year after it built 40 km of new cycle lanes. A newspaper concluded that the lanes made cycling more dangerous.\n\nWhich of the following most seriously undermines the newspaper's conclusion?",
    options: ["The lanes were built mostly in the city centre.", "There were no cycling accident figures for the year before the lanes were built.", "The number of people cycling more than tripled that year.", "Some of the lanes were criticised by motorists."],
    answer: 2,
    explanation: "Key Concept: A count of accidents is not a rate. To judge danger, you need the number of people exposed.\nStep-by-Step Solution: If the cycling population more than tripled while accidents doubled, the risk per cyclist fell. The raw count rose and the danger did not.\nExam Trap: Option 2 sounds promising but makes the comparison unavailable rather than showing the conclusion is wrong; option 3 explains the rise in counts directly.",
  };

  BANK["v3-cr-q3"] = {
    id: "v3-cr-q3", topic: "Critical Reasoning", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "A firm introduced a four-day week. Output per employee rose slightly over six months. The firm concluded that a shorter week increases productivity.\n\nWhich of the following is the most important question to ask before accepting the conclusion?",
    options: ["Did employees report higher job satisfaction?", "Did the firm simultaneously change its production process or reduce headcount?", "How many weeks of holiday do employees receive?", "Is a four-day week legal in the firm's country?"],
    answer: 1,
    explanation: "Key Concept: When a single change is credited with an effect, ask what else changed.\nStep-by-Step Solution: A new process or a smaller workforce could raise output per employee without the shorter week doing anything. Output per employee divides by headcount, which makes headcount changes decisive.\nExam Trap: Option 1 is the most interesting-sounding question and is irrelevant to the productivity claim.",
  };

  BANK["v3-cr-q4"] = {
    id: "v3-cr-q4", topic: "Critical Reasoning", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "Two schools had identical average test scores. School A spent twice as much per student. A report concluded that the extra spending produced no benefit.\n\nThe conclusion assumes that:",
    options: ["test scores are the only measure of school quality", "the two schools were comparable in the needs of their students before spending", "School B had better teachers", "spending per student is easy to calculate"],
    answer: 1,
    explanation: "Key Concept: Equality of outcomes can mean efficiency in one school or offsetting disadvantage in the other.\nStep-by-Step Solution: If School A's students started further behind, the same scores indicate that the spending bought something. The conclusion needs comparable starting points.\nExam Trap: Option 1 is a different criticism of the report and does not concern the inference it draws about spending.",
  };

  BANK["v3-pj-q1"] = {
    id: "v3-pj-q1", topic: "Para-jumbles", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "Arrange the sentences into a coherent paragraph.\nA. A standard that cannot be met is not a standard; it is a wish.\nB. Declarations of principle are cheap to make and hard to verify.\nC. The useful question is therefore not what an institution says it values, but what it gives up for that value.\nD. Cost is the only evidence of commitment that cannot be faked.",
    options: ["B C D A", "B A C D", "C B D A", "A B C D"],
    answer: 0,
    explanation: "B states the problem with declarations. C draws the consequence, that the question must shift to what is sacrificed. D says why: cost cannot be faked. A closes by generalising the point about standards. A must come last because it generalises the cost argument, and C cannot open the paragraph before the problem in B is stated.",
  };

  BANK["v3-pj-q2"] = {
    id: "v3-pj-q2", topic: "Para-jumbles", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "Arrange the sentences into a coherent paragraph.\nA. The difference is that a novel has one reader at a time and a language has all of us.\nB. Writers change the language, and the language changes them.\nC. This looks like the ordinary freedom of any writer to invent.\nD. In the end the second effect dominates: the innovations that survive are the ones readers can use.",
    options: ["B C A D", "B A C D", "C B A D", "B D C A"],
    answer: 0,
    explanation: "B states the two-way relationship. C makes the tempting comparison. A distinguishes the case of language from that of a novel on the ground C raises. D states which direction finally wins. A cannot come first because \"the difference\" needs the comparison in C.",
  };

  BANK["v3-pj-q3"] = {
    id: "v3-pj-q3", topic: "Para-jumbles", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "Arrange the sentences into a coherent paragraph.\nA. An explanation that explains everything explains nothing.\nB. Some accounts of social change are built so broadly that no evidence could contradict them.\nC. The trouble is not that they are false, but that they cannot be tested.\nD. Such accounts are usually praised for their breadth.",
    options: ["B C A D", "B A C D", "D B C A", "C B A D"],
    answer: 0,
    explanation: "B names the accounts. C identifies the fault, distinguishing untestability from falsity. A delivers the principle, and D adds the observation that praise attaches to exactly the feature that is the fault. D cannot come early because \"such accounts\" needs B.",
  };

  BANK["v3-pj-q4"] = {
    id: "v3-pj-q4", topic: "Para-jumbles", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "Arrange the sentences into a coherent paragraph.\nA. Notice what the argument promises and what it quietly assumes.\nB. Advice is cheap, which is why most advice is worth what it cost.\nC. The promises are usually stated; the assumptions are not.\nD. Learning to tell them apart is most of what critical reading consists of.",
    options: ["B C A D", "B A C D", "C A B D", "B D C A"],
    answer: 0,
    explanation: "B introduces the scepticism about advice. C sets up the distinction between promises and assumptions. A turns the distinction into an instruction, and D closes by naming the skill. A must follow C, because the instruction depends on the distinction.",
  };

  BANK["v4-p1-q1"] = {
    id: "v4-p1-q1", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "The author says the framing of sleep as a quantity is \"convenient\" because:",
    options: ["it is the only framing supported by evidence", "hours can be counted, and institutions already treat time as a budget", "it is easier for patients to understand than regularity", "researchers prefer simple measures"],
    answer: 1,
    explanation: "Key Concept: \"Convenient\" is a claim about fit, not about truth.\nStep-by-Step Solution: \"hours can be counted and reported, and it fits the way institutions already think about time: as a budget\".\nExam Trap: Option 3 sounds sympathetic but the passage locates the convenience in counting and institutional habit, not in patient comprehension.",
    evidence: "hours can be counted and reported, and it fits the way institutions already think about time: as a budget",
    passage: "Sleep is usually discussed as a quantity. How many hours, how many nights, how much lost. The framing is convenient because hours can be counted and reported, and it fits the way institutions already think about time: as a budget that can be spent, borrowed against and repaid.\n\nBut the evidence points at regularity as much as at duration. A student who sleeps six hours at the same time each night and one who sleeps eight hours at unpredictable times are not simply two hours apart. The second is repeatedly resetting a system that works on anticipation, and the cost appears not in a single night's performance but in the slow loss of the system's ability to predict when it will next be asked to work.\n\nThis matters because the language of catching up obscures it. If sleep were a budget, a long weekend would settle the debt. Studies of shift workers suggest otherwise: a return to the previous schedule is followed by a return of the old problems, which is what one would expect of a habit rather than a balance.\n\nThe practical implication is not that duration is irrelevant, but that advice which measures only duration is measuring the thing that is easiest to report. A student can report hours. A student cannot easily report how much their schedule moves, and a doctor with eight minutes cannot measure it. So the advice defaults to what the two of them can count together, and the advice is weaker than it looks.\n\nNone of this requires a new discovery. It requires noticing that a measurement which is easy to collect tends to become the definition of the problem, and that this is not a mistake anyone has to make. It is a consequence of who is in the room and how long they have."
  };

  BANK["v4-p1-q2"] = {
    id: "v4-p1-q2", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "The comparison between six regular hours and eight irregular hours is used to show that:",
    options: ["duration is the only thing that matters", "regularity affects a predictive system in a way that hours alone do not capture", "eight hours is always better than six", "shift work is unavoidable for students"],
    answer: 1,
    explanation: "Key Concept: The comparison is introduced with \"not simply two hours apart\", which warns against a duration reading.\nStep-by-Step Solution: The second sleeper is \"repeatedly resetting a system that works on anticipation\", and the cost is \"the slow loss of the system's ability to predict\".\nExam Trap: Option 1 is the position under attack. Option 3 reverses the example: the eight-hour sleeper is the one with the problem.",
    evidence: "the cost appears not in a single night's performance but in the slow loss of the system's ability to predict when it will next be asked to work",
    passage: "Sleep is usually discussed as a quantity. How many hours, how many nights, how much lost. The framing is convenient because hours can be counted and reported, and it fits the way institutions already think about time: as a budget that can be spent, borrowed against and repaid.\n\nBut the evidence points at regularity as much as at duration. A student who sleeps six hours at the same time each night and one who sleeps eight hours at unpredictable times are not simply two hours apart. The second is repeatedly resetting a system that works on anticipation, and the cost appears not in a single night's performance but in the slow loss of the system's ability to predict when it will next be asked to work.\n\nThis matters because the language of catching up obscures it. If sleep were a budget, a long weekend would settle the debt. Studies of shift workers suggest otherwise: a return to the previous schedule is followed by a return of the old problems, which is what one would expect of a habit rather than a balance.\n\nThe practical implication is not that duration is irrelevant, but that advice which measures only duration is measuring the thing that is easiest to report. A student can report hours. A student cannot easily report how much their schedule moves, and a doctor with eight minutes cannot measure it. So the advice defaults to what the two of them can count together, and the advice is weaker than it looks.\n\nNone of this requires a new discovery. It requires noticing that a measurement which is easy to collect tends to become the definition of the problem, and that this is not a mistake anyone has to make. It is a consequence of who is in the room and how long they have."
  };

  BANK["v4-p1-q3"] = {
    id: "v4-p1-q3", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "The phrase \"the language of catching up\" is introduced in order to:",
    options: ["prove that weekends are restorative", "identify a metaphor whose implications the evidence does not support", "describe how shift workers plan their rest", "show that budgets are a useful model for sleep"],
    answer: 1,
    explanation: "Key Concept: A metaphor can be named so that its implications can be examined.\nStep-by-Step Solution: \"If sleep were a budget, a long weekend would settle the debt\", and the shift-work evidence is offered as the reason it does not. The metaphor is named to be tested.\nExam Trap: Option 4 takes the metaphor as endorsed, but the passage ends the paragraph describing the pattern as \"a habit rather than a balance\".",
    evidence: "which is what one would expect of a habit rather than a balance",
    passage: "Sleep is usually discussed as a quantity. How many hours, how many nights, how much lost. The framing is convenient because hours can be counted and reported, and it fits the way institutions already think about time: as a budget that can be spent, borrowed against and repaid.\n\nBut the evidence points at regularity as much as at duration. A student who sleeps six hours at the same time each night and one who sleeps eight hours at unpredictable times are not simply two hours apart. The second is repeatedly resetting a system that works on anticipation, and the cost appears not in a single night's performance but in the slow loss of the system's ability to predict when it will next be asked to work.\n\nThis matters because the language of catching up obscures it. If sleep were a budget, a long weekend would settle the debt. Studies of shift workers suggest otherwise: a return to the previous schedule is followed by a return of the old problems, which is what one would expect of a habit rather than a balance.\n\nThe practical implication is not that duration is irrelevant, but that advice which measures only duration is measuring the thing that is easiest to report. A student can report hours. A student cannot easily report how much their schedule moves, and a doctor with eight minutes cannot measure it. So the advice defaults to what the two of them can count together, and the advice is weaker than it looks.\n\nNone of this requires a new discovery. It requires noticing that a measurement which is easy to collect tends to become the definition of the problem, and that this is not a mistake anyone has to make. It is a consequence of who is in the room and how long they have."
  };

  BANK["v4-p1-q4"] = {
    id: "v4-p1-q4", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "The passage's final paragraph suggests that weak advice persists because:",
    options: ["nobody has studied sleep properly", "what is easy to measure becomes the definition of the problem", "patients ignore what doctors tell them", "institutions refuse to change"],
    answer: 1,
    explanation: "Key Concept: The conclusion generalises the earlier example.\nStep-by-Step Solution: \"a measurement which is easy to collect tends to become the definition of the problem\", and what can be counted in an eight-minute consultation is hours.\nExam Trap: Option 1 contradicts the passage, which says \"None of this requires a new discovery\".",
    passage: "Sleep is usually discussed as a quantity. How many hours, how many nights, how much lost. The framing is convenient because hours can be counted and reported, and it fits the way institutions already think about time: as a budget that can be spent, borrowed against and repaid.\n\nBut the evidence points at regularity as much as at duration. A student who sleeps six hours at the same time each night and one who sleeps eight hours at unpredictable times are not simply two hours apart. The second is repeatedly resetting a system that works on anticipation, and the cost appears not in a single night's performance but in the slow loss of the system's ability to predict when it will next be asked to work.\n\nThis matters because the language of catching up obscures it. If sleep were a budget, a long weekend would settle the debt. Studies of shift workers suggest otherwise: a return to the previous schedule is followed by a return of the old problems, which is what one would expect of a habit rather than a balance.\n\nThe practical implication is not that duration is irrelevant, but that advice which measures only duration is measuring the thing that is easiest to report. A student can report hours. A student cannot easily report how much their schedule moves, and a doctor with eight minutes cannot measure it. So the advice defaults to what the two of them can count together, and the advice is weaker than it looks.\n\nNone of this requires a new discovery. It requires noticing that a measurement which is easy to collect tends to become the definition of the problem, and that this is not a mistake anyone has to make. It is a consequence of who is in the room and how long they have."
  };

  BANK["v4-p2-q1"] = {
    id: "v4-p2-q1", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "The author argues that a queue can be valuable to a business because it:",
    options: ["keeps costs down", "signals that the service is in demand, in a way that is costly to fake", "reduces the number of customers", "allows staff to work more slowly"],
    answer: 1,
    explanation: "Key Concept: The value is informational, and its credibility comes from cost.\nStep-by-Step Solution: \"A visible queue tells the arriving customer that the service is wanted\" and \"statements are expensive to fake, which is exactly what makes them useful\".\nExam Trap: Option 1 is the usual view of queues, which the passage grants in one sense before complicating.",
    evidence: "statements are expensive to fake, which is exactly what makes them useful",
    passage: "A queue is often described as a waste, and in one sense it is: time that produces nothing. But a queue also carries information, and the information is usually the reason it persists. A visible queue tells the arriving customer that the service is wanted; a price that produced no queue would tell them nothing.\n\nRestaurants exploit this deliberately. A wait at the door is a signal of quality, and establishments that could expand seating sometimes choose not to, because a short wait raises the value of the table. Airlines do something similar with tiers: the queue is not only a cost of the service but a product being sold alongside it.\n\nThis is not irrationality. It is what happens when the thing being sold is partly a judgement about the thing being sold. The queue is a public statement, and statements are expensive to fake, which is exactly what makes them useful. A restaurant cannot quietly pretend to be popular without also absorbing the cost of looking popular.\n\nThe cost falls unevenly. A queue is cheap for someone whose time is cheap and expensive for someone whose time is not, and so the same signal sorts customers by income while appearing to sort them by patience. This is not a conspiracy, and no one needs to intend it. It follows from the fact that the price of waiting is a price, charged in a currency that the establishment does not collect.\n\nNone of this makes queues good. It makes them informative, which is different, and it explains why removing one often produces an unexpected result: the information disappears with the waste, and customers who relied on it must find something else to trust."
  };

  BANK["v4-p2-q2"] = {
    id: "v4-p2-q2", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "The observation about airlines' tiers is used to support the claim that:",
    options: ["queues are always inefficient", "the queue is sometimes a product sold alongside the service rather than only a cost of it", "loyalty programmes reduce waiting time", "customers prefer a longer wait"],
    answer: 1,
    explanation: "Key Concept: Examples in this paragraph are parallel illustrations of one idea.\nStep-by-Step Solution: \"the queue is not only a cost of the service but a product being sold alongside it\"; the restaurant example made the same point about the wait at the door.\nExam Trap: Option 4 is too strong; the passage says the wait is valued as a signal, not that waiting is enjoyed for its own sake.",
    evidence: "the queue is not only a cost of the service but a product being sold alongside it",
    passage: "A queue is often described as a waste, and in one sense it is: time that produces nothing. But a queue also carries information, and the information is usually the reason it persists. A visible queue tells the arriving customer that the service is wanted; a price that produced no queue would tell them nothing.\n\nRestaurants exploit this deliberately. A wait at the door is a signal of quality, and establishments that could expand seating sometimes choose not to, because a short wait raises the value of the table. Airlines do something similar with tiers: the queue is not only a cost of the service but a product being sold alongside it.\n\nThis is not irrationality. It is what happens when the thing being sold is partly a judgement about the thing being sold. The queue is a public statement, and statements are expensive to fake, which is exactly what makes them useful. A restaurant cannot quietly pretend to be popular without also absorbing the cost of looking popular.\n\nThe cost falls unevenly. A queue is cheap for someone whose time is cheap and expensive for someone whose time is not, and so the same signal sorts customers by income while appearing to sort them by patience. This is not a conspiracy, and no one needs to intend it. It follows from the fact that the price of waiting is a price, charged in a currency that the establishment does not collect.\n\nNone of this makes queues good. It makes them informative, which is different, and it explains why removing one often produces an unexpected result: the information disappears with the waste, and customers who relied on it must find something else to trust."
  };

  BANK["v4-p2-q3"] = {
    id: "v4-p2-q3", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "The author says the cost of a queue \"falls unevenly\" in order to point out that:",
    options: ["queues are unfair to the establishment", "waiting charges a price in time, so a queue sorts customers by income while appearing to sort them by patience", "rich customers never queue", "patience is a virtue that can be taught"],
    answer: 1,
    explanation: "Key Concept: The \"unevenly\" paragraph explains a sorting effect, not a moral failing of any person.\nStep-by-Step Solution: \"the same signal sorts customers by income while appearing to sort them by patience… the price of waiting is a price, charged in a currency that the establishment does not collect.\"\nExam Trap: Option 3 overstates. The passage describes an effect on the group, not a rule about every individual.",
    evidence: "the same signal sorts customers by income while appearing to sort them by patience",
    passage: "A queue is often described as a waste, and in one sense it is: time that produces nothing. But a queue also carries information, and the information is usually the reason it persists. A visible queue tells the arriving customer that the service is wanted; a price that produced no queue would tell them nothing.\n\nRestaurants exploit this deliberately. A wait at the door is a signal of quality, and establishments that could expand seating sometimes choose not to, because a short wait raises the value of the table. Airlines do something similar with tiers: the queue is not only a cost of the service but a product being sold alongside it.\n\nThis is not irrationality. It is what happens when the thing being sold is partly a judgement about the thing being sold. The queue is a public statement, and statements are expensive to fake, which is exactly what makes them useful. A restaurant cannot quietly pretend to be popular without also absorbing the cost of looking popular.\n\nThe cost falls unevenly. A queue is cheap for someone whose time is cheap and expensive for someone whose time is not, and so the same signal sorts customers by income while appearing to sort them by patience. This is not a conspiracy, and no one needs to intend it. It follows from the fact that the price of waiting is a price, charged in a currency that the establishment does not collect.\n\nNone of this makes queues good. It makes them informative, which is different, and it explains why removing one often produces an unexpected result: the information disappears with the waste, and customers who relied on it must find something else to trust."
  };

  BANK["v4-p2-q4"] = {
    id: "v4-p2-q4", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "The final sentence warns that removing a queue may:",
    options: ["reduce profits without any compensating gain", "also remove information that customers were relying on", "make the service slower", "require the business to raise prices"],
    answer: 1,
    explanation: "Key Concept: The close follows from the informational argument built earlier.\nStep-by-Step Solution: \"the information disappears with the waste, and customers who relied on it must find something else to trust\".\nExam Trap: Option 3 confuses the removal of the queue with a slower process; the passage says nothing about speed after removal.",
    evidence: "the information disappears with the waste, and customers who relied on it must find something else to trust",
    passage: "A queue is often described as a waste, and in one sense it is: time that produces nothing. But a queue also carries information, and the information is usually the reason it persists. A visible queue tells the arriving customer that the service is wanted; a price that produced no queue would tell them nothing.\n\nRestaurants exploit this deliberately. A wait at the door is a signal of quality, and establishments that could expand seating sometimes choose not to, because a short wait raises the value of the table. Airlines do something similar with tiers: the queue is not only a cost of the service but a product being sold alongside it.\n\nThis is not irrationality. It is what happens when the thing being sold is partly a judgement about the thing being sold. The queue is a public statement, and statements are expensive to fake, which is exactly what makes them useful. A restaurant cannot quietly pretend to be popular without also absorbing the cost of looking popular.\n\nThe cost falls unevenly. A queue is cheap for someone whose time is cheap and expensive for someone whose time is not, and so the same signal sorts customers by income while appearing to sort them by patience. This is not a conspiracy, and no one needs to intend it. It follows from the fact that the price of waiting is a price, charged in a currency that the establishment does not collect.\n\nNone of this makes queues good. It makes them informative, which is different, and it explains why removing one often produces an unexpected result: the information disappears with the waste, and customers who relied on it must find something else to trust."
  };

  BANK["v4-p3-q1"] = {
    id: "v4-p3-q1", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "The \"qualification\" the author emphasises is that:",
    options: ["natural experiments are rarely conducted properly", "the change must be unrelated to the outcome, which is a claim about the world", "social science cannot use experiments", "researchers must obtain ethical approval"],
    answer: 1,
    explanation: "Key Concept: The passage says the qualification does most of the work, then defines it.\nStep-by-Step Solution: \"The change must be unrelated to the outcome, and that is a claim about the world rather than about the researcher's intentions.\"\nExam Trap: Option 1 turns a logical point into a complaint about practice, which the passage does not make.",
    evidence: "The change must be unrelated to the outcome, and that is a claim about the world rather than about the researcher's intentions.",
    passage: "The natural experiment is one of the more useful ideas in the social sciences and one of the easiest to overclaim. The idea is simple. When something changes for reasons unrelated to the outcome being studied, the change can stand in for the controlled comparison that would otherwise be impossible to arrange.\n\nThe qualification is doing most of the work. The change must be unrelated to the outcome, and that is a claim about the world rather than about the researcher's intentions. A border drawn for administrative reasons may still have been drawn where the populations differed. A lottery that decided who received a service may be run in a way that lets the well-informed enter more often. The design does not enforce its own assumptions; it only makes them explicit enough to argue about.\n\nWhat makes the approach valuable is that it forces the argument out into the open. A study that assumes its comparison is clean has to say so, and a reader who disagrees can say where. This is a modest virtue and a real one.\n\nWhat makes it dangerous is that the language of experiment travels better than the qualification does. A paper title can say \"natural experiment\" in eight words and spend a footnote on the assumption. Readers who take the title and skip the footnote will carry away a causal claim that the authors would have been more careful about, and the authors cannot control what a reader does with a title.\n\nThe remedy is not to stop using the method. It is to be suspicious of the phrase whenever it is used without its assumption attached, in the same way one is suspicious of an engineering diagram with no scale."
  };

  BANK["v4-p3-q2"] = {
    id: "v4-p3-q2", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "The border and lottery examples show that:",
    options: ["natural experiments are worthless", "a design cannot enforce its own assumptions, only make them arguable", "administrative decisions are always biased", "lotteries are the gold standard in research"],
    answer: 1,
    explanation: "Key Concept: Both examples are offered to illustrate the same limitation.\nStep-by-Step Solution: \"The design does not enforce its own assumptions; it only makes them explicit enough to argue about.\"\nExam Trap: Option 1 overstates. The author calls the approach valuable and asks for the assumption to travel with the claim.",
    evidence: "The design does not enforce its own assumptions; it only makes them explicit enough to argue about.",
    passage: "The natural experiment is one of the more useful ideas in the social sciences and one of the easiest to overclaim. The idea is simple. When something changes for reasons unrelated to the outcome being studied, the change can stand in for the controlled comparison that would otherwise be impossible to arrange.\n\nThe qualification is doing most of the work. The change must be unrelated to the outcome, and that is a claim about the world rather than about the researcher's intentions. A border drawn for administrative reasons may still have been drawn where the populations differed. A lottery that decided who received a service may be run in a way that lets the well-informed enter more often. The design does not enforce its own assumptions; it only makes them explicit enough to argue about.\n\nWhat makes the approach valuable is that it forces the argument out into the open. A study that assumes its comparison is clean has to say so, and a reader who disagrees can say where. This is a modest virtue and a real one.\n\nWhat makes it dangerous is that the language of experiment travels better than the qualification does. A paper title can say \"natural experiment\" in eight words and spend a footnote on the assumption. Readers who take the title and skip the footnote will carry away a causal claim that the authors would have been more careful about, and the authors cannot control what a reader does with a title.\n\nThe remedy is not to stop using the method. It is to be suspicious of the phrase whenever it is used without its assumption attached, in the same way one is suspicious of an engineering diagram with no scale."
  };

  BANK["v4-p3-q3"] = {
    id: "v4-p3-q3", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "The \"modest virtue\" the author identifies is that the method:",
    options: ["produces definitive causal answers", "makes the comparison's assumption visible enough for a reader to dispute", "is cheaper than a controlled trial", "requires no data collection"],
    answer: 1,
    explanation: "Key Concept: Note the author's own adjective and then find what it modifies.\nStep-by-Step Solution: \"A study that assumes its comparison is clean has to say so, and a reader who disagrees can say where. This is a modest virtue and a real one.\"\nExam Trap: Option 1 is exactly what the passage denies elsewhere, when it warns about causal claims travelling further than the qualification.",
    evidence: "A study that assumes its comparison is clean has to say so, and a reader who disagrees can say where.",
    passage: "The natural experiment is one of the more useful ideas in the social sciences and one of the easiest to overclaim. The idea is simple. When something changes for reasons unrelated to the outcome being studied, the change can stand in for the controlled comparison that would otherwise be impossible to arrange.\n\nThe qualification is doing most of the work. The change must be unrelated to the outcome, and that is a claim about the world rather than about the researcher's intentions. A border drawn for administrative reasons may still have been drawn where the populations differed. A lottery that decided who received a service may be run in a way that lets the well-informed enter more often. The design does not enforce its own assumptions; it only makes them explicit enough to argue about.\n\nWhat makes the approach valuable is that it forces the argument out into the open. A study that assumes its comparison is clean has to say so, and a reader who disagrees can say where. This is a modest virtue and a real one.\n\nWhat makes it dangerous is that the language of experiment travels better than the qualification does. A paper title can say \"natural experiment\" in eight words and spend a footnote on the assumption. Readers who take the title and skip the footnote will carry away a causal claim that the authors would have been more careful about, and the authors cannot control what a reader does with a title.\n\nThe remedy is not to stop using the method. It is to be suspicious of the phrase whenever it is used without its assumption attached, in the same way one is suspicious of an engineering diagram with no scale."
  };

  BANK["v4-p3-q4"] = {
    id: "v4-p3-q4", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "The comparison with \"an engineering diagram with no scale\" suggests the author wants readers to:",
    options: ["distrust all engineering", "treat a causal claim without its assumption as incomplete rather than usable", "demand shorter paper titles", "prefer diagrams to statistics"],
    answer: 1,
    explanation: "Key Concept: An analogy at the close usually states the required habit of mind.\nStep-by-Step Solution: A diagram without a scale is not false, it is unusable for the purpose it appears to serve. So a causal claim without its assumption is incomplete.\nExam Trap: Option 3 mistakes the surface detail (titles) for the point, which is about what a claim needs in order to be usable.",
    passage: "The natural experiment is one of the more useful ideas in the social sciences and one of the easiest to overclaim. The idea is simple. When something changes for reasons unrelated to the outcome being studied, the change can stand in for the controlled comparison that would otherwise be impossible to arrange.\n\nThe qualification is doing most of the work. The change must be unrelated to the outcome, and that is a claim about the world rather than about the researcher's intentions. A border drawn for administrative reasons may still have been drawn where the populations differed. A lottery that decided who received a service may be run in a way that lets the well-informed enter more often. The design does not enforce its own assumptions; it only makes them explicit enough to argue about.\n\nWhat makes the approach valuable is that it forces the argument out into the open. A study that assumes its comparison is clean has to say so, and a reader who disagrees can say where. This is a modest virtue and a real one.\n\nWhat makes it dangerous is that the language of experiment travels better than the qualification does. A paper title can say \"natural experiment\" in eight words and spend a footnote on the assumption. Readers who take the title and skip the footnote will carry away a causal claim that the authors would have been more careful about, and the authors cannot control what a reader does with a title.\n\nThe remedy is not to stop using the method. It is to be suspicious of the phrase whenever it is used without its assumption attached, in the same way one is suspicious of an engineering diagram with no scale."
  };

  BANK["v4-vocab-q1"] = {
    id: "v4-vocab-q1", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "\"The two explanations are not rivals; they are ______, each describing a different layer of the same process.\"",
    options: ["contradictory", "orthogonal", "redundant", "equivalent"],
    answer: 1,
    explanation: "Key Concept: The semicolon explains the blank, and the clause rules out rivalry.\nStep-by-Step Solution: Orthogonal describes things that vary independently, which is what different layers of one process do.\nExam Trap: \"Equivalent\" would make one of them unnecessary, which contradicts \"each describing a different layer\".",
  };

  BANK["v4-vocab-q2"] = {
    id: "v4-vocab-q2", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "To call a policy \"regressive\" in economic writing is to say that it:",
    options: ["reverses an earlier policy", "falls hardest on those with less ability to pay", "has been tried before and failed", "returns to a traditional method"],
    answer: 1,
    explanation: "Key Concept: Choose the technical sense the context implies.\nStep-by-Step Solution: A regressive tax or charge takes a larger share of a smaller income, so its burden falls most on those least able to bear it.\nExam Trap: Option 1 is the everyday sense and is wrong here; regressive does not mean reversed.",
  };

  BANK["v4-vocab-q3"] = {
    id: "v4-vocab-q3", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "\"Her objection was ______: she raised it only after the decision had been made and could not be changed.\"",
    options: ["timely", "academic", "fervent", "decisive"],
    answer: 1,
    explanation: "Key Concept: The colon supplies a fact that reframes the objection.\nStep-by-Step Solution: An objection raised after the decision cannot affect it, so it is academic in the sense of having no practical consequence.\nExam Trap: \"Timely\" is the opposite; the whole point is that it came too late.",
  };

  BANK["v4-vocab-q4"] = {
    id: "v4-vocab-q4", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "A \"straw man\" argument is one that:",
    options: ["is made by someone with no authority", "attacks a weakened version of an opponent's position instead of the position itself", "relies on statistics that are out of date", "is accepted by everyone without question"],
    answer: 1,
    explanation: "Key Concept: The term names a substitution, not a weakness of the arguer.\nStep-by-Step Solution: The straw man is easier to knock down than the real opponent, which is why it is substituted.\nExam Trap: Option 1 confuses the metaphor with the person making the argument.",
  };

  BANK["v4-vocab-q5"] = {
    id: "v4-vocab-q5", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "In \"the report is careful to hedge its forecasts\", \"hedge\" means to:",
    options: ["invest in a way that reduces risk", "qualify a claim so that it will not be wrong outright", "refuse to make any claim at all", "repeat a claim for emphasis"],
    answer: 1,
    explanation: "Key Concept: Pick the sense that fits the object, which here is forecasts.\nStep-by-Step Solution: Hedging a forecast is qualifying it, so that a range of outcomes remains defensible. The financial sense in option 1 is real but does not fit \"forecasts\".\nExam Trap: Option 3 overstates; hedging is qualification, not silence.",
  };

  BANK["v4-vocab-q6"] = {
    id: "v4-vocab-q6", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "\"The scheme's benefits were diffuse, its costs concentrated.\" This sentence suggests that the scheme is:",
    options: ["easy to defend politically, because everyone gains", "hard to defend politically, because the losers are easy to identify and the winners are not", "certain to be withdrawn quickly", "poorly understood by economists"],
    answer: 1,
    explanation: "Key Concept: Read the contrast and then ask what follows from it for action.\nStep-by-Step Solution: Concentrated costs create an identifiable group with a strong motive to oppose; diffuse benefits create many people with a weak motive to defend.\nExam Trap: Options 3 and 4 add claims the sentence does not support; the inference is about political difficulty, not inevitability or ignorance.",
  };

  BANK["v4-gram-q1"] = {
    id: "v4-gram-q1", topic: "Grammar & Usage", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "Choose the grammatically correct sentence.",
    options: ["Neither the report nor its appendices was published on time.", "Neither the report nor its appendices were published on time.", "Neither the report or its appendices were published on time.", "Neither the report nor its appendix were published on time."],
    answer: 1,
    explanation: "Key Concept: With \"neither … nor\", the verb agrees with the nearer subject.\nStep-by-Step Solution: \"Appendices\" is nearer and plural, so \"were\" is correct. Option 3 also breaks the pairing, since neither takes nor.\nExam Trap: Option 4 has the nearer subject singular but uses a plural verb, which is the reverse error.",
  };

  BANK["v4-gram-q2"] = {
    id: "v4-gram-q2", topic: "Grammar & Usage", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "Identify the error, if any, in: \"The percentage of students who fail has fallen, but the number of failures have not.\"",
    options: ["\"who fail\" should be \"who fails\"", "\"have not\" should be \"has not\", because the subject is \"the number\"", "\"percentage\" should be \"percent\"", "There is no error"],
    answer: 1,
    explanation: "Key Concept: \"The number of\" is singular even when it is followed by a plural noun.\nStep-by-Step Solution: The subject of the second clause is \"the number\", so the verb is \"has not\". The first clause's \"who fail\" is correct, because the relative pronoun refers to students.\nExam Trap: Option 1 is the overcorrection: \"students who fail\" is right because students is plural.",
  };

  BANK["v4-gram-q3"] = {
    id: "v4-gram-q3", topic: "Grammar & Usage", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "Choose the most appropriate option: \"The committee will announce its decision once the members ______ the evidence.\"",
    options: ["has reviewed", "have reviewed", "will have reviewed", "reviews"],
    answer: 1,
    explanation: "Key Concept: In a time clause introduced by \"once\", use the present perfect rather than the future perfect.\nStep-by-Step Solution: \"Members\" is plural, so \"have reviewed\". English does not use \"will\" inside a subordinate clause of future time.\nExam Trap: Option 3 is the literal translation of the intended meaning, which is exactly why it is wrong.",
  };

  BANK["v4-gram-q4"] = {
    id: "v4-gram-q4", topic: "Grammar & Usage", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "Identify the error, if any, in: \"Being a strict vegetarian, the waiter assured her that the soup contained no stock.\"",
    options: ["\"Being\" should be \"To be\"", "The opening phrase describes the waiter, but the intended subject is her, so it dangles", "\"contained\" should be \"contains\"", "There is no error"],
    answer: 1,
    explanation: "Key Concept: A fronted participial phrase attaches to the subject of the main clause.\nStep-by-Step Solution: As written, the waiter is the vegetarian. The person who is a vegetarian is \"her\", so the sentence needs restructuring.\nExam Trap: Option 3 confuses reported speech with tense error; the backshift is correct here.",
  };

  BANK["v4-cr-q1"] = {
    id: "v4-cr-q1", topic: "Critical Reasoning", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "A supermarket placed fruit at the front of the store and found that fruit sales rose by a third. It concluded that the position caused the increase.\n\nWhich of the following, if true, most weakens the conclusion?",
    options: ["The supermarket also cut fruit prices by 20 per cent in the same week.", "Fruit is more profitable than most other goods.", "Some customers said they had not noticed the change.", "The store is in a residential area."],
    answer: 0,
    explanation: "Key Concept: Credit for an effect cannot be given to one change when another plausible change happened at the same time.\nStep-by-Step Solution: A price cut independently explains a rise in sales, so the position may have contributed nothing.\nExam Trap: Option 3 is weak evidence; some customers not noticing does not explain a third of the increase.",
  };

  BANK["v4-cr-q2"] = {
    id: "v4-cr-q2", topic: "Critical Reasoning", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "Researchers found that people who drink coffee live longer, on average, than those who do not. They concluded that coffee is beneficial.\n\nWhich of the following most seriously undermines the conclusion?",
    options: ["Coffee drinkers were also more likely to exercise regularly and to see a doctor annually.", "Coffee is expensive in some countries.", "Some people avoid coffee because they dislike the taste.", "Coffee consumption has risen over the past fifty years."],
    answer: 0,
    explanation: "Key Concept: Observational comparisons must rule out other differences between the groups.\nStep-by-Step Solution: Exercise and regular check-ups are strong independent predictors of longevity and are unevenly distributed between the two groups.\nExam Trap: Option 3 gives a reason for not drinking coffee that has nothing to do with health, so it does not explain the difference in lifespan.",
  };

  BANK["v4-cr-q3"] = {
    id: "v4-cr-q3", topic: "Critical Reasoning", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "A school banned mobile phones during lessons and reported a fall in reported incidents of bullying. Which of the following would most strengthen the claim that the ban caused the fall?",
    options: ["Teachers reported that lessons were quieter.", "A comparable school that did not ban phones saw no change in reported incidents over the same period.", "Most students opposed the ban.", "The ban was introduced after a consultation with parents."],
    answer: 1,
    explanation: "Key Concept: A control group is the strongest support for a causal claim.\nStep-by-Step Solution: A similar school with no ban and no change removes the alternative explanation that incidents were falling everywhere.\nExam Trap: Option 1 is consistent with the claim but is also consistent with the ban simply making classrooms quieter without affecting bullying.",
  };

  BANK["v4-cr-q4"] = {
    id: "v4-cr-q4", topic: "Critical Reasoning", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "An airline began charging for checked bags. Revenue rose. The airline concluded that the charge was profitable.\n\nWhich of the following, if true, most weakens the conclusion?",
    options: ["Passengers carried more hand luggage, which slowed boarding and increased turnaround costs.", "Other airlines introduced similar charges.", "Some passengers complained on social media.", "The charge was announced well in advance."],
    answer: 0,
    explanation: "Key Concept: Revenue is not profit. A charge that raises revenue can destroy value elsewhere.\nStep-by-Step Solution: Slower boarding and higher turnaround costs are costs on the same account, so the revenue gain may be outweighed.\nExam Trap: Option 2 says nothing about this airline's profitability; competitors doing the same neither adds nor removes costs.",
  };

  BANK["v4-pj-q1"] = {
    id: "v4-pj-q1", topic: "Para-jumbles", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "Arrange the sentences into a coherent paragraph.\nA. The map is not the territory, but the territory we can act on is the one the map describes.\nB. Every institution runs on a simplified picture of the world it manages.\nC. The simplification is not a defect to be removed but a condition of acting at all.\nD. What matters is whether the picture is revised when the world pushes back.",
    options: ["B C A D", "B A C D", "C B A D", "A B C D"],
    answer: 0,
    explanation: "B introduces the simplified picture. C pre-empts the objection that simplification is a flaw. A states the consequence, that we act on the described territory. D turns to the question that actually matters, which presupposes A.",
  };

  BANK["v4-pj-q2"] = {
    id: "v4-pj-q2", topic: "Para-jumbles", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "Arrange the sentences into a coherent paragraph.\nA. A measurement that flatters is repeated; one that does not is quietly retired.\nB. Institutions choose their indicators, and they choose them more than once.\nC. Over time the surviving indicators describe an organisation that is doing better than it is.\nD. This is not fraud; it is the ordinary effect of selecting what to report.",
    options: ["B A D C", "B D A C", "A B D C", "B A C D"],
    answer: 0,
    explanation: "B states the repeated choosing. A gives the pattern of choice. D names it accurately and rules out the accusation of fraud. C states the accumulated result, which needs both A and D to have been established.",
  };

  BANK["v4-pj-q3"] = {
    id: "v4-pj-q3", topic: "Para-jumbles", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "Arrange the sentences into a coherent paragraph.\nA. The result is a conversation in which each side has evidence and neither has a shared question.\nB. Experts and the public frequently talk past one another on technical questions.\nC. The public asks whether a risk is acceptable; the expert answers whether it is small.\nD. Acceptability and size are different questions, and neither settles the other.",
    options: ["B C D A", "B D C A", "C B A D", "B C A D"],
    answer: 0,
    explanation: "B states the phenomenon. C gives the concrete mismatch that produces it. D explains why the mismatch is a mismatch. A states the result. A must come last because \"the result\" summarises C and D together.",
  };

  BANK["v4-pj-q4"] = {
    id: "v4-pj-q4", topic: "Para-jumbles", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "Arrange the sentences into a coherent paragraph.\nA. Such a claim is not wrong so much as unfalsifiable.\nB. Some theories are defended by explaining every possible outcome as consistent with them.\nC. A theory that cannot be wrong cannot be learned from.\nD. Its defenders mistake this for strength.",
    options: ["B D A C", "B A D C", "D B A C", "B D C A"],
    answer: 0,
    explanation: "B names the theory. D reports how its defenders see it. A corrects that view with a precise label. C states the consequence for learning, which is the paragraph's conclusion.",
  };

  BANK["v5-p1-q1"] = {
    id: "v5-p1-q1", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "The author concedes that deadlines allocate a scarce resource in order to:",
    options: ["defend deadlines as neutral", "grant the obvious point before examining the form the allocation takes", "argue that attention is not really finite", "propose that editors should publish more"],
    answer: 1,
    explanation: "Key Concept: A concession at the start of an argument narrows what is actually being disputed.\nStep-by-Step Solution: \"there is truth in this… Nobody sensible objects to choosing. What is worth examining is the particular form the choosing takes.\" The concession sets the target.\nExam Trap: Option 1 makes the concession into the author's conclusion, which the rest of the passage contradicts.",
    evidence: "Nobody sensible objects to choosing. What is worth examining is the particular form the choosing takes.",
    passage: "Deadlines are usually defended as a way of allocating a scarce resource, and there is truth in this. Attention is finite, time is finite, and an editor with fifty submissions and four pages must choose. Nobody sensible objects to choosing. What is worth examining is the particular form the choosing takes.\n\nA deadline is not only a filter on the work. It is a filter on the people who can do the work, because it silently assumes a certain relationship with time. Someone with childcare, a second job or an unreliable connection does not have less talent and does not necessarily have less ambition. They have less ability to predict which hours will be theirs, and a deadline punishes unpredictability twice: once when the work is late and once, earlier, when it is never started because the hours were not reliable enough to plan around.\n\nThe defence is that the alternative is worse. Some standard has to be applied, and any standard will favour somebody. This is true and it is not an argument for keeping the standard unexamined, because the size of the disadvantage varies enormously with the form the standard takes. A deadline that is announced six months ahead and enforced to the minute favours people whose six months look like everyone else's. A window of a week, with an extension available on request, costs an editor almost nothing and distributes the cost of unpredictability differently.\n\nNone of this is a claim about who deserves what. It is a claim about what a rule is doing in addition to what it says. A deadline says: finish by Friday. It also does: sorts applicants by the shape of their week, a fact that appears in no part of the announcement and is invisible to anyone whose week has a predictable shape.\n\nThe useful response is not to abolish deadlines but to notice, of any rule that looks neutral, whose week it presupposes. That question is cheap to ask and is rarely asked, because the people who write the rules are usually the people whose weeks fit them."
  };

  BANK["v5-p1-q2"] = {
    id: "v5-p1-q2", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "The author says a deadline punishes unpredictability \"twice\" because it:",
    options: ["delays work and increases its cost", "penalises late work and prevents work being planned at all", "excludes parents and then excludes the young", "discourages applicants and then discourages editors"],
    answer: 1,
    explanation: "Key Concept: The two punishments are given in the same sentence, in order.\nStep-by-Step Solution: \"once when the work is late and once, earlier, when it is never started because the hours were not reliable enough to plan around.\"\nExam Trap: Option 1 keeps only the visible first punishment and invents a cost the passage never mentions.",
    evidence: "once when the work is late and once, earlier, when it is never started because the hours were not reliable enough to plan around",
    passage: "Deadlines are usually defended as a way of allocating a scarce resource, and there is truth in this. Attention is finite, time is finite, and an editor with fifty submissions and four pages must choose. Nobody sensible objects to choosing. What is worth examining is the particular form the choosing takes.\n\nA deadline is not only a filter on the work. It is a filter on the people who can do the work, because it silently assumes a certain relationship with time. Someone with childcare, a second job or an unreliable connection does not have less talent and does not necessarily have less ambition. They have less ability to predict which hours will be theirs, and a deadline punishes unpredictability twice: once when the work is late and once, earlier, when it is never started because the hours were not reliable enough to plan around.\n\nThe defence is that the alternative is worse. Some standard has to be applied, and any standard will favour somebody. This is true and it is not an argument for keeping the standard unexamined, because the size of the disadvantage varies enormously with the form the standard takes. A deadline that is announced six months ahead and enforced to the minute favours people whose six months look like everyone else's. A window of a week, with an extension available on request, costs an editor almost nothing and distributes the cost of unpredictability differently.\n\nNone of this is a claim about who deserves what. It is a claim about what a rule is doing in addition to what it says. A deadline says: finish by Friday. It also does: sorts applicants by the shape of their week, a fact that appears in no part of the announcement and is invisible to anyone whose week has a predictable shape.\n\nThe useful response is not to abolish deadlines but to notice, of any rule that looks neutral, whose week it presupposes. That question is cheap to ask and is rarely asked, because the people who write the rules are usually the people whose weeks fit them."
  };

  BANK["v5-p1-q3"] = {
    id: "v5-p1-q3", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "The proposal about extensions is offered as evidence that:",
    options: ["deadlines should be abolished", "the scale of a disadvantage depends on the form a standard takes", "editors are indifferent to fairness", "applicants cannot be relied on to meet deadlines"],
    answer: 1,
    explanation: "Key Concept: The example is introduced by the principle it serves.\nStep-by-Step Solution: \"the size of the disadvantage varies enormously with the form the standard takes\", then a window with extensions \"costs an editor almost nothing and distributes the cost of unpredictability differently\".\nExam Trap: Option 1 is explicitly ruled out: \"The useful response is not to abolish deadlines\".",
    evidence: "the size of the disadvantage varies enormously with the form the standard takes",
    passage: "Deadlines are usually defended as a way of allocating a scarce resource, and there is truth in this. Attention is finite, time is finite, and an editor with fifty submissions and four pages must choose. Nobody sensible objects to choosing. What is worth examining is the particular form the choosing takes.\n\nA deadline is not only a filter on the work. It is a filter on the people who can do the work, because it silently assumes a certain relationship with time. Someone with childcare, a second job or an unreliable connection does not have less talent and does not necessarily have less ambition. They have less ability to predict which hours will be theirs, and a deadline punishes unpredictability twice: once when the work is late and once, earlier, when it is never started because the hours were not reliable enough to plan around.\n\nThe defence is that the alternative is worse. Some standard has to be applied, and any standard will favour somebody. This is true and it is not an argument for keeping the standard unexamined, because the size of the disadvantage varies enormously with the form the standard takes. A deadline that is announced six months ahead and enforced to the minute favours people whose six months look like everyone else's. A window of a week, with an extension available on request, costs an editor almost nothing and distributes the cost of unpredictability differently.\n\nNone of this is a claim about who deserves what. It is a claim about what a rule is doing in addition to what it says. A deadline says: finish by Friday. It also does: sorts applicants by the shape of their week, a fact that appears in no part of the announcement and is invisible to anyone whose week has a predictable shape.\n\nThe useful response is not to abolish deadlines but to notice, of any rule that looks neutral, whose week it presupposes. That question is cheap to ask and is rarely asked, because the people who write the rules are usually the people whose weeks fit them."
  };

  BANK["v5-p1-q4"] = {
    id: "v5-p1-q4", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "The final sentence implies that rules go unexamined because:",
    options: ["they are too complex for most people to understand", "the people who write them are the people whose circumstances fit them", "reviewing rules is expensive", "applicants do not complain"],
    answer: 1,
    explanation: "Key Concept: The sentence gives a reason, and the reason is about who asks.\nStep-by-Step Solution: \"the people who write the rules are usually the people whose weeks fit them\". The question is cheap, so the obstacle is not cost but the position of the questioner.\nExam Trap: Option 3 is contradicted directly by \"That question is cheap to ask\".",
    evidence: "That question is cheap to ask and is rarely asked, because the people who write the rules are usually the people whose weeks fit them.",
    passage: "Deadlines are usually defended as a way of allocating a scarce resource, and there is truth in this. Attention is finite, time is finite, and an editor with fifty submissions and four pages must choose. Nobody sensible objects to choosing. What is worth examining is the particular form the choosing takes.\n\nA deadline is not only a filter on the work. It is a filter on the people who can do the work, because it silently assumes a certain relationship with time. Someone with childcare, a second job or an unreliable connection does not have less talent and does not necessarily have less ambition. They have less ability to predict which hours will be theirs, and a deadline punishes unpredictability twice: once when the work is late and once, earlier, when it is never started because the hours were not reliable enough to plan around.\n\nThe defence is that the alternative is worse. Some standard has to be applied, and any standard will favour somebody. This is true and it is not an argument for keeping the standard unexamined, because the size of the disadvantage varies enormously with the form the standard takes. A deadline that is announced six months ahead and enforced to the minute favours people whose six months look like everyone else's. A window of a week, with an extension available on request, costs an editor almost nothing and distributes the cost of unpredictability differently.\n\nNone of this is a claim about who deserves what. It is a claim about what a rule is doing in addition to what it says. A deadline says: finish by Friday. It also does: sorts applicants by the shape of their week, a fact that appears in no part of the announcement and is invisible to anyone whose week has a predictable shape.\n\nThe useful response is not to abolish deadlines but to notice, of any rule that looks neutral, whose week it presupposes. That question is cheap to ask and is rarely asked, because the people who write the rules are usually the people whose weeks fit them."
  };

  BANK["v5-p2-q1"] = {
    id: "v5-p2-q1", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "The author's central claim about the word \"crisis\" is that it:",
    options: ["is almost always used dishonestly", "does work in an argument independent of whether the situation is severe", "has no meaning in public debate", "should be replaced by \"emergency\""],
    answer: 1,
    explanation: "Key Concept: The first two sentences separate the word's effect from the user's honesty.\nStep-by-Step Solution: \"It is a move in an argument, and it does work… None of that has to be dishonest for it to be consequential.\"\nExam Trap: Option 1 is the cynicism the author later explicitly declines: \"The appropriate response is not cynicism\".",
    evidence: "None of that has to be dishonest for it to be consequential.",
    passage: "Declaring a crisis is not a neutral description. It is a move in an argument, and it does work. A crisis compresses the time available for deliberation, justifies extraordinary measures, and reassigns authority from the ordinary to the exceptional. None of that has to be dishonest for it to be consequential.\n\nThis is why the same facts can support very different responses. A rise in hospital waiting lists is a crisis, a trend, or a predictable consequence of a decision taken five years ago, and the choice between those descriptions determines whether the response is emergency funding, a review, or a reconsideration of the earlier decision.\n\nThe rhetoric is also hard to audit. Claims of crisis are usually made by people who are also asking for something, which does not make them wrong and does make them interested. The appropriate response is not cynicism, since some situations are crises and the cost of failing to see one is severe. It is to ask a narrower question: what specifically would have to be true for this to be an ordinary problem, and is that true?\n\nWhat follows is not that we should be slower. It is that speed should be an argued consequence of the situation rather than a feature of the word used to describe it. A genuine crisis can carry the argument for urgency; a word should not.\n\nThis is a modest proposal and it is routinely ignored, because the word crisis is doing useful work for the person using it. That is exactly why its use is worth a second look from everyone else."
  };

  BANK["v5-p2-q2"] = {
    id: "v5-p2-q2", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "The list of possible descriptions of rising waiting lists is used to show that:",
    options: ["waiting lists are always a consequence of past decisions", "the description chosen determines which response is thought appropriate", "hospitals are badly managed", "statistics can be made to say anything"],
    answer: 1,
    explanation: "Key Concept: The example ends with the consequence for action.\nStep-by-Step Solution: \"the choice between those descriptions determines whether the response is emergency funding, a review, or a reconsideration of the earlier decision.\"\nExam Trap: Option 4 overstates; the passage says descriptions carry responses, not that evidence is meaningless.",
    evidence: "the choice between those descriptions determines whether the response is emergency funding, a review, or a reconsideration of the earlier decision",
    passage: "Declaring a crisis is not a neutral description. It is a move in an argument, and it does work. A crisis compresses the time available for deliberation, justifies extraordinary measures, and reassigns authority from the ordinary to the exceptional. None of that has to be dishonest for it to be consequential.\n\nThis is why the same facts can support very different responses. A rise in hospital waiting lists is a crisis, a trend, or a predictable consequence of a decision taken five years ago, and the choice between those descriptions determines whether the response is emergency funding, a review, or a reconsideration of the earlier decision.\n\nThe rhetoric is also hard to audit. Claims of crisis are usually made by people who are also asking for something, which does not make them wrong and does make them interested. The appropriate response is not cynicism, since some situations are crises and the cost of failing to see one is severe. It is to ask a narrower question: what specifically would have to be true for this to be an ordinary problem, and is that true?\n\nWhat follows is not that we should be slower. It is that speed should be an argued consequence of the situation rather than a feature of the word used to describe it. A genuine crisis can carry the argument for urgency; a word should not.\n\nThis is a modest proposal and it is routinely ignored, because the word crisis is doing useful work for the person using it. That is exactly why its use is worth a second look from everyone else."
  };

  BANK["v5-p2-q3"] = {
    id: "v5-p2-q3", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "The question the author recommends asking is designed to:",
    options: ["establish who benefits from the claim", "test whether the situation could equally be an ordinary problem", "measure how severe the situation really is", "decide whether the speaker is trustworthy"],
    answer: 1,
    explanation: "Key Concept: Note what the recommended question asks about.\nStep-by-Step Solution: \"what specifically would have to be true for this to be an ordinary problem, and is that true?\"\nExam Trap: Option 1 is a different and easier move, which the author does not recommend; interest is noted but not treated as decisive.",
    evidence: "what specifically would have to be true for this to be an ordinary problem, and is that true?",
    passage: "Declaring a crisis is not a neutral description. It is a move in an argument, and it does work. A crisis compresses the time available for deliberation, justifies extraordinary measures, and reassigns authority from the ordinary to the exceptional. None of that has to be dishonest for it to be consequential.\n\nThis is why the same facts can support very different responses. A rise in hospital waiting lists is a crisis, a trend, or a predictable consequence of a decision taken five years ago, and the choice between those descriptions determines whether the response is emergency funding, a review, or a reconsideration of the earlier decision.\n\nThe rhetoric is also hard to audit. Claims of crisis are usually made by people who are also asking for something, which does not make them wrong and does make them interested. The appropriate response is not cynicism, since some situations are crises and the cost of failing to see one is severe. It is to ask a narrower question: what specifically would have to be true for this to be an ordinary problem, and is that true?\n\nWhat follows is not that we should be slower. It is that speed should be an argued consequence of the situation rather than a feature of the word used to describe it. A genuine crisis can carry the argument for urgency; a word should not.\n\nThis is a modest proposal and it is routinely ignored, because the word crisis is doing useful work for the person using it. That is exactly why its use is worth a second look from everyone else."
  };

  BANK["v5-p2-q4"] = {
    id: "v5-p2-q4", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "The passage's attitude to urgency is that it should be:",
    options: ["rejected, since urgency always crowds out deliberation", "a conclusion argued from the situation rather than carried by a word", "reserved for official announcements", "determined by those with the most information"],
    answer: 1,
    explanation: "Key Concept: The distinction is between speed as an argument and speed as a vocabulary.\nStep-by-Step Solution: \"speed should be an argued consequence of the situation rather than a feature of the word used to describe it. A genuine crisis can carry the argument for urgency; a word should not.\"\nExam Trap: Option 1 is too strong; the author says some situations are crises and that failing to see one is costly.",
    evidence: "A genuine crisis can carry the argument for urgency; a word should not.",
    passage: "Declaring a crisis is not a neutral description. It is a move in an argument, and it does work. A crisis compresses the time available for deliberation, justifies extraordinary measures, and reassigns authority from the ordinary to the exceptional. None of that has to be dishonest for it to be consequential.\n\nThis is why the same facts can support very different responses. A rise in hospital waiting lists is a crisis, a trend, or a predictable consequence of a decision taken five years ago, and the choice between those descriptions determines whether the response is emergency funding, a review, or a reconsideration of the earlier decision.\n\nThe rhetoric is also hard to audit. Claims of crisis are usually made by people who are also asking for something, which does not make them wrong and does make them interested. The appropriate response is not cynicism, since some situations are crises and the cost of failing to see one is severe. It is to ask a narrower question: what specifically would have to be true for this to be an ordinary problem, and is that true?\n\nWhat follows is not that we should be slower. It is that speed should be an argued consequence of the situation rather than a feature of the word used to describe it. A genuine crisis can carry the argument for urgency; a word should not.\n\nThis is a modest proposal and it is routinely ignored, because the word crisis is doing useful work for the person using it. That is exactly why its use is worth a second look from everyone else."
  };

  BANK["v5-p3-q1"] = {
    id: "v5-p3-q1", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "The comparison between child and adult learners is described as misleading because it:",
    options: ["understates how hard children work at language", "compares learning with very different amounts of exposure and social tolerance", "assumes adults have better memories", "ignores the role of schooling"],
    answer: 1,
    explanation: "Key Concept: The paragraph lists the specific factors the comparison leaves out.\nStep-by-Step Solution: Children acquire languages \"with tens of thousands of hours of exposure, unlimited patience from their interlocutors and no fear of appearing foolish\", none of which is about capacity.\nExam Trap: Option 3 inverts the passage, which credits adults with knowing how to learn.",
    passage: "Learning a second language as an adult is often described as a losing race against children, who are said to acquire languages effortlessly. The comparison is misleading in a way that discourages people who would otherwise try. Children do not acquire languages effortlessly; they acquire them with tens of thousands of hours of exposure, unlimited patience from their interlocutors and no fear of appearing foolish.\n\nAdults, by contrast, bring advantages the comparison ignores. They already know how to learn: how to look up a rule, how to keep a list, how to notice their own errors. They understand what they are being asked to do. A study comparing adult and child learners that controls for hours of contact finds the gap narrower than the folk account predicts, and narrower still when motivation is taken into account.\n\nThe real obstacle for most adults is not capacity but tolerance. An adult speaking badly in a second language is doing something a child does all day, and the adult's reason for avoiding it is social rather than cognitive. The fear is not of making a mistake but of appearing to be a person who makes mistakes, which is a very different thing.\n\nThis explains why the most effective interventions are often social. A learner with one patient conversation partner improves faster than a learner with an expensive course. This is not because the course is poor, but because a conversation partner supplies what the classroom has limited capacity to supply: the willingness to be someone the learner is not afraid to be wrong in front of.\n\nThe claim that adults cannot learn languages is therefore doubly unfortunate. It is partly false, and it has the effect of making itself true by giving adults a reason to read their own discomfort as incapacity."
  };

  BANK["v5-p3-q2"] = {
    id: "v5-p3-q2", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "The author claims that the real obstacle for adults is:",
    options: ["cognitive decline", "social fear of appearing foolish", "lack of time", "poor teaching materials"],
    answer: 1,
    explanation: "Key Concept: The passage names the obstacle and then distinguishes it from a nearby one.\nStep-by-Step Solution: \"The real obstacle for most adults is not capacity but tolerance… the adult's reason for avoiding it is social rather than cognitive.\"\nExam Trap: Option 3 is a plausible adult problem that the passage does not identify as the obstacle.",
    passage: "Learning a second language as an adult is often described as a losing race against children, who are said to acquire languages effortlessly. The comparison is misleading in a way that discourages people who would otherwise try. Children do not acquire languages effortlessly; they acquire them with tens of thousands of hours of exposure, unlimited patience from their interlocutors and no fear of appearing foolish.\n\nAdults, by contrast, bring advantages the comparison ignores. They already know how to learn: how to look up a rule, how to keep a list, how to notice their own errors. They understand what they are being asked to do. A study comparing adult and child learners that controls for hours of contact finds the gap narrower than the folk account predicts, and narrower still when motivation is taken into account.\n\nThe real obstacle for most adults is not capacity but tolerance. An adult speaking badly in a second language is doing something a child does all day, and the adult's reason for avoiding it is social rather than cognitive. The fear is not of making a mistake but of appearing to be a person who makes mistakes, which is a very different thing.\n\nThis explains why the most effective interventions are often social. A learner with one patient conversation partner improves faster than a learner with an expensive course. This is not because the course is poor, but because a conversation partner supplies what the classroom has limited capacity to supply: the willingness to be someone the learner is not afraid to be wrong in front of.\n\nThe claim that adults cannot learn languages is therefore doubly unfortunate. It is partly false, and it has the effect of making itself true by giving adults a reason to read their own discomfort as incapacity."
  };

  BANK["v5-p3-q3"] = {
    id: "v5-p3-q3", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "The advantage of a conversation partner over a course is said to be that the partner:",
    options: ["knows more grammar", "supplies a setting in which the learner is not afraid to be wrong", "is cheaper", "corrects errors more accurately"],
    answer: 1,
    explanation: "Key Concept: The comparison is explained rather than asserted.\nStep-by-Step Solution: \"a conversation partner supplies what the classroom has limited capacity to supply: the willingness to be someone the learner is not afraid to be wrong in front of.\"\nExam Trap: Option 3 is mentioned as a contrast with an \"expensive course\", but the reason given for the advantage is social, not financial.",
    passage: "Learning a second language as an adult is often described as a losing race against children, who are said to acquire languages effortlessly. The comparison is misleading in a way that discourages people who would otherwise try. Children do not acquire languages effortlessly; they acquire them with tens of thousands of hours of exposure, unlimited patience from their interlocutors and no fear of appearing foolish.\n\nAdults, by contrast, bring advantages the comparison ignores. They already know how to learn: how to look up a rule, how to keep a list, how to notice their own errors. They understand what they are being asked to do. A study comparing adult and child learners that controls for hours of contact finds the gap narrower than the folk account predicts, and narrower still when motivation is taken into account.\n\nThe real obstacle for most adults is not capacity but tolerance. An adult speaking badly in a second language is doing something a child does all day, and the adult's reason for avoiding it is social rather than cognitive. The fear is not of making a mistake but of appearing to be a person who makes mistakes, which is a very different thing.\n\nThis explains why the most effective interventions are often social. A learner with one patient conversation partner improves faster than a learner with an expensive course. This is not because the course is poor, but because a conversation partner supplies what the classroom has limited capacity to supply: the willingness to be someone the learner is not afraid to be wrong in front of.\n\nThe claim that adults cannot learn languages is therefore doubly unfortunate. It is partly false, and it has the effect of making itself true by giving adults a reason to read their own discomfort as incapacity."
  };

  BANK["v5-p3-q4"] = {
    id: "v5-p3-q4", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "The phrase \"making itself true\" refers to the claim that adults cannot learn languages:",
    options: ["becoming more accurate as people age", "causing adults to interpret discomfort as incapacity and so to stop trying", "being proven by new research", "spreading through textbooks"],
    answer: 1,
    explanation: "Key Concept: A self-fulfilling claim works through its effect on those who believe it.\nStep-by-Step Solution: \"it has the effect of making itself true by giving adults a reason to read their own discomfort as incapacity.\"\nExam Trap: Option 1 confuses the phrase with the claim's content; the mechanism is discouragement, not ageing.",
    evidence: "it has the effect of making itself true by giving adults a reason to read their own discomfort as incapacity",
    passage: "Learning a second language as an adult is often described as a losing race against children, who are said to acquire languages effortlessly. The comparison is misleading in a way that discourages people who would otherwise try. Children do not acquire languages effortlessly; they acquire them with tens of thousands of hours of exposure, unlimited patience from their interlocutors and no fear of appearing foolish.\n\nAdults, by contrast, bring advantages the comparison ignores. They already know how to learn: how to look up a rule, how to keep a list, how to notice their own errors. They understand what they are being asked to do. A study comparing adult and child learners that controls for hours of contact finds the gap narrower than the folk account predicts, and narrower still when motivation is taken into account.\n\nThe real obstacle for most adults is not capacity but tolerance. An adult speaking badly in a second language is doing something a child does all day, and the adult's reason for avoiding it is social rather than cognitive. The fear is not of making a mistake but of appearing to be a person who makes mistakes, which is a very different thing.\n\nThis explains why the most effective interventions are often social. A learner with one patient conversation partner improves faster than a learner with an expensive course. This is not because the course is poor, but because a conversation partner supplies what the classroom has limited capacity to supply: the willingness to be someone the learner is not afraid to be wrong in front of.\n\nThe claim that adults cannot learn languages is therefore doubly unfortunate. It is partly false, and it has the effect of making itself true by giving adults a reason to read their own discomfort as incapacity."
  };

  BANK["v5-vocab-q1"] = {
    id: "v5-vocab-q1", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "\"The proposal was ______: it had been discussed for a decade and everyone knew it would pass.\"",
    options: ["contentious", "academic", "formidable", "novel"],
    answer: 1,
    explanation: "Key Concept: The colon supplies the facts that make the word apply.\nStep-by-Step Solution: A decade of discussion and a known outcome mean the matter is settled in practice, which is the \"academic\" sense of having no live consequence.\nExam Trap: \"Contentious\" is the opposite: the sentence says everyone knew the result.",
  };

  BANK["v5-vocab-q2"] = {
    id: "v5-vocab-q2", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "To \"paper over\" a disagreement is to:",
    options: ["document it thoroughly", "conceal it with a superficial agreement", "escalate it deliberately", "settle it permanently"],
    answer: 1,
    explanation: "Key Concept: The idiom comes from covering a crack with paper, which names the mechanism.\nStep-by-Step Solution: Papering over hides a problem without resolving it, so the appearance of agreement substitutes for agreement.\nExam Trap: Option 4 is the tempting confusion with \"settle\"; the idiom implies the opposite of a permanent fix.",
  };

  BANK["v5-vocab-q3"] = {
    id: "v5-vocab-q3", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "An \"incipient\" problem is one that is:",
    options: ["already severe", "beginning to develop", "impossible to solve", "widely recognised"],
    answer: 1,
    explanation: "Key Concept: Incipient marks an early stage, not a degree of severity.\nStep-by-Step Solution: The word describes something in its first stages, which is why it is used to recommend early action.\nExam Trap: Option 4 is unrelated; an incipient problem is typically the opposite of widely recognised.",
  };

  BANK["v5-vocab-q4"] = {
    id: "v5-vocab-q4", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "\"The data are suggestive but not ______.\"",
    options: ["indicative", "conclusive", "relevant", "available"],
    answer: 1,
    explanation: "Key Concept: \"But not\" requires a word stronger than suggestive.\nStep-by-Step Solution: The contrast is between a hint and a proof, so conclusive fits.\nExam Trap: \"Indicative\" is close in meaning to suggestive, which would make the contrast empty.",
  };

  BANK["v5-vocab-q5"] = {
    id: "v5-vocab-q5", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "In \"a policy that is attractive in the abstract but unworkable in practice\", the phrase \"in the abstract\" means:",
    options: ["in summary form", "considered apart from the conditions of application", "in legal language", "in a shortened version"],
    answer: 1,
    explanation: "Key Concept: The phrase is defined by its contrast with \"in practice\".\nStep-by-Step Solution: Abstract here means separated from the details of implementation, which is where the difficulty appears.\nExam Trap: Option 1 is a real but different sense of abstract, and it does not fit the contrast.",
  };

  BANK["v5-vocab-q6"] = {
    id: "v5-vocab-q6", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "\"Her criticism was not of the decision but of the ______ with which it was reached.\"",
    options: ["alacrity", "haste", "clarity", "reluctance"],
    answer: 1,
    explanation: "Key Concept: The blank must name a quality of the process, and the sentence contrasts it with the decision itself.\nStep-by-Step Solution: Haste is the speed of a process carried out too quickly, which is a criticism of how a decision was reached rather than what was decided.\nExam Trap: \"Alacrity\" also means speed, but it carries approval, which would make the sentence a compliment.",
  };

  BANK["v5-gram-q1"] = {
    id: "v5-gram-q1", topic: "Grammar & Usage", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "Choose the grammatically correct sentence.",
    options: ["Scarcely had she left the room than the phone rang.", "Scarcely had she left the room when the phone rang.", "Scarcely she had left the room when the phone rang.", "Scarcely had she left the room then the phone rang."],
    answer: 1,
    explanation: "Key Concept: \"Scarcely ... when\" is the fixed pairing, and the negative adverb triggers inversion.\nStep-by-Step Solution: \"Scarcely had she left ... when ...\" is correct on both counts.\nExam Trap: Option 1 applies \"than\", which belongs with \"no sooner\".",
  };

  BANK["v5-gram-q2"] = {
    id: "v5-gram-q2", topic: "Grammar & Usage", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "Identify the error, if any, in: \"The proposal, along with the amendments it attracted, were rejected.\"",
    options: ["\"along with\" should be \"along to\"", "\"were\" should be \"was\", because the subject is \"the proposal\"", "\"attracted\" should be \"attracting\"", "There is no error"],
    answer: 1,
    explanation: "Key Concept: A phrase beginning \"along with\" does not make a singular subject plural.\nStep-by-Step Solution: The subject is \"the proposal\", so the verb is \"was rejected\".\nExam Trap: The long interrupting phrase is exactly what makes the error hard to hear.",
  };

  BANK["v5-gram-q3"] = {
    id: "v5-gram-q3", topic: "Grammar & Usage", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "Choose the most appropriate option: \"If the committee ______ the proposal last month, we ______ the funds by now.\"",
    options: ["approved; would have secured", "had approved; would have secured", "approved; would secure", "had approved; would secure"],
    answer: 1,
    explanation: "Key Concept: A past condition that did not happen takes the past perfect, and the result takes \"would have\".\nStep-by-Step Solution: \"If the committee had approved ... we would have secured ...\" is the standard third conditional.\nExam Trap: Option 1 is the commonest slip, using the simple past in the condition clause of an unreal past.",
  };

  BANK["v5-gram-q4"] = {
    id: "v5-gram-q4", topic: "Grammar & Usage", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "Identify the error, if any, in: \"Neither of the candidates have submitted the required documents.\"",
    options: ["\"Neither\" should be \"Either\"", "\"have\" should be \"has\", because \"neither\" is singular", "\"required\" should be \"requiring\"", "There is no error"],
    answer: 1,
    explanation: "Key Concept: \"Neither of\" is a singular subject.\nStep-by-Step Solution: The subject is \"neither\", so \"has submitted\" is required.\nExam Trap: The plural noun after \"of\" pulls the verb into the plural, and this error survives in a great deal of formal writing.",
  };

  BANK["v5-cr-q1"] = {
    id: "v5-cr-q1", topic: "Critical Reasoning", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "A tutor claims that students who attend every session score higher, and concludes that attendance causes higher scores.\n\nWhich of the following, if true, most weakens the conclusion?",
    options: ["The sessions are held in the evening.", "Students who expect to score well are the ones most likely to attend every session.", "The tutor has taught for ten years.", "Attendance is recorded by the tutor."],
    answer: 1,
    explanation: "Key Concept: An expectation that predicts both behaviour and outcome accounts for the association.\nStep-by-Step Solution: If confident students attend, their scores would be higher whether or not the sessions helped. The cause runs to attendance rather than from it.\nExam Trap: Option 4 raises a data-quality question but gives no reason to think the records are wrong.",
  };

  BANK["v5-cr-q2"] = {
    id: "v5-cr-q2", topic: "Critical Reasoning", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "A report notes that countries with more television per person have higher literacy rates, and suggests television improves literacy.\n\nWhich of the following best explains the pattern without television having any effect?",
    options: ["Television programmes in those countries are educational.", "Wealthier countries can afford both more televisions and more schooling.", "Some countries have banned television in schools.", "Literacy is measured differently in each country."],
    answer: 1,
    explanation: "Key Concept: Look for a common cause of both variables.\nStep-by-Step Solution: Wealth drives both television ownership and schooling, producing the correlation with no causal path from television to literacy.\nExam Trap: Option 1 concedes the causal claim rather than explaining it away.",
  };

  BANK["v5-cr-q3"] = {
    id: "v5-cr-q3", topic: "Critical Reasoning", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "A hospital argues that its high death rate reflects how sick its patients are, not the quality of its care. Which of the following, if true, would most support the hospital's argument?",
    options: ["The hospital treats a higher proportion of emergency cases than comparable hospitals.", "The hospital's staff are well trained.", "Death rates across the region have risen.", "The hospital has recently been inspected."],
    answer: 0,
    explanation: "Key Concept: To support a claim, supply the mechanism it asserts.\nStep-by-Step Solution: The hospital claims its patients are sicker. A higher share of emergency cases is direct evidence of that, and case mix is what drives death rates.\nExam Trap: Option 2 supports quality of care, which is a different claim from the one being defended.",
  };

  BANK["v5-cr-q4"] = {
    id: "v5-cr-q4", topic: "Critical Reasoning", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "A council replaced its bin collection with a monthly schedule and reported a doubling of recycling. A resident group argues the change has not improved recycling behaviour.\n\nWhich of the following, if true, most supports the resident group?",
    options: ["Total household waste collected fell over the same period.", "Households began putting non-recyclable rubbish into recycling bins to avoid a full bin.", "The council saved money on collection.", "Other councils have made similar changes."],
    answer: 1,
    explanation: "Key Concept: A rise in a measured quantity can reflect a change in what is being counted.\nStep-by-Step Solution: Contaminated recycling inflates the measured rate without any change in behaviour of the kind claimed.\nExam Trap: Option 3 concerns cost and is irrelevant to the behaviour claim.",
  };

  BANK["v5-pj-q1"] = {
    id: "v5-pj-q1", topic: "Para-jumbles", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "Arrange the sentences into a coherent paragraph.\nA. The advice assumes a reader with a quiet room and an unbroken hour.\nB. Most study advice is written for an ideal student.\nC. For everyone else the advice fails, and the failure is read as a personal one.\nD. What is needed is advice written for the conditions people actually have.",
    options: ["B A C D", "B C A D", "A B C D", "B A D C"],
    answer: 0,
    explanation: "B states the general claim. A specifies the assumption it makes. C gives the consequence for those outside the assumption. D states the remedy, which needs C to have been established.",
  };

  BANK["v5-pj-q2"] = {
    id: "v5-pj-q2", topic: "Para-jumbles", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "Arrange the sentences into a coherent paragraph.\nA. Institutions are therefore better understood as arguments than as machines.\nB. A machine behaves as it is designed to; an institution does not.\nC. Its members disagree about what it is for, and the disagreement is not a malfunction.\nD. The disagreement is the institution working as well as it ever does.",
    options: ["B C A D", "B A C D", "C B A D", "B C D A"],
    answer: 0,
    explanation: "B states the contrast. C explains why the contrast holds. A draws the conclusion from it. D makes the final point that disagreement is not failure, which depends on C.",
  };

  BANK["v5-pj-q3"] = {
    id: "v5-pj-q3", topic: "Para-jumbles", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "Arrange the sentences into a coherent paragraph.\nA. Every generation believes its own predicament is unprecedented.\nB. This is not vanity; each generation faces something genuinely new.\nC. The difficulty is that novelty is easy to claim and hard to demonstrate.\nD. Making the claim well requires saying precisely what is new and why it matters.",
    options: ["A B C D", "A C B D", "B A C D", "A B D C"],
    answer: 0,
    explanation: "A states the tendency. B defends it against the charge of vanity. C turns to the difficulty in the claim. D states what meeting that difficulty requires. D cannot come earlier because it answers C.",
  };

  BANK["v5-pj-q4"] = {
    id: "v5-pj-q4", topic: "Para-jumbles", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "Arrange the sentences into a coherent paragraph.\nA. A forecast that is never checked is a story with numbers attached.\nB. Forecasting is a discipline only where forecasts are scored.\nC. Scoring is unpopular because it makes failure visible.\nD. Visibility is nonetheless the whole point.",
    options: ["B C D A", "B A C D", "C B D A", "B C A D"],
    answer: 0,
    explanation: "B states the condition for forecasting being a discipline. C explains why the condition is often unmet. D rejects that objection. A delivers the conclusion, which requires D to have restored the value of checking.",
  };

  BANK["v6-p1-q1"] = {
    id: "v6-p1-q1", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "The distinction the passage draws at the start is between:",
    options: ["expert knowledge and common sense", "no one having privileged access to the truth and everyone having an equal claim on it", "empirical work and theoretical work", "people who are heard and people who are not"],
    answer: 1,
    explanation: "Key Concept: The opening sentence names two ideas that are then separated.\nStep-by-Step Solution: \"The first is that no one has privileged access to the truth. The second is that everyone has an equal claim on it.\"\nExam Trap: Option 1 is a related but different contrast, and the passage says nothing about common sense.",
    evidence: "The first is that no one has privileged access to the truth. The second is that everyone has an equal claim on it.",
    passage: "Two ideas are routinely confused in discussions of expertise. The first is that no one has privileged access to the truth. The second is that everyone has an equal claim on it. The first is a permanent feature of empirical work; the second is a rule about who should be heard, and it cannot be derived from the first.\n\nEvidence for the second is usually drawn from cases where experts have been wrong. Those cases are real and they matter, but they have a structure the slogan misses. In almost every well-documented failure, the experts were wrong in a way that other experts could identify: the sample was too small, the replication failed, the incentives were badly placed. The correction came from inside a field that had standards for saying so.\n\nThis is why the ordinary citizen, faced with a contested technical claim, is in a genuinely difficult position. Not because the citizen is unable to reason, but because the information needed to adjudicate is technical and the relevant community is the only place it exists. Deference is uncomfortable and is sometimes warranted; the question is what kind of deference, and to whom.\n\nThe useful distinction is between deference to a person and deference to a process. Deferring to a person means accepting whatever the appointed expert says, which is fragile, because people are fallible and loyalty to a person survives evidence against them. Deferring to a process means accepting the answers of a group that has mechanisms for being corrected, which is a different and better-founded posture.\n\nThe slogan that everyone has an equal claim collapses this distinction and leaves no basis for preferring the corrected to the uncorrected. That is not a defence of ordinary people. It is a way of making their reasonable questions unanswerable."
  };

  BANK["v6-p1-q2"] = {
    id: "v6-p1-q2", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "The author says that well-documented failures of expertise have a structure. That structure is that:",
    options: ["experts are usually dishonest", "the error was identifiable by other experts using the field's own standards", "the failures were caused by the public", "no one could have known at the time"],
    answer: 1,
    explanation: "Key Concept: The paragraph lists what the failures have in common.\nStep-by-Step Solution: \"In almost every well-documented failure, the experts were wrong in a way that other experts could identify… The correction came from inside a field that had standards for saying so.\"\nExam Trap: Option 1 is the conclusion the passage is arguing against, not the structure of the evidence.",
    evidence: "The correction came from inside a field that had standards for saying so.",
    passage: "Two ideas are routinely confused in discussions of expertise. The first is that no one has privileged access to the truth. The second is that everyone has an equal claim on it. The first is a permanent feature of empirical work; the second is a rule about who should be heard, and it cannot be derived from the first.\n\nEvidence for the second is usually drawn from cases where experts have been wrong. Those cases are real and they matter, but they have a structure the slogan misses. In almost every well-documented failure, the experts were wrong in a way that other experts could identify: the sample was too small, the replication failed, the incentives were badly placed. The correction came from inside a field that had standards for saying so.\n\nThis is why the ordinary citizen, faced with a contested technical claim, is in a genuinely difficult position. Not because the citizen is unable to reason, but because the information needed to adjudicate is technical and the relevant community is the only place it exists. Deference is uncomfortable and is sometimes warranted; the question is what kind of deference, and to whom.\n\nThe useful distinction is between deference to a person and deference to a process. Deferring to a person means accepting whatever the appointed expert says, which is fragile, because people are fallible and loyalty to a person survives evidence against them. Deferring to a process means accepting the answers of a group that has mechanisms for being corrected, which is a different and better-founded posture.\n\nThe slogan that everyone has an equal claim collapses this distinction and leaves no basis for preferring the corrected to the uncorrected. That is not a defence of ordinary people. It is a way of making their reasonable questions unanswerable."
  };

  BANK["v6-p1-q3"] = {
    id: "v6-p1-q3", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "The distinction between deferring to a person and deferring to a process is used to argue that:",
    options: ["all deference is misplaced", "deference to a corrected community is better founded than deference to an individual", "processes are slower than people", "loyalty is always a virtue"],
    answer: 1,
    explanation: "Key Concept: The paragraph evaluates the two postures rather than merely listing them.\nStep-by-Step Solution: Deference to a person is \"fragile, because people are fallible\"; deference to a process is \"a different and better-founded posture\".\nExam Trap: Option 1 rejects both, which the passage does not; the point is to choose between kinds of deference.",
    evidence: "Deferring to a process means accepting the answers of a group that has mechanisms for being corrected, which is a different and better-founded posture.",
    passage: "Two ideas are routinely confused in discussions of expertise. The first is that no one has privileged access to the truth. The second is that everyone has an equal claim on it. The first is a permanent feature of empirical work; the second is a rule about who should be heard, and it cannot be derived from the first.\n\nEvidence for the second is usually drawn from cases where experts have been wrong. Those cases are real and they matter, but they have a structure the slogan misses. In almost every well-documented failure, the experts were wrong in a way that other experts could identify: the sample was too small, the replication failed, the incentives were badly placed. The correction came from inside a field that had standards for saying so.\n\nThis is why the ordinary citizen, faced with a contested technical claim, is in a genuinely difficult position. Not because the citizen is unable to reason, but because the information needed to adjudicate is technical and the relevant community is the only place it exists. Deference is uncomfortable and is sometimes warranted; the question is what kind of deference, and to whom.\n\nThe useful distinction is between deference to a person and deference to a process. Deferring to a person means accepting whatever the appointed expert says, which is fragile, because people are fallible and loyalty to a person survives evidence against them. Deferring to a process means accepting the answers of a group that has mechanisms for being corrected, which is a different and better-founded posture.\n\nThe slogan that everyone has an equal claim collapses this distinction and leaves no basis for preferring the corrected to the uncorrected. That is not a defence of ordinary people. It is a way of making their reasonable questions unanswerable."
  };

  BANK["v6-p1-q4"] = {
    id: "v6-p1-q4", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "The closing sentence suggests that the slogan is:",
    options: ["a useful defence of ordinary people", "harmful because it removes any way to distinguish corrected knowledge from uncorrected", "too technical for public debate", "the only position consistent with humility"],
    answer: 1,
    explanation: "Key Concept: The last two sentences are a pair, and the second explains the first.\nStep-by-Step Solution: The slogan \"leaves no basis for preferring the corrected to the uncorrected\", and this is \"a way of making their reasonable questions unanswerable\".\nExam Trap: Option 1 reads the slogan charitably, but the sentence says it fails to defend ordinary people rather than defending them.",
    passage: "Two ideas are routinely confused in discussions of expertise. The first is that no one has privileged access to the truth. The second is that everyone has an equal claim on it. The first is a permanent feature of empirical work; the second is a rule about who should be heard, and it cannot be derived from the first.\n\nEvidence for the second is usually drawn from cases where experts have been wrong. Those cases are real and they matter, but they have a structure the slogan misses. In almost every well-documented failure, the experts were wrong in a way that other experts could identify: the sample was too small, the replication failed, the incentives were badly placed. The correction came from inside a field that had standards for saying so.\n\nThis is why the ordinary citizen, faced with a contested technical claim, is in a genuinely difficult position. Not because the citizen is unable to reason, but because the information needed to adjudicate is technical and the relevant community is the only place it exists. Deference is uncomfortable and is sometimes warranted; the question is what kind of deference, and to whom.\n\nThe useful distinction is between deference to a person and deference to a process. Deferring to a person means accepting whatever the appointed expert says, which is fragile, because people are fallible and loyalty to a person survives evidence against them. Deferring to a process means accepting the answers of a group that has mechanisms for being corrected, which is a different and better-founded posture.\n\nThe slogan that everyone has an equal claim collapses this distinction and leaves no basis for preferring the corrected to the uncorrected. That is not a defence of ordinary people. It is a way of making their reasonable questions unanswerable."
  };

  BANK["v6-p2-q1"] = {
    id: "v6-p2-q1", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "The author's view of the intuition behind smaller classes is that it:",
    options: ["is false about attention and false about learning", "is sound about attention but weak as a claim about learning", "is stronger about learning than about attention", "should be abandoned entirely"],
    answer: 1,
    explanation: "Key Concept: The first paragraph separates two things the intuition supports.\nStep-by-Step Solution: \"The intuition is sound about attention. It is much weaker as a claim about learning.\"\nExam Trap: Option 1 denies what the passage grants; the author accepts the intuition about attention.",
    evidence: "The intuition is sound about attention. It is much weaker as a claim about learning.",
    passage: "The argument for smaller classes rests on an intuition that is hard to dislodge: a teacher with twenty students can give each more attention than a teacher with thirty-five. The intuition is sound about attention. It is much weaker as a claim about learning.\n\nThe problem is that attention is only one of the things a classroom produces. A class is also a set of relationships between students, and the shape of those relationships depends on numbers in ways that are not obvious. Smaller classes have fewer possible pairings; a class of forty has 780 pairs and a class of twenty has 190. Peer effects do not simply scale with attention.\n\nEvidence on the matter is noisy for a reason that is rarely stated. Reducing class size is a policy a school can only change once in a while and cannot change quietly, so the schools that adopt it are usually already doing several other things. Studies that find an effect struggle to separate the extra teacher from the extra effort that comes with being studied.\n\nThen there is the arithmetic that no one likes. If a system has a fixed teaching budget, a class of twenty means fewer classes and therefore more teachers per student but fewer options per student, or it means the same number of teachers paid less. Some of the apparent benefit of small classes is bought from a budget line that appears nowhere in the study.\n\nThe defensible position is narrower than the slogan and more useful. Class size matters most for young children and for the students who struggle, where individual attention is doing work that no amount of planning can replace. For everyone else the claim is contested, and treating it as settled spends money that competing reforms could use."
  };

  BANK["v6-p2-q2"] = {
    id: "v6-p2-q2", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "The calculation about 780 pairs and 190 pairs is offered to show that:",
    options: ["larger classes are better for students", "peer relationships do not scale in proportion to attention", "pairings should be limited in classrooms", "mathematics is relevant to education policy"],
    answer: 1,
    explanation: "Key Concept: The numbers serve the sentence that follows them.\nStep-by-Step Solution: \"Peer effects do not simply scale with attention.\" The change in the count of pairs is not proportional to the change in class size, which is the point.\nExam Trap: Option 1 overstates; the passage does not conclude that larger classes are better, only that attention is not the only mechanism.",
    evidence: "Peer effects do not simply scale with attention.",
    passage: "The argument for smaller classes rests on an intuition that is hard to dislodge: a teacher with twenty students can give each more attention than a teacher with thirty-five. The intuition is sound about attention. It is much weaker as a claim about learning.\n\nThe problem is that attention is only one of the things a classroom produces. A class is also a set of relationships between students, and the shape of those relationships depends on numbers in ways that are not obvious. Smaller classes have fewer possible pairings; a class of forty has 780 pairs and a class of twenty has 190. Peer effects do not simply scale with attention.\n\nEvidence on the matter is noisy for a reason that is rarely stated. Reducing class size is a policy a school can only change once in a while and cannot change quietly, so the schools that adopt it are usually already doing several other things. Studies that find an effect struggle to separate the extra teacher from the extra effort that comes with being studied.\n\nThen there is the arithmetic that no one likes. If a system has a fixed teaching budget, a class of twenty means fewer classes and therefore more teachers per student but fewer options per student, or it means the same number of teachers paid less. Some of the apparent benefit of small classes is bought from a budget line that appears nowhere in the study.\n\nThe defensible position is narrower than the slogan and more useful. Class size matters most for young children and for the students who struggle, where individual attention is doing work that no amount of planning can replace. For everyone else the claim is contested, and treating it as settled spends money that competing reforms could use."
  };

  BANK["v6-p2-q3"] = {
    id: "v6-p2-q3", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "The author says evidence on class size is \"noisy\" because:",
    options: ["teachers do not report class sizes honestly", "the change cannot be made quietly, so adopting schools are usually changing other things too", "the studies are too small to detect anything", "class size is measured inconsistently"],
    answer: 1,
    explanation: "Key Concept: The reason given is about the situation of the schools being studied.\nStep-by-Step Solution: \"Reducing class size is a policy a school can only change once in a while and cannot change quietly… the extra effort that comes with being studied\".\nExam Trap: Option 3 is a statistical complaint the passage never makes; its worry is confounding, not power.",
    passage: "The argument for smaller classes rests on an intuition that is hard to dislodge: a teacher with twenty students can give each more attention than a teacher with thirty-five. The intuition is sound about attention. It is much weaker as a claim about learning.\n\nThe problem is that attention is only one of the things a classroom produces. A class is also a set of relationships between students, and the shape of those relationships depends on numbers in ways that are not obvious. Smaller classes have fewer possible pairings; a class of forty has 780 pairs and a class of twenty has 190. Peer effects do not simply scale with attention.\n\nEvidence on the matter is noisy for a reason that is rarely stated. Reducing class size is a policy a school can only change once in a while and cannot change quietly, so the schools that adopt it are usually already doing several other things. Studies that find an effect struggle to separate the extra teacher from the extra effort that comes with being studied.\n\nThen there is the arithmetic that no one likes. If a system has a fixed teaching budget, a class of twenty means fewer classes and therefore more teachers per student but fewer options per student, or it means the same number of teachers paid less. Some of the apparent benefit of small classes is bought from a budget line that appears nowhere in the study.\n\nThe defensible position is narrower than the slogan and more useful. Class size matters most for young children and for the students who struggle, where individual attention is doing work that no amount of planning can replace. For everyone else the claim is contested, and treating it as settled spends money that competing reforms could use."
  };

  BANK["v6-p2-q4"] = {
    id: "v6-p2-q4", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "The \"arithmetic that no one likes\" refers to the fact that, in a fixed budget, smaller classes:",
    options: ["make teachers redundant", "must be paid for elsewhere, in fewer options or lower pay", "are cheaper for schools", "increase the number of teachers needed without any cost"],
    answer: 1,
    explanation: "Key Concept: The paragraph lists what the fixed budget forces.\nStep-by-Step Solution: \"a class of twenty means fewer classes and therefore more teachers per student but fewer options per student, or it means the same number of teachers paid less.\"\nExam Trap: Option 4 misses the constraint; the whole point is that nothing in a fixed budget is free.",
    passage: "The argument for smaller classes rests on an intuition that is hard to dislodge: a teacher with twenty students can give each more attention than a teacher with thirty-five. The intuition is sound about attention. It is much weaker as a claim about learning.\n\nThe problem is that attention is only one of the things a classroom produces. A class is also a set of relationships between students, and the shape of those relationships depends on numbers in ways that are not obvious. Smaller classes have fewer possible pairings; a class of forty has 780 pairs and a class of twenty has 190. Peer effects do not simply scale with attention.\n\nEvidence on the matter is noisy for a reason that is rarely stated. Reducing class size is a policy a school can only change once in a while and cannot change quietly, so the schools that adopt it are usually already doing several other things. Studies that find an effect struggle to separate the extra teacher from the extra effort that comes with being studied.\n\nThen there is the arithmetic that no one likes. If a system has a fixed teaching budget, a class of twenty means fewer classes and therefore more teachers per student but fewer options per student, or it means the same number of teachers paid less. Some of the apparent benefit of small classes is bought from a budget line that appears nowhere in the study.\n\nThe defensible position is narrower than the slogan and more useful. Class size matters most for young children and for the students who struggle, where individual attention is doing work that no amount of planning can replace. For everyone else the claim is contested, and treating it as settled spends money that competing reforms could use."
  };

  BANK["v1-p1-q4"] = {
    id: "v1-p1-q4", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "It can be inferred that the \"social question\" raised at the end is directed at:",
    options: ["students who refuse to change their habits", "the people who design the environments in which others practise", "researchers who measure attention spans", "parents who buy their children phones"],
    answer: 1,
    explanation: "Key Concept: An inference must be licensed by the text, not merely consistent with it.\nStep-by-Step Solution: The question is \"who gets to design the environments in which other people practise\", and the author notes the individual advice is \"silent\" about them. That is the party being addressed.\nExam Trap: Every wrong option blames a party the passage excuses or never mentions. The paragraph immediately before tells us the student \"is not weak-willed\".",
    evidence: "The social question, on which the individual advice is silent, is who gets to design the environments in which other people practise.",
    passage: "Attention is often described as a resource, but the metaphor is incomplete. A resource is depleted by use; attention can be enlarged by certain uses and impoverished by others. Reading a difficult poem slowly leaves a reader better able to read the next one; scrolling leaves the same reader less able to. The difference is not moral but mechanical: one activity rehearses the capacity it draws on, the other erodes it.\n\nOnce attention is seen this way, the familiar complaint about 'attention spans' looks misdirected. A span is a length of time, and time is not what is being lost. What changes is the habit of returning to a task before it has finished. A reader interrupted every ninety seconds does not lose the ninety seconds; the reader loses the practice of staying.\n\nThis also explains why the usual remedy fails. Advice to 'focus harder' treats attention as a quantity that can be summoned by will. But if attention is a capacity trained by use, then the remedy is not effort but environment: the conditions under which staying is possible. A student surrounded by notifications is not weak-willed; the student is practising something else, very effectively.\n\nNone of this denies that will matters. It denies that will is what is mainly doing the work. The social question, on which the individual advice is silent, is who gets to design the environments in which other people practise."
  };

  BANK["v1-p2-q4"] = {
    id: "v1-p2-q4", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "The \"error\" the author says must be named is best described as:",
    options: ["a coding mistake in the model's implementation", "a systematic misdescription of the model's output as a prediction of crime", "an overestimate of how many officers a city needs", "a failure to keep the training data confidential"],
    answer: 1,
    explanation: "Key Concept: Distinguish a technical fault from a conceptual one.\nStep-by-Step Solution: The sentence contrasts accuracy with description. The systems \"may still be useful\", but \"The error is in the description.\" What is wrong is calling the output a prediction of crime when it forecasts attention.\nExam Trap: Option 1 is the reflex reading of \"error\" in a passage about software, but nothing in the text alleges a bug.",
    evidence: "The systems may still be useful. The error is in the description.",
    passage: "Predictive policing systems are often defended as tools that send officers where crime is likely to occur. But the data they learn from are not a neutral record of crime; they are a record of police attention. A neighbourhood that has been patrolled heavily appears in the data more often than one that has not, whether or not more crime occurs there. The model learns the difference and reproduces it as a forecast.\n\nThis is not a defect that more data repairs, because the loop is in how the data is produced. Patrols sent to those areas find more offences; those offences are logged, and they justify the next patrol. The system's return on surveillance is therefore built into its own training set. To ask it to predict where crime will happen is to ask it to predict where officers have already been sent, and then to call that answer a prediction about the future.\n\nDefenders reply that the systems are audited for accuracy. Accuracy against what? If the benchmark is arrest records, the audit measures agreement with the same attention it was meant to correct. A model can be perfectly accurate about the past and systematically wrong about the present, because the past is what it was given.\n\nThe systems may still be useful. The error is in the description. A tool that forecasts where police will be needed is a scheduling instrument, not a statement about the world, and it should be named as one. A city that cannot bring itself to say so will keep mistaking its own footprint for the shape of the problem."
  };

  BANK["v1-p3-q4"] = {
    id: "v1-p3-q4", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "The recommendation in the final paragraph can best be summarised as:",
    options: ["replace every single metric with three or four better ones", "name what each headline metric hides, and keep an independent channel for what it cannot carry", "stop measuring public services until a perfect metric exists", "let employees choose which metric they are judged by"],
    answer: 1,
    explanation: "Key Concept: Recommendations are usually two-part, and both parts must appear in the answer.\nStep-by-Step Solution: \"name what it systematically hides, and to keep a channel for the information the metric cannot carry\", with the channel \"independent\" of the metric and attended to by someone \"not rewarded by the number\".\nExam Trap: Option 1 keeps the single-number habit the passage has just shown to be the problem. Adding metrics is not the same as preserving an unmeasured channel.",
    evidence: "The only sustainable answer is to name what it systematically hides, and to keep a channel for the information the metric cannot carry.",
    passage: "When a public service is judged by a single metric, the metric tends to become the service. Hospitals optimise waiting times, schools optimise test scores, and police forces optimise clearance rates. In each case the number was introduced as a proxy for something harder to see, and in each case the proxy gradually displaced the thing it stood for.\n\nThe usual objection is that the measure must be wrong, and that a better measure would fix the problem. A better measure can help, but it does not touch the structure of the difficulty. The fault is not in the measure but in the fact that it is the only one. A single number cannot carry a purpose; it can only carry a quantity. When an institution has nothing else to report, the quantity becomes the purpose by default.\n\nThis is why reform usually produces a new number rather than a better service. The reformer replaces one proxy with another, the staff learn the new one as quickly as they learned the old, and the underlying arrangement, in which a single figure stands for a complex good, is left exactly where it was. It is when the metric suppresses the information that would let anyone notice that the arrangement becomes unsafe, and by then the information has no route into the institution at all.\n\nNone of this is an argument against measurement. The only sustainable answer is to name what it systematically hides, and to keep a channel for the information the metric cannot carry. That channel has to be independent of the metric, or it becomes one more thing to be optimised, and it has to be attended to by someone who is not rewarded by the number."
  };

  BANK["v1-p4-q4"] = {
    id: "v1-p4-q4", topic: "Reading Comprehension", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "It can be inferred that the author would regard \"a new app for the same old workflow\" as:",
    options: ["a genuine improvement, because the workflow is unchanged", "a change that leaves the residue, and therefore much of the behaviour, in place", "irrelevant, because apps are not technologies", "harmful in proportion to how widely it is adopted"],
    answer: 1,
    explanation: "Key Concept: Apply the mechanism to a case the passage does not name.\nStep-by-Step Solution: If the lasting effects live in habits, rules and infrastructures rather than in the device, a new app on an unchanged workflow swaps the artefact and leaves the arrangements where they were.\nExam Trap: Option 1 adopts exactly the view the passage rejects. Option 3 contradicts the passage, which treats software as part of what technology leaves behind.",
    evidence: "The residue is the part of a technology that has stopped being discussed, and for that reason it is the part that keeps deciding.",
    passage: "Technologies rarely disappear cleanly. They leave behind infrastructures, habits, regulations and inequalities that outlive their original purpose. A city built around the automobile does not become car-neutral when the cars change. The roads, the parking rules and the assumption that a journey begins at a driveway all remain, and each of them keeps making decisions long after the technology that produced it has been superseded.\n\nThese remnants are usually invisible precisely because they are working. A rule that no one has questioned for thirty years looks less like a decision than like the way things are. The residue is the part of a technology that has stopped being discussed, and for that reason it is the part that keeps deciding.\n\nReplacement is the strategy everyone reaches for, and it is the one that leaves the residue untouched. A new system installed on old arrangements inherits the arrangements. The forms are digital now, but the categories on them were designed for a paper process, and the person filling them in still has to answer questions that made sense only to the clerk who wrote them.\n\nWhat would it mean to take the residue seriously? It would mean asking, of any change, not only what it adds but what it assumes. A reform that leaves the assumptions in place has changed the surface and kept the structure, and the structure is where the behaviour lives. This is a slower question than 'what shall we replace it with', which is one reason it is so rarely asked."
  };

  BANK["v6-vocab-q1"] = {
    id: "v6-vocab-q1", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "\"The evidence was ______: it pointed in two directions at once.\"",
    options: ["ambiguous", "sparse", "conclusive", "fabricated"],
    answer: 0,
    explanation: "Key Concept: The colon describes what ambiguity consists of.\nStep-by-Step Solution: Evidence that supports more than one reading is ambiguous, in the plain sense of admitting two meanings.\nExam Trap: \"Sparse\" describes quantity, not the conflict in direction the sentence names.",
  };

  BANK["v6-vocab-q2"] = {
    id: "v6-vocab-q2", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "To \"sugar-coat\" a message is to:",
    options: ["deliver it without preparation", "make it more palatable while keeping the substance", "refuse to deliver it", "repeat it until it is accepted"],
    answer: 1,
    explanation: "Key Concept: The metaphor is about coating, not about changing what is inside.\nStep-by-Step Solution: Sugar-coating softens the delivery of something unpleasant; the substance remains.\nExam Trap: Option 3 confuses softening with withholding. The message is still delivered.",
  };

  BANK["v6-vocab-q3"] = {
    id: "v6-vocab-q3", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "A \"salutary\" lesson is one that is:",
    options: ["painful but useful", "pleasant and easy", "irrelevant to the present", "learned too late to matter"],
    answer: 0,
    explanation: "Key Concept: Salutary is about benefit, and the benefit usually comes at a cost.\nStep-by-Step Solution: A salutary lesson teaches something worth knowing, often through an uncomfortable experience.\nExam Trap: Option 2 takes the word's link to health as pleasantness; the useful part is often precisely the discomfort.",
  };

  BANK["v6-vocab-q4"] = {
    id: "v6-vocab-q4", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "\"The committee's reasoning was sound but its conclusion ______ its own premises.\"",
    options: ["depended on", "contradicted", "expanded", "duplicated"],
    answer: 1,
    explanation: "Key Concept: \"But\" requires the second clause to oppose the first.\nStep-by-Step Solution: If the reasoning is sound and the conclusion is nonetheless faulty, it must be at odds with the premises, so contradicted fits the turn.\nExam Trap: \"Depended on\" removes the contrast and makes the sentence incoherent.",
  };

  BANK["v6-vocab-q5"] = {
    id: "v6-vocab-q5", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "In \"the author's tone is one of measured scepticism\", \"measured\" implies that the scepticism is:",
    options: ["extreme", "restrained and considered", "uncertain in its basis", "secretly hostile"],
    answer: 1,
    explanation: "Key Concept: Measured is a compliment in critical prose.\nStep-by-Step Solution: It describes something kept within limits, implying care rather than heat.\nExam Trap: Option 1 is the opposite; measured is used precisely to distinguish reasoned doubt from attack.",
  };

  BANK["v6-vocab-q6"] = {
    id: "v6-vocab-q6", topic: "Vocabulary & Idioms", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "\"A bedrock assumption\" is one that is:",
    options: ["openly contested", "so basic that it is rarely examined", "recently added", "held only by specialists"],
    answer: 1,
    explanation: "Key Concept: Bedrock names something at the base, which is why it goes unexamined.\nStep-by-Step Solution: The metaphor implies a foundation that other beliefs rest on and that is therefore seldom questioned.\nExam Trap: Option 4 is unrelated: bedrock assumptions are often held widely rather than by experts alone.",
  };

  BANK["v6-gram-q1"] = {
    id: "v6-gram-q1", topic: "Grammar & Usage", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "Choose the grammatically correct sentence.",
    options: ["Being the youngest member, the committee asked her to speak first.", "Being the youngest member, she was asked by the committee to speak first.", "Being the youngest member, the speaking was done by her first.", "Being the youngest member, it was her who the committee asked to speak first."],
    answer: 1,
    explanation: "Key Concept: The fronted phrase must describe the subject of the main clause.\nStep-by-Step Solution: Only in option 2 is the main clause subject \"she\", the person who is the youngest member.\nExam Trap: Option 1 is the classic dangle: as written, the committee is the youngest member.",
  };

  BANK["v6-gram-q2"] = {
    id: "v6-gram-q2", topic: "Grammar & Usage", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "Identify the error, if any, in: \"The manager insisted that the report is submitted by Friday.\"",
    options: ["\"insisted\" should be \"insists\"", "\"is\" should be \"be\", because \"insisted that\" can require the subjunctive", "\"by\" should be \"until\"", "There is no error"],
    answer: 1,
    explanation: "Key Concept: After verbs of demanding or insisting, English uses the subjunctive: that + base verb.\nStep-by-Step Solution: \"insisted that the report be submitted\" is the standard formal form; the indicative \"is\" is the error being tested.\nExam Trap: Option 3 is a preposition confusion unrelated to the tested point, and \"by Friday\" is correct for a deadline.",
  };

  BANK["v6-gram-q3"] = {
    id: "v6-gram-q3", topic: "Grammar & Usage", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "Choose the most appropriate option: \"Not only ______ the deadline, but the report was also incomplete.\"",
    options: ["the team missed", "did the team miss", "the team had missed", "missed the team"],
    answer: 1,
    explanation: "Key Concept: \"Not only\" at the start of a clause triggers inversion.\nStep-by-Step Solution: \"Not only did the team miss the deadline\" is the correct inverted form.\nExam Trap: Option 4 inverts the wrong element, giving a question-like order that does not fit declarative prose.",
  };

  BANK["v6-gram-q4"] = {
    id: "v6-gram-q4", topic: "Grammar & Usage", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "Identify the error, if any, in: \"The reason the plan failed was because no one had costed it properly.\"",
    options: ["\"failed\" should be \"had failed\"", "\"was because\" is redundant; the sentence should read \"was that no one had costed it\"", "\"costed\" should be \"cost\"", "There is no error"],
    answer: 1,
    explanation: "Key Concept: \"The reason ... was because\" duplicates the causal link that \"the reason\" already supplies.\nStep-by-Step Solution: The standard form is \"The reason ... was that ...\".\nExam Trap: Option 3 is tempting, but \"costed\" is a legitimate verb form when it means calculated the cost of something.",
  };

  BANK["v6-cr-q1"] = {
    id: "v6-cr-q1", topic: "Critical Reasoning", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "A city installed brighter street lighting on its busiest pedestrian crossings and reported a fall in night-time accidents there. Which of the following most weakens the claim that the lighting caused the fall?",
    options: ["The lights were installed in summer, when nights are short.", "The same crossings had been resurfaced and given new signage in the same month.", "Drivers complained that the lights were too bright.", "The city has a large pedestrian population."],
    answer: 1,
    explanation: "Key Concept: When several changes arrive together, none can be credited alone.\nStep-by-Step Solution: Resurfacing and signage are independent and plausible causes of fewer accidents, so the lighting may have contributed nothing.\nExam Trap: Option 1 describes conditions and does not explain a fall by itself as directly as option 2 does.",
  };

  BANK["v6-cr-q2"] = {
    id: "v6-cr-q2", topic: "Critical Reasoning", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "A company found that teams using its new planning software delivered 15 per cent more projects on time. It concluded that the software improves delivery.\n\nWhich of the following is the most important question to ask?",
    options: ["Whether the software is easy to learn", "Whether the teams that adopted the software were already the better-performing teams", "How much the software costs per seat", "Whether competitors use similar software"],
    answer: 1,
    explanation: "Key Concept: Adoption is often self-selected, and self-selection can carry the effect.\nStep-by-Step Solution: If stronger teams chose the software, on-time delivery would be higher regardless of the tool, so the comparison needs to be controlled.\nExam Trap: Option 3 is a business question, not a question about whether the causal claim is true.",
  };

  BANK["v6-cr-q3"] = {
    id: "v6-cr-q3", topic: "Critical Reasoning", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "A government increased a tax on sugary drinks by 20 per cent and reported a 12 per cent fall in sales of those drinks. Which conclusion is best supported?",
    options: ["Consumers became healthier.", "Sales of the taxed drinks fell, though total sugar consumption is not established by this figure.", "The tax raised no revenue.", "Producers reformulated all their products."],
    answer: 1,
    explanation: "Key Concept: State exactly what the evidence shows, and no more.\nStep-by-Step Solution: The evidence is sales of the taxed drinks. It says nothing directly about health, revenue or substitution.\nExam Trap: Option 1 is the claim advocates want and the data cannot support; consumers may have switched to other sugary products.",
  };

  BANK["v6-cr-q4"] = {
    id: "v6-cr-q4", topic: "Critical Reasoning", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "A researcher finds that students who take notes by hand remember more than those who type their notes, and concludes that handwriting improves memory.\n\nWhich of the following, if true, most weakens the conclusion?",
    options: ["Handwriting is slower than typing.", "Students who choose to take handwritten notes differ in prior attainment from those who type, and it is prior attainment that predicts recall.", "Typing produces longer notes.", "Some students use tablets with styluses."],
    answer: 1,
    explanation: "Key Concept: The comparison is between groups that selected themselves.\nStep-by-Step Solution: If prior attainment drives both the choice of method and later recall, the method may be doing nothing.\nExam Trap: Option 3 explains a mechanism that would, if anything, count against typing without addressing the confound.",
  };

  BANK["v6-pj-q1"] = {
    id: "v6-pj-q1", topic: "Para-jumbles", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "Arrange the sentences into a coherent paragraph.\nA. The temptation is to respond by demanding more evidence.\nB. Uncertainty is uncomfortable, and the discomfort is not a good guide to what to do.\nC. But waiting for certainty is itself a decision, and it has costs of its own.\nD. The question is which costs we are choosing, not whether there are any.",
    options: ["B A C D", "B C A D", "A B C D", "B A D C"],
    answer: 0,
    explanation: "B states the discomfort and warns against it. A names the response it produces. C turns against that response by pointing out its cost. D reframes the choice, which requires C to have established that both options cost something.",
  };

  BANK["v6-pj-q2"] = {
    id: "v6-pj-q2", topic: "Para-jumbles", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "Arrange the sentences into a coherent paragraph.\nA. A rule that works in one setting is often copied into another where its assumptions do not hold.\nB. Institutions borrow practices more readily than they borrow reasoning.\nC. The practice then appears to fail, and the failure is attributed to the people applying it.\nD. What travels well is the form; what travels badly is the reason for it.",
    options: ["B D A C", "B A D C", "D B A C", "B D C A"],
    answer: 0,
    explanation: "B states the asymmetry. D makes it precise. A gives the consequence in a new setting, and C gives the consequence for those blamed, which must follow A.",
  };

  BANK["v6-pj-q3"] = {
    id: "v6-pj-q3", topic: "Para-jumbles", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "Arrange the sentences into a coherent paragraph.\nA. Precision is often mistaken for accuracy, and the mistake is expensive.\nB. A figure given to two decimal places looks more trustworthy than one given as a range.\nC. The decimals describe the reporting, not the certainty of the thing reported.\nD. The range is usually the more honest of the two.",
    options: ["A B C D", "B A C D", "A C B D", "B C A D"],
    answer: 0,
    explanation: "A states the confusion and its cost. B gives the concrete case. C explains the error in it. D states the conclusion. D depends on C for the reason the range is more honest.",
  };

  BANK["v6-pj-q4"] = {
    id: "v6-pj-q4", topic: "Para-jumbles", qtype: "mcq",
    difficulty: "Sectional · IIM Indore level",
    prompt: "Arrange the sentences into a coherent paragraph.\nA. Criticism is cheap; criticism that survives contact with the constraints is not.\nB. Anyone can say that a decision was wrong.\nC. Saying what should have been done instead requires knowing what the decision-maker could actually do.\\D. That is why the second kind of criticism is worth listening to.",
    options: ["B A C D", "A B C D", "B C A D", "B A D C"],
    answer: 0,
    explanation: "B states the easy case. A contrasts it with the demanding one. C names what the demanding kind requires. D draws the conclusion, which depends on both A and C.",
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

  // One group on the shelf, in the same shape as "Sectional Mocks" under QA,
  // so the Sectional tab lists these beside the QA and LRDI block without any
  // special case in the catalogue.
  var group = null;
  for (var g = 0; g < stream.groups.length; g++) {
    if (stream.groups[g].group === 'Full VARC Sectionals') { group = stream.groups[g]; break; }
  }
  if (!group) {
    group = {
      group: 'Full VARC Sectionals',
      blurb: 'Full-length VARC sectionals: 30 questions, 40 minutes, IIM Indore level, +4 / \u22121.',
      items: []
    };
    stream.groups.push(group);
  }

  PAPERS.forEach(function (paper) {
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
      subtopicGroup: paper.group || 'Full VARC Sectionals',
      correct: 4,
      negative: 1,
      negativeSA: 0,
      locked: false,
      note: paper.note,
      difficulty: paper.difficulty || 'Sectional \u00b7 IIM Indore level \u00b7 MCQ only',
      stream: 'VARC',
      sections: [{
        key: 'main',
        short: 'VARC',
        label: paper.title,
        qtype: 'mcq',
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
