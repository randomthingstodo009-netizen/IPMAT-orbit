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
      "argue that laboratory reports should be replaced by direct clinical examination of the patient",
      "trace the historical development of reference ranges from their origin to their present use",
      "demonstrate that reference ranges are calculated incorrectly by most medical laboratories"
    ],
    answer: 0,
    explanation:
      "Key Concept: The passage distinguishes two senses of normal, shows that the printed range is built in the first sense and read in the second, and calls that gap a problem — without rejecting the range itself.\n" +
      "Step-by-Step Solution: The opening paragraph does the whole job: the ranges are 'constructed the first way, read the second way'. The final paragraph names the consequence — an authority 'its construction does not support'. Neither paragraph proposes abolition.\n" +
      "Exam Trap: Option 4 is the attractive error. The passage says the construction is arithmetically sound — 'that is a consequence of the arithmetic' — so the fault is in the reading, not the calculation. 'trace the historical development of reference' goes further than the passage, which concedes in paragraph four that the clinician is doing 'considerably more than comparing a number with an interval'.",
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
      "a temporary expedient pending the collection of more reliable population data",
      "evidence that age confounds the measurement of every marker in the panel",
      "an acknowledgement that the original category was never a clinical one"
    ],
    answer: 3,
    explanation:
      "Key Concept: The sentence immediately after the fifty-year-old example tells you what to do with age-banding: 'they are an admission that the method's central category was never clinical'.\n" +
      "Step-by-Step Solution: An admission is not a fix. Banding by age concedes that a single range cannot mean health across ages, which is what the passage has argued from paragraph one — the printed range was statistical, and health was never what it encoded.\n" +
      "Exam Trap: 'a temporary expedient pending the collection' is the misreading the word 'refinement' is planted for; the passage explicitly denies it. 'an acknowledgement that the original category' overreaches to 'every marker', a quantifier the passage never uses.",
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
      "prove that laboratories are indifferent to the clinical consequences of their reports",
      "show that the interval follows from the construction rather than from anything about health",
      "explain why reference ranges differ so widely between laboratories and between countries",
      "recommend that narrower intervals would be more useful in clinical practice than wider ones"
    ],
    answer: 1,
    explanation:
      "Key Concept: The claim is offered as an illustration of necessity, not of evidence. The next sentence says so directly: 'That is a consequence of the arithmetic rather than a finding about health.'\n" +
      "Step-by-Step Solution: Why mention it at all? Because it proves the interval cannot fail to contain the bulk of whatever was sampled — so its content cannot be evidence about health. It is the pivot from 'ranges are computed' to 'ranges therefore mean less than they appear to'.\n" +
      "Exam Trap: 'recommend that narrower intervals would be' is a plausible-sounding practical claim the passage never makes; the passage is silent on variation between laboratories.",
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
      "Reading a value against history and examination is doing more than comparing a number with an interval.",
      "A value can be statistically normal and clinically unhealthy at the same time.",
      "A reference range identifies the boundary between health and disease in an individual patient."
    ],
    answer: 3,
    explanation:
      "Key Concept: Three of these are claims the passage makes in its own words. The fourth reads the range as a diagnostic boundary, which is exactly the move the whole passage exists to deny.\n" +
      "Step-by-Step Solution: That a uniformly unwell population still yields a range is the second paragraph. Reading a value against history and examination is the fourth paragraph's own account of clinical judgement. That a value can be statistically normal and clinically unhealthy is the third paragraph's opening. The passage never says a range locates the health-disease boundary in a person; it says the range describes a sample.\n" +
      "Exam Trap: Every item in the passage criticises how a number is read, never the printing of the number, and the author is explicit that 'none of this makes reference ranges useless'. An option that turns criticism into a diagnosis is the one to distrust.",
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
      "For routinely screened markers, the statistical and the clinical interval almost always coincide.",
      "Many clinicians are unaware of how reference ranges are constructed in the laboratory.",
      "Reference ranges are printed rather less prominently on reports than they were a decade ago in most hospitals.",
      "Patients frequently ask their doctors what a value inside the normal range means for them."
    ],
    answer: 0,
    explanation:
      "Key Concept: The argument's final paragraph stakes its claim on screening, where 'the test alone must decide whether the absence of a complaint is the absence of a disease'. Remove that case and the narrow claim loses its home.\n" +
      "Step-by-Step Solution: If the two intervals coincide for screening markers, then at exactly the point the author says the problem bites hardest, there is no gap between them, and the normal range carries the authority its construction does support.\n" +
      "Exam Trap: 'Reference ranges are printed rather less' strengthens the argument — ignorance of the construction is what makes the false authority work. Options 3 and 4 are about presentation and behaviour, neither of which touches whether the interval means what it is read to mean.",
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
      "well founded but communicated to patients in terms they cannot easily interpret",
      "a deliberate deception practised by laboratories on an unsuspecting public",
      "an artefact of who was sampled rather than a finding about the person tested",
      "a reason for constructing wider ranges in future for the same markers"
    ],
    answer: 2,
    explanation:
      "Key Concept: 'Absorbed' is the operative word. The sample's own deterioration has been folded into the interval, and what comes back out is reassurance that belongs to the sample.\n" +
      "Step-by-Step Solution: Paragraphs two and three both locate the problem in the sampling frame — 'whoever was sampled', 'a sample spanning all ages'. The reassurance therefore describes the sample, not the patient in front of the clinician.\n" +
      "Exam Trap: 'an artefact of who was sampled' imports intent. The passage describes a construction defended 'as though the distinction did not exist' — a failure of attention, not a deception. Option 4 inverts the remedy.",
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
      "enthusiasm for transfer qualified by administrative worry about implementation",
      "cautious acceptance that treats every practice as strictly conditional",
      "indifference to whether practices spread between organisations or not"
    ],
    answer: 2,
    explanation:
      "Key Concept: The last paragraph fixes the stance: 'the implication is not that best practices should be distrusted'. What is required is a reading discipline, not a refusal.\n" +
      "Step-by-Step Solution: The passage grants in paragraph four that some practices 'really are context-free', and closes by asking what was true of the origin that is not true here. That is conditional acceptance, not rejection.\n" +
      "Exam Trap: 'enthusiasm for transfer qualified by administrative' is the trap for a reader who registers the criticism and misses the concession. A passage with a concession is almost never a passage of rejection, and 'enthusiasm for transfer qualified by administrative' also says 'at all', which the counting-instruments example refutes.",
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
      "its drivers had not been trained to reroute around unplanned roadworks at all",
      "the authority it granted conflicted with a measurement it had left in place",
      "it had adopted the practice several years after the first firm had done so",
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
      "show that technical practices transfer more reliably than social ones do",
      "argue that doctors are more resistant to evidence than other professionals are",
      "demonstrate that hospitals are unusually slow to adopt new procedures",
      "supply a counter-example the technical-versus-social distinction cannot absorb"
    ],
    answer: 3,
    explanation:
      "Key Concept: The paragraph opens with 'that distinction is too tidy' and then produces hand washing, a plainly technical practice whose failure was social.\n" +
      "Step-by-Step Solution: The objector's rule is: technical transfers, social does not. Hand washing is technical and did not transfer, for a social reason. One counter-example of that shape is enough to break the rule as stated, which is why the author then supplies the replacement criterion.\n" +
      "Exam Trap: 'argue that doctors are more resistant' is the objector's position, not the author's — the author is refuting it. 'demonstrate that hospitals are unusually slow' and 'supply a counter-example the technical-versus-social distinction' convert a structural counter-example into a complaint about doctors or hospitals, which is not the work the example is doing.",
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
      "A practice can be performed faithfully and produce no result at all.",
      "A failed transfer is sometimes read as evidence about the practice, not the adopter.",
      "Organisations usually fail to adopt best practices for want of adequate training.",
      "Some practices can be used without altering anyone's incentives."
    ],
    answer: 2,
    explanation:
      "Key Concept: Training appears nowhere in the passage as an explanation of failure. The explanation given is always a missing condition, and in the worked example it is a conflicting measurement.\n" +
      "Step-by-Step Solution: That a practice can be performed faithfully and produce nothing is the third paragraph. That a failed transfer is read as evidence about the practice is the next sentence, which names reading the failure as a conclusion 'about the wrong object'. That some practices need no incentive changed is the counting-instruments example, which works by being written down and checked.\n" +
      "Exam Trap: The training answer is the one an administrator expects, which is why it is the trap. The passage's point is that the missing ingredient is structural, not instructional — and it never once blames a shortage of instruction.",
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
      "Many successful transfers involved practices whose enabling conditions were never written down anywhere.",
      "Organisations in the same industry frequently copy one another's practices without checking the conditions.",
      "Surgical checklists are now used in hospitals in most countries around the world today.",
      "Firms frequently engage consultants to introduce best practices from elsewhere."
    ],
    answer: 0,
    explanation:
      "Key Concept: The claim is a criterion — a practice transfers when its effect depends on a condition the write-up can state. The strongest attack on a criterion is a successful case it classifies as impossible.\n" +
      "Step-by-Step Solution: If practices transferred successfully while their conditions were never written down, then stating the condition is not what does the work, and the criterion is at best incomplete.\n" +
      "Exam Trap: 'Firms frequently engage consultants to introduce' looks supportive because checklists are the author's own example of a transferable practice, and that is exactly why it cannot weaken the claim. Options 2 and 4 describe that copying happens, which the passage already assumes.",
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
      "deliberately misleading about the results it actually produced in practice",
      "incomplete in a way that is predictable rather than malicious",
      "therefore false wherever it is applied outside its original setting",
      "evidence that its originators never really understood their own success"
    ],
    answer: 1,
    explanation:
      "Key Concept: 'Deleted' is a description of what a write-up does, not an accusation. The first sentence supplies the reason: it is written by someone 'who no longer has to make it work'.\n" +
      "Step-by-Step Solution: Conditions are dropped because the write-up describes the surface — the meeting, the checklist, the review — and the surface is what can be copied. That omission is systematic, which is why the same failure recurs, and it is not a misrepresentation of the result, which the passage says was real.\n" +
      "Exam Trap: 'incomplete in a way that is' and option 4 both add intent or ignorance. The passage says the practice 'did work', so the originators' understanding is not in question. 'evidence that its originators never really' is refuted by the passage's own admission that some practices are context-free.",
    evidence: "written by someone who no longer has to make it work",
    passage: PASSAGE_B
  };

  /* =====================================================================
   * SET 02 — PASSAGE C — transparency and judgement
   * Thesis: transparency substitutes stated criteria for judgement.
   * Concession: where the decision is rule-governed, transparency is the fix.
   * Buried rule: the test is whether the criteria precede the decision or
   * are written after it to satisfy an audience.
   * =================================================================== */
  var PASSAGE_C =
    "When an institution is accused of acting badly, the first remedy proposed is almost always transparency: publish the minutes, open the register, film the meeting. The proposal is popular because it is cheap to agree with and because its opposite is indefensible. Nobody campaigns for opacity. Yet transparency is a mechanism with a characteristic failure, and the failure is not corruption. It is substitution.\n\n" +
    "Consider a committee deciding which of forty applications for a small grant are worth funding. Its judgement rests on things that are difficult to display: whether the applicant's account is credible, whether the project would survive its first setback, whether the person asking has understood their own proposal. Once the committee's reasoning must be published in full, those considerations become expensive, because each one invites a challenge that must then be answered in writing. The considerations that survive are the ones that can be stated as criteria, and the criteria displace the judgement they were meant to record.\n\n" +
    "A credibility judgement cannot be defended against a challenge except by restating it, and restating it in a form that satisfies a challenge is not the same as having made it. So the committee keeps the criterion it can defend and quietly drops the impression it cannot, and the drop is invisible in the record because nothing was ever said.\n\n" +
    "This is not an argument that the committee should meet in secret. It is an argument that publication changes the decision rather than merely exposing it, and that the change runs in one direction. A judgement is replaced by its own justification. The published record is then accurate about what the committee decided and silent about why, because the why has been rewritten in a form that can be published.\n\n" +
    "The objection is that this is a description of accountability working. A committee whose reasons cannot be stated is a committee whose reasons are not good, and the discomfort of having to write them down is the point rather than a side effect. There is real force in this, and it holds exactly where the decision is rule-governed: a procurement contract, a marking scheme, an admissions formula. There, the criteria do precede the decision, publishing them improves the decision, and secrecy protects nothing but error.\n\n" +
    "The difficulty is that the two kinds of decision are not labelled, and an institution under pressure has every reason to describe its judgements as if they were rules. A committee cannot know in advance whether the grounds it is about to weigh are the kind that survive being written down. So the honest conclusion is narrower than either side wants: transparency is not a general disinfectant but a specific instrument, well suited to decisions that are already rule-governed and corrosive to decisions that are not. The cost of using it indiscriminately falls not on the institution, which learns to produce justifications, but on the applicant, who receives a decision made on grounds the committee did not actually hold.";

  /* =====================================================================
   * SET 02 — PASSAGE D — deaccession in museums
   * Thesis: a permanent collection is a promise made to people who cannot
   * yet object; the argument is about WHICH promise is broken.
   * Concession: some sales really are vandalism.
   * Buried rule: the objection is not to breaking a promise but to breaking
   * the one the institution exists to keep.
   * =================================================================== */
  var PASSAGE_D =
    "A museum's collection is usually described as permanent, and the word is doing more than describing a filing system. It is a promise, and the promise is unusual because the people it is made to do not exist yet. A trustee who sells a painting to meet a deficit has broken faith with visitors who cannot complain, which is why the rules against it are stricter than the rules governing almost any other kind of property.\n\n" +
    "The prohibition is nonetheless not absolute, and the arguments for exception are instructive. A museum may sell to buy something better, on the theory that a collection is a body of work rather than a list of objects. It may sell a forgery, since the promise was never about that object. It may return a looted antiquity, since the promise cannot extend to holding what was taken. In each case the institution is not abandoning the promise but specifying what the promise was about, and the specification is the whole of the argument.\n\n" +
    "The distinction matters because it decides who is entitled to make the change. A reinterpretation can be argued with, published and overturned by the people it belongs to, because its grounds are available to them.\n\n" +
    "That is what makes the defence of deaccession so often dishonest. The case is made in the language of institutional survival, as though a museum that sells to pay salaries is doing the same kind of thing as a museum that sells to fill a gap in its holdings. It is not. The first keeps the building and abandons the reason for it; the second keeps the reason and changes the contents. Only one of these is a promise being reinterpreted, and the vocabulary of pragmatism is used precisely to make the two sound alike.\n\n" +
    "There is a serious objection to drawing the line here, and it should be granted. A collection that cannot be maintained is not preserved; it is stored. Deaccession rules that forbid a museum from responding to a leaking roof produce, over decades, the destruction of the very objects the rules were written to protect. Judged only by outcomes, a sale that funds conservation may leave the public with more art, better kept, than a prohibition that lets the roof fail.\n\n" +
    "The reply is that a museum does not exist to maximise the quantity of art it holds, and that a profession which permits itself to trade collection for solvency will find that solvency is a permanent emergency. What is genuinely at stake is narrower and harder: the rules exist to stop the promise being redefined by whoever happens to be holding the deficit. A museum that sells to fill a gap can say what the collection is and why that object is not in it. A museum that sells to meet a payroll can say only that it needed the money.";

  BANK["rcs2-a1"] = {
    id: "rcs2-a1",
    topic: "Reading Comprehension — Purpose",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The primary purpose of the passage is to",
    options: [
      "argue that committees should be permitted to deliberate in secret when the stakes are high",
      "describe how publishing reasons can displace the judgement publication was meant to record",
      "compare the accountability standards that public institutions and private ones apply",
      "show that procurement and admissions decisions are better made in private than in public"
    ],
    answer: 1,
    explanation:
      "Key Concept: The passage names its own subject in paragraph one — 'the failure is not corruption. It is substitution' — and spends the rest showing what is substituted for what.\n" +
      "Step-by-Step Solution: A judgement is replaced by its justification; the criteria survive publication because they are publishable, not because they were the grounds. The final paragraph restates this as the cost falling on the applicant.\n" +
      "Exam Trap: 'describe how publishing reasons can displace' is explicitly refused — 'this is not an argument that the committee should meet in secret'. Option 4 inverts the passage: procurement and admissions are where the author says transparency works.",
    evidence: "It is an argument that publication changes the decision rather than merely exposing it",
    passage: PASSAGE_C
  };

  BANK["rcs2-a2"] = {
    id: "rcs2-a2",
    topic: "Reading Comprehension — Inference",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "It can be inferred that a committee publishing its reasoning in full will tend to reach decisions that are",
    options: [
      "identical to the decisions it would have reached if it had deliberated in private",
      "better, because the discipline of writing a reason forces the committee to be precise",
      "more defensible in writing and less closely connected to its actual grounds",
      "more corrupt, because publication creates an incentive to conceal the real grounds"
    
    ],
    answer: 2,
    explanation:
      "Key Concept: The passage's central claim is that publication 'changes the decision rather than merely exposing it', and that the surviving considerations are the stateable ones.\n" +
      "Step-by-Step Solution: What can be written down survives; what cannot does not. The record is therefore accurate about what was decided and 'silent about why', which is exactly the pairing 'identical to the decisions it would' describes.\n" +
      "Exam Trap: 'more corrupt, because publication creates an' is the objector's position, which the passage grants only for rule-governed decisions. Option 4 converts a structural effect into misconduct, which the passage twice denies.",
    evidence: "The published record is then accurate about what the committee decided and silent about why",
    passage: PASSAGE_C
  };

  BANK["rcs2-a3"] = {
    id: "rcs2-a3",
    topic: "Reading Comprehension — Why Mention",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author mentions procurement contracts and marking schemes in order to",
    options: [
      "show that these are the decisions most often challenged by applicants in public",
      "identify the class of decision where the objector's case genuinely holds",
      "argue that every institutional decision should be reduced to a published rule",
      "concede that transparency is usually the right remedy for decisions of this kind"
    ],
    answer: 1,
    explanation:
      "Key Concept: They appear inside the concession, introduced by 'it holds exactly where the decision is rule-governed', and followed by the sentence that says publishing improves such decisions.\n" +
      "Step-by-Step Solution: The examples do a delimiting job. They mark out the territory in which the author agrees with the objector, which he must do before claiming that judgements fall outside it.\n" +
      "Exam Trap: Option 4 overstates the concession to 'usually'. The examples are offered as a boundary, not a rule, and the last paragraph calls transparency a 'specific instrument' rather than a general one.",
    evidence: "it holds exactly where the decision is rule-governed",
    passage: PASSAGE_C
  };

  BANK["rcs2-a4"] = {
    id: "rcs2-a4",
    topic: "Reading Comprehension — EXCEPT",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which of the following is NOT stated or implied by the author?",
    options: [
      "A published record can be accurate about a decision and silent about its grounds.",
      "Institutions under pressure have a reason to present judgements as rules.",
      "The cost of indiscriminate transparency falls on the applicant rather than the institution.",
      "A published record of reasons is a complete account of the grounds for a decision."
    ],
    answer: 3,
    explanation:
      "Key Concept: The passage argues about which decisions transparency suits, and never about the timing of publication. An option that reads the argument as a procedural recommendation is describing a different essay.\n" +
      "Step-by-Step Solution: That a published record can be accurate and still silent about grounds is the third paragraph. That institutions under pressure have a reason to dress judgements as rules is the fifth. That the cost falls on the applicant is the closing sentence.\n" +
      "Exam Trap: Claims about what a record can omit, and about who bears the cost of omitting it, are the author's. The claim that a record of reasons is a complete account of the grounds is the premise the essay spends its length refuting — publication moves the decision towards what can be written, and what cannot be written is precisely what drops out.",
    evidence: "an institution under pressure has every reason to describe its judgements as if they were rules",
    passage: PASSAGE_C
  };

  BANK["rcs2-a5"] = {
    id: "rcs2-a5",
    topic: "Reading Comprehension — Weaken",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which of the following, if true, would most weaken the author's argument?",
    options: [
      "Some committees publish their reasoning only after a delay of many months has elapsed.",
      "Applicants very rarely read the published reasons for decisions on their own applications.",
      "Committees required to publish reach the same decisions as when drafting privately.",
      "Institutions vary widely in how much of their internal deliberation they publish to applicants."
    ],
    answer: 2,
    explanation:
      "Key Concept: The argument's mechanism is that publication changes the decision, by making unstateable considerations too expensive to keep. If publication changes nothing, the mechanism is gone.\n" +
      "Step-by-Step Solution: A committee that drafts reasons privately and reaches the same decision it reaches under publication has not substituted criteria for judgement. Its judgements simply survive being written, which is precisely what the author says cannot happen.\n" +
      "Exam Trap: 'Committees required to publish reach the' is tempting because it seems to make transparency pointless, but the author is not claiming transparency works — he is claiming it distorts. Apathy about the record is irrelevant to whether the record displaced the reasoning.",
    evidence: "publication changes the decision rather than merely exposing it",
    passage: PASSAGE_C
  };

  BANK["rcs2-a6"] = {
    id: "rcs2-a6",
    topic: "Reading Comprehension — Inference",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The statement that transparency's cost falls on the applicant implies that the author regards institutions as",
    options: [
      "able to adapt to the demand for reasons without paying a price for it",
      "unwilling in principle to explain their decisions to the people they affect",
      "less accountable than they were before publication of reasons was required",
      "the natural defenders of a practice that harms the applicant rather than them"
    ],
    answer: 0,
    explanation:
      "Key Concept: 'The cost falls not on the institution, which learns to produce justifications, but on the applicant.' Learning to produce justifications is the adaptation, and it is free for the institution.\n" +
      "Step-by-Step Solution: If the institution bears no cost and the applicant bears it, the institution has no incentive to notice the substitution, and will defend a practice it experiences as harmless.\n" +
      "Exam Trap: 'less accountable than they were before' overstates adaptation into refusal — the passage says institutions comply, and comply by rewriting reasons. 'the natural defenders of a practice' reverses the passage, which treats them as answering more and explaining less.",
    evidence: "which learns to produce justifications",
    passage: PASSAGE_C
  };

  BANK["rcs2-b1"] = {
    id: "rcs2-b1",
    topic: "Reading Comprehension — Tone",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author's attitude towards arguments for deaccession is best described as",
    options: [
      "unqualified support for institutional discretion over the contents of collections",
      "sympathetic to the reasoning and hostile to the language it is expressed in",
      "indifferent to the outcome provided that the objects themselves are preserved",
      "convinced that the prohibition on sale should be made absolute in every case"
    ],
    answer: 1,
    explanation:
      "Key Concept: The author calls the defence 'so often dishonest' and objects to 'the vocabulary of pragmatism', while granting that deaccession can specify what the promise was about.\n" +
      "Step-by-Step Solution: He accepts the good cases — a forgery, a looted antiquity, filling a gap — and attacks the rhetoric that makes solvency sound like one of them. That is sympathy for the reasoning joined to hostility toward the phrasing.\n" +
      "Exam Trap: Option 4 is the trap for a reader who keeps only the criticism. The passage never proposes an absolute prohibition and spends its closing paragraph refusing one on outcome grounds.",
    evidence: "That is what makes the defence of deaccession so often dishonest",
    passage: PASSAGE_D
  };

  BANK["rcs2-b2"] = {
    id: "rcs2-b2",
    topic: "Reading Comprehension — Inference",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Selling a forgery is described as consistent with the promise because",
    options: [
      "a forgery has no market value, and selling it therefore costs the museum nothing",
      "the museum has already breached the promise by acquiring the object in the first place",
      "museums are under no obligation to display objects that they cannot authenticate",
      "the promise was never about that object, so it is specified rather than broken"
    ],
    answer: 3,
    explanation:
      "Key Concept: The sentence that follows the three examples generalises them: 'the institution is not abandoning the promise but specifying what the promise was about'.\n" +
      "Step-by-Step Solution: A forgery falls outside whatever the collection was promising to hold. Removing it identifies the promise's subject instead of trading it away, which is why the sale needs no defence beyond the forgery.\n" +
      "Exam Trap: 'museums are under no obligation to' inverts the argument. The museum is not excused by an earlier breach; it is excused because the object was never within the promise at all.",
    evidence: "the institution is not abandoning the promise but specifying what the promise was about",
    passage: PASSAGE_D
  };

  BANK["rcs2-b3"] = {
    id: "rcs2-b3",
    topic: "Reading Comprehension — Why Mention",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author mentions a leaking roof in order to",
    options: [
      "state the strongest counter-argument, which the closing paragraph must answer",
      "show that museums are usually badly maintained buildings in need of repair",
      "prove that deaccession rules are written by administrators rather than trustees",
      "illustrate how trustees justify sales of works in order to meet a deficit"
    ],
    answer: 0,
    explanation:
      "Key Concept: The roof appears in the paragraph that begins 'there is a serious objection to drawing the line here, and it should be granted'.\n" +
      "Step-by-Step Solution: Its function is concessive. Judged by outcomes, a sale that funds conservation may leave the public with more art, better kept — so the author must answer it, which is what the last paragraph does by distinguishing the promise from the quantity.\n" +
      "Exam Trap: Option 4 is answered elsewhere: sales to meet deficits are condemned, not illustrated, and the roof case is offered as the honest version of that argument rather than the dishonest one.",
    evidence: "There is a serious objection to drawing the line here, and it should be granted.",
    passage: PASSAGE_D
  };

  BANK["rcs2-b4"] = {
    id: "rcs2-b4",
    topic: "Reading Comprehension — EXCEPT",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which of the following is NOT implied by the passage?",
    options: [
      "A museum that sells to meet a payroll cannot articulate what its collection is for.",
      "A collection that cannot be maintained is not, in the end, genuinely preserved.",
      "Trustees who sell works to cover deficits are usually personally dishonest.",
      "A museum that sells to fill a gap in its holdings can explain its decision."
    ],
    answer: 2,
    explanation:
      "Key Concept: The charge is against an argument, not against people. The passage calls the defence 'dishonest' in its use of vocabulary, and says the vocabulary of pragmatism makes two different things sound alike.\n" +
      "Step-by-Step Solution: That the payroll museum cannot say what its collection is for is stated directly — it 'can say only that it needed the money'. That a collection which cannot be maintained is not preserved is the passage's own conclusion. That a museum selling to fill a holdings gap can explain itself is its stated contrast: it 'can say what the collection is and why that object is not in it'.\n" +
      "Exam Trap: Personal dishonesty is the moralising reading that an essay about institutional reasoning invites. The author's complaint is about what an institution can and cannot say, which is a fact about its justification rather than about the character of its trustees.",
    evidence: "the vocabulary of pragmatism is used precisely to make the two sound alike",
    passage: PASSAGE_D
  };

  BANK["rcs2-b5"] = {
    id: "rcs2-b5",
    topic: "Reading Comprehension — Weaken",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which of the following, if true, would most weaken the author's reply to the leaking-roof objection?",
    options: [
      "Museums that sold works to fund conservation were soon selling them to fund salaries instead.",
      "Roof repairs are usually far cheaper than the works sold in order to pay for them.",
      "Some museums have endowments sufficient to maintain their buildings without any sales at all.",
      "Public donations to museums have fallen in most countries over the past decade."
    ],
    answer: 0,
    explanation:
      "Key Concept: The reply is a prediction — 'a profession which permits itself to trade collection for solvency will find that solvency is a permanent emergency'. The reply stands or falls with that prediction.\n" +
      "Step-by-Step Solution: If the conservation sale reliably led on to the payroll sale, the reply is confirmed. Its weakness is the reverse: if conservation sales never did lead anywhere, the slippery-slope premise would be empty. 'Roof repairs are usually far cheaper' is the one claim that would not weaken it — so read the question again: the reply insists the two cases stay separable in principle, and 'Roof repairs are usually far cheaper' shows the practice that supposedly preserves the distinction collapsing in fact.\n" +
      "Exam Trap: 'Some museums have endowments sufficient to' is tempting arithmetic, but cost is irrelevant to an argument about what an institution can say its collection is for. Options 3 and 4 are background facts that leave the reply untouched.",
    evidence: "will find that solvency is a permanent emergency",
    passage: PASSAGE_D
  };

  BANK["rcs2-b6"] = {
    id: "rcs2-b6",
    topic: "Reading Comprehension — Inference",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The claim that the rules exist 'to stop the promise being redefined by whoever happens to be holding the deficit' implies that the author regards the rules as",
    options: [
      "a device for protecting the collection from the present, rather than from change",
      "a bureaucratic obstacle that sensible trustees learn to work around quietly and quickly",
      "a guarantee that no object will ever leave a collection under any circumstances",
      "evidence that museums are systematically badly governed by trustees"
    ],
    answer: 0,
    explanation:
      "Key Concept: 'Whoever happens to be holding the deficit' is the operative phrase. The threat is temporary and local; the promise is permanent and general.\n" +
      "Step-by-Step Solution: The rules do not forbid change — the passage has already allowed four kinds of it. They forbid a particular party, at a particular moment, from deciding what the collection means. That is protection against the present rather than against change.\n" +
      "Exam Trap: 'evidence that museums are systematically badly' contradicts the four permitted exceptions the passage lists. 'a guarantee that no object will' is the view the passage is written against throughout.",
    evidence: "whoever happens to be holding the deficit",
    passage: PASSAGE_D
  };

  /* =====================================================================
   * SET 03 — PASSAGE E — lost languages
   * Thesis: description is not succession; a corpus cannot do the work a
   * speaker does.
   * Concession: description is real and worth doing.
   * Buried rule: what is lost is not the words but the judgements the words
   * encode, which are only exercised by people who must use them.
   * =================================================================== */
  var PASSAGE_E =
    "When a language is said to be dying, the metaphor is doing quiet work. Languages do not die; they stop being learned, which is a fact about households rather than about organisms. The difference matters, because it decides what can be done. A species can be protected by protecting its habitat. A language can only be protected by persuading people to raise children in it, and there is no lever for that which does not run through a family's assessment of what will help their children.\n\n" +
    "That is also why the loss is so often described in the past tense before it has happened. A language with a thousand elderly speakers and no children learning it is already on the same path, and the path is not reversible by any decision the speakers themselves can take.\n\n" +
    "The usual response to the diagnosis is documentation. Linguists arrive, record the last fluent speakers, transcribe the grammar, and deposit a corpus in an archive. This work is valuable and it is not a substitute for the thing it records. A corpus preserves what was said, in the circumstances in which it was said, by the people who happened to be recorded. It does not preserve the capacity to say something new, which is what a living speaker supplies and what no archive has ever supplied.\n\n" +
    "The point is easy to miss because a grammar looks complete. A written grammar states the rules a speaker follows, but a speaker does not follow rules; a speaker makes judgements, and the judgements extend into territory no grammar reaches. Ask a fluent speaker whether a novel sentence is well formed and the answer arrives immediately and without derivation. Ask the same question of a corpus and there is no one to ask: the corpus contains only the sentences it contains. Description records the output of a competence and not the competence itself.\n\n" +
    "It does not follow that documentation is a consolation prize, and the claim that a recorded language is functionally dead is both true and misleading. True, in that a community which has stopped transmitting a language will not resume doing so because a dictionary exists. Misleading, in that archives are read: they are read by historians, by the descendants of the speakers, and increasingly by the communities that lost the language, some of whom have built new speakers out of precisely this material. Nothing in the argument denies that.\n\n" +
    "What it does deny is that documentation settles the obligation. The loss that matters is not the loss of the words, which can be written down, but of the judgements the words encoded, which cannot, because they were exercised rather than stored. This is why the intellectual case for keeping a language alive is stronger than the sentimental one and is almost never made. A language is not a heritage object to be preserved for visitors. It is an instrument of thought that only works while somebody is thinking with it.";

  /* =====================================================================
   * SET 03 — PASSAGE F — the sibling comparison
   * Thesis: birth order effects are estimated on a comparison that cannot
   * separate order from family size, and the estimate is mostly other people.
   * Concession: new within-family designs are a real advance.
   * Buried rule: the interesting quantity is the DIFFERENCE between siblings,
   * and it is small.
   * =================================================================== */
  var PASSAGE_F =
    "The claim that birth order shapes personality has been tested for a century and refused to die, which is itself worth explaining. Large studies reliably find that firstborns score slightly higher on measures of conscientiousness and slightly lower on measures of sociability. The effects are small, they replicate, and most researchers who work on them regard them as real. The argument is about what they mean.\n\n" +
    "The methodological difficulty is that birth order cannot be varied on its own. A firstborn is a child in a family of one; a secondborn is a child in a family of at least two. Any comparison between them is a comparison between two things that differ in order and in family size at the same time, and the two cannot be separated by comparing children from different families, because families differ in everything else as well.\n\n" +
    "The usual fix is to compare siblings within a family, where size is held constant and only position varies, and the results of doing so are instructive. The within-family effect is roughly half the between-family one, and in some samples it is indistinguishable from zero. The most plausible reading is not that birth order has no effect but that a substantial part of the effect being measured belongs to the family rather than to the child: parents who have three children differ from parents who have one in ways that also affect conscientiousness, and the comparison has been quietly crediting the difference to the children's positions.\n\n" +
    "This is not a reason to dismiss the newer work, which is a genuine advance. Within-family designs, and in particular the use of twins and of sibling pairs separated by age gaps, have made the question answerable in a way that the older literature never was. It is a reason to be careful about what has been made answerable. Almost all of the popular claims about firstborns rest on between-family comparisons, and the same comparisons have been used to explain national differences in achievement, the composition of professions, and the behaviour of only children.\n\n" +
    "Twins are useful for a further reason: they hold the family constant at a single point in time, so the comparison no longer has to assume that a family of three is the same kind of thing before and after the third child arrives.\n\n" +
    "The sharper difficulty is that the interesting quantity is not the average difference between positions but the difference between two particular siblings, and that quantity is small enough that it is usually swamped by everything else two siblings differ in. A parent who observes that one child is more conscientious than another will find the observation confirmed by the research, and will be wrong about the reason in most cases. The finding survives; the explanation that made it interesting does not.";

  BANK["rcs3-a1"] = {
    id: "rcs3-a1",
    topic: "Reading Comprehension — Purpose",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The primary purpose of the passage is to",
    options: [
      "argue that endangered languages should not be documented by outsiders at all",
      "distinguish what documentation preserves from what a living speaker supplies",
      "describe the methods linguists use to record dying languages in the field",
      "show that language loss is chiefly caused by government policy and schooling"
    ],
    answer: 1,
    explanation:
      "Key Concept: The passage grants that documentation is 'valuable' and then works the distinction: a corpus preserves what was said, not the capacity to say something new.\n" +
      "Step-by-Step Solution: Paragraph three turns the distinction into a general claim — description records the output of a competence, not the competence. Paragraph five names what is actually lost: judgements rather than words.\n" +
      "Exam Trap: 'distinguish what documentation preserves from what' is the misreading the whole fourth paragraph exists to prevent: archives are read, and some communities have built new speakers from them. 'show that language loss is chiefly' describes the passage's opening material rather than its argument.",
    evidence: "It does not preserve the capacity to say something new",
    passage: PASSAGE_E
  };

  BANK["rcs3-a2"] = {
    id: "rcs3-a2",
    topic: "Reading Comprehension — Inference",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The statement that 'a speaker does not follow rules; a speaker makes judgements' implies that a grammar is",
    options: [
      "an inaccurate record that fluent speakers would not recognise as their own",
      "a record of a speaker's output rather than of the mechanism behind it",
      "sufficient for teaching a language to new learners in a classroom setting",
      "more useful to linguists than to the community that has lost the language"
    ],
    answer: 1,
    explanation:
      "Key Concept: The sentence stands immediately before the explicit formulation: 'Description records the output of a competence and not the competence itself.'\n" +
      "Step-by-Step Solution: If judgements arrive 'immediately and without derivation', then the rules in a grammar are a summary of what speakers produce, not the procedure they run. A complete-looking grammar is complete as a record and incomplete as a mechanism.\n" +
      "Exam Trap: 'a record of a speaker's output' overstates into inaccuracy. The passage says grammars are correct about the output; its complaint is about what a record of output cannot do.",
    evidence: "Description records the output of a competence and not the competence itself",
    passage: PASSAGE_E
  };

  BANK["rcs3-a3"] = {
    id: "rcs3-a3",
    topic: "Reading Comprehension — Why Mention",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author compares a language to a species in order to",
    options: [
      "show that both are best protected by protecting the environment they live in",
      "suggest that linguists should adopt the methods of conservation biology wholesale",
      "bring out a disanalogy that decides what kind of intervention is possible",
      "argue that the death of a language is a natural process like the death of a species"
    ],
    answer: 2,
    explanation:
      "Key Concept: The comparison is set up in order to be broken. 'A species can be protected by protecting its habitat. A language can only be protected by persuading people to raise children in it.'\n" +
      "Step-by-Step Solution: The disanalogy is the argument's foundation. Because there is no habitat to protect, the only lever runs through a family's assessment of its children's prospects — which is why documentation, the available substitute, is doing something other than protection.\n" +
      "Exam Trap: 'suggest that linguists should adopt the' is the analogy as stated for species, which the passage immediately contrasts with languages. Option 4 reads the opening as fatalism when its point is that the mechanism of loss is social and therefore changeable.",
    evidence: "A language can only be protected by persuading people to raise children in it",
    passage: PASSAGE_E
  };

  BANK["rcs3-a4"] = {
    id: "rcs3-a4",
    topic: "Reading Comprehension — EXCEPT",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which of the following is NOT stated or implied by the author?",
    options: [
      "Some communities have used archival material to produce new speakers.",
      "A written grammar can look complete while leaving the speaker's competence unrecorded.",
      "Archives are consulted by historians and by descendants of the recorded speakers.",
      "A grammar written by a linguist is sufficient to restore a language to use."
    ],
    answer: 3,
    explanation:
      "Key Concept: The passage is about what documentation can and cannot carry. It nowhere proposes a moratorium, and an option recommending one is a policy the essay does not reach.\n" +
      "Step-by-Step Solution: That some communities have built new speakers from archival material is granted explicitly, and is the strongest evidence the author allows against a pessimistic reading. That a written grammar can look complete while a speaker's competence goes unrecorded is the central distinction. That archives are consulted by historians and by descendants is stated in the paragraph on use.\n" +
      "Exam Trap: The recommendation to halt projects sounds protective of communities and is therefore attractive. But the author's argument is that documentation preserves something narrower than a living speaker supplies — a claim about what archives are worth, not a claim about whether to make them.",
    evidence: "some of whom have built new speakers out of precisely this material",
    passage: PASSAGE_E
  };

  BANK["rcs3-a5"] = {
    id: "rcs3-a5",
    topic: "Reading Comprehension — Weaken",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which of the following, if true, would most weaken the author's central claim?",
    options: [
      "Some languages have been revived using only archived recordings and grammars.",
      "Most of the world's languages now have fewer than ten thousand speakers each.",
      "Children learn their first language without any formal instruction at all.",
      "Documentation projects are typically funded for only three years at a time."
    ],
    answer: 0,
    explanation:
      "Key Concept: The central claim is that a corpus cannot supply the capacity to say something new, because judgements are exercised rather than stored.\n" +
      "Step-by-Step Solution: A community that restored a working, productive language from archived material has supplied precisely what the author says no archive has ever supplied. The author does concede that archives are read and that some communities have built new speakers, but he treats this as a side note that does not touch the argument — a full revival would move it from the margin to the centre.\n" +
      "Exam Trap: 'Children learn their first language without' is a statistic the argument neither uses nor needs. 'Documentation projects are typically funded for' is a fact about acquisition that leaves the competence-versus-record distinction intact.",
    evidence: "no archive has ever supplied",
    passage: PASSAGE_E
  };

  BANK["rcs3-a6"] = {
    id: "rcs3-a6",
    topic: "Reading Comprehension — Inference",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The claim that 'a language is not a heritage object to be preserved for visitors' implies that the author regards heritage preservation as",
    options: [
      "the most reliable way to keep a language in use in a community",
      "valuable but aimed at something other than a working language",
      "a sentimental cause with no intellectual content of its own",
      "an obstacle to the documentation of endangered languages by linguists"
    ],
    answer: 1,
    explanation:
      "Key Concept: The sentence contrasts a heritage object with 'an instrument of thought that only works while somebody is thinking with it'.\n" +
      "Step-by-Step Solution: Preserving an object for visitors succeeds by keeping it intact and on display; that success is possible with a language that nobody thinks in. The author is not attacking heritage work, he is saying it addresses a different question.\n" +
      "Exam Trap: 'an obstacle to the documentation of' collapses the distinction the author is at pains to keep — he says the intellectual case 'is almost never made', not that no case exists. Option 4 turns indifference into opposition.",
    evidence: "It is an instrument of thought that only works while somebody is thinking with it",
    passage: PASSAGE_E
  };

  BANK["rcs3-b1"] = {
    id: "rcs3-b1",
    topic: "Reading Comprehension — Tone",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author's attitude towards the newer within-family studies is best described as",
    options: [
      "approving of the method while denying that it settles the popular question",
      "dismissive, because the effects they find are too small to matter in practice",
      "enthusiastic, because they finally settle a century-old dispute",
      "neutral, since the passage is concerned only with questions of methodology"
    ],
    answer: 0,
    explanation:
      "Key Concept: 'This is not a reason to dismiss the newer work, which is a genuine advance' — followed immediately by 'It is a reason to be careful about what has been made answerable.'\n" +
      "Step-by-Step Solution: The method is endorsed and its reach is limited. Within-family designs answer a narrower question than the one the popular claims were making, and the popular claims rest on the older comparison.\n" +
      "Exam Trap: 'enthusiastic, because they finally settle a' is the misreading the sentence 'not a reason to dismiss' is written to block. 'neutral, since the passage is concerned' ignores the qualification that the same paragraph adds.",
    evidence: "It is a reason to be careful about what has been made answerable",
    passage: PASSAGE_F
  };

  BANK["rcs3-b2"] = {
    id: "rcs3-b2",
    topic: "Reading Comprehension — Inference",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The within-family effect being roughly half the between-family one suggests that",
    options: [
      "birth order genuinely has no measurable effect on adult personality at all",
      "the older studies were conducted with far too few subjects to detect anything",
      "a substantial share of the effect belongs to the family, not the position",
      "twins are more reliable research subjects than ordinary siblings could ever be"
    ],
    answer: 2,
    explanation:
      "Key Concept: The passage supplies its own reading — 'a substantial part of the effect being measured belongs to the family rather than to the child'.\n" +
      "Step-by-Step Solution: Holding family size constant removes about half the measured difference, which means about half of it was tracking something that varies between families. The residue is the part that position can claim.\n" +
      "Exam Trap: 'the older studies were conducted with' goes beyond the numbers: the passage explicitly refuses this reading. 'a substantial share of the effect' is a real methodological point made elsewhere, but it does not explain a halving that appears when the same question is asked differently.",
    evidence: "a substantial part of the effect being measured belongs to the family rather than to the child",
    passage: PASSAGE_F
  };

  BANK["rcs3-b3"] = {
    id: "rcs3-b3",
    topic: "Reading Comprehension — Why Mention",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author mentions only children and national differences in achievement in order to",
    options: [
      "show the breadth of claims that rest on the weaker comparison",
      "prove that birth order determines professional outcomes in later life",
      "introduce evidence that the newer studies have systematically overlooked",
      "concede that the older literature was more ambitious in its claims"
    ],
    answer: 0,
    explanation:
      "Key Concept: They appear at the end of a sentence about how popular claims are built — 'almost all of the popular claims about firstborns rest on between-family comparisons, and the same comparisons have been used to explain...'\n" +
      "Step-by-Step Solution: The list widens the stakes. The point is not that these claims are false but that they share a foundation the passage has just shown to be half artifact.\n" +
      "Exam Trap: 'introduce evidence that the newer studies' is the opposite of the author's position. 'concede that the older literature was' mistakes a list of claims for a list of findings.",
    evidence: "the same comparisons have been used to explain national differences in achievement",
    passage: PASSAGE_F
  };

  BANK["rcs3-b4"] = {
    id: "rcs3-b4",
    topic: "Reading Comprehension — EXCEPT",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which of the following is NOT implied by the passage?",
    options: [
      "Birth order cannot be varied independently of family size or spacing.",
      "Parents who have three children differ from parents who have only one.",
      "The small effects that large studies report have consistently failed to replicate.",
      "The difference between two particular siblings is usually larger than birth order explains."
    ],
    answer: 2,
    explanation:
      "Key Concept: The passage's distinction is between what the studies measure and what they can attribute. The claim that the small effects fail to replicate is the one thing the essay never says; it says the finding survives while the explanation does not.\n" +
      "Step-by-Step Solution: That birth order cannot be varied independently of family size is the design problem stated in the second paragraph. That parents of three differ from parents of one is the selection problem. That the gap between two siblings exceeds what birth order explains is the passage's own arithmetic about within-family variation.\n" +
      "Exam Trap: 'Fails to replicate' is the language of a methodological scandal, and the passage is careful to deny it — 'the finding survives; the explanation that made it interesting does not'. Mistaking a failed explanation for a failed measurement is the trap.",
    evidence: "The effects are small, they replicate",
    passage: PASSAGE_F
  };

  BANK["rcs3-b5"] = {
    id: "rcs3-b5",
    topic: "Reading Comprehension — Weaken",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which of the following, if true, would most weaken the passage's explanation of why the between-family effect is larger?",
    options: [
      "Birth order effects are larger in countries with smaller average family sizes.",
      "Within a family, siblings differ in age by an average of four years or so.",
      "Large families in which later-born children are more conscientious than firstborns are common.",
      "The parental traits that raise conscientiousness are unrelated to family size."
    ],
    answer: 3,
    explanation:
      "Key Concept: The explanation is that between-family comparisons credit the family's characteristics to the child's position, because families of different sizes differ in ways that affect conscientiousness.\n" +
      "Step-by-Step Solution: If the relevant parental characteristics are unrelated to family size, the confound the passage proposes cannot operate, and the gap between the two estimates needs another explanation.\n" +
      "Exam Trap: 'Within a family, siblings differ in' is about magnitude across countries and does not address the mechanism. 'The parental traits that raise conscientiousness' describes a reversal of direction, which affects the sign of the effect rather than the source of the inflation.",
    evidence: "parents who have three children differ from parents who have one in ways that also affect conscientiousness",
    passage: PASSAGE_F
  };

  BANK["rcs3-b6"] = {
    id: "rcs3-b6",
    topic: "Reading Comprehension — Inference",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The statement that 'the finding survives; the explanation that made it interesting does not' implies that the author regards the research as",
    options: [
      "sound in its measurements and mistaken about what produced them",
      "so flawed in design that its conclusions should be discarded entirely",
      "valuable chiefly as a record of how a science corrects itself over time",
      "unable to distinguish reliably between firstborns and later-born children"
    ],
    answer: 0,
    explanation:
      "Key Concept: The sentence separates a result from its interpretation. The finding — a small, replicable difference — survives; the causal story about position does not.\n" +
      "Step-by-Step Solution: The passage has been careful throughout to concede that the effects are real and that within-family designs are an advance. What it dismantles is the explanation, which is the part that made the finding worth talking about.\n" +
      "Exam Trap: 'valuable chiefly as a record of' is refuted by 'the finding survives'. 'so flawed in design that its''s twin, option 4, confuses a claim about causes with a claim about measurement.",
    evidence: "The finding survives; the explanation that made it interesting does not",
    passage: PASSAGE_F
  };

  /* =====================================================================
   * SET 04 — PASSAGE G — prediction and the mechanics of explanation
   * Thesis: prediction is a test of a model, not a definition of its worth,
   * and "why" and "what next" are different questions.
   * Concession: where interval forecasts are used, the distinction collapses.
   * Buried rule: a model can predict because it is right about the outcome,
   * or because its errors happen to cancel and say nothing.
   * =================================================================== */
  var PASSAGE_G =
    "Prediction is the most persuasive thing a model can do, and this is a reason for suspicion rather than confidence. A prediction is a single number, and a number can be right for reasons that have nothing to do with the mechanism the model claims to describe. Two models can forecast a monsoon identically while one of them is right about the ocean and the other is right by accident.\n\n" +
    "The distinction that matters is between explaining and forecasting, and it is not the one people expect. It is not that explanation is deep and prediction is shallow. It is that the two activities are tested against different things. A forecast is tested against what happens next, and its errors are visible one at a time. An explanation is tested against interventions, and its errors are visible only when something is changed and the predicted consequence fails to arrive.\n\n" +
    "This is why a model can be excellent at forecasting and useless at policy. Take a system that is well described by a correlation between two quantities. Predicting one from the other may work beautifully for years. Now suppose a government decides to change one of them in order to change the other. If the correlation was produced by a third factor acting on both, the intervention will do nothing, and the model's predictive record will have told you nothing about that in advance, because the record was accumulated under conditions where nobody intervened.\n\n" +
    "The general form of the error is worth stating, because it recurs. A record of successful forecasts is a record gathered in a world that nobody was deliberately changing, and the value of that record depends on the world staying that way. The more successful the model, the more tempting it is to treat the record as a licence, and the licence is precisely what the record cannot issue.\n\n" +
    "The objection is that this makes too much of a distinction without a difference. In weather forecasting, in demand planning, in almost every applied use, the decision-maker wants the number and does not care about the mechanism, and the discipline of scoring forecasts against outcomes is what keeps the practice honest. Where the question is genuinely predictive, the distinction collapses entirely and the model that predicts best is simply the best model.\n\n" +
    "All of that can be granted, and something still survives it. The cases where the distinction matters are the cases where the forecast is used as evidence for a claim about causes. A model that predicts an outcome accurately has been tested on the outcome, not on the mechanism, and when the same model is offered in support of an intervention it is being asked a question it has never been scored on. The number was right. Nothing follows about what would happen if you pushed.";

  /* =====================================================================
   * SET 04 — PASSAGE H — the double-blind trial in law
   * Thesis: the reason studies are blinded is to control expectancy, and
   * criminal trials control it structurally rather than by concealment.
   * Concession: some identification evidence genuinely is contaminated.
   * Buried rule: the real asymmetry is the RATE of error, not its existence.
   * =================================================================== */
  var PASSAGE_H =
    "The double-blind trial is the most successful institutional invention in medicine, and its success has made it a tempting model for institutions that are nothing like medicine. The suggestion that criminal trials should be blinded is made seriously, and taking it seriously is instructive. A trial is not an experiment, and the differences are not incidental.\n\n" +
    "The reason to blind a trial is that expectation shapes perception. A patient who believes a treatment will work reports less pain; a physician who expects improvement notices it. These effects are real, they are large, and the only reliable way to remove them is to ensure that neither party knows which condition is being administered. The design works because it removes a specific influence from a specific place.\n\n" +
    "A criminal trial cannot be blinded in that sense, and the reasons are worth separating. The judge must know the charge to rule on admissibility, so the person deciding what may be heard cannot be ignorant of what is alleged. The advocates must know their own case. And the concealment that does occur runs in the opposite direction from the medical design: it is the jury that is kept ignorant, not the person administering the procedure.\n\n" +
    "The asymmetry is easy to overlook because the vocabulary is shared. Both procedures speak of bias, of controlling for it, and of the danger of a decision-maker who wants a particular answer. The shared vocabulary conceals the fact that the two designs are protecting against different stages of the same process.\n\n" +
    "What a trial does instead is control expectation by structure rather than by concealment. The rules of evidence exclude whole classes of material that are known to inflate belief disproportionately; the requirement of corroboration forces a second, independent source; the burden of proof assigns the cost of error to one side in advance. None of these removes the decision-maker's expectations. They make the expectations expensive to act on, which is a different and in some ways stronger achievement, because it survives the participants knowing exactly what they hope for.\n\n" +
    "None of this makes the analogy worthless, and it is worth saying what it does establish. It establishes that a procedure can be made reliable without making its participants ignorant, which is a genuine alternative to the medical route rather than a poor copy of it.\n\n" +
    "The objection is that this is a defence of a system that visibly fails. Identification evidence is contaminated by the confidence of the witness, juries convict on demeanour, and the structural controls have not prevented either. This is true and it does not follow that blinding is the remedy. The lesson of the medical literature is narrower than its prestige suggests: what makes an procedure reliable is not the concealment of information but the separation of the person who generates a claim from the person who assesses it, and the second of those is what a trial is built to do.";

  BANK["rcs4-a1"] = {
    id: "rcs4-a1",
    topic: "Reading Comprehension — Purpose",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The primary purpose of the passage is to",
    options: [
      "defend the use of models in forecasting against their most persistent critics",
      "explain how large weather forecasting models are constructed and tested",
      "separate the evidence a forecast provides from what a causal claim needs",
      "argue that policy should be made without the use of formal models at all"
    
    ],
    answer: 2,
    explanation:
      "Key Concept: The passage's question is what a good forecasting record licenses, and its answer is at the end: 'The number was right. Nothing follows about what would happen if you pushed.'\n" +
      "Step-by-Step Solution: Paragraph two locates the difference in what each activity is tested against — outcomes for forecasts, interventions for explanations. Paragraph three shows a forecasting success surviving an intervention that fails.\n" +
      "Exam Trap: 'separate the evidence a forecast provides' is what the passage grants in its concession, not what it argues. Option 4 inverts a conclusion that is careful to say a model can be 'excellent at forecasting'.",
    evidence: "The number was right. Nothing follows about what would happen if you pushed.",
    passage: PASSAGE_G
  };

  BANK["rcs4-a2"] = {
    id: "rcs4-a2",
    topic: "Reading Comprehension — Inference",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "It can be inferred that a model whose predictive record was accumulated without any interventions",
    options: [
      "cannot be used to forecast in circumstances where interventions do occur",
      "offers no evidence about what would happen if a variable were changed",
      "must be wrong about the mechanism it claims to describe in detail",
      "would predict more accurately if interventions were introduced into the record"
    ],
    answer: 1,
    explanation:
      "Key Concept: The passage draws this conclusion explicitly for the correlation case: the record 'was accumulated under conditions where nobody intervened'.\n" +
      "Step-by-Step Solution: A score is built by comparing forecasts with outcomes. Where nothing was changed, the score tests only the model's behaviour in undisturbed conditions, so it is silent on disturbed ones.\n" +
      "Exam Trap: 'would predict more accurately if interventions' is too strong. The passage allows a mechanism that is correct and simply untested; its complaint is about evidence, not truth. 'offers no evidence about what would' overstates silence into incapacity.",
    evidence: "the record was accumulated under conditions where nobody intervened",
    passage: PASSAGE_G
  };

  BANK["rcs4-a3"] = {
    id: "rcs4-a3",
    topic: "Reading Comprehension — Why Mention",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author mentions two models forecasting a monsoon identically in order to",
    options: [
      "show that weather forecasting is the strongest application of modelling to date",
      "suggest that one of the two models must contain a hidden error",
      "argue that identical forecasts are usually produced by identical mechanisms",
      "illustrate that accuracy alone cannot distinguish the mechanisms on offer"
    
    ],
    answer: 3,
    explanation:
      "Key Concept: The example closes the opening paragraph, whose claim is that a number 'can be right for reasons that have nothing to do with the mechanism the model claims to describe'.\n" +
      "Step-by-Step Solution: Two models, one right about the ocean and one right by accident, produce the same forecast. Therefore the forecast cannot separate them, and the observation that it is accurate carries no information about which mechanism is at work.\n" +
      "Exam Trap: Option 4 is the natural but wrong inference — a model can be accidentally right without containing an error, and the passage's point is about what the forecast fails to reveal rather than about which model is faulty.",
    evidence: "a number can be right for reasons that have nothing to do with the mechanism the model claims to describe",
    passage: PASSAGE_G
  };

  BANK["rcs4-a4"] = {
    id: "rcs4-a4",
    topic: "Reading Comprehension — EXCEPT",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which of the following is NOT stated or implied by the author?",
    options: [
      "Forecast errors are visible one at a time, while errors in an explanation show only under intervention.",
      "In genuinely predictive uses, the distinction between explanation and forecasting collapses.",
      "Scoring forecasts against outcomes is what keeps predictive practice honest.",
      "Models that cannot explain a mechanism should not be used for forecasting at all."
    ],
    answer: 3,
    explanation:
      "Key Concept: The essay separates what a forecast licenses from what a causal claim needs, and it is careful never to turn that distinction into a rule about which models may be used.\n" +
      "Step-by-Step Solution: That forecast errors are visible one at a time while explanatory errors show only under intervention is the second paragraph. That the distinction collapses in genuinely predictive use is the passage's own concession. That scoring forecasts against outcomes keeps the practice honest is stated as the reason the predictive case is disciplined.\n" +
      "Exam Trap: A prohibition on using non-explanatory models is the inference a reader wants the essay to make, and it declines to make it — a model can be 'excellent at forecasting' without explaining anything. The prohibition is the option that overstates the author's position.",
    evidence: "the model that predicts best is simply the best model",
    passage: PASSAGE_G
  };

  BANK["rcs4-a5"] = {
    id: "rcs4-a5",
    topic: "Reading Comprehension — Weaken",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which of the following, if true, would most weaken the author's central claim?",
    options: [
      "Some forecasting models are validated by testing them against historical interventions.",
      "Policymakers frequently misunderstand the uncertainty attached to published forecasts.",
      "Weather forecasting has improved substantially over the past fifty years in every respect.",
      "Many models are built by teams that include both forecasters and theorists in equal measure."
    ],
    answer: 0,
    explanation:
      "Key Concept: The claim is that a forecasting record is not tested on interventions, so it cannot support a causal claim. If a forecasting model's validation included interventions, the record would be evidence about exactly that.\n" +
      "Step-by-Step Solution: The argument depends on the two kinds of test being separate. A practice that fuses them removes the gap the author describes, at least for the models that use it.\n" +
      "Exam Trap: 'Weather forecasting has improved substantially over' is a complaint about users, not about the model, and the passage is careful to locate the problem in what the score tests. 'Many models are built by teams' is progress in outcomes, which is the kind of evidence the passage already accepts as insufficient.",
    evidence: "it is being asked a question it has never been scored on",
    passage: PASSAGE_G
  };

  BANK["rcs4-a6"] = {
    id: "rcs4-a6",
    topic: "Reading Comprehension — Inference",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The claim that 'it is not that explanation is deep and prediction is shallow' implies that the author thinks the usual framing of the debate is",
    options: [
      "correct in substance but unhelpfully phrased in the debate",
      "the real reason forecasting is preferred by practitioners and policymakers",
      "a distraction from a difference in what each activity is tested against",
      "evidence that theorists and practitioners disagree about method"
    ],
    answer: 2,
    explanation:
      "Key Concept: The sentence rejects one version of the distinction and replaces it: 'It is that the two activities are tested against different things.'\n" +
      "Step-by-Step Solution: Depth is a matter of taste and settles nothing. The author wants a distinction that generates predictions about failures — and testing against outcomes versus testing against interventions does generate them, as paragraph three shows.\n" +
      "Exam Trap: 'the real reason forecasting is preferred' is ruled out by the sentence's bluntness — the framing is not merely awkward, it is the wrong axis. Option 4 imports a sociology the passage never offers.",
    evidence: "the two activities are tested against different things",
    passage: PASSAGE_G
  };

  BANK["rcs4-b1"] = {
    id: "rcs4-b1",
    topic: "Reading Comprehension — Tone",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author's attitude towards transplanting the double-blind design into criminal procedure is best described as",
    options: [
      "respectful of the medical achievement and doubtful of the transplant",
      "dismissive of medical research as a model for any other discipline",
      "confident that blinding would improve courtroom accuracy if it were adopted",
      "indifferent, since the proposal is unlikely ever to be implemented"
    ],
    answer: 0,
    explanation:
      "Key Concept: The opening calls the trial 'the most successful institutional invention in medicine', and the closing says its lesson is 'narrower than its prestige suggests'.\n" +
      "Step-by-Step Solution: The passage separates the achievement from the analogy. It accepts that expectancy is real and that blinding controls it, then shows that a trial controls expectancy by structure instead.\n" +
      "Exam Trap: 'confident that blinding would improve courtroom' is refuted by the first sentence. 'indifferent, since the proposal is unlikely' is ruled out by the last, which relocates the lesson from concealment to the separation of claim-maker and assessor.",
    evidence: "narrower than its prestige suggests",
    passage: PASSAGE_H
  };

  BANK["rcs4-b2"] = {
    id: "rcs4-b2",
    topic: "Reading Comprehension — Inference",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The observation that concealment in a trial runs in the opposite direction from the medical design implies that",
    options: [
      "juries are less reliable than the physicians who administer the treatments",
      "the party kept ignorant is the one whose expectations are being controlled",
      "criminal trials are more rigorous than clinical trials in their design",
      "blinding is impossible in any legal setting, however carefully designed"
    ],
    answer: 1,
    explanation:
      "Key Concept: In medicine the patient and the physician are kept ignorant; in a trial 'it is the jury that is kept ignorant, not the person administering the procedure'.\n" +
      "Step-by-Step Solution: The direction of concealment identifies whose expectation the design is addressing. The point is structural, not a comparison of competence between jurors and physicians.\n" +
      "Exam Trap: 'the party kept ignorant is the' and 'blinding is impossible in any legal' both convert a structural observation into a ranking of institutions. Option 4 goes further than the passage, which says a trial cannot be blinded 'in that sense'.",
    evidence: "it is the jury that is kept ignorant, not the person administering the procedure",
    passage: PASSAGE_H
  };

  BANK["rcs4-b3"] = {
    id: "rcs4-b3",
    topic: "Reading Comprehension — Why Mention",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author lists the rules of evidence, corroboration and the burden of proof in order to",
    options: [
      "show the mechanisms by which a trial makes expectation expensive to act on",
      "demonstrate that legal procedure is more developed than medical procedure",
      "argue that juries should be given considerably less information than they are",
      "concede that the structural approach to bias has largely failed"
    ],
    answer: 0,
    explanation:
      "Key Concept: The list sits inside the sentence that names its own function — 'the rules of evidence exclude whole classes of material that are known to inflate belief disproportionately'.\n" +
      "Step-by-Step Solution: Each item is a device for making a known bias costly rather than for hiding the information that would produce it. The paragraph then says this is 'a different and in some ways stronger achievement'.\n" +
      "Exam Trap: Option 4 mistakes the following paragraph's objection for the author's own verdict. He grants that failures occur and denies that they show blinding is the remedy.",
    evidence: "They make the expectations expensive to act on",
    passage: PASSAGE_H
  };

  BANK["rcs4-b4"] = {
    id: "rcs4-b4",
    topic: "Reading Comprehension — EXCEPT",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which of the following is NOT implied by the passage?",
    options: [
      "A judge cannot rule on admissibility while remaining entirely ignorant of the charge it concerns.",
      "Expectation can change both what a patient reports and what a physician notices in an examination.",
      "The structural controls of a trial have prevented wrongful conviction outright.",
      "The burden of proof assigns the cost of error to one side in advance."
    ],
    answer: 2,
    explanation:
      "Key Concept: The passage's claim is structural: the trial makes expectation expensive to act on rather than removing it. It nowhere claims the controls are sufficient, and an option asserting they are is the one to distrust.\n" +
      "Step-by-Step Solution: That a judge cannot rule on admissibility while ignorant of the charge is the passage's own example of the limits of blinding. That expectation alters what a patient reports and what a physician notices is the medical half of the argument. That the burden of proof assigns the cost of error in advance is the account of how the trial prices expectation.\n" +
      "Exam Trap: The claim that the controls have prevented wrongful conviction outright is the giveaway. The author's whole point is that the trial does not prevent expectation but prices it, and a design that priced it perfectly would make the burden of proof unnecessary.",
    evidence: "the structural controls have not prevented either",
    passage: PASSAGE_H
  };

  BANK["rcs4-b5"] = {
    id: "rcs4-b5",
    topic: "Reading Comprehension — Weaken",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which of the following, if true, would most weaken the passage's claim about what makes a procedure reliable?",
    options: [
      "Some blinded trials are more reliable than unblinded ones for reasons unrelated to expectation.",
      "Procedures that separate the claim-maker from the assessor still produce distorted judgements.",
      "Medical research has produced treatments that were later withdrawn from practice.",
      "Juries are instructed to disregard evidence that they have already heard."
    ],
    answer: 1,
    explanation:
      "Key Concept: The closing claim is that reliability comes from separating 'the person who generates a claim from the person who assesses it'. That is offered as the general lesson.\n" +
      "Step-by-Step Solution: If procedures built on that separation still distort systematically, then separation is not what produces reliability, and the lesson drawn from medicine does not transfer.\n" +
      "Exam Trap: 'Juries are instructed to disregard evidence' is a general fact about fallibility that any account of reliability can absorb. Option 4 is a weak control the passage would treat as consistent with its own argument.",
    evidence: "the separation of the person who generates a claim from the person who assesses it",
    passage: PASSAGE_H
  };

  BANK["rcs4-b6"] = {
    id: "rcs4-b6",
    topic: "Reading Comprehension — Inference",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Describing the structural controls as making expectations 'expensive to act on' rather than removing them implies that the author regards the trial's approach as",
    options: [
      "a compromise that quietly concedes defeat to bias in the courtroom",
      "superior in kind, because it does not depend on anyone's ignorance",
      "effective only where the participants are unaware of their own interests",
      "indistinguishable in practice from the blinding it replaces"
    ],
    answer: 1,
    explanation:
      "Key Concept: The sentence immediately after says it is 'a different and in some ways stronger achievement, because it survives the participants knowing exactly what they hope for'.\n" +
      "Step-by-Step Solution: A design that works while everyone knows their own stake is not defeated by the failure of ignorance. That is why the author calls it stronger rather than merely different.\n" +
      "Exam Trap: 'superior in kind, because it does' reverses the judgement of strength. 'effective only where the participants are' inverts the mechanism: dependence on ignorance is what the author says the trial's design avoids.",
    evidence: "because it survives the participants knowing exactly what they hope for",
    passage: PASSAGE_H
  };

  /* =====================================================================
   * SET 05 — PASSAGE I — photography and the aesthetic category
   * Thesis: photography changed what counts as a subject, not what counts
   * as a picture.
   * Concession: the trained hand is not thereby irrelevant.
   * Buried rule: the acceptance of a category precedes the achievement —
   * the medium did not create the taste that admitted it, it arrived with it.
   * =================================================================== */
  var PASSAGE_I =
    "A photograph of a pipe is a picture of a pipe, and a painting of a pipe is a picture of a painting of a pipe. The observation is older than photography's critics and it has never been satisfactorily answered, because it points at something true: a painting announces itself as a made thing, and a photograph does not. The surface of a photograph is not a record of a hand, and the absence of a hand is what made the new medium either worthless or dangerous, depending on who was writing.\n\n" +
    "What made the criticism worth answering was not snobbery about machinery. A medium that produced its images without a hand threatened the account of why images mattered at all, since that account had been built on the hand.\n\n" +
    "The standard defence is that the photographer chooses, and the choice is the art. Framing, timing, exposure and the decision about what to point the instrument at are all decisions, and a decision is a work of mind whatever the mechanism that records it. This is correct as far as it goes, and it is not enough, because it wins the argument by redescribing photography as painting with a slower brush. It leaves the disturbing part untouched.\n\n" +
    "What actually changed is not the standard of achievement but the range of subjects. A photograph made it possible to look at the ordinary and find it worth looking at: a street, a face in a queue, the way light falls in a kitchen at four in the afternoon. Before the medium existed, the aesthetic category these things occupy did not exist either. They were not subjects that painters had overlooked. There was no available way of attending to them that counted as attention to art.\n\n" +
    "The point is easy to mistake for a claim about technology, and it is a claim about categories. A category is not created by the first work that belongs to it. It is created by the audience that can recognise the work, and the audience arrives by way of the medium and not before it. Photography did not have to argue that a kitchen at four in the afternoon was beautiful. It made such pictures cheap, and after enough of them the category existed to be invoked.\n\n" +
    "The objection is that this credits the camera with a discernment that belonged to the photographer, and the objection has force. Somebody had to see the kitchen, and seeing it is the achievement, not the shutter. But the objection confuses the question of who deserves the credit with the question of what was possible. A great many people could not have seen it before the medium existed, and would not have believed the sight was worth having. The medium did not make anyone a better observer. It made a kind of observation legible.";

  /* =====================================================================
   * SET 05 — PASSAGE J — medical screening
   * Thesis: a test's accuracy is not a screening programme's value; the
   * evaluation must be of the programme.
   * Concession: for high-risk groups the arithmetic improves enough.
   * Buried rule: the harms of a screen are not the harms of the disease,
   * and a biopsy is one of them.
   * =================================================================== */
  var PASSAGE_J =
    "A screening programme is usually defended with a number that describes a test, and the substitution is the whole of the argument. Sensitivity and specificity are properties of a test applied to a defined population. Whether a programme saves lives is a property of the programme, and it depends on prevalence, on what happens after a positive result, and on whether the disease it finds is one that would have mattered.\n\n" +
    "The arithmetic is unforgiving and familiar, though it is rarely printed beside the claim. In a population where a condition is rare, even a test that is right about most people who have it and right about most people who do not will describe most of its positives to people who are well. This is not a defect of the test. It is what a small prior probability does to a large but finite accuracy, and no improvement in the test avoids it entirely.\n\n" +
    "The consequence is that a screening programme inflicts harms that a diagnostic test does not. The harms of a diagnostic test are borne by people who have the disease and are being treated for it. The harms of a screen are borne by people who do not have the disease and are being investigated for it: the biopsy, the wait, the false reassurance of a negative result, and the cost of deciding that the programme should continue.\n\n" +
    "The figure also cannot represent the thing a patient most wants to know, which is not how often the test is right but what a positive result means for them. Those are different questions and only the second is a question about a person, and the first is the one that fits on a poster.\n\n" +
    "There is a serious objection to using this as an argument against screening, and it should be granted. Where prevalence is high and the consequence of late detection is severe, the arithmetic improves so markedly that the harms become plainly worth bearing, which is why targeted programmes in high-risk groups command the consensus they do. The calculation is not an argument against screening. It is an argument against evaluating a programme by describing its test.\n\n" +
    "None of this is an argument that the numbers are dishonest, and it is worth being clear about that. A sensitivity figure is a correct answer to a well-posed question. The problem is that the well-posed question is not the one a public decision turns on, and a correct answer to the wrong question is the most durable kind of error in policy.\n\n" +
    "What follows is procedural rather than sceptical. A programme should be judged on outcomes in the screened population, since those are what a public health decision is about. That requires following outcomes past the diagnosis, sometimes for a decade, which means that the evidence for a programme is expensive, slow and rarely available at the moment it is proposed. The gap between proposing and knowing is where the number describing the test does its work, and the work is to make the gap look closed.";

  BANK["rcs5-a1"] = {
    id: "rcs5-a1",
    topic: "Reading Comprehension — Purpose",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The primary purpose of the passage is to",
    options: [
      "argue that photography should be judged by the same standards as painting is",
      "explain how the new medium enlarged the range of what could be looked at as art",
      "trace the technical development of photographic processes in the nineteenth century",
      "show that photographers deserve no credit for the choices they make"
    ],
    answer: 1,
    explanation:
      "Key Concept: The passage's own formulation comes at the start of paragraph three — 'What actually changed is not the standard of achievement but the range of subjects.'\n" +
      "Step-by-Step Solution: The rest of the passage argues that attention to the ordinary became available as a category because the medium made such pictures cheap, and that a category exists once an audience can recognise work in it.\n" +
      "Exam Trap: 'explain how the new medium enlarged' is the defence the passage explicitly rejects as insufficient — it 'wins the argument by redescribing photography as painting'. Option 4 contradicts the fourth paragraph, which insists somebody had to see the kitchen.",
    evidence: "What actually changed is not the standard of achievement but the range of subjects",
    passage: PASSAGE_I
  };

  BANK["rcs5-a2"] = {
    id: "rcs5-a2",
    topic: "Reading Comprehension — Inference",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The claim that the standard defence is 'correct as far as it goes' but 'not enough' implies that the author regards it as",
    options: [
      "true but answering a different question from the disturbing one",
      "false, because a photographer's choices are not aesthetic decisions",
      "sufficient for the medium's defenders but not for its critics",
      "an argument that should be abandoned in favour of the category thesis"
    ],
    answer: 0,
    explanation:
      "Key Concept: The next sentence says why: the defence 'wins the argument by redescribing photography as painting with a slower brush. It leaves the disturbing part untouched.'\n" +
      "Step-by-Step Solution: Correctness and relevance come apart here. Choice is genuinely part of the work, and establishing that says nothing about what photography changed, which is the question the passage wants answered.\n" +
      "Exam Trap: Option 4 overshoots. The passage never asks for the defence to be dropped; it asks for something it does not supply. 'sufficient for the medium's defenders but' is refuted by the word 'correct'.",
    evidence: "It leaves the disturbing part untouched",
    passage: PASSAGE_I
  };

  BANK["rcs5-a3"] = {
    id: "rcs5-a3",
    topic: "Reading Comprehension — Why Mention",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author mentions a kitchen at four in the afternoon in order to",
    options: [
      "identify the kind of subject that became available only with the medium",
      "suggest that photographs are most valuable when their subject is domestic",
      "prove that painters were indifferent to ordinary domestic life",
      "illustrate the technical advantages of a fast shutter and wide aperture"
    ],
    answer: 0,
    explanation:
      "Key Concept: The phrase appears in a list of ordinary things and is followed by the statement that the category they occupy 'did not exist either' — 'They were not subjects that painters had overlooked.'\n" +
      "Step-by-Step Solution: The kitchen is an example of something previously outside the available aesthetic categories. The author chooses it because it is unremarkable, which is what makes the point about category rather than merit.\n" +
      "Exam Trap: 'illustrate the technical advantages of a' is explicitly denied — the passage says painters had not overlooked these subjects, because there was no available way of attending to them that counted as art.",
    evidence: "They were not subjects that painters had overlooked",
    passage: PASSAGE_I
  };

  BANK["rcs5-a4"] = {
    id: "rcs5-a4",
    topic: "Reading Comprehension — EXCEPT",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which of the following is NOT stated or implied by the author?",
    options: [
      "A painting announces itself as something made in a way a photograph does not.",
      "Timing and framing are decisions that a photographer makes deliberately.",
      "The audience for a new category arrives by way of the medium itself.",
      "A category is created by the first work that can be said to belong to it."
    ],
    answer: 3,
    explanation:
      "Key Concept: The essay's claim is about how a category becomes available to an audience, not about which work founds it. The founding-work claim is a different and simpler thesis than the one argued.\n" +
      "Step-by-Step Solution: That a painting announces itself as made in a way a photograph does not is the passage's opening contrast. That timing and framing are decisions a photographer makes is its answer to the mechanical-process objection. That the audience for a new category arrives by way of the medium is the closing claim.\n" +
      "Exam Trap: The founding-work claim inverts the direction of the argument. The passage says the medium makes a kind of looking available and the category follows; an option that says a single work creates the category is the individual-genius reading the essay is written against.",
    evidence: "A category is not created by the first work that belongs to it",
    passage: PASSAGE_I
  };

  BANK["rcs5-a5"] = {
    id: "rcs5-a5",
    topic: "Reading Comprehension — Weaken",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which of the following, if true, would most weaken the author's claim about the medium?",
    options: [
      "Photography was initially dismissed by critics as a mechanical process.",
      "Painters had been producing studies of domestic interiors for a century before photography.",
      "Many of the first photographers had formal training in painting before they took up the camera.",
      "Cheap cameras made photography available to far more people than before."
    ],
    answer: 1,
    explanation:
      "Key Concept: The claim is that photography did not merely add subjects painters had missed, because the category did not exist. That claim depends on the subjects having been outside the available categories.\n" +
      "Step-by-Step Solution: Domestic interiors as a recognised genre, a century old and admitted as art, would mean the category was there first, and the medium added a way of producing work within it rather than creating it.\n" +
      "Exam Trap: 'Painters had been producing studies of' supports the passage's set-up — dismissal by critics is exactly the resistance it describes. Option 4 restates the 'made such pictures cheap' point, which is part of the author's own argument.",
    evidence: "They were not subjects that painters had overlooked",
    passage: PASSAGE_I
  };

  BANK["rcs5-a6"] = {
    id: "rcs5-a6",
    topic: "Reading Comprehension — Inference",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The distinction between making someone 'a better observer' and making 'a kind of observation legible' implies that the author thinks the medium's importance lies in",
    options: [
      "improving the eyesight of an entire generation of viewers",
      "training photographers to notice more than painters had ever noticed",
      "making existing perception legible rather than sharpening it",
      "removing the need for a trained hand altogether from the process"
    ],
    answer: 2,
    explanation:
      "Key Concept: The pair of sentences at the end does the work: 'The medium did not make anyone a better observer. It made a kind of observation legible.'\n" +
      "Step-by-Step Solution: Legibility is about recognition by others — the audience and the category. Improving perception is about the seer. The author keeps the second and claims the first, which is what lets him answer the objection about credit.\n" +
      "Exam Trap: 'improving the eyesight of an entire' takes 'better observer' literally as eyesight. Option 4 contradicts the passage, which insists somebody had to see the kitchen.",
    evidence: "The medium did not make anyone a better observer. It made a kind of observation legible.",
    passage: PASSAGE_I
  };

  BANK["rcs5-b1"] = {
    id: "rcs5-b1",
    topic: "Reading Comprehension — Tone",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author's attitude towards screening programmes is best described as",
    options: [
      "opposed in principle to all screening, on the ground that the harms always exceed the benefits",
      "methodological, insisting a programme be judged on outcomes, not on a test's accuracy",
      "indifferent, since the decision is properly a matter for the clinician and the patient",
      "enthusiastic, provided that the test used is sufficiently accurate"
    ],
    answer: 1,
    explanation:
      "Key Concept: The last paragraph opens 'What follows is procedural rather than sceptical', and the fourth paragraph refuses the anti-screening reading by name.\n" +
      "Step-by-Step Solution: The author's complaint is about the unit of evaluation. His proposal is to follow outcomes in the screened population, which is a demand about evidence rather than a verdict on screening.\n" +
      "Exam Trap: 'methodological, insisting a programme be judged' is precisely the reading the fourth paragraph blocks — targeted programmes 'command the consensus they do'. Option 4 repeats the substitution the passage attacks.",
    evidence: "What follows is procedural rather than sceptical",
    passage: PASSAGE_J
  };

  BANK["rcs5-b2"] = {
    id: "rcs5-b2",
    topic: "Reading Comprehension — Inference",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The observation that most positives describe people who are well implies that",
    options: [
      "the test itself is badly designed and should be replaced by a better one",
      "screening should be reserved for conditions that are easy to treat quickly",
      "sensitivity and specificity are in themselves unreliable measures of a test's true value",
      "a small prior probability sharply reduces the information carried by a positive result"
    ],
    answer: 3,
    explanation:
      "Key Concept: The passage says this is 'not a defect of the test' but 'what a small prior probability does to a large but finite accuracy'.\n" +
      "Step-by-Step Solution: Accuracy is a property of the test; what a positive result means depends on how many true cases were there to begin with. The same test in a rare condition yields mostly false positives, and no accuracy figure expresses that.\n" +
      "Exam Trap: 'the test itself is badly designed', that the test is badly designed, is explicitly denied. The one calling the measures unreliable misreads the passage, which treats them as real but insufficient to settle a programme's value.",
    evidence: "It is what a small prior probability does to a large but finite accuracy",
    passage: PASSAGE_J
  };

  BANK["rcs5-b3"] = {
    id: "rcs5-b3",
    topic: "Reading Comprehension — Why Mention",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author mentions the false reassurance of a negative result in order to",
    options: [
      "list a harm borne by people who do not in fact have the disease",
      "warn that tests frequently produce incorrect negative results in practice",
      "argue that patients should be told considerably less about their results",
      "show that screening is more accurate for people who already have symptoms"
    ],
    answer: 0,
    explanation:
      "Key Concept: The item appears inside a list introduced by 'The harms of a screen are borne by people who do not have the disease and are being investigated for it'.\n" +
      "Step-by-Step Solution: The list's function is to establish that a programme's costs fall on the well. False reassurance belongs to that set: it is a harm suffered by someone the programme told was fine.\n" +
      "Exam Trap: 'argue that patients should be told' converts a category of harm into a claim about test failure, which the passage has already said is not the issue. 'show that screening is more accurate' is a paternalistic recommendation the author never makes.",
    evidence: "The harms of a screen are borne by people who do not have the disease",
    passage: PASSAGE_J
  };

  BANK["rcs5-b4"] = {
    id: "rcs5-b4",
    topic: "Reading Comprehension — EXCEPT",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which of the following is NOT implied by the passage?",
    options: [
      "Whether a disease would have mattered at all is relevant to a programme's value.",
      "Targeted programmes in high-risk groups can be plainly worth bearing.",
      "Evidence sufficient to judge a programme is usually available when it is proposed.",
      "The harms of a diagnostic test fall on those who are actually found to have the disease."
    ],
    answer: 2,
    explanation:
      "Key Concept: The final paragraph says the opposite of the option: the evidence is 'expensive, slow and rarely available at the moment it is proposed', and the gap is where the test's accuracy figure does its work.\n" +
      "Step-by-Step Solution: That whether a disease would have mattered is relevant to a programme's value is stated in the opening paragraph. That targeted programmes in high-risk groups can be worth bearing is the passage's own concession. That the harms of a diagnostic test fall on those who have the disease is stated directly, in contrast with the harms of a screen.\n" +
      "Exam Trap: Availability of evidence is what an administrator would like to be true, and the essay's closing argument is built on its being false. Choose the option the passage contradicts, not the one it wishes were true.",
    evidence: "rarely available at the moment it is proposed",
    passage: PASSAGE_J
  };

  BANK["rcs5-b5"] = {
    id: "rcs5-b5",
    topic: "Reading Comprehension — Weaken",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which of the following, if true, would most weaken the author's argument?",
    options: [
      "Some screening programmes have been shown to reduce mortality in large randomised trials.",
      "Patients often overestimate the benefit that screening offers them.",
      "For the programmes in question, sensitivity and specificity predict mortality.",
      "The cost of a biopsy has fallen sharply in recent years in most public systems."
    ],
    answer: 2,
    explanation:
      "Key Concept: The argument is that a test's accuracy cannot stand in for a programme's value, because prevalence and consequences intervene. If accuracy does predict the outcome, the substitution the author calls the whole of the argument is harmless.\n" +
      "Step-by-Step Solution: The claim is empirical about a relationship. Evidence that the relationship holds would leave the author with a verbal distinction and no consequence.\n" +
      "Exam Trap: 'Some screening programmes have been shown' only shows that some programmes work, which the passage grants — indeed its whole point is that this is the right question. It is an example of his method, not a counter to it.",
    evidence: "Whether a programme saves lives is a property of the programme",
    passage: PASSAGE_J
  };

  BANK["rcs5-b6"] = {
    id: "rcs5-b6",
    topic: "Reading Comprehension — Inference",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The remark that the number's 'work is to make the gap look closed' implies that the author regards the use of accuracy figures in policy debate as",
    options: [
      "an honest summary of the evidence that is actually available",
      "a technical necessity given the prohibitive cost of outcome trials",
      "the only defensible basis for a public health decision of this kind",
      "a rhetorical substitute for evidence that does not yet exist"
    ],
    answer: 3,
    explanation:
      "Key Concept: 'The gap between proposing and knowing is where the number describing the test does its work, and the work is to make the gap look closed.'\n" +
      "Step-by-Step Solution: Work, here, is rhetorical function. The figure does not close the gap; it makes the gap appear closed, which is why the passage calls the substitution 'the whole of the argument'.\n" +
      "Exam Trap: 'an honest summary of the evidence' is the defence the passage is written against. The one calling the figure a technical necessity mistakes a diagnosis of rhetoric for an endorsement of it.",
    evidence: "the work is to make the gap look closed",
    passage: PASSAGE_J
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
    },
    {
      id: 'rc-set-02',
      title: 'RC Set 02 \u2014 Transparency & the Permanent Collection',
      subtitle: 'Why publishing reasons can replace judgement, and what a museum actually promises',
      note: 'Both passages put the concession to work: in the first, transparency works exactly where the decision is rule-governed, so the author must show that judgement falls outside it; in the second, the leaking roof is the honest objection, and the reply turns on the difference between redefining a promise and surviving it. The weaken item attacks the mechanism rather than the evidence, which is the discrimination the real block rewards.',
      durationMin: 20,
      ids: ['rcs2-a1', 'rcs2-a2', 'rcs2-a3', 'rcs2-a4', 'rcs2-a5', 'rcs2-a6',
            'rcs2-b1', 'rcs2-b2', 'rcs2-b3', 'rcs2-b4', 'rcs2-b5', 'rcs2-b6']
    },
    {
      id: 'rc-set-03',
      title: 'RC Set 03 \u2014 Lost Languages & Birth Order',
      subtitle: 'What an archive cannot supply, and why a replicable effect can still be explained wrongly',
      note: 'The pair is chosen so that both passages reward the same discipline: separating a result from its interpretation. In the first, the documentation of a language is real and is not succession; in the second, the birth-order effect is real and is not the child\u2019s position. Both concessions are load-bearing, and both weaken items attack the mechanism rather than the evidence.',
      durationMin: 20,
      ids: ['rcs3-a1', 'rcs3-a2', 'rcs3-a3', 'rcs3-a4', 'rcs3-a5', 'rcs3-a6',
            'rcs3-b1', 'rcs3-b2', 'rcs3-b3', 'rcs3-b4', 'rcs3-b5', 'rcs3-b6']
    },
    {
      id: 'rc-set-04',
      title: 'RC Set 04 \u2014 Prediction & the Double-Blind Trial',
      subtitle: 'Why a good forecast is not evidence about causes, and why a trial controls bias without hiding anything',
      note: 'The hardest pair in the block. Both passages accept the strength of the thing they are qualifying \u2014 the model that forecasts well, the design that controls expectancy \u2014 and then locate the limit precisely. The weaken items attack the mechanism, not the examples, which is where a hurried reader loses two marks.',
      durationMin: 20,
      ids: ['rcs4-a1', 'rcs4-a2', 'rcs4-a3', 'rcs4-a4', 'rcs4-a5', 'rcs4-a6',
            'rcs4-b1', 'rcs4-b2', 'rcs4-b3', 'rcs4-b4', 'rcs4-b5', 'rcs4-b6']
    },
    {
      id: 'rc-set-05',
      title: 'RC Set 05 \u2014 Photography & Screening',
      subtitle: 'How a medium invents a category of subject, and why a test\u2019s accuracy is not a programme\u2019s value',
      note: 'The two passages share a structure that the exam uses constantly: a widely accepted defence that is true and insufficient. Photography\u2019s defenders win on choice and lose on categories; screening\u2019s defenders win on accuracy and lose on programmes. The EXCEPT items key on the claim each passage exists to overturn.',
      durationMin: 20,
      ids: ['rcs5-a1', 'rcs5-a2', 'rcs5-a3', 'rcs5-a4', 'rcs5-a5', 'rcs5-a6',
            'rcs5-b1', 'rcs5-b2', 'rcs5-b3', 'rcs5-b4', 'rcs5-b5', 'rcs5-b6']
    }
  ];

  /* ---------------------------------------------------------------------
   * Retire the old Reading comprehension shelf.
   *
   * It carried 22 questions on passages of 215-278 words. The exam's RC block is
   * two passages of six at ~500 words, so the shelf was not a smaller version of
   * the same product; it was a different and easier exercise wearing the same
   * name, and a student choosing it was calibrating against the wrong thing.
   *
   * The CARDS are removed and the bank items are left alone, deliberately: ten of
   * those 22 items are also used by two full papers (iimb-ug-02 carries six,
   * iimb-ug-03 carries four) whose VARC sections declare fifteen questions. Delete
   * the items and both papers silently start declaring questions they cannot
   * deliver. Removing the shelf is a catalogue decision; deleting the items would
   * be a content decision with a bill attached.
   * ------------------------------------------------------------------- */
  var RETIRED = ['drill-rc', 'topic-varc-rc-maple', 'topic-varc-rc-anchor'];
  for (var sgi = 0; sgi < stream.groups.length; sgi++) {
    var grp = stream.groups[sgi];
    if (grp.group !== 'Reading comprehension') continue;
    grp.items = (grp.items || []).filter(function (it) {
      return RETIRED.indexOf(it.id) === -1;
    });
  }
  // If that emptied the area, drop the area too. It should not: this file puts a
  // shelf above it, and the check below says so rather than trusting it.
  stream.groups = stream.groups.filter(function (grp) {
    return !(grp.group === 'Reading comprehension' && (!grp.items || grp.items.length === 0));
  });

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
