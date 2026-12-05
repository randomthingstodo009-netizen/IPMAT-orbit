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
    "That is not an argument against such terms, and the alternative is not available. You cannot investigate a resemblance you have no way of naming, and a science that waited for its categories to be proved before using them would never begin. The cost of the arrangement is not that the assumption is made but that it is invisible: once the term is in place, the grouping it performed is experienced as a fact about the world rather than as a decision about where to look. But it explains why the words in this family are so vulnerable to inflation. A term that gathers scattered practices is rewarded for gathering, so the pressure on it is always toward inclusion, and a term that includes everything has stopped comparing anything.\n\n" +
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
    "The dispute becomes practical when the two views meet across an exchange, and it is worth noticing how often that meeting is a transaction rather than a seminar. Loans, gifts, bequests and repatriations all require the parties to agree, silently, about what is being handed over. Where they do not agree, the object still moves and the disagreement travels with it, to be rediscovered by whoever next has to insure it, catalogue it or explain it to a visitor reading a label that says more than the institution intended. A museum that asks to borrow an object and is sent a reproduction will treat the arrival as a refusal, because in its own tradition the reproduction is not the object and cannot carry the evidence the loan was for. The lender will treat this as an insult, because in its own tradition the reproduction is the object, sincerely offered. Neither party is lying, and neither can hear the other, because the disagreement is not about the quality of the reproduction. It is about what was promised.\n\n" +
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
    "The mechanism is worth separating from the effect, because the effect looks like magic and the mechanism is ordinary, and the ordinary part is what makes the animal's problem tractable at all. Pigment cells in the skin are expanded and contracted by muscles that are wired directly to the nervous system, so a pattern can be produced by opening some cells and closing others. Beneath that layer, stacked plates of reflective tissue interfere with light to produce colours the pigments cannot, which shift with the angle of view rather than with the animal's intention. A third layer deforms the skin itself, producing texture. None of these layers understands the others. Each responds to a signal.\n\n" +
    "What makes the arrangement remarkable is where the signals come from. A large fraction of the neurons in these animals are not in the head but distributed through the arms and the skin, and this has consequences that vertebrate anatomy makes hard to imagine. An arm can solve a problem of reaching without consulting a central authority. The skin can begin a pattern locally before the brain has decided on a whole. The system is not a brain driving a body; it is a body that is partly deciding for itself, with a brain mediating among the parts.\n\n" +
    "This is why the comparison with vertebrate intelligence misleads in both directions, and why it misleads even when it flatters these animals. A cephalopod is not a clever animal in the way a mammal is clever, because most of the cleverness is not in one place. Tests built for animals that explore and manipulate will find much less than is there.\n\n" +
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
    "There is a strong objection, and it should be granted rather than dodged. Refusing assistance is not a policy, and the alternative is not a world in which people develop capability through hardship; it is a world in which the assistance is adopted anyway and the practice that refused it loses the argument and is quietly outcompeted. A profession cannot ask its members to be worse at their jobs in the present in exchange for a benefit that will accrue to whoever is doing the job in twenty years. Where the tool is genuinely all gain — where the task it removes is one nobody needed to learn — the objection is complete, and most of the assistive technology in ordinary use is of this kind.\n\n" +
    "The distinction that matters is therefore not between assistance and difficulty. It is between difficulty that is doing work and difficulty that is merely in the way. That distinction cannot be made by the person choosing to adopt the tool, because they experience only the second kind. It has to be made by whoever is responsible for the capability rather than the task, and that responsibility is usually nobody's, because an organisation is structured around the work it can see. Which is why the loss is discovered late and always from the wrong end: as a shortage of experienced people, blamed on the people.";

  var PASSAGE_O =
    "A map is not a neutral surface that politics later writes on. It is an argument that has been drawn to scale. The decision to place a boundary on a line rather than in a zone, to give a river the whole of its width, to name a feature in one language rather than another — none of these is forced by the terrain. Each is a choice made by somebody, in an office, for reasons that usually have nothing to do with the terrain at all." +
    "Consider what a border does when it is drawn as a line. On land, a line is a fiction that happens to work: the ground beneath it can be walked across, and the states on either side can agree to treat a surveyor's mark as though it were a fact of nature. At sea the fiction becomes harder to sustain, because the thing being divided moves. Fish do not recognise the median line drawn between two coasts, and yet the line determines who may take them. The convention is not that the fish are divided; it is that the right to catch them is — and the right is a legal object, which is why it can be divided so cleanly where the fish cannot." +
    "This produces an oddity that recurs whenever geography is invoked to settle a dispute. The geography is real, and it is also selected. A state that claims a boundary on the basis of a mountain range will have chosen that range from among several that could have served; a state that claims a river will have decided, at some earlier moment, which channel of the river counts as the river. The selection is the politics, and it is complete before the argument begins. What follows is a discussion about a feature that has already been made to mean something." +
    "None of this makes the geography arbitrary, and it is important not to conclude that it does. Mountains do not move, rivers do silt, coastlines do erode, and these facts constrain what can plausibly be claimed. A boundary that ignored them would be fought over until it was redrawn. The point is weaker and more uncomfortable than arbitrariness: the physical world narrows the range of arguments available without ever selecting one. It supplies the vocabulary of justification and leaves the choice of what to justify untouched." +
    "Which is why treaties about territory so often read as a description of nature. The description is not a lie. It is a selection, presented in the grammar of a discovery, and the two are very hard to tell apart once the document is signed — because by then the map is the thing everyone is arguing about, and the map has been an argument from the beginning.";

  var PASSAGE_P =
    "Every garment is a bet on a future that has not happened yet. A buyer commits to a quantity months before the season begins, on the basis of last year's sales, a colour forecast, and a judgement about what a customer will want in weather nobody can predict. The industry's answer to this uncertainty was once to hold stock and take the loss at the end of the season. It is now to shorten the interval, so that fewer bets are placed and each is settled faster." +
    "The environmental argument usually begins with the obvious fact that clothes are thrown away, and this is the least interesting part of the problem. A garment that is discarded has already been made, and the resources embodied in it were spent at the moment of manufacture, not at the moment of disposal. What matters is not how long a thing is kept but how quickly it is replaced — and speed of replacement is a property of the system that produces it, not of the consumer's character." +
    "Shortening the interval has an effect that its advocates rarely advertise. If a design can be turned around in weeks, then a design that sells can be repeated almost immediately, and a design that does not can be abandoned before it costs much. The efficient response to uncertainty is to fail cheaply and often. Done at scale, this lowers the cost of being wrong, which increases the number of attempts, which increases total output — and the output is the waste, whether or not any individual garment is worn out." +
    "There is a counter-argument worth stating fairly, because it is not foolish. A system that produces exactly what is wanted and nothing else would be less wasteful than one that produces a great deal and discounts what remains. Fast production, on this view, is a form of responsiveness: it replaces the guess with the observation, and a guess that is never made is a resource that is never spent. This would be persuasive if the observation arrived before the production. It does not. The observation arrives as a sale, and the sale can only be observed on goods that already exist." +
    "So the responsiveness is real but backwards. The system learns quickly what has already been made, and it cannot learn what has not. Every improvement in the speed of that learning increases the volume of material about which it is learning, because the learning is conducted on inventory. The industry describes this as agility, and the description is accurate in the sense that a reflex is agile: it is fast, it is involuntary, and it does not deliberate about what it is responding to. The question that would settle the matter — how much of this should exist at all — is not one the mechanism is able to ask.";

  var PASSAGE_Q =
    "A proxy is any measure used in place of the thing it is supposed to represent. The substitution is not a failure of imagination; it is the only way a large organisation can know anything at all. Nobody can inspect every classroom, every ward, every application. So a number is chosen, and the number stands in for the thing, and for as long as nobody confuses the two, the arrangement works." +
    "The trouble begins not with the choice of proxy but with the fact that people can see it. A measure that is published becomes a target, and a target is something people organise their behaviour around. This is often described as cheating, which is both too harsh and too comforting. It is too harsh because nothing dishonest need occur: the teacher who drills the format is teaching something real, and the surgeon who declines a risky case is practising defensible medicine. It is too comforting because it suggests the problem is confined to the dishonest, when in fact it is structural. Any measure that is both visible and consequential will be optimised, and optimisation is not a deviation from the system. It is the system working." +
    "What makes this genuinely difficult is that the divergence is invisible from inside the measurement. The number continues to be produced, and it continues to improve, and the improvement is real in the sense that the number has genuinely gone up. What has changed is the relationship between the number and the thing it was chosen to stand for, and that relationship is not itself measured, because if it could be measured it would not have needed a proxy in the first place." +
    "There is a standard response, and it is worth taking seriously. Use several measures rather than one, and let them check one another. Where one can be gamed, another will catch it. This works up to a point, and the point is reached quickly, because a set of measures is itself a measure. If an institution is judged on a dashboard of six indicators, it will optimise the dashboard. The regulators then add a seventh, and the seventh is optimised in turn, and the process continues until the cost of monitoring exceeds the activity being monitored." +
    "The more honest conclusion is that a proxy cannot be protected from the people it describes. What can be protected is the knowledge that it is a proxy — which is a fact about institutional culture rather than about measurement design, and is therefore the kind of fact that is hardest to specify in a procedure and easiest to lose when a procedure is written. An organisation that treats its numbers as descriptions of itself has already stopped being able to notice the gap. One that treats them as instruments for asking questions retains the only safeguard available, which is that somebody in the room is still permitted to say the number has stopped meaning what it did.";

  var PASSAGE_R =
    "An institution's memory is not its archive. The archive holds what was written down, and what was written down was written for a purpose, and the purpose selected the facts. A record of a decision typically contains the decision, the date, the authority and the reasoning that was required to be given. It does not contain the argument that was had in the corridor, the objection that was withdrawn, or the fact that two of the people in the room had stopped speaking to each other. Those things are remembered, for a while, by the people who were there." +
    "This produces a pattern that institutions find difficult to see while it is happening. The record survives and the memory does not, and because the record is what remains, it acquires an authority it never earned. A later reader finds a document that is complete on its own terms and concludes that the terms were complete. The document does not announce its omissions, and it could not, since the omissions were not known to the person writing it either. They were known to the room." +
    "So the loss of memory is not the loss of information. It is the loss of the knowledge of what the information left out. A file can be entirely accurate and still mislead, not by stating anything false but by being silent about the shape of the question it was answering. Historians of bureaucracy have long noticed this: the most misleading documents are not the dishonest ones, which can often be detected by their defensiveness, but the scrupulous ones, whose completeness invites a confidence they cannot support." +
    "The usual remedy is to record more. Write down the corridor conversation, minute the objection, log the reason for the delay. This is not useless, but it misunderstands what was lost, because what made the corridor conversation informative was not its content. It was that the participants knew which parts of it mattered, and that knowledge is the thing that walks out of the building when they do. A minute can record that an objection was raised. It cannot record that the objection was unserious, which is what everyone in the room understood without saying." +
    "Institutions therefore face a choice they rarely make explicitly. They can arrange themselves so that the people who carry the unwritten knowledge are still present when the decisions that depend on it are made — which means valuing continuity over rotation, and is expensive and unfashionable. Or they can accept that their records will be read, eventually, by people who cannot tell the difference between a complete account and a true one, and that this is the price of a system in which anyone can be replaced. Most choose the second and describe it as resilience, and the description is accurate in a narrow sense: the system survives the loss of any individual. What it does not survive is the loss of the last person who knew what the file was not saying.";

  var PASSAGE_S =
    "Displacement is usually imagined as a wall: a technology arrives, a job ends, and the person holding it is somewhere else by the following year. The image is vivid and almost entirely wrong. What actually happens is slower and harder to see. The task is not taken; it is quietly reassigned, and the person keeps the title while the content drains out of it. Job titles are remarkably durable objects. They survive reorganisations, restructurings and the wholesale replacement of the machinery underneath them, and they survive precisely because nobody is required to announce that the work has changed." +
    "Consider what a role consists of. It is a bundle of tasks, some of which require judgement and some of which require only attention. Automation rarely removes the bundle. It removes the tasks that are easiest to specify, and those are, by construction, the ones that needed the least judgement. What remains is a residue: the difficult cases, the exceptions, the situations nobody had thought to write a rule for." +
    "That residue sounds like the interesting part, and for a while it is. The remaining cases are, after all, the ones that reward experience. The trouble is that the residue is not a training ground, and it cannot be made into one by describing it as one. A junior role is valuable because it contains a large volume of routine work through which a person acquires the pattern recognition that makes the difficult cases legible. Remove the routine and you have not promoted anyone. You have given them the exceptions without the background that would let them read the exceptions, and you have removed the very cases from which the background was built." +
    "Three things follow that are rarely said together. The first is that measured productivity rises, and the rise is genuine, because the tasks that were automated were the ones that consumed time without requiring skill. The second is that the apprenticeship function of the role has been destroyed without anyone deciding to destroy it, since no line item in any budget ever carried it. The third is that the destruction is invisible for about a decade, because the people who can still read the exceptions are still employed." +
    "By the time the shortage appears it looks like a failure of the young. Employers report that candidates cannot handle difficult cases, which is true and is the predictable result of having removed every case that was not difficult. The blame settles on a cohort that was never given the routine work, and it settles there because that is where the evidence appears. The decision that produced the shortage was made a decade earlier, by people who were solving a scheduling problem, and it did not look like a decision about who would be able to think in fifteen years.";

  var PASSAGE_T =
    "Prediction is now cheap enough to be attached to almost any decision, and the attachment is usually described as assistance. A model estimates a probability; a person reads the estimate and decides. The arrangement sounds like an improvement in information, and the question worth asking is what happens to the person's judgement over time when a number arrives before it." +
    "The first effect is well documented and modest: people defer to a confident number, particularly when it agrees with what they already suspected. That this is modest is often taken as reassurance, and it should not be. The second effect is less discussed and more consequential. A judgement that is never exercised is not preserved at its previous standard. It decays, and it decays fastest in exactly the cases where it matters most, because those are the cases where the model is least reliable and the human is therefore most needed, and because those are also the cases that arrive too rarely to keep anyone in practice." +
    "This produces an asymmetry that no amount of accuracy in the model can remove. The better the model is on average, the more the human is inclined to accept it, and the more the human's own judgement atrophies in the cases where the average does not apply. Improving the model makes the arrangement more productive and simultaneously more fragile, because it moves the boundary at which the human is required further into the region where the human is least practised and least able to tell that they have become so." +
    "There is an obvious objection, and it is the strongest one available: a human who is told the model's confidence, and told when the model is uncertain, can be vigilant precisely then. This is true in principle and difficult in practice, because the signal is itself a prediction. A model that knows it is uncertain is still estimating its own uncertainty with the same machinery that produced the estimate. Where it is most wrong about the world, it may also be most confident, and the human is then given a reassuring number at the exact moment when a warning was needed and would have been acted on." +
    "What follows is uncomfortable for everyone involved. The value of a human in such a system is not that they check the model, since checking requires the very judgement that the arrangement erodes. It is that they can recognise a situation the model was never built for, which is a different capacity from checking and one that no interface can supply. Preserving it costs something that does not appear in any evaluation of the model: the deliberate maintenance of decisions made without assistance, in the cases where assistance is least necessary, so that the capacity exists in the cases where it is not.";

  var BANK = {};

  /* ---------------- Passage K ---------------- */
  BANK["rca1-a1"] = {
    id: "rca1-a1",
    topic: "Reading Comprehension — Purpose",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The passage is chiefly concerned with",
    options: [
      "the moral vocabulary that nineteenth-century psychiatry abandoned as imprecise",
      "the career of the researchers who first studied abnormal mental states in the asylums of Europe",
      "how a shared term can create the conditions for comparison rather than record it after the fact",
      "why the language of the soul was clearer than the clinical language that came to replace it"
    
    ],
    answer: 2,
    explanation:
      "Key Concept: The argument is about what a term does, not about who coined it. 'When a phrase becomes available, practices that had no reason to notice one another acquire a reason.'\n" +
      "Step-by-Step Solution: The passage moves from the arrival of a vocabulary, to the gathering it made possible, to the claim that the gathering is the event, to the inflation that follows from it. That is one argument about terms.\n" +
      "Exam Trap: 'the moral vocabulary that nineteenth-century psychiatry' takes the opening paragraph's material for the thesis; the moral vocabulary is the set-up, not the subject. 'why the language of the soul' is never claimed — the passage says the change was not merely better words, which is neither praise nor blame.",
    evidence: "practices that had no reason to notice one another acquire a reason",
    passage: PASSAGE_K
  };

  BANK["rca1-a5"] = {
    id: "rca1-a5",
    topic: "Reading Comprehension \u2014 Why Mention",
    qtype: "mcq",
    difficulty: "IPMAT Indore \u00b7 exam standard",
    prompt: "The author mentions the surgeons working under a hypnotic trance and the philosophers worrying about the will in order to",
    options: [
      "establish that nineteenth-century medicine was more advanced than its philosophy was",
      "argue that these groups were already collaborating in a single enterprise before the term arrived",
      "illustrate the range of practices that a single term could bring into one enterprise",
      "show that the vocabulary of the soul had already failed these practitioners badly"
    
    ],
    answer: 2,
    explanation:
      "Key Concept: The list is the evidence for the paragraph's claim that a phrase gives practices 'a reason' to notice one another.\\nStep-by-Step Solution: Surgeons, physicians, philosophers and researchers of apparitions are as disparate a set as the passage can assemble, which is what makes the gathering remarkable and what the term is credited with producing.\\nExam Trap: 'argue that these groups were already' is the reversal to avoid: the passage says these groups had no reason to notice one another before the vocabulary existed. The first is a ranking of disciplines that the passage never offers.",
    evidence: "acquire a reason",
    passage: PASSAGE_K
  };

  BANK["rca1-a6"] = {
    id: "rca1-a6",
    topic: "Reading Comprehension \u2014 Tone",
    qtype: "mcq",
    difficulty: "IPMAT Indore \u00b7 exam standard",
    prompt: "The author's attitude towards terms of this kind is best described as",
    options: [
      "hostile, because they assume in advance the very thing they set out to prove",
      "accepting of their necessity and alert to the specific way in which they fail",
      "indifferent, since their wording rarely outlasts the century that coined it",
      "confident that a well-chosen term will escape the pressure to expand its scope"
    
    ],
    answer: 1,
    explanation:
      "Key Concept: The fourth paragraph concedes that 'the alternative is not available', and the fifth names the failure precisely: a term that gathers is rewarded for gathering.\\nStep-by-Step Solution: Necessity plus a named structural weakness is acceptance joined to alertness. Neither the concession nor the criticism is withdrawn for the sake of the other.\\nExam Trap: 'accepting of their necessity and alert' takes the criticism as the verdict, which the sentence about the alternative forecloses. The fourth misreads the argument: pressure toward inclusion is described as a property of useful terms, not a curable defect.",
    evidence: "the alternative is not available",
    passage: PASSAGE_K
  };

  BANK["rca1-a2"] = {
    id: "rca1-a2",
    topic: "Reading Comprehension — Inference",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The statement that the term 'assumes in advance what the comparison is meant to establish' implies that the author regards its later investigation as",
    options: [
      "worthless, because the assumption on which it rests is never tested anywhere in the paper",
      "necessarily circular, and therefore an exercise that cannot count as scientific at all",
      "considerably more reliable than an investigation that had begun without any name at all",
      "legitimate as research, but not a test of the grouping the term had already performed"
    
    ],
    answer: 3,
    explanation:
      "Key Concept: The following paragraph forecloses the objection — 'the alternative is not available. You cannot investigate a resemblance you have no way of naming.'\n" +
      "Step-by-Step Solution: The term's grouping is an assumption, and the investigation proceeds inside it. That is permitted and unavoidable; what it cannot do is confirm the grouping, because the grouping is the frame the work is done in.\n" +
      "Exam Trap: 'necessarily circular, and therefore unscientific' is the natural but excessive reading. The passage calls the assumption a condition of work, not a defect that makes the work unscientific. 'worthless, because the assumption is never' is refuted by the same sentence about the alternative.",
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
      "a term that gathers scattered practices is under pressure to gather still more of them",
      "the vocabulary of the soul was replaced because it was found to be imprecise",
      "the particular formulation that catches on is often the least important part of the idea",
      "a concept stretched to cover everything may dominate an era and explain nothing at all"
    
    ],
    answer: 1,
    explanation:
      "Key Concept: The opening says the moral vocabulary carried obligations — it located a person in a scheme of character — and that what changed was what could be said. Clarity was never the charge.\n" +
      "Step-by-Step Solution: 'the vocabulary of the soul was', 'the particular formulation that catches on' and 'a concept stretched to cover everything' are all stated: the pressure toward inclusion, the claim that the gathering matters more than the phrasing, and the case of the concept that expanded until it lost its purchase.\n" +
      "Exam Trap: 'a concept stretched to cover everything' is the tidy story a reader supplies. The passage describes a change in what could be said, not a correction of an error, and it is careful about that distinction.",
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
      "The practices brought together under the term had already exchanged methods with one another.",
      "Several of the terms that were coined in this period are no longer used by anybody at all.",
      "Nineteenth-century physicians disagreed sharply about how to classify mental illness.",
      "Some of the practices involved were regarded as thoroughly disreputable by their contemporaries then."
    
    ],
    answer: 0,
    explanation:
      "Key Concept: The account's causal claim is that the vocabulary created the reason to notice one another. An existing exchange of methods would be a reason already operating.\n" +
      "Step-by-Step Solution: If those practices were sharing techniques before the term existed, then the gathering was already under way and the word recorded rather than caused it, which is precisely the sequence the passage denies.\n" +
      "Exam Trap: 'Several of the terms that were coined' is survivorship noise; terms that fell out of use say nothing about how terms work. 'Nineteenth-century physicians disagreed sharply' is disagreement within a field, which the passage's account can absorb.",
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
      "material authenticity is the correct standard and the second view is merely a rationalisation of convenience",
      "museums should refuse to lend out objects that are likely to be reproduced in any form by others",
      "restoration is always a mistake, because material once removed from the whole cannot be returned"
    
    ],
    answer: 0,
    explanation:
      "Key Concept: The passage sets out two views, insists that 'each can be right', and locates the disagreement: 'What divides them is which loss counts.'\n" +
      "Step-by-Step Solution: Both descriptions fit the cathedral; neither is shown to be a mistake; the practical conflict arises because the two produce incompatible obligations, which is what the closing recommendation addresses.\n" +
      "Exam Trap: 'material authenticity is the correct standard' is the first view presented as though it were the verdict. The last converts one view's premise into the author's conclusion, which the closing paragraph declines to draw.",
    evidence: "What divides them is which loss counts",
    passage: PASSAGE_L
  };

  BANK["rca1-b5"] = {
    id: "rca1-b5",
    topic: "Reading Comprehension \u2014 Why Mention",
    qtype: "mcq",
    difficulty: "IPMAT Indore \u00b7 exam standard",
    prompt: "The author mentions the cathedral workshop that constantly produces copies of damaged figures in order to",
    options: [
      "show that the practice view is confined to East Asia and has no Western instances",
      "argue that soft stone should not be used for buildings of any importance at all",
      "present a Western case that the material view finds genuinely uncomfortable",
      "prove that restoration is more advanced in Europe than it is in Japan"
    
    ],
    answer: 2,
    explanation:
      "Key Concept: The cathedral is introduced as the first view's own clear case and then described in terms the second view fits: 'under the second view, in excellent health'.\\nStep-by-Step Solution: The example's work is to unsettle the assumption that one tradition owns one view. A European cathedral under continuous replacement is the practice view operating in the part of the world most attached to the material one.\\nExam Trap: 'show that the practice view is' is exactly what the example refutes. The fourth is irrelevant: the passage is not comparing standards of craft but accounts of what a thing is.",
    evidence: "under the second view, in excellent health",
    passage: PASSAGE_L
  };

  BANK["rca1-b6"] = {
    id: "rca1-b6",
    topic: "Reading Comprehension \u2014 Inference",
    qtype: "mcq",
    difficulty: "IPMAT Indore \u00b7 exam standard",
    prompt: "The observation that a continuous practice 'can still destroy its own subject' implies that the author thinks",
    options: [
      "the practice view collapses into the material one whenever it is placed under pressure",
      "continuity of activity is not by itself a guarantee that anything is being preserved",
      "recording what was actually there matters more than maintaining the craft itself",
      "the material view is correct wherever an institution keeps any records at all"
    
    ],
    answer: 1,
    explanation:
      "Key Concept: The distinction drawn is that the loss is real and not a material one: rebuild without recording, and the institution keeps the ritual while losing the knowledge of what it was for.\\nStep-by-Step Solution: If a genuinely continuous practice can still lose its subject, then continuity is a condition of preservation rather than a substitute for it.\\nExam Trap: 'the practice view collapses into the' goes further than the passage, which keeps the two views distinct and recommends disclosure rather than a winner. The third reverses the passage's priorities: recording is named as what prevents a specific loss, not as the more important activity.",
    evidence: "can still destroy its own subject",
    passage: PASSAGE_L
  };

  BANK["rca1-b2"] = {
    id: "rca1-b2",
    topic: "Reading Comprehension — Inference",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The shrine is described as continuous for a returning visitor in order to",
    options: [
      "show that the timber used in the periodic rebuilding is of an unusually high quality and grade",
      "suggest that the second view depends entirely on the returning visitor remaining ignorant",
      "argue that ordinary visitors are quite unable to detect the replacements made between visits",
      "indicate that the continuity is carried by an institution rather than by the material"
    
    ],
    answer: 3,
    explanation:
      "Key Concept: The paragraph refuses the idea that the visitor is deceived: 'the continuity is not a fiction of the visitor's memory; it is carried by the institution that rebuilds'.\n" +
      "Step-by-Step Solution: The institution, the trained craftsmen and the ritual are what make the rebuilding maintenance rather than replacement. The visitor's experience is evidence of that structure, not the source of it.\n" +
      "Exam Trap: The options about visitors being unable to detect replacements, and about the view depending on their ignorance, both make the second view rest on a deception, which the sentence 'Nothing is being pretended' rules out explicitly.",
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
      "A reproduction offered in good faith can nevertheless be received as a refusal by a devotee.",
      "Under the material view, every restoration is irreversible even when it is skilfully done.",
      "Under the practice view, a shrine rebuilt on a fixed cycle has not ceased to be itself.",
      "The two views disagree about how carefully and faithfully a reproduction has been made."
    
    ],
    answer: 3,
    explanation:
      "Key Concept: The passage is explicit that quality is not the issue: 'the disagreement is not about the quality of the reproduction. It is about what was promised.'\n" +
      "Step-by-Step Solution: Irreversibility even when skilfully done, a reproduction received as a refusal, and a rebuilt shrine that has not ceased to be itself are all stated almost verbatim.\n" +
      "Exam Trap: That the two views disagree about how carefully a reproduction has been made is the intuitive explanation an outsider reaches for. If quality were the issue, a better copy would settle the dispute, and the passage's whole point is that nothing about the copy can.",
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
      "neutral between them, while insisting that the choice between them be made explicit",
      "supportive of the practice view and correspondingly dismissive of the material one",
      "convinced that the dispute is merely verbal and could be dissolved by a good definition",
      "resigned to the impossibility of any institution ever stating its position publicly"
    
    ],
    answer: 0,
    explanation:
      "Key Concept: The passage says of the two descriptions that 'both fit the facts', and reserves its recommendation for disclosure: an institution 'should state which account of authenticity it is operating'.\n" +
      "Step-by-Step Solution: A preference for one view would make the recommendation redundant — if one account were correct, there would be nothing to state. The demand that the choice be visible is what neutrality plus a practical requirement looks like.\n" +
      "Exam Trap: 'convinced that the dispute is verbal' is the tempting deflationary reading, but the passage says the views 'produce incompatible obligations', which is a disagreement with teeth. 'neutral between them, while insisting the' is contradicted by 'each can be right'.",
    evidence: "should state which account of authenticity it is operating",
    passage: PASSAGE_L
  };

  /* ---------------- Passage M ---------------- */
  BANK["rca2-a1"] = {
    id: "rca2-a1",
    topic: "Reading Comprehension — Purpose",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The passage is primarily intended to",
    options: [
      "catalogue the species of cephalopod that are able to change the colour of their skin at will and at speed",
      "explain how a soft-bodied animal controls its appearance in a distributed rather than a centralised way",
      "argue that cephalopods are considerably more intelligent than the mammals that prey upon them",
      "describe in detail the chemistry of the pigments that are found in cephalopod skin"
    
    ],
    answer: 1,
    explanation:
      "Key Concept: The opening sets the requirement — an animal that must change appearance has to know what it looks like — and the third paragraph delivers the answer: most of the neurons are not in the head.\n" +
      "Step-by-Step Solution: Separation of mechanism from effect, then the distributed control, then the warning that comparisons with vertebrates mislead. The through-line is where the control sits.\n" +
      "Exam Trap: 'argue that cephalopods are more intelligent' is refuted in the fourth paragraph, which says a cephalopod is 'not a clever animal in the way a mammal is clever'. 'describe the chemistry of the pigments' stops at the second paragraph's detail.",
    evidence: "most of the cleverness is not in one place",
    passage: PASSAGE_M
  };

  BANK["rca2-a5"] = {
    id: "rca2-a5",
    topic: "Reading Comprehension \u2014 Why Mention",
    qtype: "mcq",
    difficulty: "IPMAT Indore \u00b7 exam standard",
    prompt: "The author mentions armour, speed and poison in order to",
    options: [
      "argue that the cephalopods chose the least effective of all the available strategies",
      "establish the set of familiar solutions against which a fourth route becomes visible",
      "explain why soft-bodied animals are more numerous than armoured ones in the sea",
      "show that most lineages solve the problem of predation simply by being fast"
    
    ],
    answer: 1,
    explanation:
      "Key Concept: The sentence runs 'the usual solutions to that problem are armour, speed or poison. The cephalopods took a fourth route.'\\nStep-by-Step Solution: The three are listed to make the fourth legible as a departure. Without the familiar alternatives, being difficult to see would not register as a strategy at all.\\nExam Trap: 'argue that the cephalopods chose the' reads a judgement into a list the passage offers neutrally, and the passage never says the fourth route is worse. The fourth attributes a frequency claim to a sentence that gives no frequencies.",
    evidence: "The cephalopods took a fourth route",
    passage: PASSAGE_M
  };

  BANK["rca2-a6"] = {
    id: "rca2-a6",
    topic: "Reading Comprehension \u2014 Inference",
    qtype: "mcq",
    difficulty: "IPMAT Indore \u00b7 exam standard",
    prompt: "The statement that 'the honest position is that the field is describing a system it cannot yet model' implies that the author regards the tidier accounts of the animal as",
    options: [
      "better supported than the observational record so far suggests to the author",
      "likely to be confirmed once the relevant experiments can actually be run",
      "resting on a preference for centred explanations rather than on any evidence",
      "a reasonable summary of what the anatomy already establishes beyond doubt"
    
    ],
    answer: 2,
    explanation:
      "Key Concept: The final sentence names what the limitation cuts against: 'the tidiest of all: that complexity of behaviour must mean a centre somewhere that is doing the thinking'.\\nStep-by-Step Solution: If the evidence is observational and no mechanism can yet be isolated, then the accounts that resolve the picture neatly are doing so by assumption. The assumption named is that complexity requires a centre.\\nExam Trap: 'a reasonable summary of what the anatomy' concedes exactly what the passage denies, since anatomy is part of the evidence the author calls insufficient. The third is optimistic in a direction the passage does not take.",
    evidence: "that complexity of behaviour must mean a centre somewhere",
    passage: PASSAGE_M
  };

  BANK["rca2-a2"] = {
    id: "rca2-a2",
    topic: "Reading Comprehension — Inference",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The observation that 'none of these layers understands the others' implies that",
    options: [
      "a coherent result does not require a single place in which that result is intended",
      "the animal's appearance is largely uncoordinated and frequently wrong in practice",
      "the layers are vestigial remnants of an earlier mechanism that no longer functions",
      "the brain plays no part at all in the colour change the animal produces"
    
    ],
    answer: 0,
    explanation:
      "Key Concept: The sentence supports the paragraph's larger point about distributed control: 'Each responds to a signal.'\n" +
      "Step-by-Step Solution: Separate local responders can produce a unified effect if something coordinates the signals, and the point is that the coordination need not be a single deciding place. That is the same claim the third paragraph develops for the arms.\n" +
      "Exam Trap: 'the brain plays no part at all' overstates it — the brain contributes signals; the claim is about where control is concentrated, not whether the brain exists. 'a coherent result does not require' mistakes distributed for uncoordinated.",
    evidence: "Each responds to a signal",
    passage: PASSAGE_M
  };

  BANK["rca2-a3"] = {
    id: "rca2-a3",
    topic: "Reading Comprehension — EXCEPT",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "All of the following are stated in the passage EXCEPT that",
    options: [
      "the reflective layer produces colours that shift with the angle at which they are viewed",
      "a large fraction of the animal's neurons lie outside the head, in the arms and skin",
      "an arm can solve a problem of reaching without consulting any central authority in the brain",
      "the skin can only begin a pattern after the brain has decided on the pattern as a whole"
    
    ],
    answer: 3,
    explanation:
      "Key Concept: The passage says the opposite: 'The skin can begin a pattern locally before the brain has decided on a whole.'\n" +
      "Step-by-Step Solution: 'a large fraction of the animal's', 'an arm can solve a problem' and 'the skin can only begin a' are all stated directly — iridescence, distributed neurons, and the arm that reaches on its own.\n" +
      "Exam Trap: 'the skin can only begin a' is the reading a vertebrate-centred picture of the animal supplies. It reverses the sequence, and the reversal is exactly the point the paragraph exists to make.",
    evidence: "The skin can begin a pattern locally before the brain has decided on a whole",
    passage: PASSAGE_M
  };

  BANK["rca2-a4"] = {
    id: "rca2-a4",
    topic: "Reading Comprehension — Weaken",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which of the following would most weaken the passage's central claim?",
    options: [
      "Every coordinated pattern change is preceded by a signal from a single brain region.",
      "Some cephalopod species produce only two or three distinct patterns in total.",
      "The reflective layers respond directly to light rather than to nervous signals.",
      "Cephalopods are preyed upon by a wider range of predators than was previously thought."
    
    ],
    answer: 0,
    explanation:
      "Key Concept: The central claim is distributed control — the body partly deciding for itself, with the brain mediating. A single region specifying the whole pattern is centralised control.\n" +
      "Step-by-Step Solution: If the complete pattern is specified centrally before it is executed, then the local responders are effectors rather than deciders, and the arm and skin autonomy the passage describes is not doing the work attributed to it.\n" +
      "Exam Trap: 'The reflective layers respond directly to light' concerns one layer's input and is consistent with the passage, which already describes that layer as responding to light. The second is a range restriction that leaves the mechanism intact.",
    evidence: "it is a body that is partly deciding for itself",
    passage: PASSAGE_M
  };

  /* ---------------- Passage N ---------------- */
  BANK["rca2-b1"] = {
    id: "rca2-b1",
    topic: "Reading Comprehension — Purpose",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The passage is mainly an argument about",
    options: [
      "why a loss of capability is invisible to the people who decide to adopt a tool",
      "the laziness of the workers who come to rely on automated assistance at work",
      "the superiority of rudimentary tools over sophisticated ones in most trades",
      "the ethics of replacing skilled workers with software in a range of professional settings"
    
    ],
    answer: 0,
    explanation:
      "Key Concept: The passage's second paragraph opens by denying the obvious explanation — 'The mechanism is not that people become lazy' — and the third locates the cause in how costs and benefits are distributed.\n" +
      "Step-by-Step Solution: Benefit is immediate, individual and measurable; cost is deferred, distributed and unmeasured. The argument is about that asymmetry and its consequences for who notices what.\n" +
      "Exam Trap: 'why a loss of capability is' is the account the passage explicitly refuses. 'the superiority of rudimentary tools over' is too strong: the passage concedes that much assistance is 'of this kind' where nothing is lost.",
    evidence: "The distribution of costs and benefits across time is doing all the work",
    passage: PASSAGE_N
  };

  BANK["rca2-b5"] = {
    id: "rca2-b5",
    topic: "Reading Comprehension \u2014 Tone",
    qtype: "mcq",
    difficulty: "IPMAT Indore \u00b7 exam standard",
    prompt: "The author's attitude towards the people who build assistive tools is best described as",
    options: [
      "accusatory, since they profit from a loss that they impose on other people",
      "understanding, since they are rewarded for what they are able to measure",
      "admiring, since their tools remove a difficulty that nobody needed to face",
      "detached, since the passage is a description without any recommendation"
    
    ],
    answer: 1,
    explanation:
      "Key Concept: The paragraph ends on the point explicitly: 'No party in this arrangement is behaving badly. The distribution of costs and benefits across time is doing all the work.'\\nStep-by-Step Solution: The builders are described as rewarded for removing difficulty they can see. That is an explanation of conduct, not a charge, and the explanation is what the passage wants the reader to hold.\\nExam Trap: 'accusatory, since they profit from a' is the moralising reading the passage refuses in terms. The fourth overlooks the closing recommendation about who should make the judgement.",
    evidence: "No party in this arrangement is behaving badly",
    passage: PASSAGE_N
  };

  BANK["rca2-b6"] = {
    id: "rca2-b6",
    topic: "Reading Comprehension \u2014 Weaken",
    qtype: "mcq",
    difficulty: "IPMAT Indore \u00b7 exam standard",
    prompt: "Which of the following, if true, would most weaken the passage's main claim?",
    options: [
      "Assistive tools are usually adopted without any evaluation of their effect on skill.",
      "Some assistive tools are withdrawn after a few years because they prove unreliable.",
      "Professionals whose tools arrived decades ago show no measurable loss of capability.",
      "Trainees generally prefer the tools that let them work faster than their colleagues."
    
    ],
    answer: 2,
    explanation:
      "Key Concept: The claim is that absorbing the difficulty removes the occasion for learning it, and that the loss surfaces late as a shortage of experienced people.\\nStep-by-Step Solution: A cohort that had the tool for decades and lost nothing is the direct test that prediction has to survive. If the capability survived, the mechanism the passage describes was not operating.\\nExam Trap: 'Assistive tools are usually adopted without' supports the passage by removing the very evaluation that would catch the loss. The fourth is a preference, which the passage's account already assumes and explains.",
    evidence: "the loss is discovered late and always from the wrong end",
    passage: PASSAGE_N
  };

  BANK["rca2-b2"] = {
    id: "rca2-b2",
    topic: "Reading Comprehension — Inference",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The claim that a system which prevents errors prevents them from teaching anything implies that",
    options: [
      "errors are the only source of learning available in any professional setting at all",
      "assisted workers make fewer mistakes but learn exactly the same amount as others",
      "difficulty encountered under supervision is where professional judgement is formed",
      "supervised practice is less valuable to a learner than unsupervised practice is"
    
    ],
    answer: 2,
    explanation:
      "Key Concept: The preceding sentence names the moments that matter — 'the ambiguity that had to be resolved, the case that did not fit the pattern, the small failure that taught what the limits were'.\n" +
      "Step-by-Step Solution: Those moments are precisely what assistance absorbs, so the capability built from meeting them goes unbuilt, and the learner meets the difficult case later without supervision — 'the worst of both arrangements'.\n" +
      "Exam Trap: 'assisted workers make fewer mistakes but' restates the position the passage argues against. The last inverts it: the complaint is that unsupervised difficulty arrives too late, not that supervision is worth less.",
    evidence: "the worst of both arrangements",
    passage: PASSAGE_N
  };

  BANK["rca2-b3"] = {
    id: "rca2-b3",
    topic: "Reading Comprehension — EXCEPT",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which of the following is NOT claimed by the author?",
    options: [
      "Those who build assistance are rewarded for the difficulty that it removes.",
      "A future shortage of skilled people will tend to be blamed on those people.",
      "Some assistive tools remove difficulty that nobody needed to learn from.",
      "Refusing assistance is a workable policy for a professional body to adopt."
    
    ],
    answer: 3,
    explanation:
      "Key Concept: The fourth paragraph says the reverse — 'Refusing assistance is not a policy' — and the passage spends its concession establishing that the alternative to adoption is not available.\n" +
      "Step-by-Step Solution: 'A future shortage of skilled people', 'Some assistive tools remove difficulty that' and 'Refusing assistance is a workable policy' are all stated: the builders' reward, the misattribution of the shortage, and the class of tools that are genuinely all gain.\n" +
      "Exam Trap: 'Refusing assistance is a workable policy' sounds like the conclusion a prescriptive reader wants. The author explicitly closes that route, which is why the recommendation moves to whoever is responsible for the capability.",
    evidence: "Refusing assistance is not a policy",
    passage: PASSAGE_N
  };

  BANK["rca2-b4"] = {
    id: "rca2-b4",
    topic: "Reading Comprehension — Inference",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The distinction between difficulty that is 'doing work' and difficulty that is 'merely in the way' implies that",
    options: [
      "all difficulty should be preserved until its purpose has been firmly established",
      "the user of a tool is well placed to decide which kind of difficulty a task involves",
      "the same task is never both kinds of difficulty at the same time in practice",
      "whoever is responsible for a capability must make the judgement, not the tool's user"
    
    ],
    answer: 3,
    explanation:
      "Key Concept: The final paragraph follows the distinction with its consequence: the distinction 'cannot be made by the person choosing to adopt the tool, because they experience only the second kind'.\n" +
      "Step-by-Step Solution: The judgement requires a standpoint that sees the capability over time rather than the task in hand, and the passage notes that this responsibility is 'usually nobody's' — which is why the loss surfaces late.\n" +
      "Exam Trap: 'the user of a tool is' is exactly what the passage denies. 'all difficulty should be preserved until' overstates the conclusion into a blanket presumption, which the concession about genuinely all-gain tools forbids.",
    evidence: "they experience only the second kind",
    passage: PASSAGE_N
  };

  BANK["rca3-a1"] = {
    id: "rca3-a1",
    topic: "Reading Comprehension — Purpose",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The passage is chiefly concerned with",
    options: [
      "the history of how surveyors came to draw territorial boundaries as straight lines",
      "how the physical world supplies the language of territorial claims without settling them",
      "why maritime boundaries are more difficult to enforce than boundaries drawn on land",
      "the role of treaties in converting disputed terrain into agreed international law in practice"
    ],
    answer: 1,
    explanation:
      "Key Concept: The argument is about what geography can and cannot do in an argument. The final paragraph is explicit: the physical world 'narrows the range of arguments available without ever selecting one'." + "\n" +
      "Step-by-Step Solution: The map paragraph establishes that a boundary is a drawn argument; the sea paragraph shows the same logic where the thing divided cannot be divided; the oddity paragraph names the move, that selection is complete before the dispute begins. The closing paragraph states the thesis in the form of a limit." + "\n" +
      "Exam Trap: That surveyors draw straight lines, and that maritime boundaries are hard to enforce, are both in the passage as material rather than as subject. The treaty option describes what the passage says treaties look like, not what it is arguing.",
    evidence: "narrows the range of arguments available without ever selecting one",
    passage: PASSAGE_O
  };

  BANK["rca3-a2"] = {
    id: "rca3-a2",
    topic: "Reading Comprehension — Inference",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "It can be inferred that the author regards the choice of a mountain range as the basis for a claim as",
    options: [
      "a decision already taken before the argument it appears to support",
      "a discovery about the terrain that obliges other states to accept it",
      "an arbitrary act with no relation to the ground it is drawn across",
      "the strongest of the available claims, since mountains do not move"
    ],
    answer: 0,
    explanation:
      "Key Concept: The passage separates the selection from the argument that follows it: 'The selection is the politics, and it is complete before the argument begins.'" + "\n" +
      "Step-by-Step Solution: A state chooses which range to invoke from among several that could have served. Once chosen, the range is real and constrains what can be claimed. But the choice is prior, and the subsequent argument is about a feature that has 'already been made to mean something'." + "\n" +
      "Exam Trap: 'Arbitrary' is the conclusion the author twice refuses, and the closing paragraph is written to prevent exactly that reading. That mountains do not move is true in the passage and supports the opposite point, that geography constrains rather than selects.",
    evidence: "The selection is the politics, and it is complete before the argument begins",
    passage: PASSAGE_O
  };

  BANK["rca3-a3"] = {
    id: "rca3-a3",
    topic: "Reading Comprehension — EXCEPT",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "All of the following are claimed by the author EXCEPT that",
    options: [
      "a river boundary requires a prior decision about which channel counts as the river",
      "the division of fishing rights is a legal operation rather than a division of fish",
      "a boundary drawn in defiance of the terrain will be redrawn after conflict",
      "the physical world selects among the justifications that a state may offer"
    ],
    answer: 3,
    explanation:
      "Key Concept: The passage's limit is stated in the negative: geography narrows the range of arguments 'without ever selecting one'. Selection belongs to the political act, never to the terrain." + "\n" +
      "Step-by-Step Solution: That a river boundary depends on which channel counts is given as an example of prior selection. That fishing rights divide a legal object is the sea paragraph's whole point. That a boundary ignoring the terrain will be fought over until redrawn is stated directly. The claim that the terrain selects among justifications is the position the passage is written against." + "\n" +
      "Exam Trap: The selected-justification claim is attractive because the passage insists geography is real, and a careless reader converts that into geography doing the choosing. The passage is careful in the other direction: real, constraining, and silent on which claim to make.",
    evidence: "narrows the range of arguments available without ever selecting one",
    passage: PASSAGE_O
  };

  BANK["rca3-a4"] = {
    id: "rca3-a4",
    topic: "Reading Comprehension — Weaken",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which of the following, if true, would most weaken the author's account?",
    options: [
      "Some maritime boundaries are drawn to follow the edge of the continental shelf.",
      "Negotiators sometimes reject a mountain range that would have favoured their claim.",
      "Treaties frequently describe boundaries in language borrowed from physical geography.",
      "Maps produced by the same surveying office differ in how they mark a river mouth."
    ],
    answer: 1,
    explanation:
      "Key Concept: The account holds that selection is a political act completed before the argument, and that the geography supplies vocabulary rather than choice. Evidence of selection being constrained by something other than politics would undercut it." + "\n" +
      "Step-by-Step Solution: If a state sometimes declines a range that would help it, then the choice of justification is not simply the pursuit of advantage dressed as description. Something else is doing the selecting, and the step the argument treats as purely political is not." + "\n" +
      "Exam Trap: That boundaries follow the continental shelf, and that treaties borrow geographic language, are instances the passage already expects and can absorb. That two maps differ is a fact about maps, not about who chose what.",
    evidence: "The selection is the politics, and it is complete before the argument begins",
    passage: PASSAGE_O
  };

  BANK["rca3-a5"] = {
    id: "rca3-a5",
    topic: "Reading Comprehension — Why Mention",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author describes fish crossing a median line in order to",
    options: [
      "establish that maritime law is less developed than the law governing land",
      "argue that fishing rights should be held in common rather than divided",
      "show that the object being divided at sea cannot be divided in fact",
      "explain why coastal states prefer lines drawn close to their own shore"
    ],
    answer: 2,
    explanation:
      "Key Concept: The example is the paragraph's demonstration that the thing divided is not the thing described. The right to catch is divided; the fish are not." + "\n" +
      "Step-by-Step Solution: A median line between two coasts determines who may take fish that move across it. The convention works because what is divided is a legal object rather than a biological one. That is what makes the boundary clean where the fish cannot be." + "\n" +
      "Exam Trap: The example supports no claim about the wisdom of common ownership, and the passage never recommends anything. That maritime law is less developed is not said; if anything the passage treats the maritime solution as the more revealing case.",
    evidence: "the right to catch them is",
    passage: PASSAGE_O
  };

  BANK["rca3-a6"] = {
    id: "rca3-a6",
    topic: "Reading Comprehension — Tone",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author's attitude towards the physical geography invoked in territorial disputes is best described as",
    options: [
      "dismissive, since the features cited are chosen to fit a claim already made",
      "indifferent, because the argument concerns documents rather than land",
      "confident that a boundary following the terrain will prove the most durable",
      "respectful of its constraints while denying that it can settle a dispute"
    ],
    answer: 3,
    explanation:
      "Key Concept: The fourth paragraph concedes the reality of the terrain in order to limit its role: it constrains what can plausibly be claimed and does not choose among the claims." + "\n" +
      "Step-by-Step Solution: Mountains do not move and rivers silt, and a boundary that ignored such facts would not last. That is a real constraint, granted without qualification. What is denied is that the constraint is a decision, which is why the attitude is neither dismissal nor confidence." + "\n" +
      "Exam Trap: 'Dismissive' turns the passage's careful limit into a rejection, which the fourth paragraph exists to prevent. 'Confident' converts a constraint into a criterion, which is precisely the inference the author refuses.",
    evidence: "Mountains do not move, rivers do silt, coastlines do erode",
    passage: PASSAGE_O
  };

  BANK["rca3-b1"] = {
    id: "rca3-b1",
    topic: "Reading Comprehension — Purpose",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The passage is mainly an argument about",
    options: [
      "why shortening the production interval has increased the volume of clothing made",
      "the moral failure of consumers who discard their garments before they are worn out",
      "the technical difficulty of forecasting demand for seasonal clothing ranges",
      "the comparative environmental cost of natural fibres measured against synthetic ones"
    ],
    answer: 0,
    explanation:
      "Key Concept: The essay is about a mechanism, not a vice. Its claim is that speed of replacement, and the cheap failure it allows, is what raises total output." + "\n" +
      "Step-by-Step Solution: The first paragraph sets the forecasting problem; the second relocates the harm from disposal to manufacture; the third states the mechanism, that cheaper failure means more attempts; the last two show why responsiveness cannot correct it." + "\n" +
      "Exam Trap: Consumer behaviour is named and then set aside as 'the least interesting part of the problem'. Forecasting difficulty is the setting rather than the argument, and fibre types are never mentioned.",
    evidence: "The efficient response to uncertainty is to fail cheaply and often",
    passage: PASSAGE_P
  };

  BANK["rca3-b2"] = {
    id: "rca3-b2",
    topic: "Reading Comprehension — Inference",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The claim that a discarded garment's resources were spent at the moment of manufacture implies that",
    options: [
      "the environmental cost of clothing is fixed before any garment is worn",
      "longer use of a garment offsets the cost of producing it entirely",
      "disposal is the stage of the lifecycle that policy should address first",
      "the number of garments owned matters more than the number produced"
    ],
    answer: 0,
    explanation:
      "Key Concept: The second paragraph moves the cost backwards in time: the resources are embodied at manufacture, and disposal is where the consequence becomes visible rather than where it is incurred." + "\n" +
      "Step-by-Step Solution: If the spending happens at manufacture, then the harm attaches to the making of a thing rather than to its discarding. That is why the passage turns immediately to the rate of replacement rather than to the length of use." + "\n" +
      "Exam Trap: That longer use offsets the cost is a reasonable inference the passage does not make, and cannot, since it has just relocated the cost away from the period of use. That disposal should be the policy target is the view the paragraph is written to displace.",
    evidence: "the resources embodied in it were spent at the moment of manufacture",
    passage: PASSAGE_P
  };

  BANK["rca3-b3"] = {
    id: "rca3-b3",
    topic: "Reading Comprehension — EXCEPT",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which of the following is NOT claimed by the author?",
    options: [
      "a design that fails can be abandoned cheaply once the interval is short",
      "the system learns what customers want only from goods already produced",
      "increased responsiveness has reduced the total quantity of material produced",
      "the industry's description of itself as agile is accurate in a limited sense"
    ],
    answer: 2,
    explanation:
      "Key Concept: The essay's central claim is that responsiveness increases volume, because learning is conducted on inventory. A reduction in total output would contradict the mechanism." + "\n" +
      "Step-by-Step Solution: That failing cheaply increases attempts is the third paragraph. That the system learns only from sales of existing goods is the fourth. That 'agile' is accurate as a description of a reflex is the closing paragraph's own concession. The claim that output has fallen is the opposite of what the passage argues." + "\n" +
      "Exam Trap: The concession that the industry's language is accurate makes a reader expect a balanced verdict, and the balanced verdict would be that speed has helped. The passage grants the accuracy of the word and denies the benefit.",
    evidence: "the learning is conducted on inventory",
    passage: PASSAGE_P
  };

  BANK["rca3-b4"] = {
    id: "rca3-b4",
    topic: "Reading Comprehension — Weaken",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which of the following, if true, would most weaken the passage's explanation?",
    options: [
      "Buyers for large retailers rely on forecasts rather than on current sales.",
      "Some retailers destroy unsold stock rather than discounting it at season's end.",
      "Garments made under short lead times are worn more often than others.",
      "Retailers using short lead times produce less unsold stock than others do."
    ],
    answer: 3,
    explanation:
      "Key Concept: The explanation is that speed increases output because cheap failure permits more attempts. If the short-interval system produced less unsold stock, the proposed link between speed and volume would be broken at its first step." + "\n" +
      "Step-by-Step Solution: The argument does not claim that speed is inefficient in itself; it claims that speed raises the number of attempts and therefore the volume. A system that fails cheaply but produces less surplus is evidence that the mechanism does not run as described." + "\n" +
      "Exam Trap: That buyers still rely on forecasts concerns the decision to produce, not the consequence of producing quickly. That unsold stock is destroyed rather than discounted is a fact about disposal which the passage has already argued is not where the cost arises.",
    evidence: "this lowers the cost of being wrong, which increases the number of attempts",
    passage: PASSAGE_P
  };

  BANK["rca3-b5"] = {
    id: "rca3-b5",
    topic: "Reading Comprehension — Why Mention",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author concedes that fast production is a form of responsiveness in order to",
    options: [
      "show that the industry's defenders have understood the system correctly",
      "answer the strongest objection before showing why it does not succeed",
      "argue that responsiveness is the most important virtue a system can have",
      "suggest that the environmental case against clothing has been exaggerated"
    ],
    answer: 1,
    explanation:
      "Key Concept: The concession is introduced as 'worth stating fairly, because it is not foolish', and it is granted only far enough to be turned." + "\n" +
      "Step-by-Step Solution: The defence is that producing exactly what is wanted wastes less. The author grants it would be persuasive if the observation arrived before production, and then shows that it arrives as a sale, which can only occur on goods that exist." + "\n" +
      "Exam Trap: That the defenders have understood the system correctly is what the concession momentarily allows and the next sentence withdraws. The passage never endorses responsiveness as a virtue, and it does not soften the environmental case.",
    evidence: "This would be persuasive if the observation arrived before the production",
    passage: PASSAGE_P
  };

  BANK["rca3-b6"] = {
    id: "rca3-b6",
    topic: "Reading Comprehension — Tone",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The comparison of the industry to a reflex implies that the author regards its responsiveness as",
    options: [
      "a deliberate strategy that has been carefully calibrated to anticipate demand",
      "a necessary adaptation to a market that changes more quickly than production",
      "fast and automatic rather than chosen, and therefore unable to question itself",
      "a mechanism that would work well only if it were applied at a much smaller scale"
    ],
    answer: 2,
    explanation:
      "Key Concept: The closing simile is explicit — 'it is fast, it is involuntary, and it does not deliberate about what it is responding to'." + "\n" +
      "Step-by-Step Solution: A reflex is not a decision. Calling the system reflexive grants its speed and denies it agency, which is why the passage can say the mechanism is 'not able to ask' the question that would settle the matter." + "\n" +
      "Exam Trap: 'Deliberate' and 'carefully calibrated' reverse the simile's whole force. 'Necessary adaptation' sounds generous and is not what a reflex implies: a reflex need not be necessary, only automatic.",
    evidence: "it is fast, it is involuntary, and it does not deliberate",
    passage: PASSAGE_P
  };

  BANK["rca4-a1"] = {
    id: "rca4-a1",
    topic: "Reading Comprehension — Purpose",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The passage is chiefly concerned with",
    options: [
      "why a measure ceases to describe the thing it was chosen to stand for once it is used",
      "the reasons that large organisations are unable to inspect every case they administer",
      "the dishonest behaviour that publishing performance figures tends to encourage",
      "the relative merits of single measures against dashboards of several indicators"
    ],
    answer: 0,
    explanation:
      "Key Concept: The essay is about a structural drift, not a moral failing. Its claim is that visibility plus consequence produces optimisation, and that optimisation is 'the system working' rather than a deviation from it." + "\n" +
      "Step-by-Step Solution: The first paragraph sets out why proxies are unavoidable; the second locates the problem in visibility rather than dishonesty; the third shows the divergence is invisible from inside the measurement; the last two argue that no design fixes it and only institutional habit can." + "\n" +
      "Exam Trap: That organisations cannot inspect every case is the premise the proxy answers, not the subject. The dishonesty option is named and rejected in terms — 'both too harsh and too comforting'. The dashboard comparison is a proposal the passage examines and then limits.",
    evidence: "optimisation is not a deviation from the system. It is the system working",
    passage: PASSAGE_Q
  };

  BANK["rca4-a2"] = {
    id: "rca4-a2",
    topic: "Reading Comprehension — Inference",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The claim that the relationship between a number and its object 'is not itself measured' implies that",
    options: [
      "a measure can keep improving while its tie to what it stands for weakens",
      "the divergence would be detectable if a suitable indicator were ever added",
      "institutions would notice the drift if the numbers ever stopped improving",
      "the choice of proxy is the only point at which error enters the system"
    ],
    answer: 0,
    explanation:
      "Key Concept: The third paragraph separates the behaviour of the number from the behaviour of its meaning: the number rises genuinely, and the relationship to what it stands for is not being tracked at all." + "\n" +
      "Step-by-Step Solution: If the relationship is unmeasured, then improvement in the number carries no information about the relationship. The number can rise while the connection weakens, and nothing inside the measurement will register it." + "\n" +
      "Exam Trap: Adding an indicator is exactly the remedy the fourth paragraph considers and finds self-defeating, since a set of measures is itself a measure. That the drift would show up if numbers fell misreads the paragraph: it is precisely because the numbers keep improving that nothing is suspected.",
    evidence: "that relationship is not itself measured",
    passage: PASSAGE_Q
  };

  BANK["rca4-a3"] = {
    id: "rca4-a3",
    topic: "Reading Comprehension — EXCEPT",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "All of the following are claimed by the author EXCEPT that",
    options: [
      "a published measure becomes something that people organise their behaviour around",
      "the teacher who drills a test format is teaching something that genuinely exists",
      "the problem of gaming is largely confined to people who intend to deceive others",
      "an institution judged on several indicators will optimise the set as a whole"
    ],
    answer: 2,
    explanation:
      "Key Concept: The passage's argument depends on the problem being structural rather than intentional. It calls the cheating explanation 'too comforting' for exactly this reason." + "\n" +
      "Step-by-Step Solution: That published measures become targets is the second paragraph's opening. That the drilled format is real teaching is its concession. That a dashboard is optimised as a whole is the fourth paragraph's objection to multi-measure remedies. The claim that the problem belongs only to the dishonest is what the passage is written to deny." + "\n" +
      "Exam Trap: The passage is even-handed enough about dishonesty that a reader may think it agrees the problem is one of intent. It says the opposite in the same sentence that grants the dishonesty exists.",
    evidence: "It is too comforting because it suggests the problem is confined to the dishonest",
    passage: PASSAGE_Q
  };

  BANK["rca4-a4"] = {
    id: "rca4-a4",
    topic: "Reading Comprehension — Weaken",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which of the following, if true, would most weaken the author's position?",
    options: [
      "Some organisations publish their indicators only after a delay of several years.",
      "The cost of monitoring an institution rarely exceeds the value of what it does.",
      "Several countries have abandoned indicator-based regulation in the past decade.",
      "Where a proxy is explicitly treated as provisional, the gap stays small."
    ],
    answer: 3,
    explanation:
      "Key Concept: The author's closing claim is that only a culture which treats numbers as instruments retains any safeguard — a claim about institutional habit rather than design. Evidence that habit reliably holds the gap shut would strengthen rather than weaken. The weakening case is one where the structural drift fails to occur at all." + "\n" +
      "Step-by-Step Solution: The argument holds that any visible and consequential measure will be optimised and that divergence is invisible from inside. If treating a proxy as provisional reliably kept the number and its object together, then the structural claim would be wrong: the drift would be avoidable, and by a means the passage says cannot be specified." + "\n" +
      "Exam Trap: Delayed publication would remove the visibility that the argument treats as the cause, which at first reading looks like a fix. But the passage's mechanism is not about timing; a number acted on later is still acted on. Abandoning indicators is a change of policy, not evidence about the mechanism.",
    evidence: "An organisation that treats its numbers as descriptions of itself has already stopped being able to notice the gap",
    passage: PASSAGE_Q
  };

  BANK["rca4-a5"] = {
    id: "rca4-a5",
    topic: "Reading Comprehension — Why Mention",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author describes the surgeon who declines a risky case in order to",
    options: [
      "show that medical practice is more vulnerable to gaming than teaching is",
      "argue that risky cases should be assigned to surgeons by lot rather than by choice",
      "give an example of conduct that is defensible yet still distorts the measure",
      "demonstrate that professional judgement is superior to any numerical target"
    ],
    answer: 2,
    explanation:
      "Key Concept: The example is placed inside the concession that the cheating explanation is 'too harsh'. Nothing dishonest is happening, and the measure is being distorted anyway." + "\n" +
      "Step-by-Step Solution: Declining a risky case can be entirely defensible medicine. The case still leaves the denominator, and the published figure still improves. That is what makes the example do work the dishonesty framing cannot: it shows distortion without misconduct." + "\n" +
      "Exam Trap: The example supports no claim about allocation by lot, which the passage never raises. It is not offered as a contrast between judgement and numbers either; the surgeon's judgement is precisely what produces the distortion.",
    evidence: "the surgeon who declines a risky case is practising defensible medicine",
    passage: PASSAGE_Q
  };

  BANK["rca4-a6"] = {
    id: "rca4-a6",
    topic: "Reading Comprehension — Tone",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author's attitude towards the standard response of using several measures is best described as",
    options: [
      "sympathetic to its logic while showing that it repeats the problem",
      "confident that a well-designed dashboard can overcome the difficulty",
      "dismissive, on the ground that it has no effect whatever on behaviour",
      "indifferent, since the passage treats all remedies as matters of taste"
    ],
    answer: 0,
    explanation:
      "Key Concept: The remedy is introduced as 'worth taking seriously' and then limited: 'This works up to a point, and the point is reached quickly.'" + "\n" +
      "Step-by-Step Solution: The logic of cross-checking measures is granted, and the objection is structural rather than contemptuous. A set of measures is itself a measure, so the same optimisation applies one level up, and adding a seventh indicator merely moves the problem." + "\n" +
      "Exam Trap: 'Dismissive' ignores the explicit instruction to take the remedy seriously. 'Confident' reverses the finding, and 'indifferent' misses the argument that follows the concession.",
    evidence: "This works up to a point, and the point is reached quickly",
    passage: PASSAGE_Q
  };

  BANK["rca4-b1"] = {
    id: "rca4-b1",
    topic: "Reading Comprehension — Purpose",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The passage is mainly an argument about",
    options: [
      "the failure of institutions to keep adequate written records of their decisions",
      "why a complete record cannot carry the knowledge of what it left out",
      "the unreliability of historians who read institutional archives as evidence",
      "the advantages of rotating staff through posts rather than retaining them"
    ],
    answer: 1,
    explanation:
      "Key Concept: The essay distinguishes the record from the knowledge of its omissions, and identifies the loss of the second as the thing that matters. The closing sentence states the cost precisely." + "\n" +
      "Step-by-Step Solution: The record is selected by purpose; what is not recorded is remembered while the people are present; the record then acquires authority it did not earn. The remedy of recording more misunderstands the loss, because what mattered was the shared judgement of significance." + "\n" +
      "Exam Trap: That institutions keep inadequate records is the view the passage argues against, since the records it describes are accurate. Rotation is discussed as one of two choices rather than as the argument, and the point about historians is illustrative.",
    evidence: "It is the loss of the knowledge of what the information left out",
    passage: PASSAGE_R
  };

  BANK["rca4-b2"] = {
    id: "rca4-b2",
    topic: "Reading Comprehension — Inference",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "It can be inferred that a later reader who trusts a scrupulous document is",
    options: [
      "correct to do so, since scrupulous records contain no false statements",
      "justified, provided the document records the authority for the decision",
      "unusual, because most institutional documents are defensive and unreliable",
      "misled by completeness into assuming that nothing relevant was omitted"
    ],
    answer: 3,
    explanation:
      "Key Concept: The third paragraph names the mechanism: the most misleading documents are the scrupulous ones, because 'their completeness invites a confidence they cannot support'." + "\n" +
      "Step-by-Step Solution: A scrupulous document is accurate, so it contains nothing false. What it cannot do is announce what it left out. A later reader takes accuracy for completeness, and the error lies in that inference rather than in any statement the document makes." + "\n" +
      "Exam Trap: That the reader is correct because nothing false is stated is the inference the passage is written to block: accuracy and completeness are exactly what gets confused. That such readers are unusual reverses the passage, which says this is the ordinary fate of records.",
    evidence: "the most misleading documents are not the dishonest ones",
    passage: PASSAGE_R
  };

  BANK["rca4-b3"] = {
    id: "rca4-b3",
    topic: "Reading Comprehension — EXCEPT",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which of the following is NOT claimed by the author?",
    options: [
      "an objection can be minuted without conveying whether it was taken seriously",
      "a record is shaped by the purpose for which it was written",
      "writing down more detail would adequately replace what departing staff know",
      "a document can be accurate in every statement and still mislead its reader"
    ],
    answer: 2,
    explanation:
      "Key Concept: The fourth paragraph says the remedy of recording more 'misunderstands what was lost'. What mattered was knowing which parts of a conversation mattered, and that is not a content that can be written down." + "\n" +
      "Step-by-Step Solution: That purpose selects the facts is the opening. That an objection can be recorded without its seriousness is the passage's own example of the limit. That an accurate document can mislead is the third paragraph's central claim. The claim that more detail would adequately replace what staff know is the remedy the author rejects." + "\n" +
      "Exam Trap: The passage is generous to the recording-more remedy, calling it 'not useless', which invites the reader to treat it as endorsed. The concession is followed immediately by the reason it fails.",
    evidence: "This is not useless, but it misunderstands what was lost",
    passage: PASSAGE_R
  };

  BANK["rca4-b4"] = {
    id: "rca4-b4",
    topic: "Reading Comprehension — Weaken",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which of the following, if true, would most weaken the passage's argument?",
    options: [
      "Most institutions already retain staff far longer than they did a century ago.",
      "Exit interviews capture the informal reasoning behind most major decisions.",
      "Decision documents frequently omit the authority under which they were made.",
      "Archives are increasingly digitised and made available to outside researchers."
    ],
    answer: 1,
    explanation:
      "Key Concept: The argument holds that unwritten knowledge cannot be captured in a record, because what matters is the shared judgement of significance rather than the content. A method that reliably captured it would defeat the claim." + "\n" +
      "Step-by-Step Solution: If exit interviews did capture the informal reasoning behind decisions, then the knowledge the passage says walks out of the building would be retained. The choice it presents, between continuity and accepting loss, would not be exhaustive." + "\n" +
      "Exam Trap: Longer retention would delay the loss without showing it can be recorded, which is the claim at issue. Digitisation increases access to the same incomplete records, and missing authority lines would if anything support the passage.",
    evidence: "that knowledge is the thing that walks out of the building when they do",
    passage: PASSAGE_R
  };

  BANK["rca4-b5"] = {
    id: "rca4-b5",
    topic: "Reading Comprehension — Why Mention",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author contrasts dishonest documents with scrupulous ones in order to",
    options: [
      "argue that institutional archives are more reliable than historians suppose",
      "reverse the reader's expectation about which records are most misleading",
      "recommend that records be written defensively so that errors can be detected",
      "show that defensiveness is the most common style of official writing"
    ],
    answer: 1,
    explanation:
      "Key Concept: The contrast is counter-intuitive by design: the dishonest document can be detected by its tone, while the scrupulous one misleads through the confidence its completeness invites." + "\n" +
      "Step-by-Step Solution: A reader expects falsehood to be the danger and accuracy to be the safeguard. The passage inverts this, locating the risk in the quality that appears most trustworthy. That is what makes the point about omissions land." + "\n" +
      "Exam Trap: The passage does not conclude that archives are more reliable; it concludes that their reliability is beside the point. It never recommends defensive writing, which would be the opposite of its argument.",
    evidence: "the most misleading documents are not the dishonest ones, which can often be detected by their defensiveness",
    passage: PASSAGE_R
  };

  BANK["rca4-b6"] = {
    id: "rca4-b6",
    topic: "Reading Comprehension — Tone",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The description of staff rotation as 'resilience' is best described as",
    options: [
      "an endorsement of the practice, offered as a solution to the problem",
      "a technical term borrowed from engineering and used without modification",
      "an accurate term used in a sense narrower than the one it usually carries",
      "a euphemism for a policy that the author regards as straightforwardly wrong"
    ],
    answer: 2,
    explanation:
      "Key Concept: The closing paragraph grants the word and narrows it: the description 'is accurate in a narrow sense'. The system survives the loss of any individual, and not the loss of the last person who knew." + "\n" +
      "Step-by-Step Solution: The author does not deny that the system is resilient; the denial is of what that resilience is worth. The term is accepted and then shown to cover less than its ordinary use suggests, which is the pattern of the passage's concessions throughout." + "\n" +
      "Exam Trap: Calling it a euphemism overstates the criticism — the author says the word is accurate. Reading it as an endorsement ignores the sentence that follows, which is about what the system does not survive.",
    evidence: "the description is accurate in a narrow sense",
    passage: PASSAGE_R
  };

  BANK["rca5-a1"] = {
    id: "rca5-a1",
    topic: "Reading Comprehension — Purpose",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The passage is chiefly concerned with",
    options: [
      "how automation removes the routine work through which a role's judgement was built",
      "the pace at which automation has replaced particular job titles in recent decades",
      "the failure of employers to train young people in the skills they say they need",
      "the difficulty of measuring productivity in roles that involve professional judgement"
    ],
    answer: 0,
    explanation:
      "Key Concept: The essay's subject is the destruction of an apprenticeship function that nobody ever budgeted for. The role survives; the training it used to provide does not." + "\n" +
      "Step-by-Step Solution: The wall image is rejected; the bundle of tasks is examined; the routine work turns out to be what built the capacity to read exceptions; and the loss appears a decade later as a shortage blamed on the young." + "\n" +
      "Exam Trap: The pace of displacement is discussed in order to reject the usual image of it, not as the subject. Employer complaint is the symptom described in the final paragraph, and productivity measurement is a consequence the passage notes rather than examines.",
    evidence: "you have removed the very cases from which the background was built",
    passage: PASSAGE_S
  };

  BANK["rca5-a2"] = {
    id: "rca5-a2",
    topic: "Reading Comprehension — Inference",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The claim that a job title survives while 'the content drains out of it' implies that",
    options: [
      "a role's substance can vanish with nobody announcing the change",
      "the people holding such roles are aware of the change and quietly conceal it",
      "job titles are the most reliable indicator of what work an organisation does",
      "automation affects the tasks a role contains but never the role itself in name"
    ],
    answer: 0,
    explanation:
      "Key Concept: The sentence's point is about durability and silence together: titles survive reorganisations, 'and they survive precisely because nobody is required to announce that the work has changed'." + "\n" +
      "Step-by-Step Solution: If the title persists and the content changes, then the visible marker of the role is no longer evidence about the work. Nothing in the process requires an announcement, which is why the change goes unremarked." + "\n" +
      "Exam Trap: Concealment by holders is not suggested and the passage places the cause in the structure rather than in any actor. That titles are a reliable indicator is exactly what the passage denies, and that automation never touches the role reverses the sentence.",
    evidence: "nobody is required to announce that the work has changed",
    passage: PASSAGE_S
  };

  BANK["rca5-a3"] = {
    id: "rca5-a3",
    topic: "Reading Comprehension — EXCEPT",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "All of the following are claimed by the author EXCEPT that",
    options: [
      "automation removes the tasks that were easiest to specify in advance of doing them",
      "measured productivity rises genuinely when routine tasks are automated away",
      "the routine work of a junior role builds the very capacity to read exceptions",
      "the loss of the apprenticeship function was recorded in organisational budgets"
    ],
    answer: 3,
    explanation:
      "Key Concept: The second consequence is explicit that the loss was nobody's line item: the apprenticeship function was destroyed 'without anyone deciding to destroy it, since no line item in any budget ever carried it'." + "\n" +
      "Step-by-Step Solution: That specification-easy tasks go first is the second paragraph. That the measured rise is genuine is the first item of the third. That routine builds pattern recognition is the third paragraph's argument. The claim that the loss was budgeted is the denial the passage is built on." + "\n" +
      "Exam Trap: The passage insists the consequence is real and traceable, which makes it tempting to assume it was accounted for. Its whole point is the opposite: something valuable was destroyed off the books.",
    evidence: "no line item in any budget ever carried it",
    passage: PASSAGE_S
  };

  BANK["rca5-a4"] = {
    id: "rca5-a4",
    topic: "Reading Comprehension — Weaken",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which of the following, if true, would most weaken the author's argument?",
    options: [
      "Junior roles in many firms now include more routine work than they did thirty years ago.",
      "Employers have begun recruiting experienced staff from outside rather than training them.",
      "Productivity measures in junior roles show no improvement after automation.",
      "The shortage of experienced staff appears in some fields and not in others."
    ],
    answer: 0,
    explanation:
      "Key Concept: The argument needs routine work to have been removed from junior roles. If routine work in those roles has increased, the mechanism described cannot be operating as stated." + "\n" +
      "Step-by-Step Solution: The chain runs from removed routine, to no training ground, to unreadable exceptions, to late shortage. Evidence that the routine is still there breaks the first link and leaves the rest without a cause." + "\n" +
      "Exam Trap: Recruiting outside is a response to the shortage rather than a disproof of its cause. Unchanged productivity would undercut a claim the passage makes as a consequence, not its central claim, and uneven shortage is what a field-specific mechanism would predict.",
    evidence: "Remove the routine and you have not promoted anyone",
    passage: PASSAGE_S
  };

  BANK["rca5-a5"] = {
    id: "rca5-a5",
    topic: "Reading Comprehension — Why Mention",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author says the residue of remaining tasks 'sounds like the interesting part' in order to",
    options: [
      "concede that automation has improved the quality of junior work overall",
      "argue that the remaining cases are less interesting than the routine ones",
      "grant the attractive reading before showing the residue cannot train",
      "show that junior staff actually prefer difficult cases to routine ones"
    ],
    answer: 2,
    explanation:
      "Key Concept: The concession is granted and then withdrawn in the next sentence: 'The trouble is that the residue is not a training ground'." + "\n" +
      "Step-by-Step Solution: The remaining difficult cases do reward experience, which is why the reading is attractive. But a training ground requires volume of the ordinary, and the ordinary is what has been removed. Granting the appeal makes the withdrawal land." + "\n" +
      "Exam Trap: The passage never claims junior work improved in quality; it claims the capacity to do it was undermined. That the routine is the more interesting part is not said, and junior preference is never mentioned.",
    evidence: "The trouble is that the residue is not a training ground",
    passage: PASSAGE_S
  };

  BANK["rca5-a6"] = {
    id: "rca5-a6",
    topic: "Reading Comprehension — Tone",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author's attitude towards the employers who report a shortage of capable candidates is best described as",
    options: [
      "confident that the shortage will correct itself once the labour market adjusts",
      "sympathetic to their difficulty while locating its cause in decisions made long before",
      "indifferent, because the shortage is a matter for labour economics rather than judgement",
      "contemptuous, since their complaints are a way of avoiding responsibility for training"
    ],
    answer: 1,
    explanation:
      "Key Concept: The final paragraph is careful about causation. What employers report 'is true' and is 'the predictable result' of an earlier removal; the blame then settles where the evidence appears." + "\n" +
      "Step-by-Step Solution: The author grants the observation and disputes the attribution. The employers are reporting a real shortage; what they cannot see is that it was produced a decade earlier by people solving a scheduling problem." + "\n" +
      "Exam Trap: Contempt would require the report to be false, and the passage says it is true. Indifference ignores the argument about judgement, and no self-correction is predicted anywhere.",
    evidence: "which is true and is the predictable result",
    passage: PASSAGE_S
  };

  BANK["rca5-b1"] = {
    id: "rca5-b1",
    topic: "Reading Comprehension — Purpose",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The passage is mainly an argument about",
    options: [
      "the relative cost of maintaining human oversight against automating it entirely",
      "what happens to human judgement when a prediction always arrives before it",
      "the reluctance of professionals to accept statistical evidence in their work",
      "the accuracy of predictive models when they are applied to unfamiliar cases"
    ],
    answer: 1,
    explanation:
      "Key Concept: The essay follows a capacity rather than a technology. Its subject is the decay of judgement under a regime of prior prediction, and what it would cost to prevent that decay." + "\n" +
      "Step-by-Step Solution: Deference is noted and set aside as modest; atrophy is introduced as the consequential effect; the asymmetry is shown to worsen as models improve; the objection about uncertainty signals is answered; the closing names the only safeguard." + "\n" +
      "Exam Trap: Model accuracy is discussed as the thing that makes the problem worse rather than as the subject. Professional reluctance is the opposite of what is described, since the passage's humans defer.",
    evidence: "A judgement that is never exercised is not preserved at its previous standard",
    passage: PASSAGE_T
  };

  BANK["rca5-b2"] = {
    id: "rca5-b2",
    topic: "Reading Comprehension — Inference",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The claim that improving a model makes the arrangement 'more fragile' implies that",
    options: [
      "greater accuracy moves the human into cases humans rarely see",
      "fragility is a temporary property that further improvement will remove",
      "a less accurate model would produce better decisions overall than an accurate one",
      "the human's role becomes steadily more valuable as the model improves"
    ],
    answer: 0,
    explanation:
      "Key Concept: The mechanism is stated directly: improvement 'moves the boundary at which the human is required further into the region where the human is least practised'." + "\n" +
      "Step-by-Step Solution: If the model handles the ordinary cases well, the human is called on only for the unusual ones. Those are the cases the human has least experience of, and they are precisely where the model is weakest. Greater accuracy therefore relocates the human towards the dangerous edge." + "\n" +
      "Exam Trap: That a worse model would be better overall does not follow, since the passage grants the productivity gain. That fragility will be removed by improvement misses the claim that improvement produces it.",
    evidence: "moves the boundary at which the human is required",
    passage: PASSAGE_T
  };

  BANK["rca5-b3"] = {
    id: "rca5-b3",
    topic: "Reading Comprehension — EXCEPT",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which of the following is NOT claimed by the author?",
    options: [
      "people tend to defer to a confident number that confirms what they suspected",
      "judgement that goes unexercised does not hold its previous standard",
      "a model's report of its own uncertainty is itself a prediction",
      "supplying the model's confidence level removes the risk to human judgement"
    ],
    answer: 3,
    explanation:
      "Key Concept: The fourth paragraph examines the confidence-signal remedy and finds it circular: the signal is produced by the same machinery, so where the model is most wrong it may be most confident." + "\n" +
      "Step-by-Step Solution: Deference to confirming numbers is the second paragraph. The decay of unexercised judgement is its central claim. That an uncertainty estimate is itself a prediction is the objection's undoing. The claim that confidence signals remove the risk is the remedy the passage refutes." + "\n" +
      "Exam Trap: The passage takes the objection seriously enough ('the strongest one available') that a reader may take it as accepted. It is granted in principle and denied in practice.",
    evidence: "the signal is itself a prediction",
    passage: PASSAGE_T
  };

  BANK["rca5-b4"] = {
    id: "rca5-b4",
    topic: "Reading Comprehension — Weaken",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which of the following, if true, would most weaken the passage's central claim?",
    options: [
      "Models are usually more accurate in ordinary cases than in unusual ones.",
      "People given a model's uncertainty estimate defer to it no more than to the estimate alone.",
      "Physicians who worked without decision support for years retain their diagnostic skill.",
      "Hospitals increasingly require a human signature on every decision a model informs."
    ],
    answer: 2,
    explanation:
      "Key Concept: The central claim is that judgement decays when it is not exercised, and fastest where it matters most. Evidence that unexercised judgement in fact survives would remove the mechanism." + "\n" +
      "Step-by-Step Solution: If people who practised without support for years keep their skill while working alongside models, then the atrophy the argument depends on is not occurring in the population it describes." + "\n" +
      "Exam Trap: Higher accuracy in ordinary cases is the asymmetry's premise, not a challenge to it. That uncertainty estimates do not increase deference addresses one remedy rather than the decay, and a signature requirement is a formality that does not show the judgement is intact.",
    evidence: "A judgement that is never exercised is not preserved",
    passage: PASSAGE_T
  };

  BANK["rca5-b5"] = {
    id: "rca5-b5",
    topic: "Reading Comprehension — Why Mention",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author describes the model knowing its own uncertainty in order to",
    options: [
      "praise the technical achievement of quantifying a model's own confidence at all",
      "show the safeguard is produced by the machinery it is meant to check",
      "argue that models should not report confidence figures at all",
      "explain why uncertain predictions are more useful than confident ones are"
    ],
    answer: 1,
    explanation:
      "Key Concept: The point is circularity, not the merits of confidence reporting: the signal is estimated 'with the same machinery that produced the estimate'." + "\n" +
      "Step-by-Step Solution: If both the prediction and its uncertainty come from the same source, then the safeguard cannot be independent of the thing it is safeguarding against. That is what makes the objection fail in practice while remaining sound in principle." + "\n" +
      "Exam Trap: The passage does not recommend removing confidence figures, and it does not prefer uncertain predictions; it says a model may be most confident where it is most wrong.",
    evidence: "is still estimating its own uncertainty with the same machinery",
    passage: PASSAGE_T
  };

  BANK["rca5-b6"] = {
    id: "rca5-b6",
    topic: "Reading Comprehension — Tone",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author's attitude towards the human's role in an assisted decision is best described as",
    options: [
      "optimistic, since human beings retain a capacity that models cannot acquire",
      "resigned, because the erosion of judgement is too gradual to be resisted",
      "clear-eyed about what the role can be, and specific about what preserving it costs",
      "dismissive of the role, since checking a model requires judgement that has decayed"
    ],
    answer: 2,
    explanation:
      "Key Concept: The closing paragraph distinguishes recognising an unanticipated situation from checking a prediction, and then states a cost that appears in no evaluation of the model." + "\n" +
      "Step-by-Step Solution: The author denies that the human's value lies in checking, which is the easy answer, and identifies a different capacity. The recommendation that follows is concrete: maintain unassisted decisions in the cases where assistance is least needed." + "\n" +
      "Exam Trap: Optimism would ignore the closing cost, and the passage is explicit that preservation is deliberate and expensive. Resignation misreads a paragraph that ends with a recommendation. Dismissal ignores that the role is redefined rather than rejected.",
    evidence: "the deliberate maintenance of decisions made without assistance",
    passage: PASSAGE_T
  };

  /* ---------------------------------------------------------------------
   * Merge, then the shelf.
   * ------------------------------------------------------------------- */
  var PASSAGE_ADV_RC_06_A =
    "Every committee produces two decisions: the one it records, and the one it reached on the second day and spent the third day justifying. The gap between them is not a scandal and does not require anybody to have lied. What the minutes record is a decision. What they cannot record is the argument that would have been made by a colleague who was not in the room, or who was in the room and had already concluded that the room had made up its mind. The speed is real. So is the information the speed cost, and only one of the two appears in any account of the meeting." +
    "A group forms an impression of where a discussion is heading within the first hour, and after that the impression does the work that evidence would otherwise have had to do. A person who disagrees is therefore not weighing an argument against an argument. They are weighing a decision everybody else has accepted against the cost of being the one who delays it. In most organisations that cost is not small, and it is paid in a currency nobody itemises: the meeting that has to be reconvened, the reputation for being difficult, the sense of having wasted other people's afternoon. A rational person holding a good objection can therefore be expected to keep it, and the better the objection, the more expensive it is to raise, because a serious objection takes longer to state and cannot be floated as a remark." +
    "This is why the value of dissent is systematically underestimated by the very groups that would gain most from hearing it. The dissent that survives is the cheap kind: the objection that fits in a sentence, needs no preparation, and can be withdrawn if the room turns cold. The expensive kind - the one that needs fifteen minutes, a document and a calculation - is exactly the objection a group under time pressure cannot afford to hear, and exactly the kind capable of changing its mind. A committee that surveys its own minutes will find plenty of dissent and will conclude that it is healthy, because the dissent it can see is the dissent that was cheap enough to offer." +
    "None of this is an argument for slowness. A group that insists on hearing every objection will be defeated by objections of no consequence, and a decision taken too late is often a decision about a situation that no longer exists. Some organisations genuinely must move faster than their doubts allow, and they are not wrong to say so." +
    "The practical question is therefore not whether to tolerate dissent but where to put it, because a procedure leaving dissent to individual courage collects only the dissent that costs nothing to offer. The alternative is to make one objection mandatory and specific: before a decision is recorded, somebody must state the strongest case against it, in its strongest form, and that statement must be written down and attached. This does not require anyone to believe the objection. It requires the group to spend fifteen minutes producing the document that a serious dissenter would otherwise have to produce alone, unpaid, and at the price of being disliked. Groups that do this are not slower in any way that matters. They are slower in the one place where slowness is information.";

  var PASSAGE_ADV_RC_06_B =
    "A city that restores its oldest building is making an argument it rarely states: that one particular decade of that building's life was the one worth keeping. The stones may be genuinely old. The arrangement almost never is, because a building in continuous use has been altered in every generation that used it, and those alterations are not accidents that a later hand can peel away. They are the record of the uses the building had. To restore is to choose one entry in that record and promote it to the status of the truth." +
    "The choice is made by whoever holds the drawings. What survives from an earlier century is rarely the building itself; it is the survey, the engraving, the watercolour, made by somebody with a commission and an eye for a view. A restorer working from a nineteenth-century engraving of a twelfth-century nave is not recovering the twelfth century. He is reproducing the nineteenth century's idea of it, with twentieth-century materials, and the result is dated to the twelfth century in every guidebook and on every plaque." +
    "This is why the erasure is so difficult to see at the time. Restoration arrives as cleaning. The scaffold goes up, the later coats come off, and what emerges looks more like the building than the building did, because it looks like the building as it was drawn. Nobody has removed anything a visitor could point to. The visitor sees, for the first time, a coherence that was never there, and experiences the sight as a recovery rather than as a decision." +
    "There is a serious answer to this and it is not nostalgia. Many buildings would not exist at all without intervention: roofs fail, water finds the wall, and a structure left alone is not preserved in its original state but consumed by decay at a rate set by its materials. Doing nothing is also a decision, and it is a decision in favour of whichever state the building happened to reach last, which has no stronger claim to being the real one than any other." +
    "The honest position is narrower than either side wants. It is not that restoration is a lie; it is that restoration is a claim, and claims can be dated. A restoration that says on its face what it did and when - this wall is twelfth-century, this roof is 1890, this window is new, and nobody is pretending otherwise - gives the visitor something a seamless one cannot: a building that can be read rather than merely admired. The ruin, which makes no claim except to be what time made of it, is the most honest of the three arrangements, and it is the one almost nobody travels to see.";

  /* ---------------- adv-rc-06 ---------------- */
  BANK["rca6-a1"] = {
    id: "rca6-a1",
    topic: "Reading Comprehension — Purpose",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The passage is chiefly concerned with",
    options: [
      "how minutes should be kept so that a record of a decision is complete",
      "the procedural reforms that would let a committee hear objections it currently never hears",
      "why a group's early agreement is expensive in a way that its own records cannot reveal",
      "the psychology of individuals who lack the confidence to disagree in meetings"
    ],
    answer: 2,
    explanation:
      "Key Concept: The subject is a hidden cost, not a reform and not a defect of character. The first paragraph sets it out: the record shows the decision and cannot show what the decision cost in information." + "\n" +
      "Step-by-Step Solution: Every paragraph returns to the same asymmetry: the speed of agreement is visible and the information it removed is not. The reform in the last paragraph is offered as a consequence of that diagnosis, which is why the answer describes what the passage is about rather than what it recommends." + "\n" +
      "Exam Trap: The recommendation is a single procedure at the end, not the subject of the passage. Timidity is explicitly excluded in the second paragraph, which says the mechanism does not require anyone to be timid. Better minutes are a plausible-sounding remedy that the passage never discusses.",
    evidence: "only one of the two appears in any account of the meeting",
    passage: PASSAGE_ADV_RC_06_A
  };

  BANK["rca6-a2"] = {
    id: "rca6-a2",
    topic: "Reading Comprehension — Inference",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The passage implies that the most valuable objection in a meeting is also the one least likely to be voiced because",
    options: [
      "stating it properly costs time and standing that the objector alone has to pay",
      "the group has usually considered it already and rejected it on grounds it did not record",
      "the people who hold it are usually less senior than the people who have already spoken",
      "objections that require evidence are treated as attempts to reopen a settled question"
    ],
    answer: 0,
    explanation:
      "Key Concept: The inference is stated almost explicitly: seriousness and cost rise together, because a serious objection takes longer and cannot be floated as a remark. The social costs are itemised in the same paragraph." + "\n" +
      "Step-by-Step Solution: The argument runs through the rational calculator, not through hierarchy. What the objector weighs is a decision everyone else has accepted against a bill paid in reconvened meetings, a difficult reputation and wasted time - all of which the individual bears." + "\n" +
      "Exam Trap: The passage says nothing about seniority, and the second option invents a norm about reopening questions. The fourth contradicts the paragraph's point, which is that the group has not heard the objection at all.",
    evidence: "the better the objection, the more expensive it is to raise",
    passage: PASSAGE_ADV_RC_06_A
  };

  BANK["rca6-a3"] = {
    id: "rca6-a3",
    topic: "Reading Comprehension — Why Mention",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author lists 'the meeting that has to be reconvened, the reputation for being difficult' in order to",
    options: [
      "contrast the informal costs of dissent with the formal costs that a written procedure would impose",
      "show that committees waste more time revisiting decisions than they save by settling them",
      "specify the costs that make silence the rational choice for someone holding a good objection",
      "establish that colleagues generally treat an objector unfairly when a decision is delayed"
    ],
    answer: 2,
    explanation:
      "Key Concept: The list follows the claim that the cost is real but unaccounted for. Its function is to make the cost concrete, which is what turns silence into a rational choice rather than a failure of nerve." + "\n" +
      "Step-by-Step Solution: Read the sentence before the list and the one after it. The list converts an abstraction into a bill, and the sentence that closes the paragraph draws the conclusion: a rational person holding a good objection can be expected to keep it." + "\n" +
      "Exam Trap: Inefficiency when decisions are revisited is a side effect, not the point of the list. Unfairness is never claimed; the passage is careful to say the mechanism does not require anyone to be timid or villainous. The contrast with formal costs is never drawn.",
    evidence: "it is paid in a currency nobody itemises",
    passage: PASSAGE_ADV_RC_06_A
  };

  BANK["rca6-a4"] = {
    id: "rca6-a4",
    topic: "Reading Comprehension — EXCEPT",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "All of the following are consistent with the passage EXCEPT:",
    options: [
      "a decision recorded in the third week may well rest on an assessment that had formed within the first hour",
      "a group that hears every objection promptly will make better decisions than a group that does not",
      "a committee may contain considerably more dissent than its own minutes suggest",
      "the objection that can be stated in a single sentence is the one most likely to be recorded at all"
    ],
    answer: 1,
    explanation:
      "Key Concept: Three options restate things the passage asserts. The exception contradicts the passage's own concession, which is that unlimited objection-hearing has a cost the passage is not willing to ignore." + "\n" +
      "Step-by-Step Solution: The third paragraph says the surviving dissent is the cheap kind, so it is both more plentiful than the record shows and more likely to appear. The second paragraph says the impression formed early does the work evidence would otherwise do. Both are in the text." + "\n" +
      "Exam Trap: The remaining option is the passage's concession turned into a virtue. The author concedes that delay is a real cost and never claims that hearing everything produces better decisions; that is precisely the position the mandatory-objection procedure is designed to avoid.",
    evidence: "A group that insists on hearing every objection will be defeated by objections of no consequence",
    passage: PASSAGE_ADV_RC_06_A
  };

  BANK["rca6-a5"] = {
    id: "rca6-a5",
    topic: "Reading Comprehension — Weaken",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which one of the following, if true, would most weaken the author's proposed procedure?",
    options: [
      "The strongest objection is often already known to the group and rejected before the meeting begins",
      "Written objections are frequently ignored by the senior members of the committee who receive them",
      "Some organisations face deadlines that make any additional step in the decision-making process costly",
      "Committees that adopt the procedure take longer to reach their decisions than committees that do not adopt it"
    ],
    answer: 0,
    explanation:
      "Key Concept: The procedure's whole value is that it surfaces an objection nobody has paid to state. If the strongest objection is already in the room and already dismissed, the procedure buys nothing it claims to buy." + "\n" +
      "Step-by-Step Solution: Ask what the procedure is for. The author's diagnosis is that expensive objections are never voiced; the remedy is to pay for one to be voiced on the group's account. An objection that was known and rejected is exactly the case the diagnosis does not cover, so the remedy is idle there." + "\n" +
      "Exam Trap: Extra time is a cost the author has already conceded and argued is worth paying in one specific place, so it does not touch the argument. Ignored written objections weaken a weaker version of the proposal than the author's, and deadlines are again the conceded case.",
    evidence: "somebody must state the strongest case against it, in its strongest form",
    passage: PASSAGE_ADV_RC_06_A
  };

  BANK["rca6-a6"] = {
    id: "rca6-a6",
    topic: "Reading Comprehension — Tone",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author's attitude towards organisations that must move faster than their doubts allow is best described as",
    options: [
      "neutral, since the passage declines to say which kind of organisation it has in mind at any point",
      "dismissive, since speed is usually an excuse that an organisation uses to avoid having an argument",
      "envious, because such organisations capture advantages that slower and more careful ones cannot",
      "sympathetic to the constraint while denying that it licenses leaving dissent to individual nerve"
    ],
    answer: 3,
    explanation:
      "Key Concept: The concession is granted in full and then narrowed rather than withdrawn. The author accepts the constraint and relocates the question from whether to tolerate dissent to where to place it." + "\n" +
      "Step-by-Step Solution: Three signals point the same way: 'genuinely', 'are not wrong to say so', and the pivot that follows, which says the practical question is therefore not whether but where. That is the shape of a writer who concedes a premise and disputes the conclusion drawn from it." + "\n" +
      "Exam Trap: No scorn appears anywhere in the passage, and the concession is written to be taken seriously. Envy and neutrality both miss the move from 'not whether' to 'where', which is an argument about design rather than about preference.",
    evidence: "Some organisations genuinely must move faster than their doubts allow, and they are not wrong to say so",
    passage: PASSAGE_ADV_RC_06_A
  };

  BANK["rca6-b1"] = {
    id: "rca6-b1",
    topic: "Reading Comprehension — Purpose",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The passage is primarily an argument about",
    options: [
      "the commercial pressures that make a faithful restoration almost impossible to fund",
      "the superiority of the ruin over every other way of treating an old building that survives",
      "the technical standards that should govern the repair of historic masonry in public buildings",
      "what a restoration asserts about a building's past, and how that can be asserted honestly"
    ],
    answer: 3,
    explanation:
      "Key Concept: The passage is about the claim a restoration makes, not about materials or money. The recommendation at the end is about disclosure, which is a claim about claims." + "\n" +
      "Step-by-Step Solution: Each paragraph advances the same idea from a different side: the choice of moment, the source of the drawings, the invisibility of the erasure. The final paragraph then names the thing that has been at issue throughout." + "\n" +
      "Exam Trap: Masonry standards and funding appear nowhere. The ruin is called the most honest arrangement, but the passage does not recommend ruins; it observes that nobody wants them, which is why the recommendation has to be disclosure instead.",
    evidence: "it is that restoration is a claim, and claims can be dated",
    passage: PASSAGE_ADV_RC_06_B
  };

  BANK["rca6-b2"] = {
    id: "rca6-b2",
    topic: "Reading Comprehension — Inference",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The passage suggests that a restoration guided by a nineteenth-century engraving is best understood as",
    options: [
      "a reproduction of a later period's idea of an earlier building",
      "a forgery, because the result is presented as older than its materials",
      "a faithful reconstruction of the building as its first builders intended it",
      "an improvement on the building, since the engraving shows it at its most coherent"
    ],
    answer: 0,
    explanation:
      "Key Concept: The sentence says the thing almost directly. What is recovered is the source's conception, not the building's earlier state." + "\n" +
      "Step-by-Step Solution: Follow the chain the paragraph lays out: the building does not survive from the earlier century, the drawing does, the restorer works from the drawing, and the result is dated to the earlier century anyway. The inference is that the date belongs to the drawing's subject, not to the drawing's maker." + "\n" +
      "Exam Trap: Intentions of the first builders are inaccessible on the passage's account, not faithfully recovered. Improvement is a judgement the passage never makes. Forgery is excluded by the same paragraph's care - the result is dated by guidebooks and plaques, and the passage calls that a claim rather than a deception.",
    evidence: "He is reproducing the nineteenth century's idea of it, with twentieth-century materials",
    passage: PASSAGE_ADV_RC_06_B
  };

  BANK["rca6-b3"] = {
    id: "rca6-b3",
    topic: "Reading Comprehension — Why Mention",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author says that 'restoration arrives as cleaning' in order to explain",
    options: [
      "why restoration is usually carried out by specialists rather than by builders",
      "why older buildings require more maintenance than newer ones",
      "why visitors prefer restored buildings to unrestored ones",
      "why the change is hard to notice as a decision at the moment it is made"
    ],
    answer: 3,
    explanation:
      "Key Concept: The sentence opens a paragraph whose announced purpose is the invisibility of the erasure. The cleaning image explains the invisibility: removal presented as recovery does not read as a choice." + "\n" +
      "Step-by-Step Solution: The paragraph continues by describing what the visitor sees - coherence that was never there - and names the experience as recovery rather than decision. The image is doing explanatory work about perception, not about craft or taste." + "\n" +
      "Exam Trap: Specialisation, maintenance costs and visitor preference are all outside the passage. Visitor experience is mentioned, but as the site where the misreading happens rather than as the thing being explained.",
    evidence: "This is why the erasure is so difficult to see at the time",
    passage: PASSAGE_ADV_RC_06_B
  };

  BANK["rca6-b4"] = {
    id: "rca6-b4",
    topic: "Reading Comprehension — EXCEPT",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "All of the following are claims the passage makes EXCEPT:",
    options: [
      "the alterations that a building accumulates are a record of the various uses it was put to",
      "the state a building reaches last has the strongest claim to being its true state",
      "choosing not to intervene is itself a choice, and one with consequences for the building",
      "a building left alone is not preserved in its original state but slowly consumed by decay"
    ],
    answer: 1,
    explanation:
      "Key Concept: Three options restate the concession in the fourth paragraph. The fourth inverts the sentence it is drawn from: the passage says the latest state has no stronger claim, not the strongest." + "\n" +
      "Step-by-Step Solution: The fourth paragraph concedes that decay is real and that doing nothing is a decision. It then says that decision favours the last state, and immediately denies that the last state has any special authority. The exception is that denial reversed." + "\n" +
      "Exam Trap: The other three are close paraphrases of the concession: roofs fail, water finds the wall, alterations are the record of uses, and doing nothing is a decision. None of them is denied anywhere in the passage.",
    evidence: "which has no stronger claim to being the real one than any other",
    passage: PASSAGE_ADV_RC_06_B
  };

  BANK["rca6-b5"] = {
    id: "rca6-b5",
    topic: "Reading Comprehension — Weaken",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which one of the following, if true, would most weaken the passage's recommendation?",
    options: [
      "Engravings from the nineteenth century are often the only surviving record of a building",
      "Visitors rarely read the explanatory notices that a disclosing restoration would install",
      "Some restorations remove additions that were themselves added recently and cheaply",
      "Restorers are usually employed by bodies that have an interest in presenting a single date"
    ],
    answer: 1,
    explanation:
      "Key Concept: The recommendation is disclosure, and its stated benefit is what the visitor gets. If visitors do not read the disclosure, the benefit the author claims for it does not arise, and the recommendation loses its point." + "\n" +
      "Step-by-Step Solution: Locate the benefit clause and test the option against it. The recommendation is defended entirely by what it gives a reader of the building; an option that removes the reader removes the defence. It leaves the practice harmless but pointless, which is enough to weaken." + "\n" +
      "Exam Trap: Employers' interests explain why disclosure is needed, so they support the recommendation. Surviving engravings are the premise of the second paragraph. Recent cheap additions are a case where restoration is least controversial, not a difficulty for disclosure.",
    evidence: "gives the visitor something a seamless one cannot: a building that can be read",
    passage: PASSAGE_ADV_RC_06_B
  };

  BANK["rca6-b6"] = {
    id: "rca6-b6",
    topic: "Reading Comprehension — Application",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which situation is most closely analogous to the difficulty the passage identifies?",
    options: [
      "A museum labels an object with both the date of its manufacture and the date of a later repair",
      "A map marks a road as under construction although the work on it finished two years ago",
      "A translator renders an old text in modern prose and the edition is dated to the original",
      "A historian cites a primary source that has since been shown to contain a significant error"
    ],
    answer: 2,
    explanation:
      "Key Concept: The structure of the difficulty is: a later intermediary's version is presented under an earlier date, and the presentation is what hides the mediation. The translation case has the same shape." + "\n" +
      "Step-by-Step Solution: Name the elements. There is an original that does not survive intact, an intermediary working in a later idiom, and a label that attributes the result to the original. The translated edition carries the same three, and so does the restoration." + "\n" +
      "Exam Trap: The first option is the passage's recommended practice, not its problem. The stale map is an error nobody defends and involves no intermediary. The erroneous source is a question about a source's reliability, not about the date under which a later rendering travels.",
    evidence: "dated to the twelfth century in every guidebook and on every plaque",
    passage: PASSAGE_ADV_RC_06_B
  };

  var PASSAGE_ADV_RC_07_A =
    "Every debate carries an unstated rule about who has to prove what, and most of the arguing that looks like a dispute about facts is a fight over that rule. A claim arrives with a default attached: some propositions are taken as established until contradicted, others as unproven until supported. Move the default and you have not added a fact. You have changed what would count as winning, and the other side will experience the move as cheating even when they cannot say exactly what was cheated. " +
    "The asymmetry is easiest to see where a burden has been quietly reversed. A manufacturer is asked to demonstrate that a substance is safe; the same request made of a regulator, for the same substance, would be thought unreasonable, because regulators test claims rather than generating them. Neither arrangement is a logical error. Each is a decision about which kind of error is worse to make - the error of permitting a harm that was not proven, or the error of forbidding a benefit that was not disproven - and the two decisions cannot both be implemented at once by the same institution. " +
    "This is why so many public arguments are unwinnable rather than merely unresolved. The two sides are not disagreeing about the evidence, which both may read correctly. They are implementing different default rules and each treats its own as the neutral position rather than as a choice. The one who says 'prove it' believes he is being modest and asking for nothing. The one who is told to prove it hears a demand that his claim has already lost. Neither has a vocabulary for the thing they are actually fighting about, which is why the dispute can be conducted for a decade without either side noticing that no amount of data would settle it. " +
    "There is a way out and it is unattractive to both sides. The default must be argued for explicitly, on the ground of which error the institution exists to avoid, and once it is named it can be criticised. A body that says plainly that it would rather permit ten unproven harms than forbid one unproven benefit has made a choice that can be examined. A body that says only that the evidence is insufficient has made the same choice while presenting it as a fact about the evidence, and the presentation is what makes the argument interminable. " +
    "The awkward consequence is that some disputes are settled not by better evidence but by a procedural decision that no one is willing to own. This is not a counsel of cynicism about science, which does its work well and does not depend on these defaults to do it. It is a counsel of precision about argument: the question to ask of a claim is not only what supports it, but what would have been required for it to have been accepted, and by whom, and on whose authority that requirement was set. Most arguers have never asked, and cannot answer.";

  var PASSAGE_ADV_RC_07_B =
    "Digitising an archive feels like opening it, and it usually narrows it. The scanner has no opinion, but the selection of what to scan is made by people who do, and their reasons are almost always defensible: the fragile items first, so that they survive; then the items most often requested; then the items whose metadata is already in a form that can be read. Each of those rules is sensible on its own. Together they produce a digital archive that is a portrait of the reading room's last fifty years rather than of the collection. " +
    "The distortion has a structure. Material survives in proportion to how much it was handled, and material is handled in proportion to how legible it was to the people who handled it. A clean series of administrative letters gets requested, catalogued, described and scanned. A box of slips in three hands, some undated, sits in the same building and appears in no catalogue that a search will reach. Both are in the archive. One of them is now the archive, for anybody working at a distance, and the other is a room somebody has to travel to. " +
    "This matters more than the phrase 'access' suggests, because the effect is not a gap that a diligent researcher can notice and fill. The scanned material generates its own questions. A historian who works from a well-described series will find, at the end, that the argument he can make is the argument the description supports, and the description was written by somebody with the same assumptions about what was interesting. The unselected material does not appear as an absence at the point where it would have mattered. It appears nowhere, because the questions it would have prompted were never asked. " +
    "There are two standard responses and both are honest. The first is to require completeness: scan everything, in its original order, and refuse to make editorial choices. This is not possible at any realistic budget, and a programme that promises it will quietly do something else while announcing completeness, which is worse than a stated selection. The second is to document the selection as loudly as the selection itself: publish what was left out and why, keep the criteria visible in the interface rather than in a grant report nobody reads, and treat the act of description as an interpretation that can be contested. " +
    "The second is the better answer and it is not a solution. Documenting an exclusion tells a researcher that a gap exists; it does not tell him what the gap would have said, and the questions he does not think to ask remain unasked. What it does is move the decision from the back office to the catalogue, where it can be argued with. That is a modest gain and it is the only gain available, because the alternative - an archive with no selection - is not an archive but a room, and a room is exactly what digitisation was supposed to open.";

  /* ---------------- adv-rc-07 ---------------- */
  BANK["rca7-a1"] = {
    id: "rca7-a1",
    topic: "Reading Comprehension — Purpose",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The passage is mainly concerned with",
    options: [
      "the institutional reforms that would make public disputes about evidence shorter and more productive",
      "why disagreements over which side must prove its case cannot be settled by supplying more data",
      "the technical difficulty of establishing safety standards for industrial chemicals",
      "the reasons that regulators and manufacturers hold opposing views on scientific questions"
    ],
    answer: 1,
    explanation:
      "Key Concept: The subject is a class of disagreement that evidence cannot resolve, and the reason it cannot. Regulation is the running example, not the topic." + "\n" +
      "Step-by-Step Solution: Every paragraph circles the same idea: a hidden default determines what counts as winning, the two sides implement different defaults, and each experiences its own as neutral. The proposed reform at the end is offered as a consequence of that diagnosis rather than as the point." + "\n" +
      "Exam Trap: Reforms are mentioned once, as an unattractive option. Chemical safety is the illustration. The fourth option describes a disagreement about findings, which the third paragraph explicitly denies.",
    evidence: "no amount of data would settle it",
    passage: PASSAGE_ADV_RC_07_A
  };

  BANK["rca7-a2"] = {
    id: "rca7-a2",
    topic: "Reading Comprehension — Inference",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author implies that a demand to 'prove it' is rarely a neutral request because",
    options: [
      "it settles a default in the dispute while presenting itself as a request for information",
      "regulators are not required to justify the standards they apply to new substances",
      "the person making the demand has usually already decided what the answer is going to turn out to be",
      "evidence is generally available to one side of a public argument and not to the other"
    ],
    answer: 0,
    explanation:
      "Key Concept: The inference is about the rule, not about motive. Asking for proof decides which claim currently stands, and the third paragraph says both sides mistake their own default for neutrality." + "\n" +
      "Step-by-Step Solution: Follow the sentence in which the demand is made and the one that interprets it. The speaker hears modesty; the hearer hears that his claim has already lost. The gap between those hearings is exactly the unstated rule the passage is about." + "\n" +
      "Exam Trap: Pre-deciding the answer is a motive the passage attributes to nobody. Unequal access to evidence is never claimed. The regulatory point is that a regulator tests claims rather than generating them, which is the opposite of being exempt from justification.",
    evidence: "The one who says 'prove it' believes he is being modest and asking for nothing",
    passage: PASSAGE_ADV_RC_07_A
  };

  BANK["rca7-a3"] = {
    id: "rca7-a3",
    topic: "Reading Comprehension — Why Mention",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author contrasts a manufacturer being asked to prove safety with a regulator being asked the same thing in order to",
    options: [
      "argue that the manufacturer's burden is unfair and should be redistributed",
      "prove that neither arrangement can be defended on logical grounds",
      "show that regulators are quietly held to a considerably lower standard than the industries that they oversee",
      "make visible a default that is invisible because it is applied to only one side"
    ],
    answer: 3,
    explanation:
      "Key Concept: The contrast is diagnostic. Applying the same demand to two parties and finding it reasonable in one case and absurd in the other is how a hidden default becomes visible." + "\n" +
      "Step-by-Step Solution: Note what the paragraph does after the contrast: it says neither arrangement is a logical error, which converts the asymmetry from a fault into a choice. That is the move the example exists to enable." + "\n" +
      "Exam Trap: The passage does not say regulators are held to a lower standard; it says the demand would be thought unreasonable. It does not call the burden unfair, and it explicitly denies that either arrangement is a logical error.",
    evidence: "would be thought unreasonable, because regulators test claims rather than generating them",
    passage: PASSAGE_ADV_RC_07_A
  };

  BANK["rca7-a4"] = {
    id: "rca7-a4",
    topic: "Reading Comprehension — EXCEPT",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "All of the following are claims the passage makes EXCEPT:",
    options: [
      "the choice between two kinds of error cannot be made in both directions at once",
      "a dispute about defaults can continue for years without either party identifying the real subject",
      "naming a default explicitly makes it available for criticism in a way that leaving it implicit does not",
      "institutions that publish their default rules tend to reach better substantive conclusions"
    ],
    answer: 3,
    explanation:
      "Key Concept: The passage claims that disclosure makes a choice examinable. It never claims that disclosure produces better conclusions, and the two are different propositions." + "\n" +
      "Step-by-Step Solution: The third paragraph supplies the decade-long dispute. The fourth says a named default can be criticised while the same choice presented as a fact about evidence cannot. The second paragraph says the two decisions cannot both be implemented by one institution." + "\n" +
      "Exam Trap: The remaining option quietly upgrades 'can be examined' into 'reaches better conclusions'. The passage is careful about this: the gain it claims is procedural, and the closing paragraph describes it as a counsel of precision rather than a route to truth.",
    evidence: "has made a choice that can be examined",
    passage: PASSAGE_ADV_RC_07_A
  };

  BANK["rca7-a5"] = {
    id: "rca7-a5",
    topic: "Reading Comprehension — Weaken",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which one of the following, if true, would most weaken the author's account of why such disputes are interminable?",
    options: [
      "In most of the disputes the author describes, one side's evidence is in fact much weaker",
      "Disputes over defaults are more common in wealthy countries than in poorer ones",
      "Participants in long public disputes typically misdescribe their own position when they are interviewed by researchers",
      "Institutions rarely state their default rules because stating them invites legal challenge"
    ],
    answer: 0,
    explanation:
      "Key Concept: The explanation is that evidence is not the obstacle. If in most of these disputes one side's evidence really is much weaker, then the dispute is an ordinary evidentiary one and the author's diagnosis is unnecessary." + "\n" +
      "Step-by-Step Solution: Isolate the causal claim and find an option that supplies the ordinary explanation instead. An option showing that the evidence differs decisively in the actual cases removes the need to posit a hidden procedural disagreement, which is what the argument is for." + "\n" +
      "Exam Trap: Misdescription by participants is consistent with the author's view, which already holds that neither side can name what it is fighting about. Reluctance to publish defaults explains their invisibility rather than the length of the dispute. A geographic pattern does not touch the mechanism.",
    evidence: "They are implementing different default rules and each treats its own as the neutral position",
    passage: PASSAGE_ADV_RC_07_A
  };

  BANK["rca7-a6"] = {
    id: "rca7-a6",
    topic: "Reading Comprehension — Tone",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author's attitude towards the institutions he describes is best characterised as",
    options: [
      "confident that explicit statements of default rules would resolve most such disputes",
      "contemptuous of public bodies that disguise a procedural choice as a finding about the state of the evidence",
      "sympathetic to the difficulty of the choice, critical of how it is presented",
      "indifferent, since the passage treats both default rules as equally defensible"
    ],
    answer: 2,
    explanation:
      "Key Concept: The criticism is aimed at presentation, not at the institutions, and the passage concedes that each default is defensible. Sympathy plus a specific criticism is the accurate description." + "\n" +
      "Step-by-Step Solution: Three signals: each arrangement is called a decision rather than an error, the difficulty is acknowledged, and the fault is located in how the decision is described. The closing paragraph then refuses the cynical reading of science, which a contemptuous writer would not do." + "\n" +
      "Exam Trap: Contempt overstates a criticism the passage confines to presentation. Indifference contradicts the closing sentence about what arguers should ask. Resolve is too strong: the passage says disclosure makes a choice examinable and calls the gain modest.",
    evidence: "has made the same choice while presenting it as a fact about the evidence",
    passage: PASSAGE_ADV_RC_07_A
  };

  BANK["rca7-b1"] = {
    id: "rca7-b1",
    topic: "Reading Comprehension — Purpose",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The passage is chiefly an argument about",
    options: [
      "the cost of scanning fragile material and the level of funding that would be needed to do it properly",
      "the inadequacy of cataloguing standards in archives that hold mixed handwritten collections",
      "the superiority of physical archives over digital ones for serious historical research",
      "why a digital archive reproduces past attention, and what can honestly be done"
    ],
    answer: 3,
    explanation:
      "Key Concept: The subject is the reproduction of attention through selection, together with the limits of the available remedies. Funding and standards are details inside that argument." + "\n" +
      "Step-by-Step Solution: The first paragraph states the mechanism, the second gives it structure, the third draws out the consequence for research, and the last two assess two responses and conclude that one is better but not a solution." + "\n" +
      "Exam Trap: Cost appears only in the assessment of completeness. Cataloguing is one input to selection rather than the subject. The passage never prefers physical archives; it says the alternative to selection is a room, which is what digitisation was meant to open.",
    evidence: "Together they produce a digital archive that is a portrait of the reading room's last fifty years",
    passage: PASSAGE_ADV_RC_07_B
  };

  BANK["rca7-b2"] = {
    id: "rca7-b2",
    topic: "Reading Comprehension — Inference",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The passage suggests that a researcher working at a distance is likely to mistake the digital archive for the collection because",
    options: [
      "the scanned items are usually the most historically significant in the collection",
      "descriptions written by archivists are more reliable than the items themselves",
      "the absent material generates no questions where it would have mattered",
      "the catalogue describes material that has been excluded as missing rather than as unselected"
    ],
    answer: 2,
    explanation:
      "Key Concept: The mechanism is absence without a trace. Material that never prompts a question is not experienced as missing, which is why the narrowing goes unnoticed by exactly the person best placed to notice a gap." + "\n" +
      "Step-by-Step Solution: The third paragraph is explicit: the effect is not a gap a diligent researcher can notice and fill. The scanned series generates its own questions, and the argument available at the end is the argument the description supports." + "\n" +
      "Exam Trap: The passage does not say the catalogue records exclusions as missing; the recommended remedy would document them, which implies they currently are not. Significance is not claimed for the scanned items, and the fourth option reverses the passage's point about description.",
    evidence: "It appears nowhere, because the questions it would have prompted were never asked",
    passage: PASSAGE_ADV_RC_07_B
  };

  BANK["rca7-b3"] = {
    id: "rca7-b3",
    topic: "Reading Comprehension — Why Mention",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author describes a box of undated slips in three hands in order to",
    options: [
      "illustrate how legibility to earlier readers shapes what later readers can find",
      "establish that most archival material is not worth digitising at all",
      "argue that handwritten material ought to be catalogued before printed material is considered",
      "show that archivists systematically prefer administrative records to personal ones"
    ],
    answer: 0,
    explanation:
      "Key Concept: The box is the counter-example to the clean series. Its function is to show that handling, and therefore survival, tracked legibility rather than importance." + "\n" +
      "Step-by-Step Solution: Read the sentence that introduces both items and the one that follows. Both are in the archive, and only one is now the archive for anybody working at a distance. The difference between them is how reachable each was to the people who did the selecting." + "\n" +
      "Exam Trap: The passage recommends no ordering of cataloguing. It attributes no preference to archivists as a class; the criteria it lists are defensible on their own terms. The fourth option is far stronger than the passage, which treats selection as unavoidable rather than as evidence that material is worthless.",
    evidence: "appears in no catalogue that a search will reach",
    passage: PASSAGE_ADV_RC_07_B
  };

  BANK["rca7-b4"] = {
    id: "rca7-b4",
    topic: "Reading Comprehension — EXCEPT",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "All of the following are claims the passage makes EXCEPT:",
    options: [
      "a stated selection is preferable to an unstated one, other things being equal",
      "a fully documented selection would allow a researcher to recover what the excluded material contained",
      "documenting an exclusion allows a researcher to argue with the decision that produced it",
      "an archive that promised complete coverage would in practice do something other than what it announced"
    ],
    answer: 1,
    explanation:
      "Key Concept: The passage is precise about the limit of its own remedy. Documentation tells a researcher that a gap exists and nothing about its contents." + "\n" +
      "Step-by-Step Solution: The fourth paragraph says a completeness programme will quietly do something else while announcing completeness. The fifth says documentation moves the decision into the catalogue where it can be argued with, and immediately concedes that the questions not thought of remain unasked." + "\n" +
      "Exam Trap: The remaining option upgrades documentation into recovery. The sentence beginning 'it does not tell him what the gap would have said' is written specifically to block that reading, which makes it the intended exception.",
    evidence: "it does not tell him what the gap would have said",
    passage: PASSAGE_ADV_RC_07_B
  };

  BANK["rca7-b5"] = {
    id: "rca7-b5",
    topic: "Reading Comprehension — Weaken",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which one of the following, if true, would most weaken the author's claim that selection narrows what research can be done?",
    options: [
      "Funding for digitisation has grown more slowly than the volume of material held",
      "Selection criteria are generally set by the same committee that sets cataloguing standards",
      "Remote researchers who find a gap in a digital archive usually travel to the collection",
      "Archivists who select material for scanning are usually trained historians themselves"
    ],
    answer: 2,
    explanation:
      "Key Concept: The harm claimed is that distance-bound researchers cannot reach the unselected material and so never ask its questions. If they travel to it, the causal chain from selection to narrowed research is broken." + "\n" +
      "Step-by-Step Solution: The argument requires that the unselected material be effectively out of reach. Find the option that shows the reach is restored in practice. That option leaves the archive narrowed but removes the consequence the passage is arguing for." + "\n" +
      "Exam Trap: Shared training among selectors would if anything support the passage's point about shared assumptions. Slow funding growth is a constraint on scanning rather than a rebuttal. A shared committee strengthens the claim that description and selection carry the same assumptions.",
    evidence: "and the other is a room somebody has to travel to",
    passage: PASSAGE_ADV_RC_07_B
  };

  BANK["rca7-b6"] = {
    id: "rca7-b6",
    topic: "Reading Comprehension — Application",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which situation most closely parallels the difficulty the passage identifies?",
    options: [
      "A university library discards print journals once their digital versions are licensed",
      "A search engine ranks pages by how many other pages already link to them",
      "A museum returns an object to the country it was taken from",
      "A newspaper publishes corrections in a column that most readers never open"
    ],
    answer: 1,
    explanation:
      "Key Concept: The structure is a feedback loop: prior attention determines what is reachable, reachability produces further attention, and the result looks like a neutral ranking of what matters." + "\n" +
      "Step-by-Step Solution: Name the elements in each option. The archive case has an initial attention that selects, a selection that becomes the accessible set, and a later audience that treats the accessible set as the whole. The ranking case has all three and adds the same appearance of neutrality." + "\n" +
      "Exam Trap: Discarding print is a loss of a format, not a loop in which earlier attention manufactures later visibility. Restitution is a question of title. Corrections nobody reads is a problem of notice rather than of a self-reinforcing selection.",
    evidence: "Material survives in proportion to how much it was handled",
    passage: PASSAGE_ADV_RC_07_B
  };

  var PASSAGE_ADV_RC_08_A =
    "Prediction markets are praised for aggregating information, and they do aggregate something. What they aggregate is the information held by people who are willing to bet, in proportion to how much they are willing to bet, and neither of those quantities is the same as how much a person knows. A market is a weighted average of confident opinion, and confidence is cheaper to fake than knowledge. " +
    "The distortion has a shape and the shape is not symmetrical. On questions where the answer will be obvious within a week, the market is excellent, because a trader who is wrong is corrected by events rather than by an argument. On questions that resolve in five years, the same trader can hold a bad position for a long time and be rewarded for holding it if the position happens to be popular. Being early and wrong is indistinguishable from being early and right until the resolution date, and in the interval the market prices conviction rather than accuracy, because conviction is what shows up as volume. " +
    "This produces a selection effect that nobody intends. The participants who are most willing to take large positions on distant questions are those with the strongest views, and strong views on distant questions are not distributed evenly among people with the best information. A cautious expert with genuine knowledge of a slow-moving process has little to gain from a position that may not settle before he retires, and much to lose in reputation if it settles badly. The trader with a thesis and a following has the opposite calculation. The market's most heavily weighted voices on precisely the questions where information is hardest to obtain are therefore selected for confidence rather than for knowledge, and the mechanism that corrects this is the one thing the questions do not have: time. " +
    "There is an obvious defence and it is partly right. Markets can be scored, and a record of predictions scored over many questions is exactly the instrument that disciplines the overconfident participant. A trader who is loudly wrong repeatedly will be discounted by others who remember. This is real, and it is the strongest thing that can be said for the mechanism, and it does not reach the problem described above. The scoring works across a career. The distortion operates within a question, and the questions that matter most are the ones asked once. " +
    "None of this is an argument for ignoring markets. A price is a better summary of dispersed opinion than any single expert, and on near-term questions there is nothing that performs as well. The point is narrower: the market's own theory of itself says that it converts opinion into information, and on distant questions it converts confidence into a number that is read as information by people who have not asked how far away the resolution is.";

  var PASSAGE_ADV_RC_08_B =
    "A conservation area is a promise that a street will not change much, and the promise is made by people who have just finished liking it. The liking is not incidental to the instrument; it is the reason the instrument exists. A street becomes protected when it is old enough to be interesting, well-off enough to have been maintained, and threatened enough for somebody to organise. All three conditions select for a particular state of the street, and the state selected is the one that happened to be there when the organising began. " +
    "This has a consequence that is awkward to state in a planning meeting. The area is protected against the wrong thing. What threatens a street over a generation is usually not a developer with a proposal, which can be argued with in public, but the ordinary economics of the people who live in it: rents, repairs, the cost of keeping a roof sound, the decision of a family to stay or to leave. A rule that freezes the appearance of a place while doing nothing about who can afford to remain in it protects the photograph and not the thing photographed. " +
    "The result is familiar enough to have a name in most cities that have tried it. The protected street becomes more desirable because it has been protected, the desirability raises rents, the people who made it desirable leave, and the businesses that served them are replaced by businesses that serve visitors. At the end of the process the street looks exactly as the campaign intended and contains almost none of the people who campaigned. Nobody decided this. Each step was taken by somebody who wanted the street to stay as it was, and each step was consistent with that wish, which is why the outcome is so difficult to argue against while it is happening. " +
    "There is a version of the instrument that tries to answer this, and it is more intrusive than the original. It protects the buildings and also the tenancies: rent limits, a requirement that a proportion of the housing remain at the old rents, a rule about what a shop may be replaced with. This is unpopular with almost everybody. Owners dislike the limits on value, planners dislike the extra machinery, and the campaigners who spent a decade protecting a street discover that they have taken on the management of its residents' leases. " +
    "The honest choice is therefore between two imperfect instruments, not between protection and indifference. A rule about appearance is cheap, popular, easy to administer and largely beside the point. A rule about tenancies is expensive, contested and actually about the thing that campaigns say they are about. Most cities choose the first and describe it as the second, and the description is the part that does the damage, because it makes the question of who can afford to stay look like a question that has already been answered.";

  /* ---------------- adv-rc-08 ---------------- */
  BANK["rca8-a1"] = {
    id: "rca8-a1",
    topic: "Reading Comprehension — Purpose",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The passage is chiefly concerned with",
    options: [
      "the selection effects in a market that determine who chooses to become a full-time trader",
      "why a mechanism that summarises opinion well does so less well as resolution recedes",
      "how prediction markets should be regulated so that their prices can be trusted",
      "the legal and ethical questions raised by allowing people to bet on public events"
    ],
    answer: 1,
    explanation:
      "Key Concept: The subject is a limit that varies with time to resolution. Regulation and trader careers are supporting material." + "\n" +
      "Step-by-Step Solution: The passage separates near-term from distant questions in the second paragraph and never abandons that distinction. Its closing sentence states the limit in exactly those terms." + "\n" +
      "Exam Trap: Ethics and legality are not discussed. Who becomes a trader matters only as a selection effect on distant questions, not as a subject in itself. No regulatory proposal is made anywhere.",
    evidence: "on distant questions it converts confidence into a number that is read as information",
    passage: PASSAGE_ADV_RC_08_A
  };

  BANK["rca8-a2"] = {
    id: "rca8-a2",
    topic: "Reading Comprehension — Inference",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The passage suggests that volume is a misleading signal of information quality because",
    options: [
      "most participants in such markets are not professionally trained",
      "traders who take large positions are usually less well informed than the small ones",
      "taking a position reflects conviction, which is not the same as knowledge",
      "markets reward accuracy only when the date of resolution is close at hand"
    ],
    answer: 2,
    explanation:
      "Key Concept: Volume measures how strongly someone holds a view and how much he will stake on it. The passage's first paragraph says confidence is cheaper to fake than knowledge, and the third carries that through to weighting." + "\n" +
      "Step-by-Step Solution: The market is a weighted average in which the weights are stakes. The second paragraph then says that in the interval before resolution the market prices conviction, because conviction is what appears as volume. Both sentences point at the same mismatch." + "\n" +
      "Exam Trap: The passage never compares the information of large and small traders. It says markets reward holding a popular position during the interval, not that they reward accuracy only at short horizons. Professional status is not mentioned.",
    evidence: "conviction is what shows up as volume",
    passage: PASSAGE_ADV_RC_08_A
  };

  BANK["rca8-a3"] = {
    id: "rca8-a3",
    topic: "Reading Comprehension — Why Mention",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author contrasts a cautious expert with a trader who has a thesis and a following in order to",
    options: [
      "show that the incentive to take a slow position selects for confidence, not knowledge",
      "argue that reputation ought to play no part whatsoever in how predictions are weighted",
      "demonstrate that markets work considerably better when participation is broad",
      "criticise experts for failing to take part in any form of public forecasting at all"
    ],
    answer: 0,
    explanation:
      "Key Concept: The pair is a selection argument. Two people with different exposure to reputation face opposite incentives, and the market keeps the one whose incentives favour taking the position." + "\n" +
      "Step-by-Step Solution: Note the structure: the expert's calculation is set out first, then the trader's, and the sentence that follows draws the selection conclusion. The contrast exists to make that conclusion inevitable." + "\n" +
      "Exam Trap: The passage does not urge experts to participate. It observes that reputation enters the calculation rather than arguing it should not. Broad participation is never recommended and would not help on this argument.",
    evidence: "The market's most heavily weighted voices on precisely the questions where information is hardest to obtain are therefore selected for confidence",
    passage: PASSAGE_ADV_RC_08_A
  };

  BANK["rca8-a4"] = {
    id: "rca8-a4",
    topic: "Reading Comprehension — EXCEPT",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "All of the following are claims the passage makes EXCEPT:",
    options: [
      "a trader holding a popular position on a distant question is likely to be penalised before it resolves",
      "the correction supplied by scoring operates over a longer horizon than the distortion it is meant to fix",
      "a market price summarises dispersed opinion better than any individual expert can",
      "scoring a trader's record across a large number of questions disciplines overconfidence"
    ],
    answer: 0,
    explanation:
      "Key Concept: Three options restate the passage. The exception reverses the second paragraph: a popular position on a distant question is rewarded during the interval, not penalised." + "\n" +
      "Step-by-Step Solution: The second paragraph says the market prices conviction in the interval, which is why volume grows. The fourth paragraph concedes that scoring works across a career while the distortion operates within a question. The exception contradicts the first of those." + "\n" +
      "Exam Trap: The other three are close paraphrases: the closing paragraph on dispersed opinion, and the fourth paragraph on scoring records and on the mismatch of horizons.",
    evidence: "Being early and wrong is indistinguishable from being early and right until the resolution date",
    passage: PASSAGE_ADV_RC_08_A
  };

  BANK["rca8-a5"] = {
    id: "rca8-a5",
    topic: "Reading Comprehension — Weaken",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which one of the following, if true, would most weaken the author's argument?",
    options: [
      "The reputation of a forecaster is affected by his record across all questions, not by any single one",
      "Markets on distant questions attract fewer participants than markets on near-term ones",
      "Traders who take large positions on distant questions tend to be institutions rather than private individuals",
      "Distant questions are resolved by a few identifiable events that traders can research in advance"
    ],
    answer: 3,
    explanation:
      "Key Concept: The mechanism needs the interval to be genuinely uninformative, so that conviction can stand in for knowledge. If the events that will resolve a distant question can be researched now, the interval loses its blindness and the argument's engine stalls." + "\n" +
      "Step-by-Step Solution: Ask what the distortion depends on. It depends on the resolution being too far away for events to correct anyone. An option that makes distant questions researchable in the present removes that dependence for exactly the questions in dispute." + "\n" +
      "Exam Trap: Institutional traders could be more or less confident, which does not touch the mechanism. Reputation across all questions is the defence the author has already conceded and shown to be too slow. Fewer participants is consistent with the argument and may strengthen it.",
    evidence: "the same trader can hold a bad position for a long time and be rewarded for holding it if the position happens to be popular",
    passage: PASSAGE_ADV_RC_08_A
  };

  BANK["rca8-a6"] = {
    id: "rca8-a6",
    topic: "Reading Comprehension — Tone",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author's attitude towards prediction markets is best described as",
    options: [
      "puzzled, since the passage never explains why markets are used at all for questions that are distant",
      "hostile, treating the use of markets as a mistake that any serious institution ought to abandon",
      "enthusiastic, since the passage concedes that nothing performs as well",
      "accepting of their value within a stated range, rejecting the general claim"
    ],
    answer: 3,
    explanation:
      "Key Concept: The limits are drawn deliberately: a price beats any single expert and nothing beats it near-term. What is rejected is the general claim that opinion becomes information regardless of horizon." + "\n" +
      "Step-by-Step Solution: Three signals. The final paragraph opens by refusing the strong reading of the critique, the near-term case is granted without qualification, and the objection is described as narrower than it might appear. That is acceptance within a range, not hostility or enthusiasm." + "\n" +
      "Exam Trap: Hostility contradicts the concession in the same paragraph. Enthusiasm ignores the correction that follows it. The passage explains the phenomenon it describes, so puzzlement is the wrong description.",
    evidence: "None of this is an argument for ignoring markets",
    passage: PASSAGE_ADV_RC_08_A
  };

  BANK["rca8-b1"] = {
    id: "rca8-b1",
    topic: "Reading Comprehension — Purpose",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The passage is primarily an argument about",
    options: [
      "the architectural standards that a conservation area should be required to meet",
      "the economic interests that make owners oppose limits on rents in protected streets",
      "the superiority of rent regulation over planning controls as a means of preserving a neighbourhood",
      "what a rule protecting appearance can and cannot achieve, and the cost of pretending otherwise"
    ],
    answer: 3,
    explanation:
      "Key Concept: The subject is the gap between what the instrument does and what it is said to do. The recommendation is neither instrument but honesty about which one is being used." + "\n" +
      "Step-by-Step Solution: Each paragraph narrows the same question: what the instrument selects for, what it fails to protect, what follows, what a stronger version would cost, and finally which choice is actually on offer." + "\n" +
      "Exam Trap: Architectural standards are not discussed. Owners' opposition appears as one obstacle to the stronger instrument, not as the subject. The passage does not prefer rent regulation; it says the choice is between two imperfect instruments.",
    evidence: "Most cities choose the first and describe it as the second, and the description is the part that does the damage",
    passage: PASSAGE_ADV_RC_08_B
  };

  BANK["rca8-b2"] = {
    id: "rca8-b2",
    topic: "Reading Comprehension — Inference",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The passage implies that the three conditions for a street becoming protected are jointly problematic because",
    options: [
      "each selects for a state of the street already produced by an earlier process",
      "they make protection available only to streets in the wealthier parts of a city",
      "they require organisers who are willing to spend a decade on a campaign",
      "they ensure that the protected streets are also the oldest in the city by some distance"
    ],
    answer: 0,
    explanation:
      "Key Concept: The sentence says it directly: the conditions select. Old enough to be interesting, maintained enough to survive and threatened enough to organise are all outcomes of prior processes rather than neutral facts about a place." + "\n" +
      "Step-by-Step Solution: Read the list and the sentence that closes the paragraph. The state being protected is the state that happened to exist when organising began, which makes the instrument a snapshot of a process rather than a rule about buildings." + "\n" +
      "Exam Trap: Wealth is mentioned only of the street, not of the city. Campaign duration appears later as a cost of the stronger instrument. Age is one condition among three, and the passage does not say protected streets are the oldest.",
    evidence: "All three conditions select for a particular state of the street",
    passage: PASSAGE_ADV_RC_08_B
  };

  BANK["rca8-b3"] = {
    id: "rca8-b3",
    topic: "Reading Comprehension — Why Mention",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author says that a rule freezing appearance 'protects the photograph and not the thing photographed' in order to",
    options: [
      "argue that photography has distorted how planners understand old streets",
      "suggest that appearance is of very little importance compared with the buildings themselves",
      "distinguish preserving how a place looks from keeping it inhabited",
      "show that conservation areas are typically designated on the basis of old images"
    ],
    answer: 2,
    explanation:
      "Key Concept: The image carries the distinction the paragraph is built on: the visible surface is preserved, and the arrangements that produced it are not." + "\n" +
      "Step-by-Step Solution: The sentence before the image names the real threat - rents, repairs, the cost of a roof, a family's decision to stay. The sentence after draws the conclusion about appearance and affordability. The photograph is a way of naming the first of those without the second." + "\n" +
      "Exam Trap: Photography's influence on planning is not a theme. The passage does not rank appearance below buildings; it says appearance is not the same as occupancy. Designation by old images is invented.",
    evidence: "A rule that freezes the appearance of a place while doing nothing about who can afford to remain in it",
    passage: PASSAGE_ADV_RC_08_B
  };

  BANK["rca8-b4"] = {
    id: "rca8-b4",
    topic: "Reading Comprehension — EXCEPT",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "All of the following are claims the passage makes EXCEPT:",
    options: [
      "the process by which a protected street changes composition is a result of many small decisions",
      "campaigners who protect a street are usually unwilling to take on the management of tenancies",
      "the instrument that protects tenancies is more intrusive than the one that protects appearance",
      "a protected street becomes more desirable because it has been protected"
    ],
    answer: 1,
    explanation:
      "Key Concept: The passage says campaigners discover they have taken on that management. It does not say they refuse it, and the discovery is presented as a consequence rather than as a refusal." + "\n" +
      "Step-by-Step Solution: The third paragraph describes each step as taken by someone who wanted the street unchanged, which is the many-small-decisions claim. The fourth paragraph calls the tenancy instrument more intrusive. The third paragraph gives desirability as the first step of the sequence." + "\n" +
      "Exam Trap: The remaining option adds unwillingness. What the passage reports is surprise at the scope of the role, which is weaker than a refusal and is placed among the reasons the stronger instrument is unpopular rather than among the campaigners' own objections.",
    evidence: "the campaigners who spent a decade protecting a street discover that they have taken on the management of its residents' leases",
    passage: PASSAGE_ADV_RC_08_B
  };

  BANK["rca8-b5"] = {
    id: "rca8-b5",
    topic: "Reading Comprehension — Weaken",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which one of the following, if true, would most weaken the author's central claim about what a conservation area achieves?",
    options: [
      "Conservation status in most cities is accompanied by rent limits and requirements on shop replacement",
      "Protected streets in most cities have lost population more slowly than comparable unprotected streets",
      "Planning authorities rarely have the staff to enforce the appearance rules they adopt",
      "Some conservation areas are designated in streets where residents rent rather than own their homes"
    ],
    answer: 1,
    explanation:
      "Key Concept: The central claim is that appearance protection leaves composition to the market, with displacement as the result. An option showing that protected streets retain residents better than comparable unprotected ones removes the predicted consequence." + "\n" +
      "Step-by-Step Solution: The argument predicts a specific outcome: desirable, rising rents, original residents leaving. A comparison group is the cleanest test of a prediction of that kind, and an option showing the predicted outcome does not occur undermines the claim directly." + "\n" +
      "Exam Trap: Renters living in a protected street is consistent with the mechanism and does not block it. Rent limits accompanying designation describe a different instrument from the one the passage is criticising. Weak enforcement bears on appearance rather than on who can afford to stay.",
    evidence: "the people who made it desirable leave, and the businesses that served them are replaced",
    passage: PASSAGE_ADV_RC_08_B
  };

  BANK["rca8-b6"] = {
    id: "rca8-b6",
    topic: "Reading Comprehension — Application",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which situation most closely parallels the structure the passage identifies?",
    options: [
      "A museum keeps a collection intact by refusing all loans, and in time the collection is seen by nobody at all",
      "A government subsidises an industry to preserve jobs, and the subsidy is later withdrawn",
      "A town protects a famous view, and the farms that maintained it are sold as holiday homes",
      "A firm freezes its product design to keep a loyal customer base, and then loses those customers to cheaper rivals"
    ],
    answer: 2,
    explanation:
      "Key Concept: The structure is: an instrument preserves a surface, the surface attracts demand, demand displaces the activity that produced the surface, and the surface survives without its cause." + "\n" +
      "Step-by-Step Solution: Check each option for all four elements. The view is preserved, the view attracts buyers, the buyers displace the farms, and the view remains while the farming that made it stops. That is the same loop with a different surface." + "\n" +
      "Exam Trap: The first two are losses caused by the protective act itself, without displacement of the thing that produced the protected quality. The fourth is a policy being reversed, which involves no feedback from desirability to composition.",
    evidence: "the people who made it desirable leave, and the businesses that served them are replaced by businesses that serve visitors",
    passage: PASSAGE_ADV_RC_08_B
  };

  var PASSAGE_ADV_RC_09_A =
    "Every institution that publishes a performance figure eventually discovers that the figure and the purpose have come apart, and the discovery is usually reported as a scandal when it is closer to an inevitability. The mechanism is simple enough. A thing that is hard to measure is replaced by a thing that is easy to measure and correlated with it. Once the replacement is published, it stops being correlated, because people now optimise the replacement rather than the thing it once tracked. " +
    "What makes this hard to fix is that every step in it was defensible at the time, and the people taking the steps were not confused about what they were doing. The measure was chosen because it was observable and the alternative was not; publishing it was an improvement on publishing nothing; responding to it was rational for anyone whose funding followed the number. Nobody in the chain chose to detach the figure from its purpose, and each link in the chain would have been worse if it had been left alone. " +
    "The standard remedy is to use several measures instead of one, and it fails for a reason that is not often stated. Multiple measures do not restore the unmeasured thing; they create several new targets, each with its own optimising pressure, and the sum of them is not the purpose either. An organisation tracked on five indicators has five ways to look successful and one additional way to be gamed, because the trade-offs between the indicators are now decisions that someone can make in his own favour. " +
    "A better remedy is less popular because it sounds like giving up, and in a sense it is giving something up: the comfort of a single number that can be read and acted on without further thought. It is to stop publishing the measure as a verdict and start publishing it as an input, which means attaching to every figure a statement of what it does not capture and who decided that this was acceptable. This is not decoration. A figure published with its exclusions attached cannot be read as a verdict, and the reader who wants to treat it as one has to argue with the exclusions rather than ignore them. " +
    "The cost is real and it falls on the institution rather than on the reader. A published exclusion is a standing admission that the thing being measured is not the thing that matters, and institutions dislike nothing more than a permanent public record of their own proxy. What they usually publish instead is a note about methodology, which is not the same thing: it describes how the number was produced and leaves unstated what the number leaves out. The distinction between those two documents is the whole of the argument.";

  var PASSAGE_ADV_RC_09_B =
    "Professional training has always contained more than the skill it claims to teach, and the surplus is not waste. A law student learns to read a contract and also learns, by watching, how a partner behaves when a client is wrong. An apprentice surgeon learns a procedure and also learns when to stop and ask. These second lessons are not in any syllabus because nobody knows how to write them down, and they are not optional because a practitioner who has only the first has learned a dangerous half of the trade. " +
    "The structure of that surplus is worth stating precisely, because it explains why it is so easily destroyed. It is transmitted by exposure, in volume, at close range, and mostly from people who are not trying to teach. It is learned from the way an experienced person behaves in an ordinary case rather than from any explanation of how to behave in a hard one. That has an uncomfortable consequence: the surplus is a by-product of the volume of ordinary work, and it disappears if the ordinary work disappears, even if every formal element of the training remains exactly as it was. " +
    "Which is what the efficiencies do, one at a time, each with a good reason. The routine work is the part that can be standardised, delegated or automated, so it is the part that goes first, and the saving is measurable in the only currency an institution can report. What does not appear in the report is that the routine work was the medium in which the surplus travelled. A trainee who spends his years on the exceptional cases, supported by tooling that handles the ordinary ones, is being given the interesting half of the education and none of the part that made the interesting half legible. " +
    "This is not an argument against efficiency, and it would be a poor one if it were. The savings are genuine and the work that was automated was often tedious rather than formative. The claim is narrower and harder to act on: the loss is invisible at the point where it is incurred, because the people who could notice it are the people who received the older training and are still in post. " +
    "That gives the problem a schedule, and the schedule is the reason the problem is so rarely acted on while it can still be acted on. For about a decade, nothing appears wrong, because the senior practitioners were trained under the old arrangement and carry the surplus in their own habits. Then they retire, and the shortage arrives all at once, and it is diagnosed as a defect in the new cohort rather than as the predictable result of having removed the medium. The diagnosis is convenient because the evidence for it is real: the younger practitioners genuinely cannot do the thing, and the reason is genuinely not their fault.";

  /* ---------------- adv-rc-09 ---------------- */
  BANK["rca9-a1"] = {
    id: "rca9-a1",
    topic: "Reading Comprehension — Purpose",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The passage is chiefly concerned with",
    options: [
      "why a published measure detaches from its purpose, and what publishing differently would take",
      "the reasons that institutions prefer to publish methodology notes rather than raw figures",
      "the political consequences of publishing misleading statistics about the performance of public institutions",
      "the methodological errors that make a single performance indicator unreliable"
    ],
    answer: 0,
    explanation:
      "Key Concept: The argument is about detachment and about the remedy of publication with exclusions. Statistics and methodology notes are the materials it works with." + "\n" +
      "Step-by-Step Solution: The first paragraph states the mechanism, the middle paragraphs dispose of the obvious remedy, and the last two argue for one specific change in what gets published alongside a number." + "\n" +
      "Exam Trap: Political consequences are not discussed. Methodological error is explicitly denied: every step was defensible. Methodology notes appear as the inadequate alternative, not as the subject.",
    evidence: "it stops being correlated, because people now optimise the replacement",
    passage: PASSAGE_ADV_RC_09_A
  };

  BANK["rca9-a2"] = {
    id: "rca9-a2",
    topic: "Reading Comprehension — Inference",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author claims that the mechanism is closer to an inevitability than to a scandal because",
    options: [
      "no measure can be found that correlates with what institutions actually care about",
      "institutions have always been willing to mislead the public about their performance",
      "the people who design measures are rarely the people who are held to them",
      "each step in the chain was the best available choice at the moment it was taken"
    ],
    answer: 3,
    explanation:
      "Key Concept: The inevitability is structural, not moral. The claim is that every decision was defensible when taken, which makes the outcome a product of a sequence rather than of anyone's intention." + "\n" +
      "Step-by-Step Solution: The second paragraph is built as a list of defensible steps followed by the sentence that draws the conclusion. If each link would have been worse left alone, then the detachment is not attributable to a choice anyone could have made differently." + "\n" +
      "Exam Trap: Deliberate misleading is excluded by the phrase 'closer to an inevitability'. Separation of designer and subject is never mentioned. The fourth option is stronger than the passage, which says a measure was chosen because it was observable, not that no correlated measure exists.",
    evidence: "Nobody in the chain chose to detach the figure from its purpose, and each link in the chain would have been worse if it had been left alone",
    passage: PASSAGE_ADV_RC_09_A
  };

  BANK["rca9-a3"] = {
    id: "rca9-a3",
    topic: "Reading Comprehension — Why Mention",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author describes the institution's discomfort at a 'permanent public record of their own proxy' in order to",
    options: [
      "criticise institutions for being more concerned with reputation than with performance",
      "argue that proxy measures should be published anonymously",
      "identify the cost that explains why the better remedy is not adopted",
      "show that methodology notes are written in bad faith"
    ],
    answer: 2,
    explanation:
      "Key Concept: The sentence introduces a cost and the paragraph follows it with what institutions do instead. Its function is explanatory: the cost accounts for the choice, and the choice explains the substitute document." + "\n" +
      "Step-by-Step Solution: Read the sentence before and the sentence after. The cost is named, then the substitute practice is described, then the distinction between the two documents is called the whole of the argument. The discomfort is doing the work of explaining an institutional preference." + "\n" +
      "Exam Trap: Criticism of reputation-seeking is a possible tone but not the function of the sentence, which is to explain a cost. Anonymity is never proposed. The passage says the methodology note describes production and leaves exclusions unstated, which is a distinction of content rather than an allegation of bad faith.",
    evidence: "The cost is real and it falls on the institution rather than on the reader",
    passage: PASSAGE_ADV_RC_09_A
  };

  BANK["rca9-a4"] = {
    id: "rca9-a4",
    topic: "Reading Comprehension — EXCEPT",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "All of the following are claims the passage makes EXCEPT:",
    options: [
      "the trade-offs between several indicators become decisions someone can make in his own favour",
      "using several measures removes the pressure to optimise any single one",
      "a measure is usually chosen because it can be observed rather than because it is complete",
      "publishing an imperfect measure may still be better than publishing nothing"
    ],
    answer: 1,
    explanation:
      "Key Concept: The passage says multiple measures multiply the pressure rather than removing it. The exception states the opposite." + "\n" +
      "Step-by-Step Solution: The first three options are paraphrases of the second paragraph, which calls each step defensible and publishing an improvement. The third paragraph then says five indicators give five ways to look successful and add one way to game the system." + "\n" +
      "Exam Trap: The remaining option reverses the third paragraph. That paragraph's whole purpose is to explain why the obvious remedy fails, and its first sentence is that multiple measures do not restore the unmeasured thing.",
    evidence: "they create several new targets, each with its own optimising pressure",
    passage: PASSAGE_ADV_RC_09_A
  };

  BANK["rca9-a5"] = {
    id: "rca9-a5",
    topic: "Reading Comprehension — Weaken",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which one of the following, if true, would most weaken the author's proposed remedy?",
    options: [
      "Many readers already discount published performance figures before reading them",
      "Institutions that attach exclusions to a figure are consistently ranked lower by funders than those that do not",
      "Funders increasingly require a methodology note alongside any published figure",
      "Exclusions attached to a figure are usually written by the same team that chose the measure"
    ],
    answer: 3,
    explanation:
      "Key Concept: The remedy works because the exclusions force the reader to engage with what the figure omits. If the exclusions are written by the people with an interest in the figure looking complete, they will not do that work, and the remedy becomes a formality." + "\n" +
      "Step-by-Step Solution: Identify the mechanism the remedy depends on: a reader who must argue with a stated exclusion. Then find the option that breaks the link between the exclusion and the reader. Authorship by the measure's own designers breaks it cleanly." + "\n" +
      "Exam Trap: Reader cynicism would weaken the need for the remedy rather than the remedy itself, and it is not established that cynicism is informed. Funder rankings would explain why institutions resist, which the passage already concedes. A methodology note requirement is the inadequate alternative the passage is arguing against.",
    evidence: "the reader who wants to treat it as one has to argue with the exclusions rather than ignore them",
    passage: PASSAGE_ADV_RC_09_A
  };

  BANK["rca9-a6"] = {
    id: "rca9-a6",
    topic: "Reading Comprehension — Tone",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author's attitude towards the institutions described is best characterised as",
    options: [
      "sympathetic to the point of excusing the substitution entirely",
      "detached, since the passage sets out a mechanism without passing judgement on any institution",
      "impatient with their preference for reputation over accuracy",
      "understanding of the pressures on them, precise about the document they substitute"
    ],
    answer: 3,
    explanation:
      "Key Concept: The tone explains rather than denounces. The pressures are set out as real and the criticism is confined to a specific textual difference between two documents." + "\n" +
      "Step-by-Step Solution: Three signals: every step is called defensible, the cost is called real, and the criticism lands on the distinction between exclusions and a methodology note. Explanation plus one precise objection is the accurate description." + "\n" +
      "Exam Trap: Impatience would not concede that each step was defensible. Excusing would not call the distinction the whole of the argument. Purely detached would not say what the substitute document leaves unstated.",
    evidence: "and institutions dislike nothing more than a permanent public record of their own proxy",
    passage: PASSAGE_ADV_RC_09_A
  };

  BANK["rca9-b1"] = {
    id: "rca9-b1",
    topic: "Reading Comprehension — Purpose",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The passage is primarily an argument about",
    options: [
      "why the unstated part of training is destroyed by efficiencies that look harmless",
      "the declining quality of apprenticeships compared with formal education",
      "the retirement of senior practitioners and its effect on institutional memory",
      "the failure of professional syllabuses to include any serious ethical instruction at all"
    ],
    answer: 0,
    explanation:
      "Key Concept: The subject is a by-product that disappears when its medium is removed, and the argument is about the timing of that disappearance." + "\n" +
      "Step-by-Step Solution: The first two paragraphs describe the surplus and its mode of transmission, the third explains its removal, the fourth concedes the efficiency case, and the fifth gives the schedule of the loss." + "\n" +
      "Exam Trap: Ethics appears only as an example of what is caught by watching. Apprenticeship quality is the thing being explained rather than the subject. Retirement is the mechanism by which the loss becomes visible, not the argument.",
    evidence: "the surplus is a by-product of the volume of ordinary work",
    passage: PASSAGE_ADV_RC_09_B
  };

  BANK["rca9-b2"] = {
    id: "rca9-b2",
    topic: "Reading Comprehension — Inference",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The passage implies that the second lessons are not optional because",
    options: [
      "they cannot be assessed and so cannot be certified in any other way",
      "professional bodies require evidence of them before licensing a practitioner",
      "a practitioner with only the skill has learned an unsafe half of the trade",
      "they are the part of the training that clients are most willing to pay a premium for"
    ],
    answer: 2,
    explanation:
      "Key Concept: The passage says the surplus is necessary, not that it is required by a regulator. Its ground is that the half without it is dangerous." + "\n" +
      "Step-by-Step Solution: Read the sentence that contains 'not optional' and the clause that follows it. The justification given is about the adequacy of the practitioner rather than about any external requirement." + "\n" +
      "Exam Trap: Licensing requirements are never mentioned. Willingness to pay is never mentioned. The fourth option inverts the passage: they cannot be written down, which is why they are transmitted by exposure rather than why they are mandatory.",
    evidence: "a practitioner who has only the first has learned a dangerous half of the trade",
    passage: PASSAGE_ADV_RC_09_B
  };

  BANK["rca9-b3"] = {
    id: "rca9-b3",
    topic: "Reading Comprehension — Why Mention",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author specifies that the lessons are learned 'mostly from people who are not trying to teach' in order to",
    options: [
      "explain why formal instruction cannot preserve the surplus once the work is gone",
      "show that trainees learn more from their peers than from their seniors",
      "criticise senior practitioners for neglecting the teaching duties that come with the role",
      "argue that teaching ought to be made a formal part of every senior practitioner's role"
    ],
    answer: 0,
    explanation:
      "Key Concept: The phrase locates transmission in ordinary exposure rather than in instruction, which is why removing the exposure cannot be compensated by adding classes." + "\n" +
      "Step-by-Step Solution: Follow the sentence to its conclusion: the surplus travels in volume at close range from people not intending to teach. The third paragraph then says the routine work was the medium, and a medium is not replaced by a syllabus." + "\n" +
      "Exam Trap: Neglect is not alleged; the point is that transmission does not depend on intent. Making teaching formal is the kind of substitution the passage says will not work. Peer learning is not discussed.",
    evidence: "the surplus is a by-product of the volume of ordinary work",
    passage: PASSAGE_ADV_RC_09_B
  };

  BANK["rca9-b4"] = {
    id: "rca9-b4",
    topic: "Reading Comprehension — EXCEPT",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "All of the following are claims the passage makes EXCEPT:",
    options: [
      "the people best placed to notice the loss are those who received the older training",
      "the loss becomes visible immediately in the performance of new practitioners",
      "the routine work that transmits the surplus is often tedious rather than formative",
      "the savings from removing routine work are genuine"
    ],
    answer: 1,
    explanation:
      "Key Concept: The passage is explicit that the loss is invisible at the point where it is incurred. The exception states the opposite." + "\n" +
      "Step-by-Step Solution: The fourth paragraph concedes tedium and the genuineness of savings. The sentence after it says the loss is invisible because the people who could notice it were trained under the older arrangement. The fifth paragraph then gives the decade." + "\n" +
      "Exam Trap: The remaining option compresses the schedule the passage is at pains to draw out. Visibility arriving at once is the retirement event, and even then it is misdiagnosed rather than recognised.",
    evidence: "For about a decade, nothing appears wrong",
    passage: PASSAGE_ADV_RC_09_B
  };

  BANK["rca9-b5"] = {
    id: "rca9-b5",
    topic: "Reading Comprehension — Weaken",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which one of the following, if true, would most weaken the author's argument?",
    options: [
      "Trainees in the automated institutions report spending more time on exceptional cases than their predecessors did",
      "Some institutions have begun recording senior practitioners handling ordinary cases for training purposes",
      "The savings from automation have been smaller than the institutions predicted",
      "Institutions that automated routine work most thoroughly have also expanded their formal training programmes"
    ],
    answer: 1,
    explanation:
      "Key Concept: The argument is that the medium of ordinary work is required and cannot be replaced. If the exposure can be recorded and replayed, the medium survives the removal of the work, and the predicted loss does not follow." + "\n" +
      "Step-by-Step Solution: The claim to attack is that the surplus dies with the volume of ordinary work. An option that preserves the exposure by another means leaves the mechanism intact but removes its consequence. The recordings do precisely that." + "\n" +
      "Exam Trap: Expanded formal training is the substitution the passage says will not work, so it supports the argument. More time on exceptional cases is exactly the condition the passage predicts is harmful. Smaller savings weaken the efficiency case, which the author has already conceded.",
    evidence: "It is transmitted by exposure, in volume, at close range",
    passage: PASSAGE_ADV_RC_09_B
  };

  BANK["rca9-b6"] = {
    id: "rca9-b6",
    topic: "Reading Comprehension — Application",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which situation most closely parallels the difficulty the passage identifies?",
    options: [
      "A firm documents its processes in a manual and then loses the staff who understood the manual",
      "A language school replaces conversation classes with grammar drills and finds that examination scores rise",
      "A family recipe is passed on by cooking alongside a grandmother, and the family stops cooking at home",
      "A hospital buys better diagnostic equipment but does not hire technicians to operate it"
    ],
    answer: 2,
    explanation:
      "Key Concept: The structure is a competence carried by daily practice at close range, which vanishes when the practice stops even though nothing was formally abolished." + "\n" +
      "Step-by-Step Solution: Check each option for the elements: an unstated competence, a medium of ordinary activity, and the medium ceasing without a decision to end the teaching. The kitchen case has all three and adds the same invisibility, since no one decided to lose the recipe." + "\n" +
      "Exam Trap: Rising examination scores is a substitution succeeding at what it measures, without loss of a by-product. Equipment without technicians is an incomplete purchase. A manual that outlives its readers is a documentation failure rather than a by-product disappearing with its medium.",
    evidence: "It is learned from the way an experienced person behaves in an ordinary case",
    passage: PASSAGE_ADV_RC_09_B
  };

  var PASSAGE_ADV_RC_10_A =
    "A standard is only useful if it is applied before the thing it judges is finished, and most of the standards a reader encounters are applied afterwards. A review, an audit, a retrospective all arrive when the work exists and the question has narrowed to whether it was done well. The distinction matters because the expensive errors are not made at that point. They are made earlier, when the shape of the problem was set, and by then each individual decision was reasonable enough that no reviewer would have flagged it. " +
    "This is the strongest case for a practice that is otherwise hard to defend. Any procedure that forces a team to write down, at the start, what it believes and what would show it to be wrong is expensive and feels like paperwork. It is also the only point in a project at which the assumption is still visible as an assumption rather than as a premise everybody shares. Once work is under way, the assumption has been absorbed into the design and no longer looks like something that could have been otherwise. " +
    "The evidence for this is easiest to see in the record of a failure. Reconstruct the decisions in the order they were taken and almost every one is defensible; reconstruct them from the end and the whole sequence looks like negligence. Neither reading is dishonest, and the difference between them is not hindsight in the loose sense. It is that the earlier reading has access to what the team knew and the later one has access only to what the outcome proves. A review conducted at the end is therefore structurally incapable of locating the error, because it can only grade the decisions against the result. " +
    "There is an objection worth taking seriously. Writing down assumptions at the start encourages a team to defend them later, and a documented assumption becomes a position rather than a question. This is a real cost and it is the reason the practice fails in many organisations. The version that works is narrower than the slogan: the document must record what would count as disconfirming evidence, in terms specific enough to check, and it must be consulted at fixed points rather than only at the end. " +
    "A document that says a project will succeed if adoption reaches a certain level, and is examined only when the project is over, has become a retrospective with better formatting. A document that says the same thing and is examined at three named points has changed the shape of the project, because at each point somebody has to decide whether the evidence has arrived. That difference - between a record and a checkpoint - is the whole of what such a procedure can offer, and it is more than it sounds.";

  var PASSAGE_ADV_RC_10_B =
    "Most accounts of institutional failure are written by people who were not there, and this shows up in a characteristic error. The account assumes that the people involved did not know what they know, and it explains the failure by a deficiency: they lacked the data, they lacked the expertise, they lacked the imagination to see what was coming. Sometimes this is true. More often the people involved knew a great deal and were prevented from acting on it by something the account has no category for. " +
    "What the account usually misses is that knowledge in an institution is not held in a place but distributed across roles, and the distribution is not random. The person who first notices the problem is usually the person with the least standing to raise it: the one closest to the machinery, the one who sees the anomaly because they see the ordinary case every day. The person with standing to act on it sees the summary, and the summary is produced by a process that was designed to remove exactly the kind of anomaly the first person noticed. " +
    "This is not a story about cowards, and telling it as one is the reason nothing changes. Nobody in the chain suppresses anything. The person at the machinery reports what he can in the form available, which is a form that has no field for what he noticed. The person with the summary receives figures that are accurate and incomplete in the same way. Each is behaving correctly, and the information is destroyed by the correctness of each, which is what makes the failure so hard to learn from: there is no decision to reverse. " +
    "Schemes meant to fix this usually fail for the same reason they are proposed. A channel for staff to report concerns assumes the difficulty is that nobody asked, and in most of these cases somebody did ask, in the ordinary course of the work, and the answer went into a system that could not carry it. What is needed is not a new channel but a change in what the existing ones are able to transmit, which is a duller and far more expensive proposition. " +
    "The practical implication is uncomfortable for anybody who writes these accounts, including this one. The value of a failure investigation lies less in what it concludes about the people involved than in what it reveals about the path a piece of information had to travel and where that path narrowed. A report that identifies a deficient individual has located a cause that can be corrected by replacing him. A report that identifies a narrowing has located a cause that will outlast everybody who was in the room.";

  /* ---------------- adv-rc-10 ---------------- */
  BANK["rca10-a1"] = {
    id: "rca10-a1",
    topic: "Reading Comprehension — Purpose",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The passage is chiefly concerned with",
    options: [
      "the psychology of teams that persist with a project long after the evidence against it is clear",
      "the administrative burden that documentation places on small organisations",
      "the relative merits of audits and of retrospective reviews as instruments of institutional accountability",
      "why when assumptions are recorded decides whether an error can be found later"
    ],
    answer: 3,
    explanation:
      "Key Concept: The subject is timing and what timing makes visible. Audits are the contrast case, not the topic, and nothing is said about organisational size." + "\n" +
      "Step-by-Step Solution: Each paragraph returns to the same claim: the earlier the record, the more the assumption can still be seen as one. The recommendation at the end is a specification of that claim rather than a separate argument." + "\n" +
      "Exam Trap: Persistence in a failing project is never discussed. Documentation burden is mentioned once, as the cost that makes the practice hard to defend, which is a concession rather than the subject.",
    evidence: "It is also the only point in a project at which the assumption is still visible as an assumption",
    passage: PASSAGE_ADV_RC_10_A
  };

  BANK["rca10-a2"] = {
    id: "rca10-a2",
    topic: "Reading Comprehension — Inference",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The passage implies that an end-of-project review cannot locate the error because",
    options: [
      "the people who conduct such reviews are usually senior to the people who made the original decisions",
      "the record of early decisions is usually lost by the time a review takes place",
      "reviewers are unwilling to criticise a decision that was entirely reasonable at the time it was taken",
      "it can only compare decisions with an outcome, not with what was known then"
    ],
    answer: 3,
    explanation:
      "Key Concept: The limitation is informational, not social. The reviewer has the outcome and not the contemporaneous knowledge, so the comparison available to him is the wrong one." + "\n" +
      "Step-by-Step Solution: The third paragraph draws the contrast directly: the earlier reading has access to what the team knew, the later one only to what the outcome proves. The sentence about structural incapacity follows from that, and the reason given is the comparison available." + "\n" +
      "Exam Trap: Seniority is never mentioned. The passage says the record can be reconstructed, which implies it survives. Unwillingness is not alleged; the point is that the reviewer cannot make a comparison he lacks the material for.",
    evidence: "it can only grade the decisions against the result",
    passage: PASSAGE_ADV_RC_10_A
  };

  BANK["rca10-a3"] = {
    id: "rca10-a3",
    topic: "Reading Comprehension — Why Mention",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author says that a documented assumption 'becomes a position rather than a question' in order to",
    options: [
      "show that teams become more committed to their assumptions than to their own results",
      "explain why most organisations record assumptions at the wrong time",
      "argue that assumptions should never be written down at any point in a project",
      "state the strongest objection to his proposal and then narrow it"
    ],
    answer: 3,
    explanation:
      "Key Concept: The sentence is the content of a conceded objection. What follows it is a narrowing of the proposal rather than an abandonment, which is the signature of a concession being answered." + "\n" +
      "Step-by-Step Solution: Read the paragraph as a unit. It introduces an objection, calls it real, says it explains why the practice fails, and then specifies a narrower version. The sentence about position and question is the objection, not the author's verdict." + "\n" +
      "Exam Trap: The passage recommends a narrower version of the practice, which rules out the first option. Commitment to assumptions over results is not claimed. The timing of recording is the passage's own point rather than the explanation of a mistake.",
    evidence: "There is an objection worth taking seriously",
    passage: PASSAGE_ADV_RC_10_A
  };

  BANK["rca10-a4"] = {
    id: "rca10-a4",
    topic: "Reading Comprehension — EXCEPT",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "All of the following are claims the passage makes EXCEPT:",
    options: [
      "expensive errors are usually made before a review can examine the work",
      "a documented assumption makes a project be defended rather than examined",
      "reconstructing decisions in the order taken makes them look defensible",
      "a document examined at three named points changes the shape of a project"
    ],
    answer: 1,
    explanation:
      "Key Concept: The passage says documentation encourages defence. It does not say the document predicts defence, which would make the objection a law rather than a risk." + "\n" +
      "Step-by-Step Solution: The first paragraph places the expensive errors early. The third says the reconstructed sequence looks defensible in order and negligent from the end. The fifth contrasts a document examined once with one examined at three points." + "\n" +
      "Exam Trap: The remaining option is the objection stated as a certainty about what a document will produce. The passage introduces it as a real cost and immediately describes a version that avoids it, which would be unnecessary if documentation simply caused defence.",
    evidence: "encourages a team to defend them later, and a documented assumption becomes a position",
    passage: PASSAGE_ADV_RC_10_A
  };

  BANK["rca10-a5"] = {
    id: "rca10-a5",
    topic: "Reading Comprehension — Weaken",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which one of the following, if true, would most weaken the author's proposal?",
    options: [
      "Teams often revise their recorded assumptions without recording that they have done so",
      "Organisations that adopt such documents complete fewer projects than those that do not",
      "Assumptions recorded at the start are usually written by the most junior member of the team",
      "The fixed points at which a document is examined tend to coincide with existing reporting deadlines"
    ],
    answer: 0,
    explanation:
      "Key Concept: The proposal's value is that a checkpoint forces a decision about whether disconfirming evidence has arrived. Undocumented revision removes the comparison the checkpoint depends on, leaving the document as a record of whatever the team now believes." + "\n" +
      "Step-by-Step Solution: Locate the mechanism. The checkpoint works by comparing what was expected with what has arrived. If the expectation can be altered silently, the comparison is available only in a form the team controls, and the procedure loses the property that made it worth its cost." + "\n" +
      "Exam Trap: Junior authorship does not affect whether the document is consulted. Coinciding with existing deadlines describes convenience rather than a defect. Fewer completed projects is a cost of the kind the author has already conceded.",
    evidence: "it must be consulted at fixed points rather than only at the end",
    passage: PASSAGE_ADV_RC_10_A
  };

  BANK["rca10-a6"] = {
    id: "rca10-a6",
    topic: "Reading Comprehension — Tone",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author's attitude towards the practice he recommends is best described as",
    options: [
      "sceptical, since the passage spends more space on its failures than its benefits",
      "enthusiastic, presenting documentation as a sufficient remedy for institutional error",
      "qualified, defending a narrow version of the practice while granting its costs",
      "resigned, recommending it because nothing better is available"
    ],
    answer: 2,
    explanation:
      "Key Concept: Both the cost and the limit are stated. The defence is of a specified version, and the closing sentence claims a modest but real value rather than a remedy." + "\n" +
      "Step-by-Step Solution: Three signals: the objection is called worth taking seriously, the working version is described as narrower than the slogan, and the final claim is bounded by the phrase 'the whole of what such a procedure can offer'. That is a qualified defence." + "\n" +
      "Exam Trap: Enthusiasm would not call the practice paperwork or grant that it fails in many organisations. Resignation would not say the gain is more than it sounds. Space spent on failures is a measure of the passage's honesty rather than its scepticism about the remedy it ends by defending.",
    evidence: "That difference - between a record and a checkpoint - is the whole of what such a procedure can offer, and it is more than it sounds",
    passage: PASSAGE_ADV_RC_10_A
  };

  BANK["rca10-b1"] = {
    id: "rca10-b1",
    topic: "Reading Comprehension — Purpose",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The passage is primarily an argument about",
    options: [
      "how the shape of an information path, not individual conduct, explains failure",
      "the inadequacy of the summaries that senior managers and boards receive about the work",
      "why failure investigations should be conducted by people who were present",
      "the reluctance of junior employees to report problems to their managers"
    ],
    answer: 0,
    explanation:
      "Key Concept: The subject is a path and its narrowing. Juniors and summaries are elements of the path rather than the argument, and the passage does not call for insiders to conduct investigations." + "\n" +
      "Step-by-Step Solution: The first paragraph rejects deficiency explanations, the second locates the problem in the distribution of knowledge, the third insists that no one misbehaved, and the last draws the implication for how investigations should be read." + "\n" +
      "Exam Trap: Reluctance to report is precisely what the passage says is not the problem. Summaries are one narrowing point rather than the subject. The passage's point about investigators concerns what they should look for, not who they should be.",
    evidence: "the information is destroyed by the correctness of each",
    passage: PASSAGE_ADV_RC_10_B
  };

  BANK["rca10-b2"] = {
    id: "rca10-b2",
    topic: "Reading Comprehension — Inference",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The passage suggests that a report identifying a deficient individual is attractive because",
    options: [
      "it names a cause that can be addressed by a single replaceable action",
      "individuals are usually the most reliable source of information about a failure",
      "senior managers prefer explanations that do not implicate their own systems",
      "it is easier to write than an account of a distributed process"
    ],
    answer: 0,
    explanation:
      "Key Concept: The attraction is stated as a property of the remedy: a deficient person implies a replacement, which is an available action. The passage contrasts that with a narrowing, which outlasts the people." + "\n" +
      "Step-by-Step Solution: Read the last paragraph's two sentences together. The first says a deficient individual is a cause correctable by replacement. The second says a narrowing is a cause that will outlast everybody in the room. The contrast explains the preference without attributing it to anyone's comfort." + "\n" +
      "Exam Trap: Ease of writing is not claimed. Individuals are described as a source of a partial report rather than as reliable. Managerial preference is an inference the passage does not make and does not need.",
    evidence: "has located a cause that can be corrected by replacing him",
    passage: PASSAGE_ADV_RC_10_B
  };

  BANK["rca10-b3"] = {
    id: "rca10-b3",
    topic: "Reading Comprehension — Why Mention",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The author describes the person closest to the machinery as having the least standing to raise a problem in order to",
    options: [
      "establish that junior staff understand machinery better than their managers do",
      "criticise institutions for routinely ignoring the views of their least senior members of staff",
      "show that useful knowledge and the authority to act on it sit far apart",
      "argue that reporting channels should bypass line management"
    ],
    answer: 2,
    explanation:
      "Key Concept: The sentence illustrates the non-random distribution announced in the same paragraph. Its function is to make the pattern concrete, not to recommend a remedy or to apportion blame." + "\n" +
      "Step-by-Step Solution: The paragraph's opening claim is that the distribution is not random. The example then shows the pattern: proximity to the anomaly and standing to act on it sit at opposite ends of the chain. The following sentences show how the report travels and where it narrows." + "\n" +
      "Exam Trap: Criticism of institutions for ignoring juniors is close to the deficiency story the passage is arguing against. Bypassing line management is a channel proposal of exactly the kind the fourth paragraph says fails. Comparative understanding is not claimed; the point is what each person can see.",
    evidence: "knowledge in an institution is not held in a place but distributed across roles, and the distribution is not random",
    passage: PASSAGE_ADV_RC_10_B
  };

  BANK["rca10-b4"] = {
    id: "rca10-b4",
    topic: "Reading Comprehension — EXCEPT",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "All of the following are claims the passage makes EXCEPT:",
    options: [
      "summaries are designed to remove the kind of anomaly that the closest observer notices",
      "the people involved in a failure are usually less well informed than their accounts suggest",
      "a channel for reporting concerns usually addresses a difficulty that was not the real one",
      "a form that has no field for an observation can destroy the observation without anyone suppressing it"
    ],
    answer: 1,
    explanation:
      "Key Concept: The passage's central claim is the reverse: the people involved usually knew more than the account credits them with. The exception restates the deficiency explanation the passage rejects." + "\n" +
      "Step-by-Step Solution: The first paragraph sets up the error and the second paragraph corrects it. The third paragraph supplies the form with no field. The second says the summary is produced by a process designed to remove that anomaly, and the fourth says a channel assumes nobody asked." + "\n" +
      "Exam Trap: The remaining option is the deficiency story in its usual form. It is exactly what the first paragraph identifies as the characteristic error of accounts written by people who were not there.",
    evidence: "More often the people involved knew a great deal and were prevented from acting on it",
    passage: PASSAGE_ADV_RC_10_B
  };

  BANK["rca10-b5"] = {
    id: "rca10-b5",
    topic: "Reading Comprehension — Weaken",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which one of the following, if true, would most weaken the passage's central claim?",
    options: [
      "Failure investigations into such events are usually commissioned several months after the event itself",
      "In most such failures, someone with standing to act had the information and declined to",
      "Summaries prepared for senior managers are often considerably more accurate than the raw reports they replace",
      "Staff who report concerns through existing channels rarely receive any response"
    ],
    answer: 1,
    explanation:
      "Key Concept: The claim is that the information is destroyed by correct behaviour at every step, leaving nothing to reverse. An option showing a person with the information and the authority who declined to act supplies exactly the decision the passage says does not exist." + "\n" +
      "Step-by-Step Solution: Identify what the argument needs: no one in the chain choosing wrongly. Then find the option that supplies a choosing. The first option does so at the one point where the passage insists there is nothing to find, which is what makes it decisive rather than merely relevant." + "\n" +
      "Exam Trap: Accurate summaries would reduce one narrowing point without restoring the claim about distributed knowledge. Unanswered reports describe a different failure from the one alleged, since the passage says the answer went into a system rather than that nobody replied. Late commissions concern investigations rather than the failure itself.",
    evidence: "there is no decision to reverse",
    passage: PASSAGE_ADV_RC_10_B
  };

  BANK["rca10-b6"] = {
    id: "rca10-b6",
    topic: "Reading Comprehension — Application",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Which situation most closely parallels the structure the passage identifies?",
    options: [
      "A firm's engineers are told to escalate concerns, and the escalation form is not available to them",
      "A bank's risk models are built by a team that never speaks to the traders whose positions they are measuring",
      "A safety complaint is logged for an annual review, and the machine fails in the interval",
      "A hospital's infection rates are reported every month to a board with no authority over ward practice"
    ],
    answer: 2,
    explanation:
      "Key Concept: The structure is: a correct observation enters an existing channel, the channel cannot carry it, and no one has misbehaved. The log case has all three, with the added feature that the information was filed properly and still arrived too late." + "\n" +
      "Step-by-Step Solution: Compare each option against the elements. The complaint is made, the log is the ordinary channel, the annual review is the designed cadence, and the failure is the consequence of the path rather than of any individual's choice." + "\n" +
      "Exam Trap: The board with no authority is a separation of authority from information, which is close but lacks a reporting act that is correct and ineffective. The unavailable form is an obstacle, not a channel that removes what it cannot carry. The separated team is an absence of communication rather than a correct report narrowed by a system.",
    evidence: "The person at the machinery reports what he can in the form available, which is a form that has no field for what he noticed",
    passage: PASSAGE_ADV_RC_10_B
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

  var GROUP = 'Advanced RC';
  var BLURB = 'Two passages of six, 20 minutes, +4 / \u22121 \u2014 the exam block shape, pitched harder: longer arguments, denser options, one decisive clause per question.';

  var SETS = [
    {
      id: 'adv-rc-01',
      title: 'Advanced RC 01 \u2014 Terms & Copies',
      subtitle: 'How a word creates a field \u00b7 two accounts of what makes an object the real one',
      note: 'Two passages of six at the harder end of the exam band: longer arguments, tighter options, one decisive clause per question. Both turn on a distinction that looks verbal and is not \u2014 between naming and discovering, and between two losses that cannot both be counted.',
      durationMin: 20,
      ids: ['rca1-a1', 'rca1-a2', 'rca1-a3', 'rca1-a4', 'rca1-a5', 'rca1-a6',
            'rca1-b1', 'rca1-b2', 'rca1-b3', 'rca1-b4', 'rca1-b5', 'rca1-b6']
    },
    {
      id: 'adv-rc-02',
      title: 'Advanced RC 02 \u2014 Bodies & Tools',
      subtitle: 'Control that is not in one place \u00b7 the difficulty that convenience removes',
      note: 'Two passages of six on where a cause actually sits. In the first, a behaviour is coordinated without being decided anywhere in particular; in the second, a cost is real without being borne by anyone who chose it.',
      durationMin: 20,
      ids: ['rca2-a1', 'rca2-a2', 'rca2-a3', 'rca2-a4', 'rca2-a5', 'rca2-a6',
            'rca2-b1', 'rca2-b2', 'rca2-b3', 'rca2-b4', 'rca2-b5', 'rca2-b6']
    },
    {
      id: 'adv-rc-03',
      title: 'Advanced RC 03 \u2014 Ground & Goods',
      subtitle: 'Geography as justification \u00b7 the waste that speed produces',
      note: 'Two passages of six on a cause that sits somewhere other than where it is looked for. In the first, the physical world supplies the vocabulary of a claim without choosing which claim to make; in the second, the harm is incurred at manufacture and only noticed at disposal.',
      durationMin: 20,
      ids: ['rca3-a1', 'rca3-a2', 'rca3-a3', 'rca3-a4', 'rca3-a5', 'rca3-a6',
            'rca3-b1', 'rca3-b2', 'rca3-b3', 'rca3-b4', 'rca3-b5', 'rca3-b6']
    },
    {
      id: 'adv-rc-04',
      title: 'Advanced RC 04 \u2014 Measures & Memory',
      subtitle: 'When a number stops describing \u00b7 what a record cannot carry',
      note: 'Two passages of six about knowledge that goes missing without anything being lost. In the first, a measure keeps rising after it has stopped standing for what it was chosen for; in the second, an accurate file is read by someone who cannot tell a complete account from a true one.',
      durationMin: 20,
      ids: ['rca4-a1', 'rca4-a2', 'rca4-a3', 'rca4-a4', 'rca4-a5', 'rca4-a6',
            'rca4-b1', 'rca4-b2', 'rca4-b3', 'rca4-b4', 'rca4-b5', 'rca4-b6']
    },
    {
      id: 'adv-rc-05',
      title: 'Advanced RC 05 \u2014 Rungs & Numbers',
      subtitle: 'The routine that was training \u00b7 judgement that arrives second',
      note: 'Two passages of six on capacities that are lost without being removed. In the first, automation takes the easy tasks and with them the ground on which the hard ones were learned; in the second, a prediction that always arrives before a judgement quietly erodes the judgement it depends on.',
      durationMin: 20,
      ids: ['rca5-a1', 'rca5-a2', 'rca5-a3', 'rca5-a4', 'rca5-a5', 'rca5-a6',
            'rca5-b1', 'rca5-b2', 'rca5-b3', 'rca5-b4', 'rca5-b5', 'rca5-b6']
    },
    {
      id: "adv-rc-06",
      title: "Advanced RC 06 — Minutes & Restorations",
      subtitle: "The objection nobody was paid to make · what a restoration asserts about a date",
      note: "Two passages of six on a claim that hides inside a record. In the first, a committee's speed is real and so is the information it cost, and only one of them reaches the minutes; in the second, a building is dated to a century it no longer physically resembles, because a drawing made later became the plan.",
      durationMin: 20,
      ids: ['rca6-a1', 'rca6-a2', 'rca6-a3', 'rca6-a4', 'rca6-a5', 'rca6-a6', 'rca6-b1', 'rca6-b2', 'rca6-b3', 'rca6-b4', 'rca6-b5', 'rca6-b6']
    },
    {
      id: "adv-rc-07",
      title: "Advanced RC 07 — Burdens & Archives",
      subtitle: "Who has to prove it · the archive that is a portrait of its reading room",
      note: "Two passages of six on a distortion nobody chose. In the first, two sides implement different rules about who must prove what, and each experiences its own rule as neutrality; in the second, a digital archive reproduces fifty years of desk requests and nobody can see the gap it makes.",
      durationMin: 20,
      ids: ['rca7-a1', 'rca7-a2', 'rca7-a3', 'rca7-a4', 'rca7-a5', 'rca7-a6', 'rca7-b1', 'rca7-b2', 'rca7-b3', 'rca7-b4', 'rca7-b5', 'rca7-b6']
    },
    {
      id: "adv-rc-08",
      title: "Advanced RC 08 — Forecasts & Frontages",
      subtitle: "Confidence priced as information · the street protected against the wrong threat",
      note: "Two passages of six on an instrument that protects the wrong thing. In the first, a market turns opinion into a number well at short horizons and turns conviction into a number at long ones; in the second, a rule freezes how a street looks while leaving who can afford to live in it to the market.",
      durationMin: 20,
      ids: ['rca8-a1', 'rca8-a2', 'rca8-a3', 'rca8-a4', 'rca8-a5', 'rca8-a6', 'rca8-b1', 'rca8-b2', 'rca8-b3', 'rca8-b4', 'rca8-b5', 'rca8-b6']
    },
    {
      id: "adv-rc-09",
      title: "Advanced RC 09 — Proxies & Apprentices",
      subtitle: "The number that stops standing for its purpose · training that travels in routine work",
      note: "Two passages of six on a good removed without a decision. In the first, a published measure detaches from its purpose one defensible step at a time; in the second, the unstated half of professional training is carried by routine work and vanishes when the routine is automated.",
      durationMin: 20,
      ids: ['rca9-a1', 'rca9-a2', 'rca9-a3', 'rca9-a4', 'rca9-a5', 'rca9-a6', 'rca9-b1', 'rca9-b2', 'rca9-b3', 'rca9-b4', 'rca9-b5', 'rca9-b6']
    },
    {
      id: "adv-rc-10",
      title: "Advanced RC 10 — Checkpoints & Channels",
      subtitle: "When an assumption is still visible · where an information path narrows",
      note: "Two passages of six on timing and on the shape of a path. In the first, a review conducted at the end can grade a decision against its result but cannot see the assumption it rested on; in the second, an institution loses information without anyone suppressing anything, because the form could not carry what was noticed.",
      durationMin: 20,
      ids: ['rca10-a1', 'rca10-a2', 'rca10-a3', 'rca10-a4', 'rca10-a5', 'rca10-a6', 'rca10-b1', 'rca10-b2', 'rca10-b3', 'rca10-b4', 'rca10-b5', 'rca10-b6']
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
