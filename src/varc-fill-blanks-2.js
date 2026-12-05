/* ============================================================================
 * VARC - fill in the blanks, steps 3 and 4
 *
 * Written against the actual 2026 paper rather than invented. Two shapes:
 *
 *   step 3  three-blank sentence completion. The paper's Section E has six of
 *           these (Q74-Q79) and every option is a semicolon triple - one word
 *           per gap, in order. The three words are fixed together by a
 *           collocation, an antithesis already written into the sentence, or a
 *           colon that tells you what the third word has to do. No single word
 *           is right on its own, which is why the length of an option tells you
 *           nothing here.
 *
 *   step 4  paragraph completion. The paper's Section D has four (Q70-Q73) and
 *           the blank is a whole sentence inside a paragraph. The decisive
 *           evidence is almost never in the sentences before the blank; it is
 *           in the sentence after it - a pivot, a pronoun that needs an
 *           antecedent, or an effect whose cause the blank must supply.
 *
 * Additive. src/varc-fill-blanks.js creates the shelf and its first two sets;
 * this file appends two more to the same shelf and touches nothing else.
 * ========================================================================== */
(function () {
  'use strict';
  var DATA = window.ORBIT_MOCK_DATA = window.ORBIT_MOCK_DATA || {};
  DATA.bank = DATA.bank || {};

  var BANK = {};
  BANK["fb3-01"] = {
    id: "fb3-01",
    topic: "Verbal Ability — Three Blanks",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Old institutions rarely ____ overnight; they give way to pressure by absorbing it, and what looks like ____ is often only the slowest form of ____.",
    options: [
      "concede; triumph; extinction",
      "yield; defeat; survival",
      "submit; victory; decline",
      "surrender; collapse; ruin"
    ],
    answer: 1,
    explanation:
      "Signal: the antithesis in \"what looks like X is often only the slowest form of Y\" - X must be the appearance, Y the reality it is mistaken for, and \"absorbing it\" says the institution is still standing." + "\n" +
      "Why the key fits: The first blank is settled by \"by absorbing it\": the institution bends but is not broken, so \"yield to pressure\" fits and \"collapse\" does not. That leaves the appearance/reality frame. Absorption keeps the thing alive, so the appearance is defeat and the reality is survival - the two words must point in opposite directions while \"survival\" answers \"still here\"." + "\n" +
      "Why the others fail: In (c) and (a) the pair runs the wrong way round: \"victory\" and \"triumph\" are what absorption looks least like. (d) is a single movement from collapse to ruin with no reversal in it at all, and it contradicts \"rarely collapse overnight\" in the same sentence.",
    evidence: "the antithesis in \"what looks like X is often only the slowest form of Y\" - X must be the appearance, Y the reality it is mistaken for, and \"absorbing it\" says the institution is still standing",
    passage: ""
  };

  BANK["fb3-02"] = {
    id: "fb3-02",
    topic: "Verbal Ability — Three Blanks",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "A good editor is not the person who ____ most, but the one who ____ least: the page should lose its ____ without losing its argument.",
    options: [
      "deletes; alters; shape",
      "rewrites; explains; footnotes",
      "cuts; apologises; authors",
      "changes; adds; clutter"
    ],
    answer: 3,
    explanation:
      "Signal: the \"not X but Y\" frame plus the colon, which defines what should go: a page that keeps its argument but sheds something it does not need." + "\n" +
      "Why the key fits: The frame \"not the person who does X most, but the one who does Y least\" sets up a paradox the colon resolves: the editor's heavy work is invisible addition of clarity, not visible change. The word that can be lost \"without losing its argument\" is therefore decoration - \"clutter\" - and only \"changes\" pairs with it: the editor changes least on the surface while doing most of the work." + "\n" +
      "Why the others fail: (a) makes the editor's restraint a restraint on altering, which the closing clause about the argument contradicts. (b) offers \"footnotes\", a category the sentence never mentions, and \"explains\" is the opposite of the editor's policy. (c) \"cuts\" fights \"adds\", so the antithesis collapses into a plain contrast, and \"apologises\" has no grammatical or logical place.",
    evidence: "the \"not X but Y\" frame plus the colon, which defines what should go: a page that keeps its argument but sheds something it does not need",
    passage: ""
  };

  BANK["fb3-03"] = {
    id: "fb3-03",
    topic: "Verbal Ability — Three Blanks",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Every generation believes it has ____ the vices of the previous one and ____ the virtues; the belief is not evidence of ____ but of how little either generation examines itself.",
    options: [
      "abandoned; inherited; decadence",
      "inherited; shed; progress",
      "diagnosed; cured; medicine",
      "escaped; escaped; history"
    ],
    answer: 1,
    explanation:
      "Signal: the semicolon, which turns the sentence against itself: the belief is offered as proof of one thing and is then re-read as proof of the opposite, so the third blank must name the self-congratulatory reading." + "\n" +
      "Why the key fits: The first two blanks must be a clean inversion against the vices/virtues pairing: you inherit the faults and shed them, which leaves the virtues to shed as well - and that is precisely the smug reading. The semicolon then withdraws it: \"not evidence of progress but of how little either generation examines itself\" gives the third blank the role of the too-easy verdict being rejected." + "\n" +
      "Why the others fail: (a) makes the generation inherit the virtues, which is the modest claim the sentence is mocking, not the claim it states. (c) drags in medicine: diagnosis and cure fit the metaphor but \"medicine\" cannot be what a belief is evidence of. (d) repeats \"escaped\" and then supplies \"history\", so the judgement the second clause overturns is never named.",
    evidence: "the semicolon, which turns the sentence against itself: the belief is offered as proof of one thing and is then re-read as proof of the opposite, so the third blank must name the self-congratulatory reading",
    passage: ""
  };

  BANK["fb3-04"] = {
    id: "fb3-04",
    topic: "Verbal Ability — Three Blanks",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The witness was ____ rather than dishonest: his account was ____ to a fault, so ____ that it left no room for the one detail everyone remembered.",
    options: [
      "unreliable; vague; blurred",
      "evasive; candid; long",
      "confused; exacting; stubborn",
      "mistaken; precise; detailed"
    ],
    answer: 3,
    explanation:
      "Signal: the \"X rather than Y\" frame, which rules out bad faith, and the \"to a fault\" plus the closing consequence, which require an excess of a virtue." + "\n" +
      "Why the key fits: Dishonesty is ruled out by \"rather than\", so the fault has to be an excess of something respectable. \"Precise to a fault\" is the idiom; the consequence - so much detail that a conspicuous detail was squeezed out - asks for \"detailed\". A man can be accurate and still wrong, which is exactly the distinction the sentence draws." + "\n" +
      "Why the others fail: (a) collapses the distinction: \"vague\" and \"blurred\" are failures of the same kind as unreliability, so the contrast with dishonesty disappears. (b) gives a man who is candid and long-winded, which does not produce the omission described. (c) \"confused\" is close to dishonest in effect, and \"exacting\" describes a person's standards, not an account.",
    evidence: "the \"X rather than Y\" frame, which rules out bad faith, and the \"to a fault\" plus the closing consequence, which require an excess of a virtue",
    passage: ""
  };

  BANK["fb3-05"] = {
    id: "fb3-05",
    topic: "Verbal Ability — Three Blanks",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "What is striking about the reform is not its ____ but its ____: it was announced with great ceremony and then ____ almost without comment.",
    options: [
      "novelty; familiarity; withdrawn",
      "ambition; modesty; implemented",
      "promise; delivery; celebrated",
      "scale; cost; defended"
    ],
    answer: 1,
    explanation:
      "Signal: the ceremony/\"almost without comment\" contrast at the end, which tells you the second blank is the opposite of the first." + "\n" +
      "Why the key fits: The sentence sets two nouns against each other and then supplies the resolution in the last clause: something was announced loudly and executed quietly. That is ambition against modesty. The third blank must be neutral about attention, which \"implemented\" is - it simply happened." + "\n" +
      "Why the others fail: (d) pairs scale with cost, which are not opposites, and \"defended\" has no counterpart in the sentence. (a) offers \"withdrawn\", which would be a story, but nothing in the sentence says the reform was taken back. (c) \"delivery\" and \"celebrated\" both look outward, so the quiet execution never arrives.",
    evidence: "the ceremony/\"almost without comment\" contrast at the end, which tells you the second blank is the opposite of the first",
    passage: ""
  };

  BANK["fb3-06"] = {
    id: "fb3-06",
    topic: "Verbal Ability — Three Blanks",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The lecture was ____ learned and ____ dull: every claim was ____ with a citation, and none of them was allowed to surprise anyone.",
    options: [
      "immensely; correspondingly; buttressed",
      "barely; only somewhat; flatly contradicted",
      "widely; rarely; ornamented",
      "grudgingly; uncommonly; disputed"
    ],
    answer: 0,
    explanation:
      "Signal: the colon, which explains both judgements at once: a citation after every claim (learned) and no room for surprise (dull)." + "\n" +
      "Why the key fits: The colon is the whole item. Citations for every claim is what makes \"learned\" true; a talk where nothing can surprise is what makes \"dull\" true. The two adverbs have to rise together, and \"buttressed\" is the verb that describes what a citation does to a claim." + "\n" +
      "Why the others fail: (b) puts the two judgements in conflict with its own evidence: \"barely learned\" cannot be established by citing everything. (c) \"ornamented\" makes the citations decorative, which argues against learning rather than for it. (d) \"disputed\" every claim with a citation is not a thing citations do, and \"grudgingly learned\" is a strange collocation.",
    evidence: "the colon, which explains both judgements at once: a citation after every claim (learned) and no room for surprise (dull)",
    passage: ""
  };

  BANK["fb3-07"] = {
    id: "fb3-07",
    topic: "Verbal Ability — Three Blanks",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "A ____ is not the absence of ____ but the willingness to act on ____ evidence; the timid and the reckless both fail it, from opposite directions.",
    options: [
      "virtue; courage; uncertain",
      "decision; doubt; complete",
      "habit; risk; contradictory",
      "courage; fear; overwhelming"
    ],
    answer: 0,
    explanation:
      "Signal: the definitional \"X is not A but B\" plus the closing clause, which names two failures at opposite ends and so requires a midpoint quality." + "\n" +
      "Why the key fits: The sentence defines something by what it is not and then shows what it is: acting on evidence that is not conclusive. That rules out \"overwhelming\" and \"complete\", since either would remove the need for the quality being defined. \"Virtue\" is the only first word wide enough for a thing that the timid and the reckless can both miss." + "\n" +
      "Why the others fail: (d) is self-cancelling: overwhelming evidence makes courage unnecessary, so the definition explains nothing. (b) and (c) put a demand for certainty into a sentence whose whole point is that certainty is absent. \"Complete\" and \"contradictory\" also cannot both be answered by the same closing clause.",
    evidence: "the definitional \"X is not A but B\" plus the closing clause, which names two failures at opposite ends and so requires a midpoint quality",
    passage: ""
  };

  BANK["fb3-08"] = {
    id: "fb3-08",
    topic: "Verbal Ability — Three Blanks",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The biography is ____ where it should be ____: it spends forty pages on a childhood that left no trace and ____ the twenty years in which its subject wrote everything that matters.",
    options: [
      "silent; thorough; expands",
      "detailed; generous; lingers",
      "sparse; exhaustive; compresses",
      "generous; brisk; hurries"
    ],
    answer: 3,
    explanation:
      "Signal: the two quantities in the sentence - forty pages on a period that \"left no trace\" against \"everything that matters\" compressed into twenty - which set the first blank as too much and the second as too little." + "\n" +
      "Why the key fits: The arithmetic is the answer. Forty pages for nothing and a rush through the twenty years that contain everything wrong it in both directions, so the first pair must be excessive against cursory. \"Generous\" and \"brisk\" are those two, and the last blank follows from a rush: the book hurries past the part it should dwell on." + "\n" +
      "Why the others fail: (b) reverses the proportions the sentence has just given. (c) says the book is thin where the sentence says it is lavish. (a) has the biographer expand the twenty productive years, which contradicts the complaint the sentence is making.",
    evidence: "the two quantities in the sentence - forty pages on a period that \"left no trace\" against \"everything that matters\" compressed into twenty - which set the first blank as too much and the second as too little",
    passage: ""
  };

  BANK["fb3-09"] = {
    id: "fb3-09",
    topic: "Verbal Ability — Three Blanks",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Criticism of the paper was ____ in tone but ____ in substance: the reviewers conceded that its data were ____, then argued that its conclusions were not.",
    options: [
      "acid; sweeping; reliable",
      "biting; slight; suspect",
      "sharp; mild; sound",
      "placid; severe; unimpeachable"
    ],
    answer: 2,
    explanation:
      "Signal: the \"but\" between the two adjectives, then the reviewers' two moves - conceding the data and denying the conclusions - which fix both words." + "\n" +
      "Why the key fits: The second half tells you what each reviewer actually did: they gave ground on the data (so the substance of the attack was mild) and then pressed hard on the conclusion (so the tone was sharp). \"Sound\" is required by \"conceded\", since you concede what is sound." + "\n" +
      "Why the others fail: (d) is the plausible reversal - placid in tone, severe in substance - and the reviewers' concession rules it out, because conceding the data shows the substance of the attack was mild, not severe. (a) makes both halves severe: acid in tone and sweeping in substance leaves the \"but\" nothing to turn on. (b) has the reviewers conceding suspect data, which breaks the sentence against itself.",
    evidence: "the \"but\" between the two adjectives, then the reviewers' two moves - conceding the data and denying the conclusions - which fix both words",
    passage: ""
  };

  BANK["fb3-10"] = {
    id: "fb3-10",
    topic: "Verbal Ability — Three Blanks",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Nothing is more ____ than a rule that has never been ____: a prohibition nobody has thought to ____ looks like wisdom until the first person tests it.",
    options: [
      "respectable; written; followed",
      "dangerous; published; obey",
      "valuable; amended; quote",
      "deceptive; questioned; break"
    ],
    answer: 3,
    explanation:
      "Signal: the colon, which converts the first judgement into a warning, and the final clause, which requires the rule to look good until it is tried." + "\n" +
      "Why the key fits: The colon promises an explanation of the first blank, and the explanation is a rule that survives only because no one has pushed against it. So \"deceptive\" is the judgement, \"questioned\" is the thing that has not happened, and \"break\" is what the first person does to it. The third blank must be the testing event, not an act of compliance." + "\n" +
      "Why the others fail: (a) and (b) make the rule respectable or dangerous in itself, which is not a claim about untested rules. \"Written\" and \"published\" are the wrong kind of never. (c) treats the rule as valuable, which the closing \"until\" then contradicts, and \"quote\" is not a test.",
    evidence: "the colon, which converts the first judgement into a warning, and the final clause, which requires the rule to look good until it is tried",
    passage: ""
  };

  BANK["fb3-11"] = {
    id: "fb3-11",
    topic: "Verbal Ability — Three Blanks",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "He had the ____ of the well-read and the ____ of the widely travelled: he could ____ any subject without ever having been anywhere.",
    options: [
      "silence; considerable caution; defend",
      "patience; budget; avoid",
      "reputation; instinct; enter",
      "manner; vocabulary; describe"
    ],
    answer: 3,
    explanation:
      "Signal: the final clause, \"without ever having been anywhere\", which turns both nouns into surface qualities rather than achievements." + "\n" +
      "Why the key fits: The sentence is a complaint about veneer. If he has never been anywhere, what he owns is the sound of experience, not experience: the \"manner\" of reading and the \"vocabulary\" of travel. The third blank must be something he can do to any subject from a distance, which is \"describe\"." + "\n" +
      "Why the others fail: (b) \"budget\" has nothing to do with being well-travelled, and \"avoid\" reverses the point. (c) makes his instinct a real asset, which \"without ever having been anywhere\" denies. (a) gives him silence and caution, neither of which can be displayed across any subject.",
    evidence: "the final clause, \"without ever having been anywhere\", which turns both nouns into surface qualities rather than achievements",
    passage: ""
  };

  BANK["fb3-12"] = {
    id: "fb3-12",
    topic: "Verbal Ability — Three Blanks",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The committee's ____ was not that the scheme had failed but that it had ____ too easily: a policy that succeeds by ____ its own aims is not obviously succeeding at anything.",
    options: [
      "objection; succeeded; abandoning",
      "proposal; failed; pursuing",
      "finding; stalled; clarifying",
      "recommendation; expanded; exceeding"
    ],
    answer: 0,
    explanation:
      "Signal: the \"not that X but that Y\" frame, which requires Y to be a different kind of failure, and the closing \"by ____ its own aims\", which names the mechanism." + "\n" +
      "Why the key fits: The first clause rules out plain failure, so the second must say the scheme won in a hollow way. \"Succeeded too easily\" is that charge, and the mechanism is quietly dropping the aims - \"abandoning\" them - which is why success and failure become hard to distinguish. \"Objection\" names the committee's act, not its verdict." + "\n" +
      "Why the others fail: (b) and (c) describe the outcome the first clause has already excluded. (d) treats \"expanded\" as a ground for doubt, but expansion is not a way of losing your aims; \"exceeding\" them is the opposite of the complaint.",
    evidence: "the \"not that X but that Y\" frame, which requires Y to be a different kind of failure, and the closing \"by ____ its own aims\", which names the mechanism",
    passage: ""
  };

  BANK["fb3-13"] = {
    id: "fb3-13",
    topic: "Verbal Ability — Three Blanks",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The essay is at its most ____ when it is least ____: the passages everyone quotes are the ones in which the argument ____ itself and the writer notices.",
    options: [
      "confident; persuasive; repeats",
      "convincing; certain; doubts",
      "original; derivative; defends",
      "difficult; accessible; interrupts"
    ],
    answer: 1,
    explanation:
      "Signal: the colon's \"the ones in which the argument X itself and the writer notices\" - a self-catching, not a self-asserting." + "\n" +
      "Why the key fits: Two superlatives face each other, so the colon must explain both. The quoted passages are the ones where the argument turns back on itself, which makes them both the least certain and the most convincing. \"Doubts itself\" is the phrase the syntax needs, and \"convincing\" is what a moment of self-doubt produces in a reader." + "\n" +
      "Why the others fail: (a) offers self-repetition as the quoted quality, which no reader quotes for. (c) makes the argument defend itself, which is the confident mode the sentence is praising the essay for leaving. (d) \"interrupts itself\" is close in shape but \"difficult\" and \"accessible\" describe the reader's experience, not the writer's honesty.",
    evidence: "the colon's \"the ones in which the argument X itself and the writer notices\" - a self-catching, not a self-asserting",
    passage: ""
  };

  BANK["fb3-14"] = {
    id: "fb3-14",
    topic: "Verbal Ability — Three Blanks",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Reformers usually overrate ____ and underrate ____: the law can be changed in a session, while the habits the law was meant to ____ take a generation.",
    options: [
      "legislation; custom; correct",
      "majorities; courts; appeal",
      "custom; legislation; describe",
      "rhetoric; money; purchase"
    ],
    answer: 0,
    explanation:
      "Signal: the \"can be changed in a session\" against \"takes a generation\", which assigns speed to the first noun and slowness to the second." + "\n" +
      "Why the key fits: The sentence hands out two time scales, so the first pair must be a fast instrument set against a slow one. Law changes in a session; habits take a generation. \"Legislation\" and \"custom\" are those two, and the third blank names what a law does to a habit it was written for - \"correct\" it." + "\n" +
      "Why the others fail: (c) inverts the time scales the sentence has just stated. (d) and (b) introduce money, courts and majorities, none of which are in the sentence, and none of which \"takes a generation\" in the way described.",
    evidence: "the \"can be changed in a session\" against \"takes a generation\", which assigns speed to the first noun and slowness to the second",
    passage: ""
  };

  BANK["fb3-15"] = {
    id: "fb3-15",
    topic: "Verbal Ability — Three Blanks",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "There is a difference between a country that is ____ and one that is merely ____: the first has stopped fighting, the second has stopped ____.",
    options: [
      "pacified; quiet; arguing",
      "peaceful; armed; trading",
      "defeated; prosperous; governing",
      "divided; united; remembering"
    ],
    answer: 0,
    explanation:
      "Signal: the paired colon, which defines the first word by what has happened and the second by what has not, so the two definitions must differ in exactly one respect." + "\n" +
      "Why the key fits: The colon runs two near-synonyms past each other and shows the gap: an imposed settlement versus a real one. A country that has been pacified has been made to stop; a country that is quiet has simply gone silent. The third blank must be the activity the merely-quiet country has abandoned, which is the argument itself." + "\n" +
      "Why the others fail: (b) \"armed\" is not the opposite of anything in \"merely peaceful\", and \"trading\" is not what peace consists in. (c) confuses defeat with settlement, and \"governing\" does not follow from prosperity. (d) \"divided\" against \"united\" is a different distinction from the one the colon sets up, and remembering is not the missing activity.",
    evidence: "the paired colon, which defines the first word by what has happened and the second by what has not, so the two definitions must differ in exactly one respect",
    passage: ""
  };

  BANK["fb3-16"] = {
    id: "fb3-16",
    topic: "Verbal Ability — Three Blanks",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The apology was ____ but not ____: it named every ____ in detail and never once said the word sorry.",
    options: [
      "brief; entirely sincere; witness",
      "grudging; complete; remedy",
      "public; private; victim",
      "elaborate; contrite; offence"
    ],
    answer: 3,
    explanation:
      "Signal: the colon, which grants the apology its detail and then withholds the one thing that would make it an apology." + "\n" +
      "Why the key fits: The \"but not\" sets a quality the apology has against one it lacks, and the colon tells you which is which: it has detail and lacks remorse. \"Elaborate\" is the detail; \"contrite\" is the missing sorrow; and what gets named in detail is the \"offence\"." + "\n" +
      "Why the others fail: (a) has the apology sincere, which the absence of the word sorry denies, and \"witness\" is not what an apology names. (b) \"remedy\" is not a thing an apology names, and \"grudging\" plus \"not complete\" makes the two halves say the same thing. (c) turns on publicity, a distinction the sentence never draws.",
    evidence: "the colon, which grants the apology its detail and then withholds the one thing that would make it an apology",
    passage: ""
  };

  BANK["fb3-17"] = {
    id: "fb3-17",
    topic: "Verbal Ability — Three Blanks",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "A ____ market rewards patience and a ____ one rewards speed; most investors lose money by bringing the habits of the second to the ____.",
    options: [
      "free; regulated; market",
      "bull; bear; broker",
      "value; momentum; first",
      "falling; rising; second"
    ],
    answer: 2,
    explanation:
      "Signal: the semicolon's pair of opposed rewards and the closing clause, which requires the transplanted habits to be wrong for the place they are taken to." + "\n" +
      "Why the key fits: Two markets are defined by the behaviour they pay for, and the last clause needs a habit arriving where it does not belong. Patience pays in a value market and speed pays in a momentum market, so a speed-driven investor is the one who loses - and the habits of the second are being carried into the \"first\"." + "\n" +
      "Why the others fail: (d) assigns patience to falling markets and speed to rising ones, which is not a distinction the sentence can support. (a) makes the mistake a matter of regulation, which does not explain losing money. (b) needs a bull/bear contrast, but the sentence's contrast is between two kinds of reward, and \"broker\" is not a market.",
    evidence: "the semicolon's pair of opposed rewards and the closing clause, which requires the transplanted habits to be wrong for the place they are taken to",
    passage: ""
  };

  BANK["fb3-18"] = {
    id: "fb3-18",
    topic: "Verbal Ability — Three Blanks",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "What the report calls ____ is really ____: the department has not become less ____, it has simply stopped keeping records of what it does.",
    options: [
      "growth; decline; funded",
      "reform; resistance; bureaucratic",
      "decline; concealment; capable",
      "failure; success; transparent"
    ],
    answer: 2,
    explanation:
      "Signal: the second clause, which supplies the real explanation - no records - so the first noun must be the impression that explanation corrects." + "\n" +
      "Why the key fits: The sentence offers a name and then replaces it. If the only change is that records stopped, then nothing has actually got worse; what has happened is that the deterioration has become invisible. \"Decline\" is the impression, \"concealment\" is what it really is, and \"capable\" is the capacity the correction denies has shrunk." + "\n" +
      "Why the others fail: (a) has the report calling growth what is really decline, but the second clause shows no change of substance at all, only of paperwork. (b) makes resistance the reality, which the stopping of records does not show. (d) inverts the correction, since the sentence's point is that the appearance is bad and the reality is merely unrecorded.",
    evidence: "the second clause, which supplies the real explanation - no records - so the first noun must be the impression that explanation corrects",
    passage: ""
  };

  BANK["fb3-19"] = {
    id: "fb3-19",
    topic: "Verbal Ability — Three Blanks",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The novel is ____ rather than ____: its sentences are plain, and it is the ____ of what its characters refuse to say that carries the book.",
    options: [
      "long; short; title",
      "restrained; austere; weight",
      "ornate; plain; ornamentation",
      "comic; serious; number"
    ],
    answer: 1,
    explanation:
      "Signal: the \"X rather than Y\" frame plus the gloss \"its sentences are plain\", which forbids the second word from meaning plain." + "\n" +
      "Why the key fits: Plainness is granted as a fact, so the contrast cannot be plain against ornate - the sentence is distinguishing two ways of being plain. Restraint is a discipline that holds something back; austerity is plainness with nothing behind it. The book is the first, and what it carries is the \"weight\" of the unsaid." + "\n" +
      "Why the others fail: (c) is the trap: it reads \"plain\" as the second term and so puts the sentence in contradiction with itself. \"Ornate\" is what the sentences are explicitly said not to be. (d) and (a) substitute categories - humour, length - for the one distinction the gloss is drawing.",
    evidence: "the \"X rather than Y\" frame plus the gloss \"its sentences are plain\", which forbids the second word from meaning plain",
    passage: ""
  };

  BANK["fb3-20"] = {
    id: "fb3-20",
    topic: "Verbal Ability — Three Blanks",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "____ is not the same as ____: a rule can be applied to every case and still be ____, if the cases were never allowed to look alike.",
    options: [
      "Severity; leniency; lenient",
      "Legality; morality; illegal",
      "Consistency; fairness; unjust",
      "Fairness; consistency; uniform"
    ],
    answer: 2,
    explanation:
      "Signal: the closing clause, which shows a uniform procedure producing an unfair outcome, so the two compared terms must be procedure and justice." + "\n" +
      "Why the key fits: The sentence separates the even-handed application of a rule from the justice of the result. Treating unlike cases alike is consistent and unjust. So the first blank is the procedure and the third must name the bad result the procedure can still produce - \"unjust\"." + "\n" +
      "Why the others fail: (d) reverses the comparison, so \"uniform\" would have to be the criticism of consistency, which makes the sentence say its own opposite. (a) has the two terms as a matter of degree, not of kind. (b) withholds \"illegal\" for a rule that has been applied, which conflicts with the sentence's premise.",
    evidence: "the closing clause, which shows a uniform procedure producing an unfair outcome, so the two compared terms must be procedure and justice",
    passage: ""
  };

  BANK["fb3-21"] = {
    id: "fb3-21",
    topic: "Verbal Ability — Three Blanks",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The museum's new wing is ____ in intention and ____ in effect: it was built to open the collection to the city, and its ____ entrance faces a car park.",
    options: [
      "generous; unfortunate; only",
      "ambitious; inexpensive; main",
      "modest; grand; side",
      "commercial; cultural; rear"
    ],
    answer: 0,
    explanation:
      "Signal: the colon, which supplies the intention and then the detail that defeats it - a single entrance pointing at a car park." + "\n" +
      "Why the key fits: Intention and effect must be opposed, and the detail that does the opposing is the entrance. A wing meant to open the collection to the city has been given one way in, facing a car park, which is unfortunate in effect. \"Only\" is what makes the detail a defeat rather than a fact." + "\n" +
      "Why the others fail: (c) gives a modest intention, which does not set up the sentence's complaint. (d) makes the wing commercial, a claim the sentence does not make, and the rear entrance does not follow. (b) \"cheap\" is not established, and a main entrance facing a car park would weaken the complaint rather than support it.",
    evidence: "the colon, which supplies the intention and then the detail that defeats it - a single entrance pointing at a car park",
    passage: ""
  };

  BANK["fb3-22"] = {
    id: "fb3-22",
    topic: "Verbal Ability — Three Blanks",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Most explanations of the shortage are ____ where they should be ____: they tell us that prices rose, and never ask why the ____ did not simply build more.",
    options: [
      "lengthy; admirably brief; economists",
      "simple; complex; government",
      "technical; plain; customers",
      "tautological; causal; suppliers"
    ],
    answer: 3,
    explanation:
      "Signal: the colon, which illustrates the first word by an explanation that restates the thing to be explained - prices rose because prices rose - and then names the agent the account omits." + "\n" +
      "Why the key fits: The colon shows the fault: explaining a shortage by a price rise explains nothing, since the price rise is the shortage seen from the other side. That is circular, or \"tautological\", where a real account would be \"causal\". The party missing from the story is whoever could have built more - the \"suppliers\"." + "\n" +
      "Why the others fail: (b) makes the explanations simple where they should be complex, but the example given is not simple, it is empty. (c) and (a) aim at style and length, neither of which the example demonstrates, and \"customers\" and \"economists\" are not the agents who build.",
    evidence: "the colon, which illustrates the first word by an explanation that restates the thing to be explained - prices rose because prices rose - and then names the agent the account omits",
    passage: ""
  };

  BANK["fb3-23"] = {
    id: "fb3-23",
    topic: "Verbal Ability — Three Blanks",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "A ____ is not a ____, and a ____ is not a strategy: the first is a hope, the second is a preference, and neither survives contact with a budget.",
    options: [
      "policy; slogan; vision",
      "slogan; blueprint; plan",
      "vision; plan; slogan",
      "plan; vision; budget"
    ],
    answer: 2,
    explanation:
      "Signal: the three-part series at the end, which fixes the order: a hope, then a preference, then the thing that does not survive a budget." + "\n" +
      "Why the key fits: The closing list is the key that decodes the two comparisons in order. First term is a hope - a \"vision\". Second is a preference - a \"plan\" is still a preference until it is funded. Third is the one that never meets a budget at all, which is the \"slogan\". Read in that order the sentence walks down from aspiration to noise." + "\n" +
      "Why the others fail: (d) starts with a plan, but a plan is not naturally a hope, and it puts a budget in a list of things that are not policies. (a) and (b) shuffle the order, which breaks the one-to-one mapping the three-item list has already fixed.",
    evidence: "the three-part series at the end, which fixes the order: a hope, then a preference, then the thing that does not survive a budget",
    passage: ""
  };

  BANK["fb3-24"] = {
    id: "fb3-24",
    topic: "Verbal Ability — Three Blanks",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The judge was ____ rather than ____: he applied the statute exactly as written in a case the statute had never ____.",
    options: [
      "political; impartial; mentioned",
      "harsh; faithful; appealed",
      "literal; harsh; contemplated",
      "lenient; strictly textual; punished"
    ],
    answer: 2,
    explanation:
      "Signal: the \"X rather than Y\" frame plus the gloss - applying the text exactly in a case it never contemplated - which describes literalism, not cruelty." + "\n" +
      "Why the key fits: The gloss is a definition of literalism, so the first word must be literal and the second must be the harsher quality the sentence declines to attribute. The outcome was severe, but severity is not the judge's disposition here; his disposition was fidelity to text in a case the text had never \"contemplated\"." + "\n" +
      "Why the others fail: (d) reverses the pair, making the judge lenient, which the note about severity contradicts. (a) puts impartiality in the rejected slot, which is the one quality the sentence's own account supports. (b) keeps harshness as the rejected term but then has the statute appealed, which is not what a statute does when a judge applies it.",
    evidence: "the \"X rather than Y\" frame plus the gloss - applying the text exactly in a case it never contemplated - which describes literalism, not cruelty",
    passage: ""
  };

  BANK["fb3-25"] = {
    id: "fb3-25",
    topic: "Verbal Ability — Three Blanks",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Good summaries are ____ rather than ____: they cut the argument down to its ____ and trust the reader to rebuild the rest.",
    options: [
      "vague; precise; examples",
      "selective; compressed; joints",
      "short; long; length",
      "fair; frankly partisan; author"
    ],
    answer: 1,
    explanation:
      "Signal: the closing clause, which names the operation - leaving the reader to rebuild - so the key distinction must be between choosing what to keep and squeezing everything smaller." + "\n" +
      "Why the key fits: The second half tells you what the summary does: it keeps the load-bearing parts and leaves the rest to the reader. That is selection, not shrinkage. Length is a by-product. So the pair is \"selective\" against \"compressed\", and what is preserved is the argument's \"joints\" - the places where it holds together." + "\n" +
      "Why the others fail: (c) puts length on both sides of the \"rather than\", which leaves nothing to distinguish. (d) raises fairness, which the closing clause has nothing to do with. (a) asks the summary to be vague, which cannot preserve an argument's joints.",
    evidence: "the closing clause, which names the operation - leaving the reader to rebuild - so the key distinction must be between choosing what to keep and squeezing everything smaller",
    passage: ""
  };


  BANK["fb4-01"] = {
    id: "fb4-01",
    topic: "Verbal Ability — Paragraph Completion",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "For a decade the city council treated congestion as a road-building problem. Each year it published a plan, each year it widened another arterial, and for a decade the new lanes filled within twelve months of opening. The engineers were not incompetent and the surveys were not cooked. ____ The evidence had been available since the first lane opened; what was missing was anyone with the standing to end the argument.",
    options: [
      "A wider road does not create capacity so much as invite traffic to use it.",
      "The council had always insisted in public that new lanes would ease the problem.",
      "Congestion is now the single most complained-about issue in the city, ahead of housing.",
      "Engineers have long known how to build roads that last for decades without resurfacing."
    ],
    answer: 0,
    explanation:
      "Signal: the sentence after the blank, which reports that a verdict had been possible since the first lane opened - so the blank must state that verdict, and the last clause must then be about authority rather than knowledge." + "\n" +
      "Why the key fits: The paragraph clears two suspects - competence and honesty - and then needs the finding that was there all along. For the closing clause about \"standing to end the argument\" to land, the blank has to be the conclusion the evidence supported: extra capacity generates the traffic that fills it. Then the paragraph's real subject, why nothing changed, follows naturally." + "\n" +
      "Why the others fail: (c) shifts to public opinion, which nothing afterwards refers to. (d) praises road engineering, which concedes the point the paragraph is disputing. (b) reports that the council kept insisting, which is already implied by the opening sentence and leaves the evidence clause with no antecedent.",
    evidence: "the sentence after the blank, which reports that a verdict had been possible since the first lane opened - so the blank must state that verdict, and the last clause must then be about authority rather than knowledge",
    passage: ""
  };

  BANK["fb4-02"] = {
    id: "fb4-02",
    topic: "Verbal Ability — Paragraph Completion",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Farmers who plant a single crop across a whole district get efficient harvesting and a shared calendar of machinery, credit and labour. The same contractor can cross every field in one pass, the same mill takes delivery in one week, and the same lender can value the harvest without leaving the road. ____ When the same weather arrives everywhere at once, so does the yield, and the price that a glut of identical produce commands is the price nobody needs. Uniformity, in other words, is a wager on the weather being kind in one direction at a time.",
    options: [
      "Monoculture is often blamed for soil exhaustion and for the outbreaks of pests.",
      "Many growers have nevertheless resisted every attempt to diversify their acreage.",
      "This is why mechanisation spread faster in the plains than in the hill districts.",
      "What such a district gives up is the buffering that variety used to provide."
    ],
    answer: 3,
    explanation:
      "Signal: the two consequences in the following sentence - simultaneous yield and a collapsing price - which are the loss the blank has to name." + "\n" +
      "Why the key fits: The first sentence lists the gains of uniformity; the third sentence describes a specific cost that arises from everything arriving at once. The blank has to be the hinge between them, and the only option that names a loss while leaving the third sentence free to specify it is the one about losing a buffer. The closing sentence then names the bet." + "\n" +
      "Why the others fail: (b) is a resistance claim whose subject - the growers - the following sentence cannot continue. (c) is about the geography of mechanisation, which the third sentence does not pick up. (a) brings in soil and pests, two costs the paragraph never discusses.",
    evidence: "the two consequences in the following sentence - simultaneous yield and a collapsing price - which are the loss the blank has to name",
    passage: ""
  };

  BANK["fb4-03"] = {
    id: "fb4-03",
    topic: "Verbal Ability — Paragraph Completion",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The invention of the index is usually filed under convenience, somewhere between the bookmark and the filing cabinet. It is easy to see why. An index saves time, it is consulted rather than read, and it appears at the back of a book like an appendix to somebody else's work. ____ A reader who can look up a passage no longer has to hold the whole book in mind, and a book that can be entered at any point no longer has to be built to be read straight through. The form of the argument changed because the form of the access changed.",
    options: [
      "Readers complained for a generation that the better indexes were incomplete.",
      "It was in fact a change in what a book was for, and not a saving of anybody's time.",
      "Few inventions have saved so much time for so many people over so long a period.",
      "Indexes are now generated automatically by most publishers, which has lowered their quality."
    ],
    answer: 1,
    explanation:
      "Signal: the last sentence, which makes access the cause and the argument's form the effect - so the blank must upgrade the index from a convenience to something structural." + "\n" +
      "Why the key fits: The paragraph builds the convenience case at length and then refuses it. The blank is where the refusal happens, and the two sentences after it supply the structural consequence: reading becomes lookup, and the argument reorganises around that. The closing sentence then rewards the refusal by naming the causal direction." + "\n" +
      "Why the others fail: (d) is a production detail that the paragraph's argument neither uses nor needs. (a) is a reception complaint, which would keep the discussion on quality rather than purpose. (c) doubles down on convenience, which the third and fourth sentences go on to contradict.",
    evidence: "the last sentence, which makes access the cause and the argument's form the effect - so the blank must upgrade the index from a convenience to something structural",
    passage: ""
  };

  BANK["fb4-04"] = {
    id: "fb4-04",
    topic: "Verbal Ability — Paragraph Completion",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Every profession has a story about why its work cannot be automated, and the stories are almost always about judgement. The clerk says that filing requires a sense of what matters, which no scanner has. The solicitor says that drafting requires an ear for what a clause will do in a dispute. The surgeon says that an operation requires a hand that knows when to stop. ____ In both cases the claim is unfalsifiable as stated: the task is defined by whatever the human still does, so the human is never out of a job.",
    options: [
      "Judgement is precisely what the machines are now said to be acquiring.",
      "Automation has already eliminated most clerical work in large organisations.",
      "The story is told with equal confidence at both ends of the skill range.",
      "Surgeons, in fact, use more machinery in a working day than clerks do."
    ],
    answer: 2,
    explanation:
      "Signal: \"in both cases\" in the sentence after the blank, which requires the blank to have named exactly two cases." + "\n" +
      "Why the key fits: The following sentence begins from two cases, so the blank must supply them - and the point of pairing the ends of the skill range is that the same story is told at both. Only then does \"unfalsifiable\" do its work, since the argument is about the shape of the claim rather than about who makes it." + "\n" +
      "Why the others fail: (b) is a single claim about one occupation, so \"both cases\" has nothing to refer to. (d) is a comparison of machinery, which the next sentence cannot continue. (a) is the strongest rival because it is topical, but it argues about what machines can do rather than about the structure of the story, and \"both cases\" still needs two.",
    evidence: "\"in both cases\" in the sentence after the blank, which requires the blank to have named exactly two cases",
    passage: ""
  };

  BANK["fb4-05"] = {
    id: "fb4-05",
    topic: "Verbal Ability — Paragraph Completion",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Cities plant trees for shade and for beauty, and then discover what the roots do to the pavement. The planting is announced in a season, photographed, and counted in a report that reaches the council before the saplings have taken. The repair arrives fifteen years later, in a different budget cycle, under a different administration, billed to a department that has no record of having promised anything. ____ The tree keeps its side of a bargain nobody wrote down; the city, having budgeted for planting and not for maintenance, does not.",
    options: [
      "Native species are usually a better choice than imported ones for street planting.",
      "Shade measurably lowers street temperatures in summer, which reduces heat deaths.",
      "Some cities have stopped planting street trees altogether as a result of the bills.",
      "The costs arrive long after the benefits were promised, and to a different office."
    ],
    answer: 3,
    explanation:
      "Signal: the final sentence, which assigns blame by comparing two parties' keeping of an unwritten bargain - so the blank must put the cost on a time delay the city failed to plan for." + "\n" +
      "Why the key fits: The closing sentence needs an antecedent for \"bargain nobody wrote down\", and the sentence before the blank has already set up the planting promise and its photographs. What the blank must contribute is the mechanism by which the city gets caught out - the reward now, the bill later and elsewhere - so the fair-sounding comparison at the end can be made." + "\n" +
      "Why the others fail: (c) says planting stopped, which ends the story the last sentence continues. (a) raises species choice, which is not a cost at all. (b) restates the benefit the paragraph has already conceded, and adds a consequence the argument does not reach for.",
    evidence: "the final sentence, which assigns blame by comparing two parties' keeping of an unwritten bargain - so the blank must put the cost on a time delay the city failed to plan for",
    passage: ""
  };

  BANK["fb4-06"] = {
    id: "fb4-06",
    topic: "Verbal Ability — Paragraph Completion",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The report recommends that the agency publish its uncertainty, not just its estimates. The recommendation was resisted for the usual reasons: ministers prefer a figure, journalists prefer a figure, and a figure is what survives the journey from a technical annex into a headline. The report's authors accept all of this and recommend it anyway. ____ A number with a range attached invites argument about the range; a number on its own invites only use. And an agency that wants its figures argued about has to accept that some of the arguments will be won by other people.",
    options: [
      "Most agencies already publish confidence intervals in their technical annexes.",
      "The public, however, is known to distrust ranges and to prefer a single figure.",
      "Publishing uncertainty has been standard practice in the physical sciences for decades.",
      "They understand that a single figure ends the conversation it appears to settle."
    ],
    answer: 3,
    explanation:
      "Signal: the following sentence, which contrasts \"a range attached\" with \"a number on its own\" and treats the second as conversation-ending." + "\n" +
      "Why the key fits: The paragraph is about what a number does to a discussion. The sentence after the blank defines the difference exactly, so the blank must state the reason the authors persist against the resistance already described: a bare figure appears to settle the matter. The last sentence then draws the consequence - inviting argument means losing some of it." + "\n" +
      "Why the others fail: (a) is a fact about current practice which would make the recommendation unnecessary. (b) is the strongest rival because it is a real objection, but it is the resistance the paragraph has already granted, and the following sentence would then contradict it. (c) is an appeal to other fields, which the argument's logic does not need.",
    evidence: "the following sentence, which contrasts \"a range attached\" with \"a number on its own\" and treats the second as conversation-ending",
    passage: ""
  };

  BANK["fb4-07"] = {
    id: "fb4-07",
    topic: "Verbal Ability — Paragraph Completion",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "For twenty years the charity measured itself by meals served. The number went on the letterhead, into the annual report, and onto the slide that opened every funding conversation; staff were told to treat it as the number that mattered. It rose in eighteen of those twenty years. ____ The number had been rising every year, which is to say that need had been rising every year, and nobody had asked whether a rising number was a success or a diagnosis.",
    options: [
      "Donors, in the main, prefer a simple number to a complicated one.",
      "Meals served is a common measure among food charities of its size.",
      "It had chosen a measure that had no way of going down.",
      "It had recently begun to expand into two neighbouring districts."
    ],
    answer: 2,
    explanation:
      "Signal: the sentence after the blank, which reports the number rising every year and then reinterprets the rise as a possible symptom." + "\n" +
      "Why the key fits: The paragraph's turn is a reinterpretation: what looked like growth may be evidence of the problem. For that to work, the blank must show that the chosen measure had no way of registering failure - it could only climb. Rising meals served is then not a record of achievement but a sign that nobody asked what the rise meant." + "\n" +
      "Why the others fail: (d) is a fact about expansion that the rising number does not require. (a) explains why the measure was chosen but not why it was dangerous. (b) says the measure is ordinary, which weakens rather than supplies the paragraph's specific worry.",
    evidence: "the sentence after the blank, which reports the number rising every year and then reinterprets the rise as a possible symptom",
    passage: ""
  };

  BANK["fb4-08"] = {
    id: "fb4-08",
    topic: "Verbal Ability — Paragraph Completion",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Scholarship on the region has grown rapidly. There are now four journals where there was one, a biennial conference that fills a hotel, and a generation of doctoral students who between them have read more of the regional archive than any scholar of the previous century. Most of this work is written in languages that the region's own students do not read. ____ A field can be internationally excellent and locally unusable in the same breath, and this one is.",
    options: [
      "Translation, however, is expensive, slow and rarely rewarded in promotion.",
      "The result is a literature that its own subjects cannot enter.",
      "Few of these students go on afterwards to research degrees abroad.",
      "Regional universities have expanded their language teaching in response."
    ],
    answer: 1,
    explanation:
      "Signal: the closing sentence, which names the two qualities that must coexist and diagnoses the field - so the blank must state the condition they coexist in." + "\n" +
      "Why the key fits: The paragraph sets up a contrast between quantity and accessibility and then resolves it into a single verdict using two adjectives. The blank has to be the state of affairs those adjectives describe: an impressive body of work closed to the people it concerns. \"Cannot enter\" also supplies exactly what the final clause leans on." + "\n" +
      "Why the others fail: (a) is a practical obstacle that the verdict does not mention and does not need. (c) shifts to careers, which the paragraph's complaint is not about. (d) is encouraging news that would undercut the diagnosis the paragraph is heading towards.",
    evidence: "the closing sentence, which names the two qualities that must coexist and diagnoses the field - so the blank must state the condition they coexist in",
    passage: ""
  };

  BANK["fb4-09"] = {
    id: "fb4-09",
    topic: "Verbal Ability — Paragraph Completion",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The committee spent its first year on definitions and its second on the boundaries of what it was defining. There were minutes, sub-committees, a glossary, and a working paper on whether the glossary should be binding. By the third year the members had stopped describing what they were doing as answering anything. ____ Its report, when it came, was three hundred pages long, unanimous, and about nothing that anyone had asked it to decide.",
    options: [
      "A minority had argued throughout for a narrower and more urgent remit.",
      "It had been given a question and had turned it into a subject.",
      "Three hundred pages is not unusual for a committee of this kind.",
      "Its members had been appointed by three different ministries."
    ],
    answer: 1,
    explanation:
      "Signal: the final sentence, which lists the report's scale and unanimity and then its irrelevance - so the blank must explain how a question became a subject." + "\n" +
      "Why the key fits: The last sentence is a verdict with three parts, and only the third is a failure. For that failure to read as the outcome of the three years described rather than as an accident, the blank must name the process: a question that had an answer was converted into a subject that had a literature." + "\n" +
      "Why the others fail: (d) is background about appointments that the verdict does not use. (a) introduces a dissent, which the unanimity of the report then contradicts. (c) normalises the length and so removes the paragraph's irony.",
    evidence: "the final sentence, which lists the report's scale and unanimity and then its irrelevance - so the blank must explain how a question became a subject",
    passage: ""
  };

  BANK["fb4-10"] = {
    id: "fb4-10",
    topic: "Verbal Ability — Paragraph Completion",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Networks are valuable in proportion to the number of people already on them, which means they are most valuable to the people who need them least. A farmer who joins the only telephone exchange in the valley gets almost nothing; a farmer who joins the second joins a crowd. ____ The advantages of joining late are real, but they belong to the platform, not to the joiner, and the platform did nothing to earn them.",
    options: [
      "Regulators in several countries have begun to treat these effects as a competition problem.",
      "A latecomer pays the same price for a network built by other people's patience.",
      "Early users are usually more tolerant of faults in a brand new service.",
      "Some networks fail precisely because too few people join them at the start."
    ],
    answer: 1,
    explanation:
      "Signal: the last sentence, which distinguishes whose advantage a late arrival is - the platform's - so the blank must locate a cost or benefit on the joiner's side that the last sentence can then reassign." + "\n" +
      "Why the key fits: The paragraph is about how benefit is distributed, and its closing move is to say that what looked like the latecomer's gain is the platform's. The blank has to put the latecomer's side of the ledger on the table first: the same price paid for a network somebody else assembled. The last sentence then corrects the attribution." + "\n" +
      "Why the others fail: (a) is regulation, which nothing in the paragraph takes up. (c) is about tolerance of faults, a different kind of advantage and one the closing clause cannot reassign. (d) is about failure, whereas the paragraph is about how success distributes its gains.",
    evidence: "the last sentence, which distinguishes whose advantage a late arrival is - the platform's - so the blank must locate a cost or benefit on the joiner's side that the last sentence can then reassign",
    passage: ""
  };

  BANK["fb4-11"] = {
    id: "fb4-11",
    topic: "Verbal Ability — Paragraph Completion",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The hospital's waiting list fell sharply in the year it began publishing the list weekly. It was the largest fall in a decade, it was reported in the local paper, and the trust's annual review gave it a page. ____ The list did not treat anyone; it made the queue visible to the people standing in it, and some of them looked at it and went elsewhere.",
    options: [
      "It is tempting to conclude that transparency had done the work.",
      "Weekly publication is now required of every hospital in the trust.",
      "The fall was welcomed by the staff and by the patients alike.",
      "Waiting lists elsewhere in the region rose over the same twelve months."
    ],
    answer: 0,
    explanation:
      "Signal: the two sentences after the blank, which test an inference and then supply the mechanism - visibility, not treatment." + "\n" +
      "Why the key fits: The paragraph reports a striking correlation and then explains it away. The blank sits exactly where a reader would jump to a conclusion, so it has to name that conclusion in order that the next two sentences can dismantle it. The mechanism that follows is about information reaching patients who then left, not about care improving." + "\n" +
      "Why the others fail: (d) is a comparison with the region that the paragraph's mechanism does not need. (b) is a policy fact, and it assumes the conclusion the paragraph is about to qualify. (c) reports a reaction, which does not set up an explanation.",
    evidence: "the two sentences after the blank, which test an inference and then supply the mechanism - visibility, not treatment",
    passage: ""
  };

  BANK["fb4-12"] = {
    id: "fb4-12",
    topic: "Verbal Ability — Paragraph Completion",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Nobody doubts that the training programme raises test scores. The effect is large, it has been replicated in three countries, and the schools that adopted it first have kept it for a decade. ____ A score is a sample of performance taken under conditions the programme also controls, and the conditions do not travel: the invigilator, the seating, the practised format, the hour of the morning. The programme may well be teaching the test, which is a real achievement and a narrower one than it sounds.",
    options: [
      "Test scores have risen across the country for a number of other reasons.",
      "The doubt is not whether it raises scores but whether it raises anything else.",
      "Its methods are broadly similar to those used by several rival providers.",
      "The programme has since been adopted by forty schools across two states and a territory."
    ],
    answer: 1,
    explanation:
      "Signal: the sentence after the blank, which redefines a score as a sample taken under conditions the programme controls - so the blank must move the doubt from the score to everything beyond it." + "\n" +
      "Why the key fits: The first sentence concedes the measured effect; the rest of the paragraph explains why that measurement is narrow. So the blank must be the question that survives the concession, and it has to be a doubt rather than a denial, since the effect is granted. The following sentence then justifies the doubt by describing what a score actually is." + "\n" +
      "Why the others fail: (d) is adoption, which the paragraph's caution would make premature. (a) removes the effect by attributing the rise elsewhere, which contradicts the concession in the first sentence. (c) is a similarity to other providers and establishes no doubt about this one.",
    evidence: "the sentence after the blank, which redefines a score as a sample taken under conditions the programme controls - so the blank must move the doubt from the score to everything beyond it",
    passage: ""
  };

  BANK["fb4-13"] = {
    id: "fb4-13",
    topic: "Verbal Ability — Paragraph Completion",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "For most of its history the census counted people in order to tax them. The questions were about land, livestock, hearths and the means of production, and the enumerators were often the same men who collected the revenue. Over two centuries the questions changed almost completely. ____ The questions changed when the purposes changed, and the purposes changed when the state wanted something other than revenue from the same households.",
    options: [
      "Some households have always resisted being counted, and some still do.",
      "Taxation remains the largest single use to which census data is put.",
      "Counting and governing turned out not to be the same operation.",
      "Censuses are among the oldest instruments of administration that we possess."
    ],
    answer: 2,
    explanation:
      "Signal: the last sentence, which makes purpose the cause and the questionnaire the effect - so the blank must state a distinction between two purposes." + "\n" +
      "Why the key fits: The paragraph explains a wholesale change of questions by a change in what was wanted, and it needs a pivot that separates the two wants. The blank must deny that counting and governing are one activity: revenue is one reason to count, and there are others. The final sentence then supplies the causal order the paragraph is built on." + "\n" +
      "Why the others fail: (d) is an antiquity claim that the paragraph's causal story does not use. (a) is resistance, which the final sentence about purposes does not pick up. (b) keeps taxation central, which makes the change the paragraph reports almost impossible to explain.",
    evidence: "the last sentence, which makes purpose the cause and the questionnaire the effect - so the blank must state a distinction between two purposes",
    passage: ""
  };

  BANK["fb4-14"] = {
    id: "fb4-14",
    topic: "Verbal Ability — Paragraph Completion",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The archive holds four thousand letters and almost nothing that explains why they were kept. There is no collector's note, no inventory in the hand of the man who assembled them, and no record of the purchases that filled the gaps. What survives is the arrangement: who was kept together with whom, which years were thin, and which writers are represented by a single letter that cannot have been all they wrote. ____ A collection is an argument about what matters, made by someone who mostly did not say so in writing.",
    options: [
      "Most of the letters were donated in 1961 by a single family, in two wooden crates and a tin box.",
      "Conservation is expensive and the building that holds them leaks in winter.",
      "Selection is therefore the only testimony that the collector never had to sign.",
      "Researchers have now catalogued roughly two thirds of the collection."
    ],
    answer: 2,
    explanation:
      "Signal: the last sentence, which defines a collection as an argument about value - so the blank must locate the argument in the act of selection itself." + "\n" +
      "Why the key fits: The paragraph begins with an absence of explanation and establishes, in detail, that nothing but the arrangement survives. The blank has to be the bridge: selection is unspoken testimony. Only then does the definition in the last sentence read as the consequence of what came before rather than as a fresh topic." + "\n" +
      "Why the others fail: (a) is provenance, which the argument about meaning does not need. (b) is about the building, a different subject entirely. (d) is a progress report on cataloguing, which the definition has nothing to do with.",
    evidence: "the last sentence, which defines a collection as an argument about value - so the blank must locate the argument in the act of selection itself",
    passage: ""
  };

  BANK["fb4-15"] = {
    id: "fb4-15",
    topic: "Verbal Ability — Paragraph Completion",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Two teams were given the same data and the same question and reached opposite conclusions. Both were competent, both worked carefully, and both have since published their reasoning in full. Neither made an error that the other could point to. ____ The disagreement was not about the numbers; it was about which comparison counted as the relevant one, and that question is never in the dataset, however large the dataset is.",
    options: [
      "One team was considerably more experienced than the other, though both were careful and thorough.",
      "The data had been collected over four years by an independent agency.",
      "Each had chosen a different baseline, without noticing that the choice was a choice.",
      "Both published their findings in the same journal, within a month of each other."
    ],
    answer: 2,
    explanation:
      "Signal: the two sentences after the blank, which clear the numbers and locate the dispute in the choice of comparison - so the blank must name that choice." + "\n" +
      "Why the key fits: The paragraph insists that no error was made, which leaves the disagreement to be explained by something that precedes the arithmetic. The blank must supply the instance: a baseline selected without reflection. That way the following sentence reads as the diagnosis of what the blank described, rather than as a fresh claim." + "\n" +
      "Why the others fail: (a) turns a methodological dispute into a difference of competence, which the two previous sentences reject outright. (b) is provenance, which explains nothing about the conclusions. (d) is publication, which is not evidence of method.",
    evidence: "the two sentences after the blank, which clear the numbers and locate the dispute in the choice of comparison - so the blank must name that choice",
    passage: ""
  };

  BANK["fb4-16"] = {
    id: "fb4-16",
    topic: "Verbal Ability — Paragraph Completion",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Teachers are routinely told to make their expectations explicit. The advice comes from a good place: vague expectations are unfair, and the students who suffer most from them are usually the ones with the least help at home. But the advice has a hidden cost that is rarely mentioned in the training. ____ An expectation stated precisely enough to be assessed is usually also stated precisely enough to be taught to, and the students who most need the teaching are exactly the ones who least infer it.",
    options: [
      "This sounds like clarity, and it functions like a syllabus.",
      "Ambiguity, however, can sometimes be productive in a classroom.",
      "Many teachers already do this, and have done so without being told.",
      "Students, for their part, rarely read the expectations that are displayed."
    ],
    answer: 0,
    explanation:
      "Signal: the sentence after the blank, which turns a virtue into a limitation by showing what a precise expectation also permits - it can be taught to." + "\n" +
      "Why the key fits: The paragraph grants the advice its good reasons in order to make the objection sharper, so the blank must carry the re-description rather than a complaint. \"Clarity\" against \"syllabus\" names the shift without denying the virtue, and the following sentence then works out its consequence for the students at the bottom." + "\n" +
      "Why the others fail: (c) is a mild objection that leaves the paragraph's argument unstarted. (d) would make the expectation irrelevant to students, which contradicts the final clause about teaching them. (b) praises ambiguity, which reverses the paragraph's direction without engaging its reasoning.",
    evidence: "the sentence after the blank, which turns a virtue into a limitation by showing what a precise expectation also permits - it can be taught to",
    passage: ""
  };

  BANK["fb4-17"] = {
    id: "fb4-17",
    topic: "Verbal Ability — Paragraph Completion",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The firm's productivity rose after it moved to open-plan offices. The move was cheap, it was popular with the board, and the figure on the quarterly slide went up in the first three months and stayed up. ____ Density rose at the same time, by about a third, and the measures that improved most were the ones that a watching colleague can see: keystrokes, calls answered, tickets closed.",
    options: [
      "The move was completed over a single weekend, with no lost working days.",
      "Three explanations were available to the firm, and only one was adopted.",
      "Open-plan offices have been widely criticised for reducing concentration.",
      "Staff surveys conducted before the move had been broadly positive."
    ],
    answer: 1,
    explanation:
      "Signal: the sentence after the blank, which offers a rival cause (density) and a rival mechanism (being watched) - so the blank must announce that the attribution was a choice." + "\n" +
      "Why the key fits: The paragraph's job is to show that a convenient explanation was preferred to equally available ones. The blank must therefore frame what follows as one option among several, otherwise the two following sentences read as unrelated observations about offices. Only then does the list of visible measures become an indictment of the inference." + "\n" +
      "Why the others fail: (a) is logistics and carries no argument. (c) is the standard criticism of open-plan, which would compete with the paragraph's own point rather than support it. (d) is baseline sentiment, which does not bear on the productivity claim at all.",
    evidence: "the sentence after the blank, which offers a rival cause (density) and a rival mechanism (being watched) - so the blank must announce that the attribution was a choice",
    passage: ""
  };

  BANK["fb4-18"] = {
    id: "fb4-18",
    topic: "Verbal Ability — Paragraph Completion",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Maps are arguments that have been drawn rather than written. The argument is made in conventions that a reader absorbs without being taught: scale, projection, what is named and what is left unnamed, and above all the weight of the line. ____ A border drawn thick is a claim about where authority is settled; a border drawn faint is a claim that it is not, and both claims are made in ink by people who could have chosen otherwise.",
    options: [
      "Most maps are now produced digitally, and few cartographers draw by hand.",
      "Cartographers have long debated the politics of their various projections.",
      "The drawing carries that argument before any caption has said a word.",
      "A map is only as reliable as the survey that lies behind it."
    ],
    answer: 2,
    explanation:
      "Signal: the following sentence, which reads two line weights as two different claims about authority - so the blank must say that the drawing itself, not the text, makes the claim." + "\n" +
      "Why the key fits: The sentence after the blank does the work of demonstrating the first sentence's metaphor, and it does so through the weight of a line. The blank must therefore hand the argument over to the drawing, otherwise the demonstration looks like a change of subject. \"Before any caption\" also sets up the closing point about ink and choice." + "\n" +
      "Why the others fail: (a) is a change in production technology with no bearing on meaning. (b) is a debate about projections, a different kind of choice. (d) is about accuracy, which is not the axis this paragraph is on.",
    evidence: "the following sentence, which reads two line weights as two different claims about authority - so the blank must say that the drawing itself, not the text, makes the claim",
    passage: ""
  };

  BANK["fb4-19"] = {
    id: "fb4-19",
    topic: "Verbal Ability — Paragraph Completion",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The panel interviewed forty candidates over two weeks and afterwards could remember six. The six were described in vivid detail at every subsequent meeting, and the other thirty-four were described, when they were described at all, as having been fine. ____ The six were not the best six. They were the six whose answers could be retold, and a story survives a committee meeting in a way that a sound judgement does not.",
    options: [
      "All candidates were scored on a rubric that the panel had agreed in advance.",
      "Several members of the panel had been trained in structured interviewing.",
      "Each interview lasted forty-five minutes and followed a common structure.",
      "What a group recalls is not a sample of what the group heard."
    ],
    answer: 3,
    explanation:
      "Signal: the sentence after the blank, which corrects an assumption - not the best six, but the most retellable - so the blank must deny that memory is a fair sample." + "\n" +
      "Why the key fits: The paragraph moves from a fact about recall to a skew in the outcome. The blank must break the link a reader would assume between remembering someone and their being good, so that the next sentence has an assumption to overturn. \"Sample\" and \"heard\" also set up the vocabulary of evidence the final clause uses." + "\n" +
      "Why the others fail: (c) and (b) are procedural details that leave the inference intact. (a) is the strongest rival, since a rubric sounds relevant, but a rubric is precisely the control the paragraph is about to show to be useless once recall takes over.",
    evidence: "the sentence after the blank, which corrects an assumption - not the best six, but the most retellable - so the blank must deny that memory is a fair sample",
    passage: ""
  };

  BANK["fb4-20"] = {
    id: "fb4-20",
    topic: "Verbal Ability — Paragraph Completion",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "A subsidy is a statement about who should not pay. It is rarely described that way, because the beneficiaries are usually visible and articulate while the payers are diffuse, unorganised, and unaware that they are paying anything. A subsidy for fertiliser looks like help for a farmer; it looks like nothing at all to the taxpayer who funds it through a price he does not examine. ____ The argument at the budget meeting was never about whether the money was well spent; it was about which of the costs had been made invisible, and by whom.",
    options: [
      "Subsidies of this kind are common in agriculture and in higher education.",
      "Most subsidies are reviewed on a five-year cycle, with little public notice.",
      "The scheme had been proposed by the previous administration, and inherited.",
      "Every rupee of it moves a cost onto someone who was not in the room."
    ],
    answer: 3,
    explanation:
      "Signal: the final sentence, which relocates the argument from value for money to the invisibility of costs - so the blank must establish that a subsidy moves a cost onto an absent party." + "\n" +
      "Why the key fits: The last sentence describes an argument about who bears costs that have been hidden, and the opening sentences have already set out the asymmetry between visible beneficiaries and invisible payers. The blank has to complete that definition so the closing sentence follows from it, and \"not in the room\" gives the final clause its \"by whom\"." + "\n" +
      "Why the others fail: (a) and (b) are administrative facts with no argument in them. (c) is political provenance, which cannot supply the absent payer the last sentence needs.",
    evidence: "the final sentence, which relocates the argument from value for money to the invisibility of costs - so the blank must establish that a subsidy moves a cost onto an absent party",
    passage: ""
  };

  BANK["fb4-21"] = {
    id: "fb4-21",
    topic: "Verbal Ability — Paragraph Completion",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The tradition is admired for its continuity. Its central texts have been copied, recited and taught without interruption for six centuries, and the same phrases appear in the earliest manuscripts and in the classroom today. To say this is to say something true and to miss what happened. ____ Each generation that transmitted it also edited it, and the edits were made in the belief that nothing was being changed, by people who would have been shocked to be told that they were changing anything.",
    options: [
      "Continuity is what editing looks like from a sufficient distance.",
      "Comparatively few scholars now read the tradition in its original language.",
      "Continuity of this length is rare among traditions of a comparable age.",
      "The texts were copied by hand for most of those centuries, by scribes."
    ],
    answer: 0,
    explanation:
      "Signal: the sentence after the blank, which says that transmission was also editing and that the editors believed they changed nothing - so the blank must reframe continuity as the long-run appearance of that process." + "\n" +
      "Why the key fits: The paragraph's structure is a reversal by perspective: what looks like sameness close up is alteration over time. The blank must supply that reframing, so the following sentence can describe the mechanism. \"From a sufficient distance\" also earns the detail about people who would have been shocked at the suggestion they were changing anything." + "\n" +
      "Why the others fail: (d) is a copying detail that, on its own, supports continuity rather than explaining it. (b) is about present-day readership. (c) repeats the admiration the paragraph is about to qualify.",
    evidence: "the sentence after the blank, which says that transmission was also editing and that the editors believed they changed nothing - so the blank must reframe continuity as the long-run appearance of that process",
    passage: ""
  };

  BANK["fb4-22"] = {
    id: "fb4-22",
    topic: "Verbal Ability — Paragraph Completion",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The tool was adopted because it made the work visible. The argument for it was honest: what cannot be measured cannot be managed, and the department had never been able to say what it did all day. The instrument was installed in March and the first dashboard arrived in April. ____ Within a year the staff were doing the parts of the job the tool could see and quietly leaving the rest, and the rest was the reason the job existed at all.",
    options: [
      "Training in the new system took a fortnight for each team in the department.",
      "The vendor had promised quarterly updates and a dedicated support line.",
      "It was considerably cheaper than the system it replaced, and easier to maintain.",
      "Visibility is not a neutral property of a process that is being measured."
    ],
    answer: 3,
    explanation:
      "Signal: the sentence after the blank, which describes staff reshaping the job to fit the instrument - so the blank must state that being visible is not a neutral feature." + "\n" +
      "Why the key fits: The paragraph is an account of a measurement changing the thing measured. The blank has to state the general principle, so that the specific outcome - people optimising for the visible portion and dropping the rest - reads as an instance of it. Without the principle the outcome looks like laziness rather than a consequence of the dashboard." + "\n" +
      "Why the others fail: (c) and (b) are procurement considerations with no bearing on behaviour. (a) is training time, which does not explain why the work was re-shaped around what could be counted.",
    evidence: "the sentence after the blank, which describes staff reshaping the job to fit the instrument - so the blank must state that being visible is not a neutral feature",
    passage: ""
  };

  BANK["fb4-23"] = {
    id: "fb4-23",
    topic: "Verbal Ability — Paragraph Completion",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Everyone agrees the bridge should have been inspected more often. The agreement is sincere, it is unanimous, and it has produced no proposal of any kind in three years. The reason is that the question is never asked in the form that has an answer. ____ The interval was set in 1987, when an inspection took a week and the bridge carried a fifth of the traffic it carries now, and nobody has since been asked to defend the number.",
    options: [
      "Two other bridges in the county are in demonstrably worse condition.",
      "Inspections are costly, and the maintenance budget has been fixed since 2015.",
      "The bridge was designed by a distinguished engineer whose other work in the county still stands.",
      "A rule can outlive the reason it was written for and keep the authority of that reason."
    ],
    answer: 3,
    explanation:
      "Signal: the sentence after the blank, which dates the interval and shows that the conditions that produced it have changed - so the blank must be a principle about rules surviving their reasons." + "\n" +
      "Why the key fits: The paragraph begins with agreement, which offers no lever, and then goes looking for the source of the practice rather than its justification. The blank has to convert the agreement into a diagnosis: the number was defensible once and is now merely inherited. The final clause about nobody defending it completes that diagnosis." + "\n" +
      "Why the others fail: (b) explains why inspections are infrequent, which is the practice under examination, and says nothing about the interval. (c) is irrelevant prestige. (a) moves to other bridges and shifts the subject away from the rule.",
    evidence: "the sentence after the blank, which dates the interval and shows that the conditions that produced it have changed - so the blank must be a principle about rules surviving their reasons",
    passage: ""
  };

  BANK["fb4-24"] = {
    id: "fb4-24",
    topic: "Verbal Ability — Paragraph Completion",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Libraries were built around the assumption that information is scarce and that the building is where it lives. The shelves, the catalogue, the reference desk and the rule of silence all follow from that assumption, and so does the architecture: thick walls, small windows, and a reading room placed at the centre of the plan. ____ A reader now arrives with more material in a pocket than the shelves hold, and asks not for a book but for a place to think without one.",
    options: [
      "The building has outlived the assumption and is now asked to justify itself.",
      "Digitisation has been considerably slower than was confidently predicted throughout the 1990s.",
      "Book borrowing has declined in every age group over the past decade.",
      "Many libraries have extended their opening hours in response to demand."
    ],
    answer: 0,
    explanation:
      "Signal: the sentence after the blank, which describes the reader arriving with more than the shelves hold and asking for a place rather than a book - so the blank must pose the building's problem of justification." + "\n" +
      "Why the key fits: The paragraph exists to explain why a building designed for one scarcity is being used for another. The blank must state the mismatch as a question of purpose, so that the following sentence can show the new demand. It also has to keep the building as its subject, since the closing clause is about a place to think in." + "\n" +
      "Why the others fail: (d) is an operational response that presumes the purpose is already settled. (b) is a prediction about digitisation, which is a different debate. (c) is a trend in borrowing, which does not address what the building is now for.",
    evidence: "the sentence after the blank, which describes the reader arriving with more than the shelves hold and asking for a place rather than a book - so the blank must pose the building's problem of justification",
    passage: ""
  };

  BANK["fb4-25"] = {
    id: "fb4-25",
    topic: "Verbal Ability — Paragraph Completion",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "The committee was asked for a range and it returned a number. The request had been carefully worded, the chair had repeated it twice, and the minute records that the committee understood it. It returned a number anyway, and the number was warmly received. ____ A range invites the question of where inside it you should act; a number answers a question nobody asked, and it answers it in a way that ends the meeting.",
    options: [
      "The committee met four times over a period of two months.",
      "Its members had been chosen for their independence rather than their expertise.",
      "Precision was not more information but less of it.",
      "The number was later revised upwards, after the meeting had ended."
    ],
    answer: 2,
    explanation:
      "Signal: the two clauses after the blank, which contrast what a range and a number each do to a conversation - so the blank must say that the precision reduced rather than added information." + "\n" +
      "Why the key fits: The paragraph's argument is that the narrower answer carried less. The blank must make that counter-intuitive claim, and the two sentences that follow justify it by describing the effect of each form on a discussion. \"Not more information but less\" is exactly the claim they exist to support." + "\n" +
      "Why the others fail: (a) and (b) are procedural facts about the committee. (d) is a later revision, which would undercut rather than illustrate the complaint about false precision.",
    evidence: "the two clauses after the blank, which contrast what a range and a number each do to a conversation - so the blank must say that the precision reduced rather than added information",
    passage: ""
  };

  var SETS = [
    {
      id: 'fill-blank-03',
      title: 'Three Blanks 03',
      subtitle: 'One word per gap, three gaps fixed together',
      note: 'Twenty-five items with three blanks each, written to the shape the paper uses: every option is a semicolon triple and the three words are settled together. One gap is fixed by a collocation, a second by an antithesis already in the sentence, and the third by the clause after it \u2014 so a word that fits its own gap perfectly can still be wrong.',
      durationMin: 20,
      ids: ['fb3-01', 'fb3-02', 'fb3-03', 'fb3-04', 'fb3-05', 'fb3-06', 'fb3-07', 'fb3-08', 'fb3-09', 'fb3-10', 'fb3-11', 'fb3-12', 'fb3-13', 'fb3-14', 'fb3-15', 'fb3-16', 'fb3-17', 'fb3-18', 'fb3-19', 'fb3-20', 'fb3-21', 'fb3-22', 'fb3-23', 'fb3-24', 'fb3-25']
    },
    {
      id: 'fill-blank-04',
      title: 'Paragraph Completion 04',
      subtitle: 'One missing sentence, decided by the one after it',
      note: 'Twenty-five paragraphs with a sentence missing. The evidence is in the sentence that follows the gap \u2014 a pivot the paragraph needs, a pronoun that must have an antecedent, or an effect whose cause has to be supplied. Options that would sit comfortably in the gap and ignore what comes next are the whole difficulty.',
      durationMin: 20,
      ids: ['fb4-01', 'fb4-02', 'fb4-03', 'fb4-04', 'fb4-05', 'fb4-06', 'fb4-07', 'fb4-08', 'fb4-09', 'fb4-10', 'fb4-11', 'fb4-12', 'fb4-13', 'fb4-14', 'fb4-15', 'fb4-16', 'fb4-17', 'fb4-18', 'fb4-19', 'fb4-20', 'fb4-21', 'fb4-22', 'fb4-23', 'fb4-24', 'fb4-25']
    }
  ];

  var added = 0;
  for (var qid in BANK) {
    if (!Object.prototype.hasOwnProperty.call(BANK, qid)) continue;
    if (DATA.bank[qid]) continue;
    DATA.bank[qid] = BANK[qid];
    added++;
  }

  var stream = null;
  var streams = DATA.practice || [];
  for (var s = 0; s < streams.length; s++) {
    if (streams[s] && streams[s].stream === 'VARC') { stream = streams[s]; break; }
  }
  if (!stream) return;
  stream.groups = stream.groups || [];

  var GROUP = 'Fill in the Blanks';
  var shelf = null;
  for (var g = 0; g < stream.groups.length; g++) {
    if (stream.groups[g].group === GROUP) { shelf = stream.groups[g]; break; }
  }
  if (!shelf) {
    shelf = {
      group: GROUP,
      blurb: 'One blank, then two tied by a single relation - the sentence decides the answer, not the register.',
      items: []
    };
    stream.groups.push(shelf);
  }

  SETS.forEach(function (set) {
    var exists = false;
    for (var i = 0; i < shelf.items.length; i++) {
      if (shelf.items[i].id === set.id) { exists = true; break; }
    }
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
      subtopicGroup: GROUP,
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

  window.ORBIT_FILL_BLANKS_2 = { sets: SETS.length, questions: added };
})();
