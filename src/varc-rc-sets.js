/*
 * ORBIT RC SETS — 12-question exam blocks
 *
 * A separate object from the VARC sectionals, and deliberately so.
 *
 * The Indore VARC section carries 12 reading-comprehension questions, built as
 * two passages of six. A 45-question sectional reproduces the whole section; it
 * does not let a student practise the one block that decides the section's
 * accuracy under time. These sets are that block on its own: two passages,
 * six questions each, 20 minutes, +4 / -1, four options.
 *
 * Built to EXAM_PATTERN_INDORE.md section 4, which is the calibration reference:
 *   - ~500-word non-fiction argument with a thesis AND a concession, because the
 *     concession is where Indore puts the item that separates candidates;
 *   - the six question types the paper uses: purpose, inference, why-mention,
 *     EXCEPT, weaken, tone;
 *   - options that are the outputs of specific misreadings, not filler.
 *
 * EXCEPT and weaken appear in every set: the bank had zero EXCEPT items anywhere
 * before this file, and an RC block without them is not the block the exam sets.
 *
 * Answer positions are spread 3/3/3/3 across A-D. The first draft of this file
 * put eight of twelve keys on B, which rc_sets_probe.js caught; for a block that
 * is only twelve questions long, a slot holding two-thirds of the keys is
 * guessable without reading a word of the passage.
 *
 * Nothing here is copied from any source. The 501 RC book informed the question
 * typology only; its passages and items are copyrighted and are not reproduced.
 *
 * This file is additive. It creates one new shelf at the TOP of Practice -> VARC
 * and pushes into it; no existing group, paper or bank item is read, moved or
 * rewritten.
 */
(function () {
  var DATA = window.ORBIT_MOCK_DATA;
  if (!DATA) return; // built after mock-data.js; absent only in a partial build
  DATA.bank = DATA.bank || {};

  /* =====================================================================
   * PASSAGE A — reference ranges
   * Thesis: "normal" is a statistical claim wearing a clinical authority.
   * Concession: for sharp-threshold markers the two ranges converge.
   * Buried rule: the interval is a property of the sample, not the patient.
   * =================================================================== */
  var PASSAGE_A =
    "When a blood test reports that a value is within the normal range, the word normal is doing two jobs at once, and they are not the same job. In statistics, an interval is normal if it contains the middle bulk of a distribution, conventionally the central ninety-five per cent. In medicine, an interval is normal if it indicates health. The first is a statement about how often a value occurs; the second is a statement about what a value means. Reference ranges printed on laboratory reports are usually constructed the first way, read the second way, and defended as though the distinction did not exist.\n\n" +
    "The construction is straightforward. Take a large sample of people who are not known to be ill, measure the marker, discard the extremes, and report the interval containing the rest. Ninety-five per cent of any sample must fall inside a ninety-five per cent interval, whatever the marker measures and whoever was sampled. That is a consequence of the arithmetic rather than a finding about health. A population that is uniformly unwell will still yield a range, and if the whole population shares a condition, the range will comfortably contain it.\n\n" +
    "So a value can be normal and unhealthy at the same time, and the pairing is not rare. Consider a marker that drifts upward across adult life. Build the range from a sample spanning all ages and it will be wide enough to certify a fifty-year-old at a value that would be worth investigating in a twenty-year-old. The range has absorbed the population's decline and then presented the absorption as reassurance. Age-banded ranges are not a refinement of the method; they are an admission that the method's central category was never clinical.\n\n" +
    "None of this makes reference ranges useless. Where a marker has a sharp threshold, so that values below a point reliably produce symptoms and values above it reliably do not, the statistical interval and the clinical one converge and the distinction is pedantry. Nor is it reasonable to expect every report to carry an essay on its own epistemics: a clinician reading a value against a range, a history and a physical examination is doing something considerably more than comparing a number with an interval.\n\n" +
    "The point is narrower, and it bites where the stakes are highest. A number described as normal has been handed an authority its construction does not support, and that authority does most work in screening, where the person tested has no symptoms and the test alone must decide whether the absence of a complaint is the absence of a disease. There, normal is read as nothing to investigate. The range's origin in a sample of the apparently well is not an incidental detail of that reading; it is the whole of the problem.";

  /* =====================================================================
   * PASSAGE B — the transfer of best practice
   * Thesis: what travels is the visible surface, not the mechanism.
   * Concession: some practices really are context-free.
   * Buried rule: transferability turns on whether the effect depends on a
   * condition the write-up can state — not on technical versus social.
   * =================================================================== */
  var PASSAGE_B =
    "A best practice is a description of something that worked, written by someone who no longer has to make it work. The phrase travels far better than the thing it describes, and most of its trouble starts there. What moves between organisations is almost never the mechanism that produced the result; it is the visible surface of that mechanism, the meeting, the checklist, the weekly review. The surface is precisely the part that can be copied without being understood.\n\n" +
    "Consider a firm that cut its delivery times by letting drivers reroute without asking permission. Written up, the practice is empower the front line. A second firm adopts the phrase, runs the workshop, and finds its delivery times unchanged, because the first firm's gain rested on something the write-up left out: its dispatchers had been measured on adherence to plan rather than on delivery, and until that measurement changed, the new authority was unusable, since a driver who rerouted was recorded as having failed. The visible practice was a permission. The mechanism was the removal of a conflicting incentive.\n\n" +
    "This is why transfer fails in so characteristic a way. The adopting organisation acquires the ceremony and not the mechanism, so the practice is performed faithfully and produces nothing. The failure is then read as evidence that the practice does not work, which is a conclusion about the wrong object. The practice did work. What failed was the reproduction of its form without its conditions.\n\n" +
    "The objection is obvious and partly right. Some practices really are context-free. Washing hands does not depend on an incentive structure, and a checklist that ensures an instrument is counted before a wound is closed works wherever there are instruments and wounds. The objector will add that the difference is simply whether a practice is technical or social, and that technical practices transfer while social ones do not.\n\n" +
    "That distinction is too tidy. Hand washing failed in hospitals for the better part of a century, and its failure was social: it was resisted partly because it implied that a doctor's hands were unclean, and the implication was easier to reject than the practice was to adopt. What makes a practice transferable is therefore not whether it is technical but whether its effect depends on a condition the write-up can state. Counting instruments works because the condition, that somebody counts, can be written down and checked. Empowerment works only where the incentive that suppressed it has been removed, and that removal is a change to a system rather than an instruction, so it resists being written down as a practice at all.\n\n" +
    "The implication is not that best practices should be distrusted, but that a best practice should be read as a claim with its conditions deleted. The first question to ask of one is not whether it worked, but what was true of the place it came from that is not true here.";

  var BANK = {};

  /* ---------------- Passage A questions ---------------- */
  BANK["rcs1-a1"] = {
    id: "rcs1-a1",
    topic: "Reading Comprehension — Purpose",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The primary purpose of the passage is to",
    options: [
      "explain how a statistical construction comes to carry a clinical authority it cannot support",
      "argue that laboratory reports should be replaced by clinical examination",
      "trace the historical development of reference ranges in laboratory medicine",
      "demonstrate that reference ranges are calculated incorrectly"
    ],
    answer: 0,
    explanation:
      "Key Concept: The passage distinguishes two senses of normal, shows that the printed range is built in the first sense and read in the second, and calls that gap a problem — without rejecting the range itself.\n" +
      "Step-by-Step Solution: The opening paragraph does the whole job: the ranges are 'constructed the first way, read the second way'. The final paragraph names the consequence — an authority 'its construction does not support'. Neither paragraph proposes abolition.\n" +
      "Exam Trap: Option 4 is the attractive error. The passage says the construction is arithmetically sound — 'that is a consequence of the arithmetic' — so the fault is in the reading, not the calculation. Option 2 goes further than the passage, which concedes in paragraph four that the clinician is doing 'considerably more than comparing a number with an interval'.",
    evidence: "constructed the first way, read the second way",
    passage: PASSAGE_A
  };

  BANK["rcs1-a2"] = {
    id: "rcs1-a2",
    topic: "Reading Comprehension — Inference",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "It can be inferred that the author regards age-banded ranges as",
    options: [
      "a technical refinement that removes the difficulty the passage describes",
      "a temporary expedient pending the collection of better data",
      "evidence that age confounds the measurement of every marker",
      "an acknowledgement that the original category was never clinical"
    ],
    answer: 3,
    explanation:
      "Key Concept: The sentence immediately after the fifty-year-old example tells you what to do with age-banding: 'they are an admission that the method's central category was never clinical'.\n" +
      "Step-by-Step Solution: An admission is not a fix. Banding by age concedes that a single range cannot mean health across ages, which is what the passage has argued from paragraph one — the printed range was statistical, and health was never what it encoded.\n" +
      "Exam Trap: Option 1 is the misreading the word 'refinement' is planted for; the passage explicitly denies it. Option 3 overreaches to 'every marker', a quantifier the passage never uses.",
    evidence: "they are an admission that the method's central category was never clinical",
    passage: PASSAGE_A
  };

  BANK["rcs1-a3"] = {
    id: "rcs1-a3",
    topic: "Reading Comprehension — Why Mention",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author mentions that ninety-five per cent of any sample must fall inside a ninety-five per cent interval in order to",
    options: [
      "prove that laboratories are indifferent to patient outcomes",
      "show that the interval follows from the construction rather than from anything about health",
      "explain why reference ranges differ between laboratories",
      "recommend that narrower intervals would be more useful in practice"
    ],
    answer: 1,
    explanation:
      "Key Concept: The claim is offered as an illustration of necessity, not of evidence. The next sentence says so directly: 'That is a consequence of the arithmetic rather than a finding about health.'\n" +
      "Step-by-Step Solution: Why mention it at all? Because it proves the interval cannot fail to contain the bulk of whatever was sampled — so its content cannot be evidence about health. It is the pivot from 'ranges are computed' to 'ranges therefore mean less than they appear to'.\n" +
      "Exam Trap: Option 3 is a plausible-sounding practical claim the passage never makes; the passage is silent on variation between laboratories.",
    evidence: "a consequence of the arithmetic rather than a finding about health",
    passage: PASSAGE_A
  };

  BANK["rcs1-a4"] = {
    id: "rcs1-a4",
    topic: "Reading Comprehension — EXCEPT",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which of the following is NOT stated or implied by the author?",
    options: [
      "A range can be produced from a population that is uniformly unwell.",
      "A clinician who reads a value against history and examination is doing more than comparing a number with an interval.",
      "A value can be statistically normal and clinically unhealthy at the same time.",
      "Laboratory reports should stop printing reference ranges."
    ],
    answer: 3,
    explanation:
      "Key Concept: Three of these are claims the passage makes in its own words; the fourth is a policy the passage never reaches, and its opening sentence forbids — 'none of this makes reference ranges useless'.\n" +
      "Step-by-Step Solution: Option 1 is paragraph two: 'a population that is uniformly unwell will still yield a range'. Option 2 is paragraph four almost verbatim. Option 3 is paragraph three's opening sentence. Option 4 would abolish what the author has just defended.\n" +
      "Exam Trap: Option 4 borrows the passage's critical tone. Criticism of how a number is read is not a proposal to stop printing it, and a 'should' is always the tell in an EXCEPT item.",
    evidence: "None of this makes reference ranges useless",
    passage: PASSAGE_A
  };

  BANK["rcs1-a5"] = {
    id: "rcs1-a5",
    topic: "Reading Comprehension — Weaken",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which of the following, if true, would most weaken the author's argument?",
    options: [
      "For the markers used in routine screening, the statistical interval and the clinical interval almost always coincide.",
      "Many clinicians are unaware of how reference ranges are constructed.",
      "Reference ranges are printed less prominently on reports than they were a decade ago.",
      "Patients frequently ask their doctors what a value within the normal range means."
    ],
    answer: 0,
    explanation:
      "Key Concept: The argument's final paragraph stakes its claim on screening, where 'the test alone must decide whether the absence of a complaint is the absence of a disease'. Remove that case and the narrow claim loses its home.\n" +
      "Step-by-Step Solution: If the two intervals coincide for screening markers, then at exactly the point the author says the problem bites hardest, there is no gap between them, and the normal range carries the authority its construction does support.\n" +
      "Exam Trap: Option 2 strengthens the argument — ignorance of the construction is what makes the false authority work. Options 3 and 4 are about presentation and behaviour, neither of which touches whether the interval means what it is read to mean.",
    evidence: "the test alone must decide whether the absence of a complaint is the absence of a disease",
    passage: PASSAGE_A
  };

  BANK["rcs1-a6"] = {
    id: "rcs1-a6",
    topic: "Reading Comprehension — Inference",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The observation that the range 'has absorbed the population's decline and then presented the absorption as reassurance' implies that the author regards that reassurance as",
    options: [
      "well founded but poorly communicated to patients",
      "a deliberate deception practised by laboratories",
      "an artefact of who was sampled rather than a finding about the person tested",
      "a reason for building wider ranges in future"
    ],
    answer: 2,
    explanation:
      "Key Concept: 'Absorbed' is the operative word. The sample's own deterioration has been folded into the interval, and what comes back out is reassurance that belongs to the sample.\n" +
      "Step-by-Step Solution: Paragraphs two and three both locate the problem in the sampling frame — 'whoever was sampled', 'a sample spanning all ages'. The reassurance therefore describes the sample, not the patient in front of the clinician.\n" +
      "Exam Trap: Option 2 imports intent. The passage describes a construction defended 'as though the distinction did not exist' — a failure of attention, not a deception. Option 4 inverts the remedy.",
    evidence: "The range has absorbed the population's decline",
    passage: PASSAGE_A
  };

  /* ---------------- Passage B questions ---------------- */
  BANK["rcs1-b1"] = {
    id: "rcs1-b1",
    topic: "Reading Comprehension — Tone",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author's attitude towards the transfer of best practice is best described as",
    options: [
      "outright rejection of the idea that practices can be transferred at all",
      "enthusiasm qualified by administrative worry",
      "cautious acceptance that treats every practice as conditional",
      "indifference to whether practices spread between organisations"
    ],
    answer: 2,
    explanation:
      "Key Concept: The last paragraph fixes the stance: 'the implication is not that best practices should be distrusted'. What is required is a reading discipline, not a refusal.\n" +
      "Step-by-Step Solution: The passage grants in paragraph four that some practices 'really are context-free', and closes by asking what was true of the origin that is not true here. That is conditional acceptance, not rejection.\n" +
      "Exam Trap: Option 1 is the trap for a reader who registers the criticism and misses the concession. A passage with a concession is almost never a passage of rejection, and option 1 also says 'at all', which the counting-instruments example refutes.",
    evidence: "The implication is not that best practices should be distrusted",
    passage: PASSAGE_B
  };

  BANK["rcs1-b2"] = {
    id: "rcs1-b2",
    topic: "Reading Comprehension — Inference",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The second firm's delivery times were unchanged because",
    options: [
      "its drivers had not been trained to reroute",
      "the authority it granted conflicted with a measurement it had left in place",
      "it adopted the practice several years after the first firm had",
      "its dispatchers were already measured on delivery rather than on plan"
    ],
    answer: 1,
    explanation:
      "Key Concept: The mechanism is named explicitly — the first firm's dispatchers 'had been measured on adherence to plan rather than on delivery, and until that measurement changed, the new authority was unusable'.\n" +
      "Step-by-Step Solution: The second firm copied the permission and not the removal. A driver who reroutes is recorded as having failed, so the permission exists on paper and cannot be used.\n" +
      "Exam Trap: Option 4 is the reversal trap — if the second firm's dispatchers had already been measured on delivery, the permission would have worked. Reading the causal direction backwards is the commonest error in this item type.",
    evidence: "until that measurement changed, the new authority was unusable",
    passage: PASSAGE_B
  };

  BANK["rcs1-b3"] = {
    id: "rcs1-b3",
    topic: "Reading Comprehension — Why Mention",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author refers to the history of hand washing in hospitals in order to",
    options: [
      "show that technical practices transfer more reliably than social ones",
      "argue that doctors are more resistant to evidence than other professionals",
      "demonstrate that hospitals are unusually slow to adopt new procedures",
      "supply a counter-example that the technical-versus-social distinction cannot accommodate"
    ],
    answer: 3,
    explanation:
      "Key Concept: The paragraph opens with 'that distinction is too tidy' and then produces hand washing, a plainly technical practice whose failure was social.\n" +
      "Step-by-Step Solution: The objector's rule is: technical transfers, social does not. Hand washing is technical and did not transfer, for a social reason. One counter-example of that shape is enough to break the rule as stated, which is why the author then supplies the replacement criterion.\n" +
      "Exam Trap: Option 1 is the objector's position, not the author's — the author is refuting it. Options 2 and 3 convert a structural counter-example into a complaint about doctors or hospitals, which is not the work the example is doing.",
    evidence: "That distinction is too tidy.",
    passage: PASSAGE_B
  };

  BANK["rcs1-b4"] = {
    id: "rcs1-b4",
    topic: "Reading Comprehension — EXCEPT",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which of the following is NOT implied by the passage?",
    options: [
      "A practice can be performed faithfully and produce no result.",
      "A failed transfer is sometimes read as evidence about the practice rather than about the adopter.",
      "Organisations usually fail to adopt best practices for want of adequate training.",
      "Some practices can be used without altering anyone's incentives."
    ],
    answer: 2,
    explanation:
      "Key Concept: Training appears nowhere in the passage as an explanation of failure. The explanation given is always a missing condition, and in the worked example it is a conflicting measurement.\n" +
      "Step-by-Step Solution: Option 1 is paragraph three — 'performed faithfully and produces nothing'. Option 2 is the next sentence, on reading the failure as a conclusion 'about the wrong object'. Option 4 is the counting-instruments example, which works by being written down and checked rather than by changing incentives.\n" +
      "Exam Trap: Option 3 is the answer an administrator expects, which is why it is the trap. The passage's whole point is that the missing ingredient is structural, not instructional.",
    evidence: "The practice did work. What failed was the reproduction of its form without its conditions.",
    passage: PASSAGE_B
  };

  BANK["rcs1-b5"] = {
    id: "rcs1-b5",
    topic: "Reading Comprehension — Weaken",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which of the following, if true, would most weaken the author's claim about what makes a practice transferable?",
    options: [
      "Many successful transfers involved practices whose enabling conditions were never written down.",
      "Organisations in the same industry frequently copy one another's practices.",
      "Surgical checklists are now used in hospitals in most countries.",
      "Firms often engage consultants to introduce best practices."
    ],
    answer: 0,
    explanation:
      "Key Concept: The claim is a criterion — a practice transfers when its effect depends on a condition the write-up can state. The strongest attack on a criterion is a successful case it classifies as impossible.\n" +
      "Step-by-Step Solution: If practices transferred successfully while their conditions were never written down, then stating the condition is not what does the work, and the criterion is at best incomplete.\n" +
      "Exam Trap: Option 3 looks supportive because checklists are the author's own example of a transferable practice, and that is exactly why it cannot weaken the claim. Options 2 and 4 describe that copying happens, which the passage already assumes.",
    evidence: "whether its effect depends on a condition the write-up can state",
    passage: PASSAGE_B
  };

  BANK["rcs1-b6"] = {
    id: "rcs1-b6",
    topic: "Reading Comprehension — Inference",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Describing a best practice as 'a claim with its conditions deleted' implies that the practice, as written, is",
    options: [
      "deliberately misleading about the results it produced",
      "incomplete in a way that is predictable rather than malicious",
      "therefore false wherever it is applied",
      "evidence that its originators did not understand their own success"
    ],
    answer: 1,
    explanation:
      "Key Concept: 'Deleted' is a description of what a write-up does, not an accusation. The first sentence supplies the reason: it is written by someone 'who no longer has to make it work'.\n" +
      "Step-by-Step Solution: Conditions are dropped because the write-up describes the surface — the meeting, the checklist, the review — and the surface is what can be copied. That omission is systematic, which is why the same failure recurs, and it is not a misrepresentation of the result, which the passage says was real.\n" +
      "Exam Trap: Option 1 and option 4 both add intent or ignorance. The passage says the practice 'did work', so the originators' understanding is not in question. Option 3 is refuted by the passage's own admission that some practices are context-free.",
    evidence: "written by someone who no longer has to make it work",
    passage: PASSAGE_B
  };

  /* ---------------------------------------------------------------------
   * Merge. Additive only: an id that already exists is left untouched.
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

  var GROUP = 'Reading Comprehension \u2014 12-Question Exam Blocks';
  var BLURB = 'One complete RC block of the Indore section: two passages of six, 20 minutes, +4 / \u22121. Purpose, inference, why-mention, EXCEPT, weaken and tone.';

  var SETS = [
    {
      id: 'rc-set-01',
      title: 'RC Set 01 \u2014 Reference Ranges & Best Practice',
      subtitle: 'What a \u2018normal\u2019 result actually means, and why a practice that worked elsewhere produces nothing here',
      note: 'Two passages of six built to the 2026 block: a ~500-word argument with a thesis and a concession, and six questions that the concession decides. The EXCEPT item keys on a policy the passage never proposes, and the weaken item on the one case the author has staked the argument across. Every option is a specific misreading, not filler.',
      durationMin: 20,
      ids: ['rcs1-a1', 'rcs1-a2', 'rcs1-a3', 'rcs1-a4', 'rcs1-a5', 'rcs1-a6',
            'rcs1-b1', 'rcs1-b2', 'rcs1-b3', 'rcs1-b4', 'rcs1-b5', 'rcs1-b6']
    }
  ];

  // The new shelf goes to the TOP: the newest block is the one to sit next, and
  // the existing shelves keep their order underneath.
  var shelf = null;
  for (var g = 0; g < stream.groups.length; g++) {
    if (stream.groups[g].group === GROUP) { shelf = stream.groups[g]; break; }
  }
  if (!shelf) {
    shelf = { group: GROUP, blurb: BLURB, items: [] };
    stream.groups.unshift(shelf);
  }

  SETS.forEach(function (set) {
    var exists = shelf.items.some(function (it) { return it.id === set.id; });
    if (exists) return;
    shelf.items.push({
      id: set.id,
      kind: 'sectional',
      stream: 'VARC',
      title: set.title,
      subtitle: set.subtitle,
      questionCount: set.ids.length,
      durationMin: set.durationMin,
      subject: 'VARC',
      category: 'VARC',
      subcategory: 'Reading comprehension',
      // Kept short: this string becomes the topic chip, and topicKey() truncates
      // anything over 34 characters, so the shelf name would show up cut in half.
      subtopicGroup: 'Exam Block',
      correct: 4,
      negative: 1,
      negativeSA: 0,
      locked: false,
      note: set.note,
      difficulty: 'IIM Indore level \u00b7 RC block \u00b7 MCQ only',
      sections: [{
        key: 'main',
        short: 'RC',
        label: set.title,
        qtype: 'mcq',
        count: set.ids.length,
        durationMin: set.durationMin,
        questionIds: set.ids
      }]
    });
  });

  window.ORBIT_RC_SETS = { sets: SETS.length, questions: added };
})();
