/*
 * ORBIT ADVANCED RC — 4 passages x 4 questions
 *
 * A second RC product, and deliberately not the same object as the 12-question
 * exam blocks next door.
 *
 *   - RC exam blocks  : 2 passages x 6, 20 min  = the Indore section's actual RC
 *                       shape. Structure practice.
 *   - Advanced RC     : 4 passages x 4, 20 min  = the shape the Advance RC source
 *                       set uses. Harder per passage, more passages per sitting,
 *                       fewer questions each.
 *
 * Both are legitimate and they train different things, so a student is told which
 * is which rather than discovering it halfway through. The exam-block shelf is the
 * one that mirrors the paper; this shelf is the one that stretches.
 *
 * PROVENANCE. The Advance RC 1-15 documents in the reference folder are a coaching
 * institute's material, watermarked and copyrighted, and several of their items are
 * not of exam standard: "Which interpretation of this one sentence is closest in
 * meaning?" is a paraphrase item, not the inference work the exam sets. Nothing
 * from those documents is reproduced here. What was taken from them is the SUBJECT
 * AREA and the difficulty target of each passage; every sentence, question, option,
 * key and explanation in this file is original.
 *
 * Additive. Creates one shelf ("Advanced RC") below the exam blocks and pushes into
 * it. No existing group, paper or bank item is read, moved or rewritten.
 */
(function () {
  var DATA = window.ORBIT_MOCK_DATA;
  if (!DATA) return; // built after mock-data.js; absent only in a partial build
  DATA.bank = DATA.bank || {};

  /* =====================================================================
   * PASSAGE K — how a word makes a science possible
   * After the history-of-ideas passage in the source set. Rewritten.
   * Thesis: a term does not name a discovery; it creates the conditions for
   * one, by letting scattered practices recognise each other.
   * Concession: naming without discipline destroys the term's precision.
   * =================================================================== */
  var PASSAGE_K =
    "It is a strange fact about the mind that the vocabulary for describing it was, for most of its history, a vocabulary of the soul. Words for what a person felt, feared and intended were borrowed from moral and religious discourse, and they carried obligations with them: to call a man melancholy was not only to describe him but to locate him in a scheme of character with consequences attached. The gradual arrival of a clinical vocabulary during the nineteenth century changed what could be said, and the change was not a matter of finding better words for the same things.\n\n" +
    "A term of this kind does more than label. When a phrase becomes available, practices that had no reason to notice one another acquire a reason. The people who study apparitions, the physicians who treat delusions, the surgeons working under a hypnotic trance, and the philosophers worrying about the will were not, before the vocabulary existed, all engaged in one enterprise. Afterward they could be, because there was now a name under which their separate difficulties could be gathered and compared. The gathering is the event. The particular formulation is often the least important thing about it.\n\n" +
    "This is why the history of such terms is not a history of discoveries. What is discovered is a set of behaviours that seem to share something; what arrives is a word that says what the shared thing is, before anyone has shown that it is shared. The term therefore does double duty. It makes comparison possible, and it assumes in advance what the comparison is meant to establish.\n\n" +
    "That is not an argument against such terms, and the alternative is not available. You cannot investigate a resemblance you have no way of naming. But it explains why the words in this family are so vulnerable to inflation. A term that gathers scattered practices is rewarded for gathering, so the pressure on it is always toward inclusion, and a term that includes everything has stopped comparing anything.\n\n" +
    "The instructive case is not the word that won but the one that expanded until it lost its purchase. A concept stretched to cover the organic, the spiritual and the instinctive may command the century and explain nothing in it. The failure looks like overreach and is really a failure to refuse: the discipline a vocabulary needs is the willingness to say what it is not about, and a term that has proved useful is precisely the one under the most pressure to stop doing so.";

  /* =====================================================================
   * PASSAGE L — what a copy is for
   * After the authenticity-and-replica passage. Rewritten.
   * Thesis: two coherent accounts of authenticity; the argument is over
   * which OBJECT the promise attaches to.
   * Concession: some heritage really is lost when an object is replaced.
   * =================================================================== */
  var PASSAGE_L =
    "Two traditions can regard the same artefact and disagree about whether it is the real one, and each can be right. In one, authenticity belongs to the material: an object is the object it was made from, and once the material is replaced, what stands in its place is a copy however fine. In the other, authenticity belongs to the practice: what is real is the continuing activity of making, maintaining and using the thing, and an object that has been remade by the same hands to the same design has not ceased to be itself. These are not degrees of the same view. They answer a prior question differently.\n\n" +
    "A shrine rebuilt on a fixed cycle is the clearest case of the second view. To a visitor who returns every decade the place is continuous, and the continuity is not a fiction of the visitor's memory; it is carried by the institution that rebuilds, the craftsmen who trained to rebuild, and the ritual that makes the rebuilding an act of maintenance rather than an act of replacement. Nothing is being pretended. The claim is that the thing being maintained was never the timber.\n\n" +
    "The first view has its own clear case, and it is not naive. A great cathedral whose soft stone is continually renewed is, under the second view, in excellent health; under the first, it is a building steadily becoming a replica of itself, in which each restoration is irreversible even when it is skilful, because the piece removed cannot be put back. Both descriptions fit the facts. What divides them is which loss counts.\n\n" +
    "The dispute becomes practical when the two views meet across an exchange. A museum that asks to borrow an object and is sent a reproduction will treat the arrival as a refusal, because in its own tradition the reproduction is not the object and cannot carry the evidence the loan was for. The lender will treat this as an insult, because in its own tradition the reproduction is the object, sincerely offered. Neither party is lying, and neither can hear the other, because the disagreement is not about the quality of the reproduction. It is about what was promised.\n\n" +
    "None of this dissolves the obligation, and it is worth being clear that the second view is not a licence. A practice that is genuinely continuous can still destroy its own subject: rebuild for long enough without recording what was there, and the institution retains the ritual and loses the knowledge of what the ritual was for. That is a real loss and it is not a material one. The reasonable conclusion is not that one tradition is correct but that any institution holding objects for a public should state which account of authenticity it is operating, since the two produce incompatible obligations and the choice is invisible until it is disputed.";

  /* =====================================================================
   * PASSAGE M — why a soft animal needed a mind
   * After the cephalopod-camouflage passage. Rewritten.
   * Thesis: the capacity is not general intelligence but distributed
   * control; the cost of being soft is met by being responsive.
   * Concession: the comparison with vertebrate intelligence is the wrong
   * frame and the evidence is observational.
   * =================================================================== */
  var PASSAGE_M =
    "A lineage that gives up its shell buys mobility and pays for it in exposure. Almost everything larger than itself will eat a soft-bodied animal, and the usual solutions to that problem are armour, speed or poison. The cephalopods took a fourth route, which is to be difficult to see, and the machinery they built to do it is the most elaborate in the animal kingdom. That machinery raises a question the armour always avoided: an animal that must change its appearance within a second has to know what it looks like, and knowing what you look like is not a trivial requirement.\n\n" +
    "The mechanism is worth separating from the effect, because the effect looks like magic and the mechanism is ordinary. Pigment cells in the skin are expanded and contracted by muscles that are wired directly to the nervous system, so a pattern can be produced by opening some cells and closing others. Beneath that layer, stacked plates of reflective tissue interfere with light to produce colours the pigments cannot, which shift with the angle of view rather than with the animal's intention. A third layer deforms the skin itself, producing texture. None of these layers understands the others. Each responds to a signal.\n\n" +
    "What makes the arrangement remarkable is where the signals come from. A large fraction of the neurons in these animals are not in the head but distributed through the arms and the skin, and this has consequences that vertebrate anatomy makes hard to imagine. An arm can solve a problem of reaching without consulting a central authority. The skin can begin a pattern locally before the brain has decided on a whole. The system is not a brain driving a body; it is a body that is partly deciding for itself, with a brain mediating among the parts.\n\n" +
    "This is why the comparison with vertebrate intelligence misleads in both directions. A cephalopod is not a clever animal in the way a mammal is clever, because most of the cleverness is not in one place. Tests built for animals that explore and manipulate will find much less than is there.\n\n" +
    "The evidence for all of this is observational, and the honest position is that the field is describing a system it cannot yet model. Almost everything known about these animals comes from watching them behave and from anatomy, not from experiments that would let one mechanism be isolated. That is a real limitation and it cuts against the tidier stories, including the tidiest of all: that complexity of behaviour must mean a centre somewhere that is doing the thinking.";

  /* =====================================================================
   * PASSAGE N — the convenience that removes the practice
   * After the automation-and-skill passage. Rewritten.
   * Thesis: the gain and the loss fall on different people at different
   * times, which is why the loss is invisible to the people choosing.
   * Concession: refusal is not a policy; some aid really is all gain.
   * =================================================================== */
  var PASSAGE_N =
    "A tool that removes difficulty from a task also removes the occasion for learning it. This is obvious once stated and almost impossible to act on, because the benefit is immediate, individual and measurable while the cost is deferred, distributed and not. The person who adopts the assistance gains an hour this week. The capability that is lost was never on anyone's balance sheet, because it belonged to a group of people over years rather than to a task on a Tuesday.\n\n" +
    "The mechanism is not that people become lazy. It is that the moments which used to force a decision — the ambiguity that had to be resolved, the case that did not fit the pattern, the small failure that taught what the limits were — are precisely the moments the assistance is designed to absorb. A system that prevents errors prevents the errors from teaching anything. The learner who never meets a difficult case under supervision will meet it unsupervised later, which is the worst of both arrangements.\n\n" +
    "The asymmetry in the incentives is what makes this durable. Those who build the assistance are rewarded for the difficulty it removes, and they measure that difficulty on the tasks they can see. Those who bear the loss are a future cohort who cannot be surveyed, and whose absence of skill will be attributed, when it shows up, to their own training rather than to a design decision made years earlier by someone else. No party in this arrangement is behaving badly. The distribution of costs and benefits across time is doing all the work.\n\n" +
    "There is a strong objection, and it should be granted rather than dodged. Refusing assistance is not a policy, and the alternative is not a world in which people develop capability through hardship; it is a world in which the assistance is adopted anyway and the practice loses the argument. Where the tool is genuinely all gain — where the task it removes is one nobody needed to learn — the objection is complete, and most of the assistive technology in ordinary use is of this kind.\n\n" +
    "The distinction that matters is therefore not between assistance and difficulty but between difficulty that is doing work and difficulty that is merely in the way. That distinction cannot be made by the person choosing to adopt the tool, because they experience only the second kind. It has to be made by whoever is responsible for the capability rather than the task, and that responsibility is usually nobody's, which is why the loss is discovered late and always from the wrong end: as a shortage of experienced people, blamed on the people.";

  var BANK = {};

  /* ---------------- Passage K ---------------- */
  BANK["rca1-a1"] = {
    id: "rca1-a1",
    topic: "Reading Comprehension — Purpose",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The passage is chiefly concerned with",
    options: [
      "the moral vocabulary that nineteenth-century psychiatry abandoned",
      "how a shared term can create the conditions for comparison rather than record it",
      "the career of the researchers who first studied abnormal mental states",
      "why the language of the soul was clearer than the clinical language that replaced it"
    ],
    answer: 1,
    explanation:
      "Key Concept: The argument is about what a term does, not about who coined it. 'When a phrase becomes available, practices that had no reason to notice one another acquire a reason.'\n" +
      "Step-by-Step Solution: The passage moves from the arrival of a vocabulary, to the gathering it made possible, to the claim that the gathering is the event, to the inflation that follows from it. That is one argument about terms.\n" +
      "Exam Trap: Option 1 takes the opening paragraph's material for the thesis; the moral vocabulary is the set-up, not the subject. Option 4 is never claimed — the passage says the change was not merely better words, which is neither praise nor blame.",
    evidence: "practices that had no reason to notice one another acquire a reason",
    passage: PASSAGE_K
  };

  BANK["rca1-a2"] = {
    id: "rca1-a2",
    topic: "Reading Comprehension — Inference",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The statement that the term 'assumes in advance what the comparison is meant to establish' implies that the author regards its later investigation as",
    options: [
      "worthless, because the assumption is never tested",
      "necessarily circular, and therefore unscientific",
      "legitimate, but not a test of the grouping the term performed",
      "more reliable than an investigation begun without a name"
    ],
    answer: 2,
    explanation:
      "Key Concept: The following paragraph forecloses the objection — 'the alternative is not available. You cannot investigate a resemblance you have no way of naming.'\n" +
      "Step-by-Step Solution: The term's grouping is an assumption, and the investigation proceeds inside it. That is permitted and unavoidable; what it cannot do is confirm the grouping, because the grouping is the frame the work is done in.\n" +
      "Exam Trap: Option 2 is the natural but excessive reading. The passage calls the assumption a condition of work, not a defect that makes the work unscientific. Option 1 is refuted by the same sentence about the alternative.",
    evidence: "You cannot investigate a resemblance you have no way of naming",
    passage: PASSAGE_K
  };

  BANK["rca1-a3"] = {
    id: "rca1-a3",
    topic: "Reading Comprehension — EXCEPT",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "All of the following are claimed by the author EXCEPT that",
    options: [
      "a term that gathers scattered practices is under pressure to gather more",
      "the particular formulation that catches on is often the least important part of it",
      "a concept stretched to cover everything may dominate an era and explain nothing",
      "the vocabulary of the soul was replaced because it was imprecise"
    ],
    answer: 3,
    explanation:
      "Key Concept: The opening says the moral vocabulary carried obligations — it located a person in a scheme of character — and that what changed was what could be said. Clarity was never the charge.\n" +
      "Step-by-Step Solution: Options 1, 2 and 3 are all stated: the pressure toward inclusion, the claim that the gathering matters more than the phrasing, and the case of the concept that expanded until it lost its purchase.\n" +
      "Exam Trap: Option 4 is the tidy story a reader supplies. The passage describes a change in what could be said, not a correction of an error, and it is careful about that distinction.",
    evidence: "the change was not a matter of finding better words for the same things",
    passage: PASSAGE_K
  };

  BANK["rca1-a4"] = {
    id: "rca1-a4",
    topic: "Reading Comprehension — Weaken",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which of the following, if true, would most weaken the author's account?",
    options: [
      "The practices the term brought together had already been exchanging methods for decades.",
      "Several of the terms coined in this period are no longer used.",
      "Nineteenth-century physicians disagreed about how to classify mental illness.",
      "Some of the practices involved were regarded as disreputable by contemporaries."
    ],
    answer: 0,
    explanation:
      "Key Concept: The account's causal claim is that the vocabulary created the reason to notice one another. An existing exchange of methods would be a reason already operating.\n" +
      "Step-by-Step Solution: If those practices were sharing techniques before the term existed, then the gathering was already under way and the word recorded rather than caused it, which is precisely the sequence the passage denies.\n" +
      "Exam Trap: Option 2 is survivorship noise; terms that fell out of use say nothing about how terms work. Option 3 is disagreement within a field, which the passage's account can absorb.",
    evidence: "acquire a reason",
    passage: PASSAGE_K
  };

  /* ---------------- Passage L ---------------- */
  BANK["rca1-b1"] = {
    id: "rca1-b1",
    topic: "Reading Comprehension — Purpose",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The central argument of the passage is that",
    options: [
      "two coherent accounts of authenticity exist, and what divides them is which loss counts",
      "material authenticity is the correct standard and the second view is a rationalisation",
      "museums should refuse to lend objects that are likely to be reproduced",
      "restoration is always a mistake, because removed material cannot be returned"
    ],
    answer: 0,
    explanation:
      "Key Concept: The passage sets out two views, insists that 'each can be right', and locates the disagreement: 'What divides them is which loss counts.'\n" +
      "Step-by-Step Solution: Both descriptions fit the cathedral; neither is shown to be a mistake; the practical conflict arises because the two produce incompatible obligations, which is what the closing recommendation addresses.\n" +
      "Exam Trap: The second option is the first view presented as though it were the verdict. The last converts one view's premise into the author's conclusion, which the closing paragraph declines to draw.",
    evidence: "What divides them is which loss counts",
    passage: PASSAGE_L
  };

  BANK["rca1-b2"] = {
    id: "rca1-b2",
    topic: "Reading Comprehension — Inference",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The shrine is described as continuous for a returning visitor in order to",
    options: [
      "show that the timber used in rebuilding is of unusually high quality",
      "argue that visitors are unable to detect replacements",
      "indicate that the continuity is carried by an institution rather than by the material",
      "suggest that the second view depends on the visitor's ignorance"
    ],
    answer: 2,
    explanation:
      "Key Concept: The paragraph refuses the idea that the visitor is deceived: 'the continuity is not a fiction of the visitor's memory; it is carried by the institution that rebuilds'.\n" +
      "Step-by-Step Solution: The institution, the trained craftsmen and the ritual are what make the rebuilding maintenance rather than replacement. The visitor's experience is evidence of that structure, not the source of it.\n" +
      "Exam Trap: Options 2 and 4 both make the second view depend on ignorance, which the sentence 'Nothing is being pretended' rules out explicitly.",
    evidence: "it is carried by the institution that rebuilds",
    passage: PASSAGE_L
  };

  BANK["rca1-b3"] = {
    id: "rca1-b3",
    topic: "Reading Comprehension — EXCEPT",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which of the following is NOT implied by the passage?",
    options: [
      "Under the material view, each restoration is irreversible even when skilfully done.",
      "A reproduction offered in good faith can be received as a refusal.",
      "The two views disagree about how carefully a reproduction has been made.",
      "Under the practice view, a shrine rebuilt on a fixed cycle has not ceased to be itself."
    ],
    answer: 2,
    explanation:
      "Key Concept: The passage is explicit that quality is not the issue: 'the disagreement is not about the quality of the reproduction. It is about what was promised.'\n" +
      "Step-by-Step Solution: The first, second and last options are stated almost verbatim — irreversibility, the exchange that misfires, and the shrine's continuity.\n" +
      "Exam Trap: The option in third place is the intuitive explanation an outsider reaches for. If quality were the issue, a better copy would settle the dispute, and the passage's whole point is that nothing about the copy can.",
    evidence: "the disagreement is not about the quality of the reproduction",
    passage: PASSAGE_L
  };

  BANK["rca1-b4"] = {
    id: "rca1-b4",
    topic: "Reading Comprehension — Tone",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author's attitude towards the two views of authenticity is best described as",
    options: [
      "neutral between them, while insisting the choice be made explicit",
      "supportive of the practice view and dismissive of the material one",
      "convinced that the dispute is verbal and could be dissolved by definition",
      "resigned to the impossibility of any institution stating its position"
    ],
    answer: 0,
    explanation:
      "Key Concept: The passage says of the two descriptions that 'both fit the facts', and reserves its recommendation for disclosure: an institution 'should state which account of authenticity it is operating'.\n" +
      "Step-by-Step Solution: A preference for one view would make the recommendation redundant — if one account were correct, there would be nothing to state. The demand that the choice be visible is what neutrality plus a practical requirement looks like.\n" +
      "Exam Trap: Option 3 is the tempting deflationary reading, but the passage says the views 'produce incompatible obligations', which is a disagreement with teeth. Option 1 is contradicted by 'each can be right'.",
    evidence: "should state which account of authenticity it is operating",
    passage: PASSAGE_L
  };

  /* ---------------- Passage M ---------------- */
  BANK["rca1-c1"] = {
    id: "rca1-c1",
    topic: "Reading Comprehension — Purpose",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The passage is primarily intended to",
    options: [
      "catalogue the species that are able to change colour",
      "explain how a soft-bodied animal's control of appearance is distributed rather than centralised",
      "argue that cephalopods are more intelligent than mammals",
      "describe the chemistry of the pigments found in cephalopod skin"
    ],
    answer: 1,
    explanation:
      "Key Concept: The opening sets the requirement — an animal that must change appearance has to know what it looks like — and the third paragraph delivers the answer: most of the neurons are not in the head.\n" +
      "Step-by-Step Solution: Separation of mechanism from effect, then the distributed control, then the warning that comparisons with vertebrates mislead. The through-line is where the control sits.\n" +
      "Exam Trap: Option 3 is refuted in the fourth paragraph, which says a cephalopod is 'not a clever animal in the way a mammal is clever'. Option 4 stops at the second paragraph's detail.",
    evidence: "most of the cleverness is not in one place",
    passage: PASSAGE_M
  };

  BANK["rca1-c2"] = {
    id: "rca1-c2",
    topic: "Reading Comprehension — Inference",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The observation that 'none of these layers understands the others' implies that",
    options: [
      "the animal's appearance is largely uncoordinated and frequently wrong",
      "a coherent result does not require a single place where it is intended",
      "the layers are vestigial remnants of an earlier mechanism",
      "the brain plays no part in colour change"
    ],
    answer: 1,
    explanation:
      "Key Concept: The sentence supports the paragraph's larger point about distributed control: 'Each responds to a signal.'\n" +
      "Step-by-Step Solution: Separate local responders can produce a unified effect if something coordinates the signals, and the point is that the coordination need not be a single deciding place. That is the same claim the third paragraph develops for the arms.\n" +
      "Exam Trap: Option 4 overstates it — the brain contributes signals; the claim is about where control is concentrated, not whether the brain exists. Option 1 mistakes distributed for uncoordinated.",
    evidence: "Each responds to a signal",
    passage: PASSAGE_M
  };

  BANK["rca1-c3"] = {
    id: "rca1-c3",
    topic: "Reading Comprehension — EXCEPT",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "All of the following are stated in the passage EXCEPT that",
    options: [
      "the reflective layer produces colours that shift with the angle of view",
      "a large fraction of the animal's neurons lie outside the head",
      "an arm can solve a problem of reaching without consulting a central authority",
      "the skin can only begin a pattern after the brain has decided on a whole"
    ],
    answer: 3,
    explanation:
      "Key Concept: The passage says the opposite: 'The skin can begin a pattern locally before the brain has decided on a whole.'\n" +
      "Step-by-Step Solution: Options 1, 2 and 3 are all stated directly — iridescence, distributed neurons, and the arm that reaches on its own.\n" +
      "Exam Trap: Option 4 is the reading a vertebrate-centred picture of the animal supplies. It reverses the sequence, and the reversal is exactly the point the paragraph exists to make.",
    evidence: "The skin can begin a pattern locally before the brain has decided on a whole",
    passage: PASSAGE_M
  };

  BANK["rca1-c4"] = {
    id: "rca1-c4",
    topic: "Reading Comprehension — Weaken",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which of the following would most weaken the passage's central claim?",
    options: [
      "Every coordinated pattern change is preceded by a signal from a single brain region that specifies the whole pattern.",
      "Some cephalopod species produce only two or three distinct patterns.",
      "The reflective layers respond to light rather than to nervous signals.",
      "Cephalopods are preyed upon by a wider range of predators than previously thought."
    ],
    answer: 0,
    explanation:
      "Key Concept: The central claim is distributed control — the body partly deciding for itself, with the brain mediating. A single region specifying the whole pattern is centralised control.\n" +
      "Step-by-Step Solution: If the complete pattern is specified centrally before it is executed, then the local responders are effectors rather than deciders, and the arm and skin autonomy the passage describes is not doing the work attributed to it.\n" +
      "Exam Trap: The third option concerns one layer's input and is consistent with the passage, which already describes that layer as responding to light. The second is a range restriction that leaves the mechanism intact.",
    evidence: "it is a body that is partly deciding for itself",
    passage: PASSAGE_M
  };

  /* ---------------- Passage N ---------------- */
  BANK["rca1-d1"] = {
    id: "rca1-d1",
    topic: "Reading Comprehension — Purpose",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The passage is mainly an argument about",
    options: [
      "the laziness of workers who rely on automated assistance",
      "why a loss of capability is invisible to the people who decide to adopt a tool",
      "the superiority of rudimentary tools over sophisticated ones",
      "the ethics of replacing skilled workers with software"
    ],
    answer: 1,
    explanation:
      "Key Concept: The passage's second paragraph opens by denying the obvious explanation — 'The mechanism is not that people become lazy' — and the third locates the cause in how costs and benefits are distributed.\n" +
      "Step-by-Step Solution: Benefit is immediate, individual and measurable; cost is deferred, distributed and unmeasured. The argument is about that asymmetry and its consequences for who notices what.\n" +
      "Exam Trap: Option 1 is the account the passage explicitly refuses. Option 3 is too strong: the passage concedes that much assistance is 'of this kind' where nothing is lost.",
    evidence: "The distribution of costs and benefits across time is doing all the work",
    passage: PASSAGE_N
  };

  BANK["rca1-d2"] = {
    id: "rca1-d2",
    topic: "Reading Comprehension — Inference",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The claim that a system which prevents errors prevents them from teaching anything implies that",
    options: [
      "errors are the only source of learning in a professional setting",
      "assisted workers make fewer mistakes but learn the same amount",
      "difficulty encountered under supervision is where judgement is formed",
      "supervised practice is less valuable than unsupervised practice"
    ],
    answer: 2,
    explanation:
      "Key Concept: The preceding sentence names the moments that matter — 'the ambiguity that had to be resolved, the case that did not fit the pattern, the small failure that taught what the limits were'.\n" +
      "Step-by-Step Solution: Those moments are precisely what assistance absorbs, so the capability built from meeting them goes unbuilt, and the learner meets the difficult case later without supervision — 'the worst of both arrangements'.\n" +
      "Exam Trap: The second option restates the position the passage argues against. The last inverts it: the complaint is that unsupervised difficulty arrives too late, not that supervision is worth less.",
    evidence: "the worst of both arrangements",
    passage: PASSAGE_N
  };

  BANK["rca1-d3"] = {
    id: "rca1-d3",
    topic: "Reading Comprehension — EXCEPT",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which of the following is NOT claimed by the author?",
    options: [
      "Those who build assistance are rewarded for the difficulty it removes.",
      "A future shortage of skilled people will tend to be blamed on those people.",
      "Some assistive tools remove difficulty that nobody needed to learn from.",
      "Refusing assistance is a workable policy for a professional body."
    ],
    answer: 3,
    explanation:
      "Key Concept: The fourth paragraph says the reverse — 'Refusing assistance is not a policy' — and the passage spends its concession establishing that the alternative to adoption is not available.\n" +
      "Step-by-Step Solution: Options 1, 2 and 3 are all stated: the builders' reward, the misattribution of the shortage, and the class of tools that are genuinely all gain.\n" +
      "Exam Trap: Option 4 sounds like the conclusion a prescriptive reader wants. The author explicitly closes that route, which is why the recommendation moves to whoever is responsible for the capability.",
    evidence: "Refusing assistance is not a policy",
    passage: PASSAGE_N
  };

  BANK["rca1-d4"] = {
    id: "rca1-d4",
    topic: "Reading Comprehension — Inference",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The distinction between difficulty that is 'doing work' and difficulty that is 'merely in the way' implies that",
    options: [
      "all difficulty should be preserved until its purpose has been established",
      "the user of a tool is well placed to decide which kind of difficulty a task involves",
      "the same task is never both kinds of difficulty at once",
      "whoever is responsible for a capability, rather than a task, must make the judgement"
    ],
    answer: 3,
    explanation:
      "Key Concept: The final paragraph follows the distinction with its consequence: the distinction 'cannot be made by the person choosing to adopt the tool, because they experience only the second kind'.\n" +
      "Step-by-Step Solution: The judgement requires a standpoint that sees the capability over time rather than the task in hand, and the passage notes that this responsibility is 'usually nobody's' — which is why the loss surfaces late.\n" +
      "Exam Trap: Option 2 is exactly what the passage denies. Option 1 overstates the conclusion into a blanket presumption, which the concession about genuinely all-gain tools forbids.",
    evidence: "they experience only the second kind",
    passage: PASSAGE_N
  };

  /* ---------------------------------------------------------------------
   * Merge, then the shelf.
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

  var GROUP = 'Advanced RC';
  var BLURB = 'Four passages of four questions, 20 minutes, +4 / \u22121. Harder per passage than the exam blocks: more argument, tighter options, one decisive clause.';

  var SETS = [
    {
      id: 'adv-rc-01',
      title: 'Advanced RC 01 \u2014 Terms, Copies, Bodies, Tools',
      subtitle: 'How a word creates a field \u00b7 two accounts of authenticity \u00b7 control that is not in one place \u00b7 the difficulty convenience removes',
      note: 'Four passages of four, built to the Advanced RC shape: one harder passage per question set, so a sitting costs more reading per mark than the exam block. Question mix per passage is purpose, inference, EXCEPT and either weaken or tone. Every option is a named misreading, and the EXCEPT items key on the tidy conclusion the passage exists to refuse.',
      durationMin: 20,
      ids: ['rca1-a1', 'rca1-a2', 'rca1-a3', 'rca1-a4',
            'rca1-b1', 'rca1-b2', 'rca1-b3', 'rca1-b4',
            'rca1-c1', 'rca1-c2', 'rca1-c3', 'rca1-c4',
            'rca1-d1', 'rca1-d2', 'rca1-d3', 'rca1-d4']
    }
  ];

  var shelf = null;
  for (var g = 0; g < stream.groups.length; g++) {
    if (stream.groups[g].group === GROUP) { shelf = stream.groups[g]; break; }
  }
  if (!shelf) {
    shelf = { group: GROUP, blurb: BLURB, items: [] };
    // Directly below the 12-question exam blocks, which is the paper's own shape
    // and therefore the shelf to meet first. Both sit above the older material.
    var at = 0;
    for (var k = 0; k < stream.groups.length; k++) {
      if (/12-Question Exam Blocks/.test(stream.groups[k].group)) { at = k + 1; break; }
    }
    stream.groups.splice(at, 0, shelf);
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
      subtopicGroup: 'Advanced RC',
      correct: 4,
      negative: 1,
      negativeSA: 0,
      locked: false,
      note: set.note,
      difficulty: 'IIM Indore level \u00b7 Advanced RC \u00b7 MCQ only',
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

  window.ORBIT_ADV_RC = { sets: SETS.length, questions: added };
})();
