/* ============================================================================
 * VARC — fill in the blanks
 *
 * Written from the analysis in EXAM_PATTERN_INDORE.md rather than invented.
 * The paper's blank items are decided by a signal already in the sentence: a
 * colon that defines the missing word, a "rather than" that sets two terms
 * against each other, a "far from" that names the charge being escaped, or a
 * "not X but Y" that has already excluded one answer. Every distractor here is
 * a near-miss that would fit the register while reversing or weakening the
 * relation the sentence states, which is what the exam does and what a
 * thesaurus approach cannot survive.
 *
 * Two steps, in order of difficulty:
 *   step-file-01  a single blank, 25 items
 *   step-file-02  two blanks tied by one relation, 25 items
 *
 * New shelf, new file. Nothing existing is touched.
 * ========================================================================== */
(function () {
  'use strict';
  var DATA = window.ORBIT_MOCK_DATA = window.ORBIT_MOCK_DATA || {};
  DATA.bank = DATA.bank || {};

  var BANK = {};
  BANK["fb1-01"] = {
    id: "fb1-01",
    topic: "Verbal Ability — Single Blank",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The committee's report was less a verdict than a ____: it restated every faction's position without deciding among them.",
    options: [
      "synthesis",
      "compromise",
      "catalogue",
      "judgement"
    ],
    answer: 2,
    explanation:
      "Signal: less X than Y — Y must name the thing that merely lists." + "\n" +
      "Why the key fits: The colon defines the missing word: restating every position without deciding is listing, not concluding. 'Catalogue' is that. 'Synthesis' and 'compromise' both imply the positions were combined or resolved, which the sentence explicitly denies, and 'judgement' is the word the sentence has already refused." + "\n" +
      "Why the others fail: they share the register and miss the relation. The blank is not asking which word sounds appropriate to the sentence; it is asking which word the sentence has already chosen, and every distractor here would need the signal to say something else.",
    evidence: "less X than Y — Y must name the thing that merely lists",
    passage: ""
  };

  BANK["fb1-02"] = {
    id: "fb1-02",
    topic: "Verbal Ability — Single Blank",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Far from being ____, the objection was the only one the committee had heard that engaged with the proposal's actual arithmetic.",
    options: [
      "central to the argument",
      "decisive",
      "peripheral",
      "technical"
    ],
    answer: 2,
    explanation:
      "Signal: far from X — X must be the opposite of 'engaged with the actual arithmetic'." + "\n" +
      "Why the key fits: The sentence insists the objection mattered, so the blank must supply the charge it escapes: being beside the point. Only 'peripheral' does that. 'Decisive' and 'central' describe the objection as important rather than as unfairly dismissed, which inverts the construction." + "\n" +
      "Why the others fail: they share the register and miss the relation. The blank is not asking which word sounds appropriate to the sentence; it is asking which word the sentence has already chosen, and every distractor here would need the signal to say something else.",
    evidence: "far from X — X must be the opposite of 'engaged with the actual arithmetic'",
    passage: ""
  };

  BANK["fb1-03"] = {
    id: "fb1-03",
    topic: "Verbal Ability — Single Blank",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The evidence was ____: it had been gathered by an interested party, from a sample chosen to produce the result.",
    options: [
      "conclusive",
      "abundant",
      "compromised",
      "provisional"
    ],
    answer: 2,
    explanation:
      "Signal: the colon lists two defects, so the word must name their combined effect." + "\n" +
      "Why the key fits: Two flaws are listed — a partisan collector and a loaded sample — and either alone would discredit the evidence. 'Compromised' names that. 'Provisional' would fit a single flaw; two deliberate ones make the evidence worse than merely unfinished. 'Abundant' and 'conclusive' ignore the colon entirely." + "\n" +
      "Why the others fail: they share the register and miss the relation. The blank is not asking which word sounds appropriate to the sentence; it is asking which word the sentence has already chosen, and every distractor here would need the signal to say something else.",
    evidence: "the colon lists two defects, so the word must name their combined effect",
    passage: ""
  };

  BANK["fb1-04"] = {
    id: "fb1-04",
    topic: "Verbal Ability — Single Blank",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The argument is not that the data are wrong but that they are ____: they are accurate about a population that is not the one the claim concerns.",
    options: [
      "fabricated",
      "ambiguous",
      "irrelevant",
      "insufficient"
    ],
    answer: 2,
    explanation:
      "Signal: 'not X but Y' — Y must differ from 'wrong' in a specific way." + "\n" +
      "Why the key fits: The colon explains the defect: accurate, but about the wrong population. That is irrelevance, not error. 'Fabricated' is the charge the sentence has just disowned, and 'insufficient' would mean too little data rather than data that answers another question." + "\n" +
      "Why the others fail: they share the register and miss the relation. The blank is not asking which word sounds appropriate to the sentence; it is asking which word the sentence has already chosen, and every distractor here would need the signal to say something else.",
    evidence: "'not X but Y' — Y must differ from 'wrong' in a specific way",
    passage: ""
  };

  BANK["fb1-05"] = {
    id: "fb1-05",
    topic: "Verbal Ability — Single Blank",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Her novels are best read not as autobiography but as ____: she invents, exaggerates and rearranges, and calls the result a life.",
    options: [
      "confession",
      "testimony",
      "history",
      "invention"
    ],
    answer: 3,
    explanation:
      "Signal: not as X but as Y — Y must be what the colon describes." + "\n" +
      "Why the key fits: The colon lists selecting verbs — invents, exaggerates, rearranges — so the books are made up rather than recorded. 'Invention' names that. 'Confession' and 'testimony' both presuppose a person reporting on themselves, which is what the 'not' has excluded." + "\n" +
      "Why the others fail: they share the register and miss the relation. The blank is not asking which word sounds appropriate to the sentence; it is asking which word the sentence has already chosen, and every distractor here would need the signal to say something else.",
    evidence: "not as X but as Y — Y must be what the colon describes",
    passage: ""
  };

  BANK["fb1-06"] = {
    id: "fb1-06",
    topic: "Verbal Ability — Single Blank",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The proposal was rejected less on its merits than on its ____: nobody could say what it would cost, or who would pay.",
    options: [
      "timing",
      "substance",
      "impossibility",
      "presentation"
    ],
    answer: 3,
    explanation:
      "Signal: less on X than on Y — Y must be the ground the colon supplies." + "\n" +
      "Why the key fits: What is missing is not the argument's quality but the plain information without which no committee can act. 'Presentation' covers how it was put rather than what was absent from it. 'Substance' and 'timing' name grounds the colon does not describe." + "\n" +
      "Why the others fail: they share the register and miss the relation. The blank is not asking which word sounds appropriate to the sentence; it is asking which word the sentence has already chosen, and every distractor here would need the signal to say something else.",
    evidence: "less on X than on Y — Y must be the ground the colon supplies",
    passage: ""
  };

  BANK["fb1-07"] = {
    id: "fb1-07",
    topic: "Verbal Ability — Single Blank",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "It is a mistake to read the silence in the minutes as ____: committees record decisions, and the absence of a debate is often a sign that it happened elsewhere.",
    options: [
      "omission",
      "deliberation",
      "dissent",
      "consent"
    ],
    answer: 3,
    explanation:
      "Signal: the colon corrects a natural misreading." + "\n" +
      "Why the key fits: The sentence warns against taking a missing debate as agreement. 'Consent' is that misreading. 'Omission' would mean the minutes are incomplete, which the sentence concedes as normal rather than warns against, and 'dissent' is the opposite error." + "\n" +
      "Why the others fail: they share the register and miss the relation. The blank is not asking which word sounds appropriate to the sentence; it is asking which word the sentence has already chosen, and every distractor here would need the signal to say something else.",
    evidence: "the colon corrects a natural misreading",
    passage: ""
  };

  BANK["fb1-08"] = {
    id: "fb1-08",
    topic: "Verbal Ability — Single Blank",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The manuscript's value lies not in its accuracy but in its ____: it is the only surviving record of a debate nobody thought worth reporting.",
    options: [
      "precision",
      "candour",
      "rarity",
      "style"
    ],
    answer: 2,
    explanation:
      "Signal: not X but Y, with the colon supplying the reason." + "\n" +
      "Why the key fits: The sentence says the accuracy is beside the point and the document survives alone. That is rarity. 'Candour' would be a quality of the reporting, which the 'not' has already set aside, and 'precision' is the thing the sentence explicitly denies." + "\n" +
      "Why the others fail: they share the register and miss the relation. The blank is not asking which word sounds appropriate to the sentence; it is asking which word the sentence has already chosen, and every distractor here would need the signal to say something else.",
    evidence: "not X but Y, with the colon supplying the reason",
    passage: ""
  };

  BANK["fb1-09"] = {
    id: "fb1-09",
    topic: "Verbal Ability — Single Blank",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Calling the practice ____ does not make it so: the label describes how the work is classified, not how it is done.",
    options: [
      "certified",
      "entirely informal",
      "unskilled",
      "traditional"
    ],
    answer: 3,
    explanation:
      "Signal: the colon separates classification from reality." + "\n" +
      "Why the key fits: The sentence is about a name that carries an assumption of age rather than a description of method. 'Traditional' is the label that does the work here. 'Certified' and 'unskilled' describe credential or skill, neither of which the colon is contrasting." + "\n" +
      "Why the others fail: they share the register and miss the relation. The blank is not asking which word sounds appropriate to the sentence; it is asking which word the sentence has already chosen, and every distractor here would need the signal to say something else.",
    evidence: "the colon separates classification from reality",
    passage: ""
  };

  BANK["fb1-10"] = {
    id: "fb1-10",
    topic: "Verbal Ability — Single Blank",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The objection was dismissed as ____, and it was: the arithmetic was wrong in three places, and the conclusion did not follow even when it was right.",
    options: [
      "hostile",
      "trivial",
      "sloppy",
      "premature"
    ],
    answer: 2,
    explanation:
      "Signal: the colon confirms the charge rather than rebutting it." + "\n" +
      "Why the key fits: Three wrong computations and a conclusion that does not follow is carelessness, not ill will or insignificance. 'Sloppy' names it. 'Hostile' describes motive, and 'trivial' describes weight, neither of which the colon establishes." + "\n" +
      "Why the others fail: they share the register and miss the relation. The blank is not asking which word sounds appropriate to the sentence; it is asking which word the sentence has already chosen, and every distractor here would need the signal to say something else.",
    evidence: "the colon confirms the charge rather than rebutting it",
    passage: ""
  };

  BANK["fb1-11"] = {
    id: "fb1-11",
    topic: "Verbal Ability — Single Blank",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The witness's account was ____ in a way that no cross-examination could repair: every detail was accurate and the sequence was wrong.",
    options: [
      "evasive",
      "critically sparse",
      "hostile",
      "unreliable"
    ],
    answer: 3,
    explanation:
      "Signal: the colon concedes accuracy and denies dependability." + "\n" +
      "Why the key fits: Accurate details in the wrong order cannot be trusted as an account, and no questioning fixes an ordering error. 'Unreliable' is that. 'Sparse' contradicts 'every detail', and 'evasive' describes intent the colon does not support." + "\n" +
      "Why the others fail: they share the register and miss the relation. The blank is not asking which word sounds appropriate to the sentence; it is asking which word the sentence has already chosen, and every distractor here would need the signal to say something else.",
    evidence: "the colon concedes accuracy and denies dependability",
    passage: ""
  };

  BANK["fb1-12"] = {
    id: "fb1-12",
    topic: "Verbal Ability — Single Blank",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The scheme's savings were ____: they were calculated against a baseline that had itself been invented for the purpose.",
    options: [
      "projected",
      "illusory",
      "modest",
      "contested"
    ],
    answer: 1,
    explanation:
      "Signal: the colon shows the figure rests on nothing." + "\n" +
      "Why the key fits: A comparison against an invented baseline produces a saving that does not exist. 'Illusory' names it. 'Projected' would be true of any forward figure and does not carry the colon's charge; 'modest' and 'contested' miss the point entirely." + "\n" +
      "Why the others fail: they share the register and miss the relation. The blank is not asking which word sounds appropriate to the sentence; it is asking which word the sentence has already chosen, and every distractor here would need the signal to say something else.",
    evidence: "the colon shows the figure rests on nothing",
    passage: ""
  };

  BANK["fb1-13"] = {
    id: "fb1-13",
    topic: "Verbal Ability — Single Blank",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The two historians agree on every fact and disagree about what the facts ____.",
    options: [
      "prove",
      "mean",
      "record",
      "permit"
    ],
    answer: 1,
    explanation:
      "Signal: the contrast is between fact and significance." + "\n" +
      "Why the key fits: Agreement on facts with disagreement downstream is a disagreement about significance. 'Mean' carries it. 'Prove' would imply a logical dispute over what follows, and 'record' is what facts do rather than what is disputed." + "\n" +
      "Why the others fail: they share the register and miss the relation. The blank is not asking which word sounds appropriate to the sentence; it is asking which word the sentence has already chosen, and every distractor here would need the signal to say something else.",
    evidence: "the contrast is between fact and significance",
    passage: ""
  };

  BANK["fb1-14"] = {
    id: "fb1-14",
    topic: "Verbal Ability — Single Blank",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The report is ____ in the way that matters most: it is entirely accurate and describes a situation that no longer exists.",
    options: [
      "cautious",
      "brief",
      "technical",
      "outdated"
    ],
    answer: 3,
    explanation:
      "Signal: the colon defines the defect precisely." + "\n" +
      "Why the key fits: Accurate about a vanished situation is accurate and useless. 'Outdated' is the single word for it. 'Cautious' and 'technical' describe manner, and 'brief' describes length; the colon is about timing." + "\n" +
      "Why the others fail: they share the register and miss the relation. The blank is not asking which word sounds appropriate to the sentence; it is asking which word the sentence has already chosen, and every distractor here would need the signal to say something else.",
    evidence: "the colon defines the defect precisely",
    passage: ""
  };

  BANK["fb1-15"] = {
    id: "fb1-15",
    topic: "Verbal Ability — Single Blank",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "His defence was ____: it established that he had not done the thing, and left untouched the question of whether he had intended to.",
    options: [
      "conclusive",
      "eloquent",
      "lengthy",
      "partial"
    ],
    answer: 3,
    explanation:
      "Signal: the colon shows what was proved and what was not." + "\n" +
      "Why the key fits: A defence that settles one question and abandons another is incomplete. 'Partial' does that work. 'Conclusive' overstates it, and the sentence's own second clause contradicts any claim of completeness." + "\n" +
      "Why the others fail: they share the register and miss the relation. The blank is not asking which word sounds appropriate to the sentence; it is asking which word the sentence has already chosen, and every distractor here would need the signal to say something else.",
    evidence: "the colon shows what was proved and what was not",
    passage: ""
  };

  BANK["fb1-16"] = {
    id: "fb1-16",
    topic: "Verbal Ability — Single Blank",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The committee's finding was ____ by its own evidence: the documents it released showed the opposite of what its conclusion asserted.",
    options: [
      "contradicted",
      "supported",
      "anticipated",
      "simply delayed"
    ],
    answer: 0,
    explanation:
      "Signal: the colon states the reversal." + "\n" +
      "Why the key fits: Documents showing the opposite of the conclusion contradict the finding. 'Supported' is the opposite of what the colon says. 'Anticipated' and 'delayed' have no relation to the evidence at all." + "\n" +
      "Why the others fail: they share the register and miss the relation. The blank is not asking which word sounds appropriate to the sentence; it is asking which word the sentence has already chosen, and every distractor here would need the signal to say something else.",
    evidence: "the colon states the reversal",
    passage: ""
  };

  BANK["fb1-17"] = {
    id: "fb1-17",
    topic: "Verbal Ability — Single Blank",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "What the report treats as a ____ is better understood as a symptom: the falling numbers are the consequence of the policy, not its cause.",
    options: [
      "coincidence",
      "cause",
      "failure",
      "trend"
    ],
    answer: 1,
    explanation:
      "Signal: the colon sets cause against consequence." + "\n" +
      "Why the key fits: The numbers are being read as a cause when they are a consequence. The blank must name the misreading, which is 'cause'. 'Symptom' is already in the sentence as the correct description, so the blank cannot be it." + "\n" +
      "Why the others fail: they share the register and miss the relation. The blank is not asking which word sounds appropriate to the sentence; it is asking which word the sentence has already chosen, and every distractor here would need the signal to say something else.",
    evidence: "the colon sets cause against consequence",
    passage: ""
  };

  BANK["fb1-18"] = {
    id: "fb1-18",
    topic: "Verbal Ability — Single Blank",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The novel's ending is ____ rather than resolved: nothing is settled, and the last page simply stops.",
    options: [
      "abrupt",
      "ambiguous",
      "tragic",
      "conventional"
    ],
    answer: 0,
    explanation:
      "Signal: the colon supplies stopping without settlement." + "\n" +
      "Why the key fits: A book that simply stops has an abrupt ending, which is different from a resolved one. 'Ambiguous' would mean the settlement admits two readings; here there is no settlement at all." + "\n" +
      "Why the others fail: they share the register and miss the relation. The blank is not asking which word sounds appropriate to the sentence; it is asking which word the sentence has already chosen, and every distractor here would need the signal to say something else.",
    evidence: "the colon supplies stopping without settlement",
    passage: ""
  };

  BANK["fb1-19"] = {
    id: "fb1-19",
    topic: "Verbal Ability — Single Blank",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The distinction is worth making ____: it costs nothing to make and prevents a confusion that has wasted years.",
    options: [
      "carefully",
      "precisely",
      "briefly",
      "in passing"
    ],
    answer: 0,
    explanation:
      "Signal: the colon gives a cost and a benefit before the blank's manner." + "\n" +
      "Why the key fits: The sentence argues the distinction is cheap and valuable, which supports doing it with care. 'Carefully' fits the economy described. 'Briefly' and 'in passing' undercut the benefit the colon insists on." + "\n" +
      "Why the others fail: they share the register and miss the relation. The blank is not asking which word sounds appropriate to the sentence; it is asking which word the sentence has already chosen, and every distractor here would need the signal to say something else.",
    evidence: "the colon gives a cost and a benefit before the blank's manner",
    passage: ""
  };

  BANK["fb1-20"] = {
    id: "fb1-20",
    topic: "Verbal Ability — Single Blank",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The proposal was ____ from the outset: it required the cooperation of two departments that had not spoken in a decade.",
    options: [
      "ambitious",
      "doomed",
      "novel",
      "expensive"
    ],
    answer: 1,
    explanation:
      "Signal: the colon gives the fatal obstacle." + "\n" +
      "Why the key fits: A plan needing cooperation that will not come is not merely large but finished before it starts. 'Doomed' carries that. 'Ambitious' understates it, and the colon supplies an impossibility rather than a scale." + "\n" +
      "Why the others fail: they share the register and miss the relation. The blank is not asking which word sounds appropriate to the sentence; it is asking which word the sentence has already chosen, and every distractor here would need the signal to say something else.",
    evidence: "the colon gives the fatal obstacle",
    passage: ""
  };

  BANK["fb1-21"] = {
    id: "fb1-21",
    topic: "Verbal Ability — Single Blank",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The essay is ____ in the best sense: it refuses to conclude, and shows exactly why no conclusion is available.",
    options: [
      "inconclusive",
      "tentative",
      "needlessly harsh",
      "brief"
    ],
    answer: 0,
    explanation:
      "Signal: 'in the best sense' licenses a word that would otherwise be a criticism." + "\n" +
      "Why the key fits: Refusing to conclude while showing why is being inconclusive with justification. The phrase 'in the best sense' tells you the pejorative reading is being overridden, which points at 'inconclusive'. 'Tentative' would mean uncertain rather than resolved not to conclude." + "\n" +
      "Why the others fail: they share the register and miss the relation. The blank is not asking which word sounds appropriate to the sentence; it is asking which word the sentence has already chosen, and every distractor here would need the signal to say something else.",
    evidence: "'in the best sense' licenses a word that would otherwise be a criticism",
    passage: ""
  };

  BANK["fb1-22"] = {
    id: "fb1-22",
    topic: "Verbal Ability — Single Blank",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The council's silence was ____: it had been asked a direct question and had published a report instead.",
    options: [
      "evasive",
      "principled",
      "temporary",
      "accidental"
    ],
    answer: 0,
    explanation:
      "Signal: the colon shows substitution rather than answer." + "\n" +
      "Why the key fits: Answering a question with a report is a way of not answering it. 'Evasive' names that. 'Principled' would supply a reason the sentence does not give, and 'temporary' is contradicted by the publication." + "\n" +
      "Why the others fail: they share the register and miss the relation. The blank is not asking which word sounds appropriate to the sentence; it is asking which word the sentence has already chosen, and every distractor here would need the signal to say something else.",
    evidence: "the colon shows substitution rather than answer",
    passage: ""
  };

  BANK["fb1-23"] = {
    id: "fb1-23",
    topic: "Verbal Ability — Single Blank",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The correction was ____: it fixed the figure in the table and left the sentence that drew the conclusion from it unchanged.",
    options: [
      "partial",
      "prompt",
      "welcome",
      "unnecessary"
    ],
    answer: 0,
    explanation:
      "Signal: the colon shows what was fixed and what was not." + "\n" +
      "Why the key fits: Fixing the input and leaving the conclusion that depends on it is an incomplete correction. 'Partial' is exact. 'Prompt' and 'welcome' describe the correction's speed or value, neither of which the colon addresses." + "\n" +
      "Why the others fail: they share the register and miss the relation. The blank is not asking which word sounds appropriate to the sentence; it is asking which word the sentence has already chosen, and every distractor here would need the signal to say something else.",
    evidence: "the colon shows what was fixed and what was not",
    passage: ""
  };

  BANK["fb1-24"] = {
    id: "fb1-24",
    topic: "Verbal Ability — Single Blank",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The hospital's guidance was ____: it advised staff to use their judgement while prohibiting every judgement it had in mind.",
    options: [
      "wholly coherent",
      "self-defeating",
      "considerably more generous",
      "quite urgent"
    ],
    answer: 1,
    explanation:
      "Signal: the colon gives the contradiction." + "\n" +
      "Why the key fits: Telling people to use judgement while forbidding each judgement you anticipate defeats its own instruction. 'Self-defeating' names it. 'Coherent' is the opposite, and 'generous' or 'urgent' describe neither the conflict nor its effect." + "\n" +
      "Why the others fail: they share the register and miss the relation. The blank is not asking which word sounds appropriate to the sentence; it is asking which word the sentence has already chosen, and every distractor here would need the signal to say something else.",
    evidence: "the colon gives the contradiction",
    passage: ""
  };

  BANK["fb1-25"] = {
    id: "fb1-25",
    topic: "Verbal Ability — Single Blank",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The figure is ____ for a purpose nobody has stated: it measures the number of visits and is quoted as though it measured the number of patients.",
    options: [
      "appropriate",
      "misleading",
      "outdated",
      "provisional"
    ],
    answer: 1,
    explanation:
      "Signal: the colon shows the number answering a different question." + "\n" +
      "Why the key fits: A count of visits presented as a count of patients misdescribes the thing it is said to describe. 'Misleading' is that. 'Outdated' is about age and 'provisional' about status, neither of which the colon establishes." + "\n" +
      "Why the others fail: they share the register and miss the relation. The blank is not asking which word sounds appropriate to the sentence; it is asking which word the sentence has already chosen, and every distractor here would need the signal to say something else.",
    evidence: "the colon shows the number answering a different question",
    passage: ""
  };

  BANK["fb2-01"] = {
    id: "fb2-01",
    topic: "Verbal Ability — Two Blanks",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The scheme was ____ in design and so ____ in administration that few of the intended beneficiaries ever received anything.",
    options: [
      "modest; efficient",
      "sound; careful",
      "ambitious; inept",
      "flawed; generous"
    ],
    answer: 2,
    explanation:
      "Signal: 'though' sets the two halves against each other." + "\n" +
      "Why the key fits: The contrast requires a good design and a bad execution. 'Ambitious; inept' supplies exactly that opposition. 'Sound; careful' removes the contrast the 'though' promises, and 'flawed; generous' makes the design the problem when the sentence locates it in the administration." + "\n" +
      "Why the others fail: they share the register and miss the relation. The blank is not asking which word sounds appropriate to the sentence; it is asking which word the sentence has already chosen, and every distractor here would need the signal to say something else.",
    evidence: "'though' sets the two halves against each other",
    passage: ""
  };

  BANK["fb2-02"] = {
    id: "fb2-02",
    topic: "Verbal Ability — Two Blanks",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The historian's prose is ____ rather than ____: every sentence is short, plain and free of ornament.",
    options: [
      "plain; ornate",
      "terse; dull",
      "ornate; plain",
      "elegant; simple"
    ],
    answer: 2,
    explanation:
      "Signal: rather than — the second term must be the quality the prose does NOT have." + "\n" +
      "Why the key fits: The colon describes plainness, so the prose is plain and not its opposite. 'Ornate; plain' reads 'ornate rather than plain', which the colon contradicts outright. The trap is 'plain; ornate', which reverses the order of the construction and says the opposite of the sentence." + "\n" +
      "Why the others fail: they share the register and miss the relation. The blank is not asking which word sounds appropriate to the sentence; it is asking which word the sentence has already chosen, and every distractor here would need the signal to say something else.",
    evidence: "rather than — the second term must be the quality the prose does NOT have",
    passage: ""
  };

  BANK["fb2-03"] = {
    id: "fb2-03",
    topic: "Verbal Ability — Two Blanks",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "A policy that is ____ in intent may still be ____ in effect if it ignores the constraints faced by those it aims to help.",
    options: [
      "openly hostile; genuinely beneficial",
      "benevolent; counterproductive",
      "needlessly complex; wholly simple",
      "entirely neutral; completely irrelevant"
    ],
    answer: 1,
    explanation:
      "Signal: may still — the two adjectives must pull against each other." + "\n" +
      "Why the key fits: The sentence describes good intentions producing bad results. 'Benevolent; counterproductive' is the only pair on opposite sides. 'Hostile; beneficial' inverts it, and 'neutral; irrelevant' gives no contrast at all, since an irrelevant effect is not the opposite of a neutral intent." + "\n" +
      "Why the others fail: they share the register and miss the relation. The blank is not asking which word sounds appropriate to the sentence; it is asking which word the sentence has already chosen, and every distractor here would need the signal to say something else.",
    evidence: "may still — the two adjectives must pull against each other",
    passage: ""
  };

  BANK["fb2-04"] = {
    id: "fb2-04",
    topic: "Verbal Ability — Two Blanks",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "What looks like ____ in the fossil record is often ____: the species may have persisted for millions of years at a density too low to leave anything behind.",
    options: [
      "abundance; artifice",
      "absence; sampling",
      "diversity; luck",
      "extinction; survival"
    ],
    answer: 1,
    explanation:
      "Signal: the colon supplies the explanation, so the two nouns must fit 'looks X, is really Y'." + "\n" +
      "Why the key fits: The sentence says a missing species may not have been missing. That is an appearance of absence produced by sampling. 'Extinction; survival' is close but the colon describes low density rather than an escape from extinction, and 'abundance' gets the direction backwards." + "\n" +
      "Why the others fail: they share the register and miss the relation. The blank is not asking which word sounds appropriate to the sentence; it is asking which word the sentence has already chosen, and every distractor here would need the signal to say something else.",
    evidence: "the colon supplies the explanation, so the two nouns must fit 'looks X, is really Y'",
    passage: ""
  };

  BANK["fb2-05"] = {
    id: "fb2-05",
    topic: "Verbal Ability — Two Blanks",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The review was ____ in the narrow sense — every fact was checked — and ____ in the sense that mattered, since it never asked whether the facts were the right ones.",
    options: [
      "careless; rigorous",
      "openly hostile; quietly generous",
      "thorough; superficial",
      "brief; exhaustive"
    ],
    answer: 2,
    explanation:
      "Signal: two senses set against one another with 'and'." + "\n" +
      "Why the key fits: Checking every fact is thoroughness; never asking whether those were the facts is superficiality. The two senses must oppose, which only 'thorough; superficial' achieves. 'Brief; exhaustive' is a contradiction rather than a contrast, and 'careless; rigorous' inverts the first sense the sentence has granted." + "\n" +
      "Why the others fail: they share the register and miss the relation. The blank is not asking which word sounds appropriate to the sentence; it is asking which word the sentence has already chosen, and every distractor here would need the signal to say something else.",
    evidence: "two senses set against one another with 'and'",
    passage: ""
  };

  BANK["fb2-06"] = {
    id: "fb2-06",
    topic: "Verbal Ability — Two Blanks",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The trouble with the metric is not that it can be ____ but that it is ____: everyone improves it, and no one can say what has improved.",
    options: [
      "gamed; gamed",
      "ignored; ignored",
      "measured; gamed",
      "reversed; reversed"
    ],
    answer: 2,
    explanation:
      "Signal: the true contrast is between the mechanism and its consequence." + "\n" +
      "Why the key fits: The sentence distinguishes a possible abuse from a universal effect. 'Gamed' names the abuse; the second blank must name the state in which everyone games it, which the same word cannot do without collapsing the contrast. 'Measured; gamed' is the only pair that keeps two distinct ideas, and the colon then explains the second." + "\n" +
      "Why the others fail: they share the register and miss the relation. The blank is not asking which word sounds appropriate to the sentence; it is asking which word the sentence has already chosen, and every distractor here would need the signal to say something else.",
    evidence: "the true contrast is between the mechanism and its consequence",
    passage: ""
  };

  BANK["fb2-07"] = {
    id: "fb2-07",
    topic: "Verbal Ability — Two Blanks",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The biography is generous to its subject without being ____, and severe about his work without being ____.",
    options: [
      "hostile; accurate",
      "exhaustively detailed; almost insultingly brief",
      "uncritical; unfair",
      "reliable; partial"
    ],
    answer: 2,
    explanation:
      "Signal: the frame is 'X without being Y', repeated, with Y the excess of X." + "\n" +
      "Why the key fits: Generosity taken too far becomes uncritical; severity taken too far becomes unfair. Each blank must name the excess of the quality just granted. 'Hostile; accurate' pairs the wrong excesses, and 'detailed; brief' opposes the qualities rather than their excesses." + "\n" +
      "Why the others fail: they share the register and miss the relation. The blank is not asking which word sounds appropriate to the sentence; it is asking which word the sentence has already chosen, and every distractor here would need the signal to say something else.",
    evidence: "the frame is 'X without being Y', repeated, with Y the excess of X",
    passage: ""
  };

  BANK["fb2-08"] = {
    id: "fb2-08",
    topic: "Verbal Ability — Two Blanks",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The committee treated the objection as ____ when it was first raised, and as ____ once the same point appeared in the auditor's report.",
    options: [
      "urgent; trivial",
      "novel; familiar",
      "valid; invalid",
      "trivial; urgent"
    ],
    answer: 3,
    explanation:
      "Signal: 'once' marks the change, so the two terms must move in opposite directions." + "\n" +
      "Why the key fits: The point was dismissed while it was inconvenient and taken seriously once it carried authority. That is a rise from trivial to urgent. 'Urgent; trivial' reverses the direction, and 'novel; familiar' describes the objection's novelty rather than the committee's estimate of its weight." + "\n" +
      "Why the others fail: they share the register and miss the relation. The blank is not asking which word sounds appropriate to the sentence; it is asking which word the sentence has already chosen, and every distractor here would need the signal to say something else.",
    evidence: "'once' marks the change, so the two terms must move in opposite directions",
    passage: ""
  };

  BANK["fb2-09"] = {
    id: "fb2-09",
    topic: "Verbal Ability — Two Blanks",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Her account is ____ rather than ____: she describes what she saw, and refuses the explanations that would make it a story.",
    options: [
      "interpretive; descriptive",
      "hostile; neutral",
      "partial; complete",
      "descriptive; interpretive"
    ],
    answer: 3,
    explanation:
      "Signal: 'rather than' plus the description of what she does." + "\n" +
      "Why the key fits: Describing what she saw and refusing explanations is description without interpretation. The order matters: 'descriptive rather than interpretive' is what the colon supports; the reverse inverts it. 'Hostile; neutral' has no support in the sentence at all." + "\n" +
      "Why the others fail: they share the register and miss the relation. The blank is not asking which word sounds appropriate to the sentence; it is asking which word the sentence has already chosen, and every distractor here would need the signal to say something else.",
    evidence: "'rather than' plus the description of what she does",
    passage: ""
  };

  BANK["fb2-10"] = {
    id: "fb2-10",
    topic: "Verbal Ability — Two Blanks",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The shortage is ____ rather than ____: there is no lack of people with the qualification, only a lack of people willing to do the work.",
    options: [
      "absolute; relative",
      "relative; absolute",
      "seasonal; structural",
      "acute; chronic"
    ],
    answer: 1,
    explanation:
      "Signal: the colon contrasts a false description with the true one." + "\n" +
      "Why the key fits: A shortage of willing people rather than of qualified people is a shortage relative to a task, not in the population. The colon makes the second blank the true account, so the order must be 'relative; absolute'. 'Absolute; relative' says the opposite of the colon's explanation." + "\n" +
      "Why the others fail: they share the register and miss the relation. The blank is not asking which word sounds appropriate to the sentence; it is asking which word the sentence has already chosen, and every distractor here would need the signal to say something else.",
    evidence: "the colon contrasts a false description with the true one",
    passage: ""
  };

  BANK["fb2-11"] = {
    id: "fb2-11",
    topic: "Verbal Ability — Two Blanks",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The novel is ____ in its politics and ____ in its prose: it argues nothing and says it beautifully.",
    options: [
      "strident; clumsy",
      "subtle; crude",
      "explicit; elegant",
      "silent; exquisite"
    ],
    answer: 3,
    explanation:
      "Signal: the colon tells you which blank takes which quality." + "\n" +
      "Why the key fits: Arguing nothing is political silence; saying it beautifully is prose quality. The colon assigns them in that order, so 'silent; exquisite' is required. 'Explicit; elegant' denies the silence, and 'strident; clumsy' contradicts both halves." + "\n" +
      "Why the others fail: they share the register and miss the relation. The blank is not asking which word sounds appropriate to the sentence; it is asking which word the sentence has already chosen, and every distractor here would need the signal to say something else.",
    evidence: "the colon tells you which blank takes which quality",
    passage: ""
  };

  BANK["fb2-12"] = {
    id: "fb2-12",
    topic: "Verbal Ability — Two Blanks",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "What the report calls ____ is really ____: the institution did not lose its memory, it stopped writing any of it down.",
    options: [
      "decline; neglect",
      "failure; change",
      "loss; decision",
      "confusion; neglect"
    ],
    answer: 2,
    explanation:
      "Signal: what X calls A is really B — B must be an act, not a misfortune." + "\n" +
      "Why the key fits: 'Stopped writing any of it down' is a choice, not a disappearance. 'Decision' names that, and the colon is the correction of a misdescription. 'Decline' and 'failure' keep the passive framing the sentence is trying to overturn." + "\n" +
      "Why the others fail: they share the register and miss the relation. The blank is not asking which word sounds appropriate to the sentence; it is asking which word the sentence has already chosen, and every distractor here would need the signal to say something else.",
    evidence: "what X calls A is really B — B must be an act, not a misfortune",
    passage: ""
  };

  BANK["fb2-13"] = {
    id: "fb2-13",
    topic: "Verbal Ability — Two Blanks",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The lecturer was ____ rather than ____: he gave the impression of having read everything, which was not the same as having understood it.",
    options: [
      "wise; erudite",
      "diligent; honest",
      "gifted; trained",
      "erudite; wise"
    ],
    answer: 3,
    explanation:
      "Signal: the colon separates breadth from depth." + "\n" +
      "Why the key fits: Having read everything is erudition; understanding it would be wisdom. The impression belongs to the first, so 'erudite; wise' is the order the sentence needs. 'Wise; erudite' hands the impression to the wrong quality, and 'diligent; honest' introduces terms the sentence does not use." + "\n" +
      "Why the others fail: they share the register and miss the relation. The blank is not asking which word sounds appropriate to the sentence; it is asking which word the sentence has already chosen, and every distractor here would need the signal to say something else.",
    evidence: "the colon separates breadth from depth",
    passage: ""
  };

  BANK["fb2-14"] = {
    id: "fb2-14",
    topic: "Verbal Ability — Two Blanks",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The objection is not that the model is ____ but that it is ____: its errors are rare, and they are always in the same place.",
    options: [
      "accurate; wrong",
      "simple; complex",
      "systematically biased; entirely random",
      "wrong; confident"
    ],
    answer: 3,
    explanation:
      "Signal: 'not X but Y' and the colon together name the defect." + "\n" +
      "Why the key fits: Rare errors that always fall in the same place describe a model that is right most of the time and over-trusted in one region. The contrast is between being wrong and being confident; 'confident' is the defect, and 'wrong' is what the sentence has denied. 'Accurate; wrong' contradicts itself." + "\n" +
      "Why the others fail: they share the register and miss the relation. The blank is not asking which word sounds appropriate to the sentence; it is asking which word the sentence has already chosen, and every distractor here would need the signal to say something else.",
    evidence: "'not X but Y' and the colon together name the defect",
    passage: ""
  };

  BANK["fb2-15"] = {
    id: "fb2-15",
    topic: "Verbal Ability — Two Blanks",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The two accounts are ____ rather than ____: they describe the same events and disagree only about what those events mean.",
    options: [
      "contradictory; complementary",
      "identical; similar",
      "partial; complete",
      "complementary; contradictory"
    ],
    answer: 3,
    explanation:
      "Signal: the colon separates a difference of meaning from a difference of fact." + "\n" +
      "Why the key fits: Same events, different meanings: the accounts complete rather than oppose one another. 'Complementary; contradictory' follows the colon; 'contradictory; complementary' says the sentence denies the very thing it then explains." + "\n" +
      "Why the others fail: they share the register and miss the relation. The blank is not asking which word sounds appropriate to the sentence; it is asking which word the sentence has already chosen, and every distractor here would need the signal to say something else.",
    evidence: "the colon separates a difference of meaning from a difference of fact",
    passage: ""
  };

  BANK["fb2-16"] = {
    id: "fb2-16",
    topic: "Verbal Ability — Two Blanks",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The regulation was ____ when written and ____ in practice: its drafters assumed that the firms it governed would stay small.",
    options: [
      "adequate; obsolete",
      "obsolete; adequate",
      "strict; lenient",
      "vague; precise"
    ],
    answer: 0,
    explanation:
      "Signal: the colon supplies the reason it worked once and stopped." + "\n" +
      "Why the key fits: An assumption that held at the time made the rule fit for purpose then; the assumption failing made it unfit later. That is adequate then, obsolete now. 'Obsolete; adequate' reverses the chronology the colon describes." + "\n" +
      "Why the others fail: they share the register and miss the relation. The blank is not asking which word sounds appropriate to the sentence; it is asking which word the sentence has already chosen, and every distractor here would need the signal to say something else.",
    evidence: "the colon supplies the reason it worked once and stopped",
    passage: ""
  };

  BANK["fb2-17"] = {
    id: "fb2-17",
    topic: "Verbal Ability — Two Blanks",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "His certainty was ____ rather than ____: he had not examined the alternatives, and mistook the absence of doubt for the presence of evidence.",
    options: [
      "unearned; justified",
      "justified; unearned",
      "quiet; loud",
      "recent; old"
    ],
    answer: 0,
    explanation:
      "Signal: the colon gives the reason the certainty lacks standing." + "\n" +
      "Why the key fits: Not having examined the alternatives means the confidence was never earned; 'justified' is what it is not. 'Justified; unearned' reverses it. 'Quiet; loud' describes manner, which the sentence is not discussing." + "\n" +
      "Why the others fail: they share the register and miss the relation. The blank is not asking which word sounds appropriate to the sentence; it is asking which word the sentence has already chosen, and every distractor here would need the signal to say something else.",
    evidence: "the colon gives the reason the certainty lacks standing",
    passage: ""
  };

  BANK["fb2-18"] = {
    id: "fb2-18",
    topic: "Verbal Ability — Two Blanks",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The distinction is ____ rather than ____: the two categories differ in name, and not in anything a reader could point to in the text.",
    options: [
      "verbal; real",
      "real; verbal",
      "subtle; obvious",
      "useful; idle"
    ],
    answer: 0,
    explanation:
      "Signal: the colon defines a difference of name only." + "\n" +
      "Why the key fits: A difference that exists in wording and nowhere else is verbal rather than real. The order follows the colon; 'real; verbal' asserts the opposite. 'Subtle; obvious' addresses difficulty of detection, not the kind of difference." + "\n" +
      "Why the others fail: they share the register and miss the relation. The blank is not asking which word sounds appropriate to the sentence; it is asking which word the sentence has already chosen, and every distractor here would need the signal to say something else.",
    evidence: "the colon defines a difference of name only",
    passage: ""
  };

  BANK["fb2-19"] = {
    id: "fb2-19",
    topic: "Verbal Ability — Two Blanks",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The department's response was ____ where it should have been ____: it published a great deal of data and answered none of the questions.",
    options: [
      "generous; frank",
      "voluminous; forthcoming",
      "prompt; thorough",
      "visibly guarded; properly open"
    ],
    answer: 1,
    explanation:
      "Signal: the colon supplies a quantity on one side and an openness on the other." + "\n" +
      "Why the key fits: Publishing a great deal of data is volume; answering the questions would have been candour. 'Voluminous; forthcoming' splits the two exactly. 'Generous; frank' misses the quantity, and 'guarded; open' puts the abundance on the wrong side." + "\n" +
      "Why the others fail: they share the register and miss the relation. The blank is not asking which word sounds appropriate to the sentence; it is asking which word the sentence has already chosen, and every distractor here would need the signal to say something else.",
    evidence: "the colon supplies a quantity on one side and an openness on the other",
    passage: ""
  };

  BANK["fb2-20"] = {
    id: "fb2-20",
    topic: "Verbal Ability — Two Blanks",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The apology was ____ without being ____: it named every error, and then explained why each had been unavoidable.",
    options: [
      "complete; sincere",
      "brief; specific",
      "noisily public; genuinely costly",
      "detailed; hasty"
    ],
    answer: 0,
    explanation:
      "Signal: X without being Y — Y must be the quality that the second clause removes." + "\n" +
      "Why the key fits: Naming errors completes an apology; explaining them away removes the sincerity. 'Complete; sincere' is that contrast. 'Brief; specific' opposes two qualities of the writing rather than the apology's honesty, and 'public; costly' has no support in the sentence." + "\n" +
      "Why the others fail: they share the register and miss the relation. The blank is not asking which word sounds appropriate to the sentence; it is asking which word the sentence has already chosen, and every distractor here would need the signal to say something else.",
    evidence: "X without being Y — Y must be the quality that the second clause removes",
    passage: ""
  };

  BANK["fb2-21"] = {
    id: "fb2-21",
    topic: "Verbal Ability — Two Blanks",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "What the committee called ____ was in fact ____: it had simply not decided, and the absence of a decision was recorded as a decision not to act.",
    options: [
      "delay; refusal",
      "refusal; delay",
      "silence; dissent",
      "caution; haste"
    ],
    answer: 0,
    explanation:
      "Signal: 'what X called A was in fact B' — the colon names the real state." + "\n" +
      "Why the key fits: The body did not decide; the record converted that into a decision. So the appearance was a delay and the fact a refusal. 'Refusal; delay' inverts it. 'Silence; dissent' invents an opposition the sentence never supplies." + "\n" +
      "Why the others fail: they share the register and miss the relation. The blank is not asking which word sounds appropriate to the sentence; it is asking which word the sentence has already chosen, and every distractor here would need the signal to say something else.",
    evidence: "'what X called A was in fact B' — the colon names the real state",
    passage: ""
  };

  BANK["fb2-22"] = {
    id: "fb2-22",
    topic: "Verbal Ability — Two Blanks",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The evidence is ____ rather than ____: it establishes what happened, and says nothing whatever about why.",
    options: [
      "circumstantial; conclusive",
      "descriptive; explanatory",
      "weak; strong",
      "hearsay; direct"
    ],
    answer: 1,
    explanation:
      "Signal: the colon splits 'what' from 'why'." + "\n" +
      "Why the key fits: Establishing what happened is description; the missing part is explanation. 'Descriptive; explanatory' is the pair the colon draws. 'Circumstantial; conclusive' concerns proof strength, which the sentence is not discussing." + "\n" +
      "Why the others fail: they share the register and miss the relation. The blank is not asking which word sounds appropriate to the sentence; it is asking which word the sentence has already chosen, and every distractor here would need the signal to say something else.",
    evidence: "the colon splits 'what' from 'why'",
    passage: ""
  };

  BANK["fb2-23"] = {
    id: "fb2-23",
    topic: "Verbal Ability — Two Blanks",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The lecturer's manner was ____ to the point of ____: students asked fewer questions each week, and by the end none at all.",
    options: [
      "warm; indulgence",
      "intimidating; silence",
      "unfailingly formal; visible boredom",
      "patient; fatigue"
    ],
    answer: 1,
    explanation:
      "Signal: the colon reports the effect on students." + "\n" +
      "Why the key fits: Fewer questions each week, ending at none, is the effect of a manner that discourages them. 'Intimidating; silence' fits. 'Warm; indulgence' would predict more questions rather than fewer, and 'formal; boredom' makes the students' state the endpoint of the lecturer's manner, which the sentence attributes to their questions." + "\n" +
      "Why the others fail: they share the register and miss the relation. The blank is not asking which word sounds appropriate to the sentence; it is asking which word the sentence has already chosen, and every distractor here would need the signal to say something else.",
    evidence: "the colon reports the effect on students",
    passage: ""
  };

  BANK["fb2-24"] = {
    id: "fb2-24",
    topic: "Verbal Ability — Two Blanks",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The scheme failed not because it was ____ but because it was ____: it solved the problem it was designed for, and the problem changed.",
    options: [
      "misconceived; late",
      "ambitious; modest",
      "generously funded; genuinely popular",
      "opposed; ignored"
    ],
    answer: 0,
    explanation:
      "Signal: 'not because X but because Y', with the colon giving the second reason." + "\n" +
      "Why the key fits: A scheme that solved its problem and was overtaken by a new one failed by arriving late, not by being wrong in conception. 'Misconceived; late' is the pair. 'Ambitious; modest' is not a reason for failure at all." + "\n" +
      "Why the others fail: they share the register and miss the relation. The blank is not asking which word sounds appropriate to the sentence; it is asking which word the sentence has already chosen, and every distractor here would need the signal to say something else.",
    evidence: "'not because X but because Y', with the colon giving the second reason",
    passage: ""
  };

  BANK["fb2-25"] = {
    id: "fb2-25",
    topic: "Verbal Ability — Two Blanks",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The report's language is ____ rather than ____: nothing in it could be read aloud in a courtroom without a lawyer objecting.",
    options: [
      "precise; cautious",
      "cautious; precise",
      "angry; calm",
      "technical; plain"
    ],
    answer: 0,
    explanation:
      "Signal: the colon supplies a consequence of excess caution." + "\n" +
      "Why the key fits: Language engineered to avoid every commitment is cautious to the point of imprecision. 'Precise; cautious' is that pairing; the reverse would say the report is precise and not cautious, which no lawyer's objection would explain." + "\n" +
      "Why the others fail: they share the register and miss the relation. The blank is not asking which word sounds appropriate to the sentence; it is asking which word the sentence has already chosen, and every distractor here would need the signal to say something else.",
    evidence: "the colon supplies a consequence of excess caution",
    passage: ""
  };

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

  var GROUP = 'Fill in the Blanks';
  var BLURB = 'One blank, then two tied by a single relation \u2014 the sentence decides the answer, not the register.';

  var SHELF = '';
  var SETS = [
    {
      id: 'fill-blank-01',
      title: 'Single Blank 01',
      subtitle: 'One gap, one signal in the sentence',
      note: 'Twenty-five single-blank items. Each is decided by a marker already present \u2014 a colon defining the word, a "far from" naming the charge being escaped, a "not X but Y" that has excluded an answer before you read the options.',
      durationMin: 20,
      ids: ['fb1-01', 'fb1-02', 'fb1-03', 'fb1-04', 'fb1-05', 'fb1-06', 'fb1-07', 'fb1-08', 'fb1-09', 'fb1-10', 'fb1-11', 'fb1-12', 'fb1-13', 'fb1-14', 'fb1-15', 'fb1-16', 'fb1-17', 'fb1-18', 'fb1-19', 'fb1-20', 'fb1-21', 'fb1-22', 'fb1-23', 'fb1-24', 'fb1-25']
    },
    {
      id: 'fill-blank-02',
      title: 'Two Blanks 02',
      subtitle: 'Two gaps joined by one relation',
      note: 'Twenty-five items with two blanks. The relation between the gaps is stated \u2014 contrast, concession, cause \u2014 so the pair must be fixed together. An option that fits the first blank perfectly is usually there to make you stop reading.',
      durationMin: 20,
      ids: ['fb2-01', 'fb2-02', 'fb2-03', 'fb2-04', 'fb2-05', 'fb2-06', 'fb2-07', 'fb2-08', 'fb2-09', 'fb2-10', 'fb2-11', 'fb2-12', 'fb2-13', 'fb2-14', 'fb2-15', 'fb2-16', 'fb2-17', 'fb2-18', 'fb2-19', 'fb2-20', 'fb2-21', 'fb2-22', 'fb2-23', 'fb2-24', 'fb2-25']
    }
  ];

  var shelf = null;
  for (var g = 0; g < stream.groups.length; g++) {
    if (stream.groups[g].group === GROUP) { shelf = stream.groups[g]; break; }
  }
  if (!shelf) {
    shelf = { group: GROUP, blurb: BLURB, items: [] };
    stream.groups.push(shelf);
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
      subcategory: 'Verbal ability',
      subtopicGroup: 'Fill in the Blanks',
      correct: 4,
      negative: 1,
      negativeSA: 0,
      locked: false,
      note: set.note,
      difficulty: 'IIM Indore level \u00b7 fill in the blanks \u00b7 MCQ only',
      sections: [{
        key: 'main',
        short: 'VA',
        label: set.title,
        qtype: 'mcq',
        count: set.ids.length,
        durationMin: set.durationMin,
        questionIds: set.ids
      }]
    });
  });

  window.ORBIT_FILL_BLANKS = { sets: SETS.length, questions: added };
})();
