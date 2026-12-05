/* ============================================================================
 * VARC - cloze passages
 *
 * The Notion coverage checklist for section E asks for "short contextual cloze
 * passages" alongside the single-, double- and triple-blank sentence items the
 * Fill in the Blanks shelf already holds. This is the passage-level shape: one
 * short passage of about 100 words with three gaps, and every option a
 * semicolon triple, so the candidate picks a combination rather than a word.
 *
 * The design point, taken from how the paper's own multi-blank items work: at
 * passage level a gap can be anchored by something AFTER it. "The omission is
 * not dishonest" fixes a verb two sentences earlier; "it is the reconstruction"
 * tells you what the first gap had to be. A reader who fills gaps one at a time
 * in order will pick a word that fits its own sentence and fails the passage.
 *
 * Additive: new shelf, new file. Nothing existing is modified.
 * ========================================================================== */
(function () {
  'use strict';
  var DATA = window.ORBIT_MOCK_DATA = window.ORBIT_MOCK_DATA || {};
  DATA.bank = DATA.bank || {};

  var BANK = {};
  BANK["cz-01"] = {
    id: "cz-01",
    topic: "Verbal Ability — Cloze Passage",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the option that fills all three blanks, in order.\n\nThe annual report on the water supply is a model of its kind, and that is the difficulty. Every figure in it is accurate, every source is cited, and every table has been checked by someone whose name appears at the back. The document as a whole nevertheless manages to be ____ about the one thing a reader opens it to learn. The reservoirs are described in ____ detail, the rainfall series is plotted back to 1901, and the question of whether the city will run dry is ____ in a single sentence that names neither a date nor a volume.",
    options: [
      "candid; selective; buried",
      "cagey; lavish; answered",
      "meticulous; meagre; firmly settled",
      "evasive; exhaustive; raised"
    ],
    answer: 3,
    explanation:
      "Signal: the contrast the passage builds - \"accurate\", \"cited\", \"checked\" against \"the one thing a reader opens it to learn\" - and the closing clause, where the question appears but is given neither a date nor a volume." + "\n" +
      "Why the key fits: The passage praises everything except the thing that matters, so the first gap has to name an absence of answer where there is no absence of detail. Exhaustive detail on the reservoirs is exactly what makes the evasion work, and the final sentence describes a question that has been put on the page without being answered - raised - rather than one that has been settled." + "\n" +
      "Why the others fail: (c) contradicts the first three sentences by calling the detail meagre, and a question settled in a sentence naming no date is not settled. (a) would make the report candid, so there would be nothing to evade. (b) has the question answered, which the sentence that names neither a date nor a volume cannot support.",
    evidence: "the contrast the passage builds - \"accurate\", \"cited\", \"checked\" against \"the one thing a reader opens it to learn\" - and the closing clause, where the question appears but is given neither a date nor a volume",
    passage: ""
  };

  BANK["cz-02"] = {
    id: "cz-02",
    topic: "Verbal Ability — Cloze Passage",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the option that fills all three blanks, in order.\n\nEvery measuring instrument writes its own limits into the record. A thermometer accurate to a tenth of a degree cannot ____ the difference between 9.0 and 9.1 where the reading falls between the marks, and a century of observations made with that instrument will ____ the difference as though it were not there. The omission is not dishonest, and no observer has been careless: it is ____, and it is invisible precisely because every generation uses the same instrument. A record can be perfectly faithful and still be wrong about the world in the same place for a hundred years.",
    options: [
      "register; omit; structural",
      "detect; repeat; incidental",
      "record; report; careless",
      "measure; conceal; deliberate"
    ],
    answer: 0,
    explanation:
      "Signal: the noun \"the omission\" two sentences later, which fixes the second gap as a verb meaning to leave out, and the closing claim that a record can be faithful and still wrong." + "\n" +
      "Why the key fits: The second gap is settled by an anaphor: whatever word goes there is called the omission later on. Concealing would be an act, and the passage denies dishonesty and denies carelessness. The third gap must name the kind of fault no single generation can see, which shared instruments make structural rather than deliberate." + "\n" +
      "Why the others fail: (c) contradicts \"as though it were not there\", since the difference is not being reported. (d) makes concealment and deliberation the fault, which the following sentence rules out twice. (b) is the strongest rival, but an omission caused by the only instrument everyone uses is not incidental to the practice - it is built into it.",
    evidence: "the noun \"the omission\" two sentences later, which fixes the second gap as a verb meaning to leave out, and the closing claim that a record can be faithful and still wrong",
    passage: ""
  };

  BANK["cz-03"] = {
    id: "cz-03",
    topic: "Verbal Ability — Cloze Passage",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the option that fills all three blanks, in order.\n\nA definition that covers every case covers none. If courage is whatever survives fear, then the soldier who freezes and the soldier who runs away are both ____ it, provided each can be described as having felt fear before he moved. The trouble is not that the definition is false; nothing in it can be convicted of a factual error, and it is not vague either. The trouble is that it is ____: it admits the very cases it was built to ____, and a definition that admits everything has stopped describing anything.",
    options: [
      "within; precise; describe",
      "inside; narrow; praise",
      "beyond; generous; include",
      "outside; empty; exclude"
    ],
    answer: 3,
    explanation:
      "Signal: the opening line, which is the whole item - a definition that covers every case covers none - and the closing clause, which names the cases the definition was built to reject." + "\n" +
      "Why the key fits: The first sentence states the thesis and the last clause explains it. If a definition admits the coward as easily as the brave, then neither is outside it, and the definition is empty of content rather than mistaken in detail. The third gap must be the opposite of \"admits\": the cases it was built to exclude." + "\n" +
      "Why the others fail: (c) makes the definition generous, which is close, but \"beyond it\" cannot be right if the point is that both soldiers are covered by it. (a) calls the definition precise while the passage is demonstrating that it is indiscriminate. (b) inverts the opening line, and praise is not a relation a definition can have to a case.",
    evidence: "the opening line, which is the whole item - a definition that covers every case covers none - and the closing clause, which names the cases the definition was built to reject",
    passage: ""
  };

  BANK["cz-04"] = {
    id: "cz-04",
    topic: "Verbal Ability — Cloze Passage",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the option that fills all three blanks, in order.\n\nThe subsidy was meant to make an expensive thing affordable, and instead it made an affordable thing ____. Once the price fell, everyone who had always wanted the thing bought one, and so did a great many people who had never wanted it at all, because at that price there was no reason not to. Supply did not move, the queue lengthened, and the thing became harder to obtain at the moment it became easier to pay for. The policy did not fail. It ____ a demand its designers had assumed was ____, and it did so with money that had been raised to help.",
    options: [
      "cheap; met; rising",
      "popular; measured; elastic",
      "scarce; created; fixed",
      "plentiful; redirected; unlimited"
    ],
    answer: 2,
    explanation:
      "Signal: the opening contrast between what the subsidy was meant to do and what it did, together with \"supply did not move\", and the closing \"did not fail\" against the designers' assumption." + "\n" +
      "Why the key fits: The passage is built on a reversal. The thing did not become more affordable in any useful sense; with supply fixed and a flood of new buyers it became harder to obtain. The last clause then names the mistake: demand was treated as a constant when it was not." + "\n" +
      "Why the others fail: (a) has the subsidy meeting demand, which removes the reversal the passage spends four sentences establishing. (b) treats demand as elastic, which is the correct view and not the assumption described. (d) says the thing became plentiful, which contradicts every buyer in the passage wanting one.",
    evidence: "the opening contrast between what the subsidy was meant to do and what it did, together with \"supply did not move\", and the closing \"did not fail\" against the designers' assumption",
    passage: ""
  };

  BANK["cz-05"] = {
    id: "cz-05",
    topic: "Verbal Ability — Cloze Passage",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the option that fills all three blanks, in order.\n\nEvery newsroom now has a dashboard, and every dashboard measures what a reader did rather than what a reader ____. The distinction matters because the two can ____, and in practice they do. The story that is read to the end is often the story that was easy to read, not the story that was worth reading; the paragraph that is shared is often the one that flatters. A paper that optimises for completion will slowly become ____ without deciding to, and will report its audience growing in the same quarter that its readers began to learn less.",
    options: [
      "wanted; agree; longer",
      "needed; diverge; trivial",
      "wrote; converge; popular",
      "read; coincide; expensive"
    ],
    answer: 1,
    explanation:
      "Signal: the third sentence, which puts \"easy to read\" against \"worth reading\" and so rules out any word for agreement, and the closing clause, which supplies the consequence." + "\n" +
      "Why the key fits: The paragraph's engine is a gap between what was consumed and what was needed. That gap is only visible if the two can diverge, and the sentences that follow supply the examples. The consequence - readers learning less while the audience grows - fixes the third word as something that carries no weight." + "\n" +
      "Why the others fail: (a) makes the two agree, which leaves the examples with nothing to illustrate. (c) has the dashboard measuring what a reader wrote, which no dashboard does. (d) is the strongest rival, but if the two coincide then the paragraph contradicts itself two sentences later.",
    evidence: "the third sentence, which puts \"easy to read\" against \"worth reading\" and so rules out any word for agreement, and the closing clause, which supplies the consequence",
    passage: ""
  };

  BANK["cz-06"] = {
    id: "cz-06",
    topic: "Verbal Ability — Cloze Passage",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the option that fills all three blanks, in order.\n\nRestoring a wetland is not the same as building one. A constructed marsh can be made to look right within a season: the water arrives, the reeds go in, and by the second summer the photographs are indistinguishable from the real thing. But the ____ that make a marsh work - the slow exchange between mud and water, the invertebrate populations that take years to ____ across a landscape that has to be reachable - cannot be installed on a schedule. What is built is a photograph of a marsh. What is ____ is a marsh, and the difference is measured in decades rather than in budgets.",
    options: [
      "rules; collapse; designed",
      "processes; establish; restored",
      "costs; disappear; funded",
      "plants and insects; migrate; utterly destroyed"
    ],
    answer: 1,
    explanation:
      "Signal: the two examples that follow the second gap - a slow exchange, and populations that take years - which require a word for working processes and a verb for what populations do when they arrive." + "\n" +
      "Why the key fits: The passage distinguishes an appearance from a working system, and the examples fix what each gap must hold: the things that make the marsh work, and a verb for what those populations need years to do. The closing contrast with a photograph then fixes the third word as the opposite of built." + "\n" +
      "Why the others fail: (d) names plants where the passage names a process and populations, and migrating is exactly the activity the passage says does happen. (a) has the processes collapse, which inverts the direction of the argument. (c) makes the passage about money, and funded cannot be the opposite of built.",
    evidence: "the two examples that follow the second gap - a slow exchange, and populations that take years - which require a word for working processes and a verb for what populations do when they arrive",
    passage: ""
  };

  BANK["cz-07"] = {
    id: "cz-07",
    topic: "Verbal Ability — Cloze Passage",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the option that fills all three blanks, in order.\n\nMemory is not a recording but a ____, and what it produces is edited to fit whatever the rememberer now believes. Ask two people who watched the same accident, from the same kerb, on the same afternoon, and they will ____ two accounts: one will have heard the brake, the other will have seen the swerve, and each will be entirely certain. The certainty is not evidence of accuracy. It is evidence of how ____ the reconstruction has become, and a seamless account is the one least likely to have kept its seams.",
    options: [
      "habit; remember; accurate",
      "reconstruction; give; complete",
      "decision; publish; fragile",
      "photograph; freely exchange; very recent"
    ],
    answer: 1,
    explanation:
      "Signal: the final sentence, which re-names the first gap - \"the reconstruction\" - and then asks what the certainty is evidence of, having just denied that it is accuracy." + "\n" +
      "Why the key fits: The last sentence settles the first gap by referring back to it as the reconstruction. The middle gap must be the neutral verb for producing two differing accounts. The closing line rules out accuracy and requires a word for how finished or seamless the account has become, which is what confidence actually tracks." + "\n" +
      "Why the others fail: (d) has the certainty as evidence of being recent, which the passage never claims. (a) offers accurate, which the same sentence explicitly rules out. (c) is the strongest rival, but a fragile reconstruction is the one that would produce doubt rather than certainty.",
    evidence: "the final sentence, which re-names the first gap - \"the reconstruction\" - and then asks what the certainty is evidence of, having just denied that it is accuracy",
    passage: ""
  };

  BANK["cz-08"] = {
    id: "cz-08",
    topic: "Verbal Ability — Cloze Passage",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the option that fills all three blanks, in order.\n\nA translation is judged by two standards that rarely agree, and most arguments about translations are really arguments about which standard is being applied. The first asks whether the work is ____, and rewards the version a reader in the target language can finish without noticing that anything was ever left out or moved. The second asks whether it is ____, and rewards the version that keeps the awkwardness it found, in the order it found it. A translation that satisfies the first will almost always ____ the second on the points that matter, which is why the translations readers argue about for a century are rarely the ones that were easiest to read.",
    options: [
      "readable; faithful; fail",
      "literal; free; meet",
      "brief; complete; ignore",
      "accurate; elegantly turned; pass"
    ],
    answer: 0,
    explanation:
      "Signal: the gloss after each gap - \"can finish without noticing\" names the first standard, \"keeps the awkwardness\" names the second - and the closing clause about which translations survive." + "\n" +
      "Why the key fits: Each gap is defined by the clause that follows it, which is what makes the two standards separable. Once separated, the last sentence states the relation between them, and a century of argument tells you it is opposition rather than harmony." + "\n" +
      "Why the others fail: (d) reverses the two standards, since elegance is not what keeps awkwardness. (b) puts literal and free the wrong way round against their own glosses. (c) makes the two standards compatible, so the sentence about argument has nothing left to explain.",
    evidence: "the gloss after each gap - \"can finish without noticing\" names the first standard, \"keeps the awkwardness\" names the second - and the closing clause about which translations survive",
    passage: ""
  };

  BANK["cz-09"] = {
    id: "cz-09",
    topic: "Verbal Ability — Cloze Passage",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the option that fills all three blanks, in order.\n\nRights are cheap to declare and expensive to ____. A constitution that promises every citizen a home has done something real; nobody should pretend otherwise. But what it has done is to ____ an obligation, not to discharge one, and the distance between those two verbs is where most political disappointment lives. The obligation then falls on a government that must find the land, the money and the argument, in that order, and it is at that point that the promise is either ____ or quietly narrowed until it means something a government can afford.",
    options: [
      "explain; describe; praised",
      "write; hide; ignored",
      "honour; create; kept",
      "defend; refuse; broken"
    ],
    answer: 2,
    explanation:
      "Signal: \"not to discharge one\" in the second sentence, which sets creating against meeting, and the closing pair \"either ____ or quietly narrowed\", which requires one positive outcome." + "\n" +
      "Why the key fits: The second sentence does the work for both early gaps: if the constitution has not discharged the obligation, it has created one, and the first sentence has already placed the expense in the honouring rather than in the declaring. The closing either/or puts one word in a positive slot, so it must be the promise being kept." + "\n" +
      "Why the others fail: (b) repeats the declaring that the first sentence calls cheap. (d) has a constitution refusing an obligation, and broken leaves the closing pair with two negatives. (a) makes the second sentence describe rather than create, which leaves the government's burden with no cause.",
    evidence: "\"not to discharge one\" in the second sentence, which sets creating against meeting, and the closing pair \"either ____ or quietly narrowed\", which requires one positive outcome",
    passage: ""
  };

  BANK["cz-10"] = {
    id: "cz-10",
    topic: "Verbal Ability — Cloze Passage",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the option that fills all three blanks, in order.\n\nAn experiment is a question put to nature, and like any question it ____ part of the answer in advance. The choice of what to hold constant, of which variable to move and which merely to watch, decides what can ____ be seen at the end of it. This is not a scandal and it is not a complaint about science; it is the reason a well-designed experiment is ____, and the reason a badly designed one can run for twenty years without ever being wrong. A design that forecloses nothing has not been designed.",
    options: [
      "quietly hides; easily; wholly reproducible",
      "contains; possibly; informative",
      "announces; rarely; dangerous",
      "repeats; never; expensive"
    ],
    answer: 1,
    explanation:
      "Signal: the three-fold list that follows - hold constant, move, watch - which shows what a design forecloses, and the closing paradox about an experiment that is never wrong." + "\n" +
      "Why the key fits: The list is the evidence that a design decides in advance what can show up, so the second gap must be the word for what becomes visible. The last clause is the giveaway: an experiment that can never be wrong tells you nothing, so the virtue being named is informativeness." + "\n" +
      "Why the others fail: (d) says the experiment repeats the answer, which no list of design choices supports. (a) makes a good experiment reproducible, a real virtue but not the one the closing paradox is about. (c) is close on the adverb, but announces and dangerous do not follow from anything the passage says.",
    evidence: "the three-fold list that follows - hold constant, move, watch - which shows what a design forecloses, and the closing paradox about an experiment that is never wrong",
    passage: ""
  };

  BANK["cz-11"] = {
    id: "cz-11",
    topic: "Verbal Ability — Cloze Passage",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the option that fills all three blanks, in order.\n\nThe case for open offices rested on a claim about ____, and the claim was never tested before the walls came down. Put people in one room, the argument ran, and ideas will cross the desks without an appointment. What the studies found was close to the opposite: face-to-face conversation ____ when the partitions were removed, by something like seventy per cent, because the same openness that let a colleague see you also let them ____ you at any moment of the day. Headphones did the rest, and the office became a room full of people quietly signalling that they were not available.",
    options: [
      "efficiency; rose; notice",
      "supervision; stopped entirely; avoid",
      "comfort; continued; imitate",
      "serendipity; fell; interrupt"
    ],
    answer: 3,
    explanation:
      "Signal: \"ideas will cross the desks without an appointment\" names the first gap, and \"what the studies found was close to the opposite\" fixes the direction of the second." + "\n" +
      "Why the key fits: The first gap is defined by the sentence that follows it, and the second by the contrast with the expectation. The clause about seeing and interrupting supplies the mechanism, which only works if the openness permitted interruption. The final image of headphones completes a decline rather than a rise." + "\n" +
      "Why the others fail: (a) reverses the finding the passage states and contradicts the headphones. (b) has conversation stopping entirely, which is stronger than the studies support and makes the mechanism clause redundant. (c) leaves the second gap rising, which the closing image cannot continue.",
    evidence: "\"ideas will cross the desks without an appointment\" names the first gap, and \"what the studies found was close to the opposite\" fixes the direction of the second",
    passage: ""
  };

  BANK["cz-12"] = {
    id: "cz-12",
    topic: "Verbal Ability — Cloze Passage",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the option that fills all three blanks, in order.\n\nA map is a promise about scale, and every promise has an ____. The London tube map makes the centre larger and the suburbs smaller so that a journey of three stops looks like a journey of three stops, whatever the walking involved. That is not a defect; it is the whole point of the drawing, and it is why the map can be read in four seconds by somebody who has never been to the city. But what it gains in ____ it loses in distance, and a traveller who plans a walk from it will arrive ____, having allowed eight minutes for a mile and a half.",
    options: [
      "exception; legibility; late",
      "error; accuracy; early",
      "answer; beauty; tired",
      "audience; prestige; eventually"
    ],
    answer: 0,
    explanation:
      "Signal: the clause \"so that a journey of three stops looks like a journey of three stops\" - which names what the drawing gains - and the closing consequence, which follows from what it loses." + "\n" +
      "Why the key fits: The tube map is the standard case of a distortion deliberately made. Its gain is that it can be taken in at a glance, and its loss is distance, so a traveller trusting it to plan a walk will misjudge the time. An exception is what any promise about scale must have." + "\n" +
      "Why the others fail: (b) has the map gain accuracy while the passage has just said it distorts distances. (c) puts beauty in the gain slot, which the four-second reading does not describe. (d) makes the map's gain prestige, which no part of the passage supports.",
    evidence: "the clause \"so that a journey of three stops looks like a journey of three stops\" - which names what the drawing gains - and the closing consequence, which follows from what it loses",
    passage: ""
  };

  BANK["cz-13"] = {
    id: "cz-13",
    topic: "Verbal Ability — Cloze Passage",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the option that fills all three blanks, in order.\n\nAir conditioning made the hot world ____, and in doing so it made the heat ____. A city where every interior is cooled can keep working through a heatwave at almost normal output, which means it no longer has to ____ its buildings, its working hours or its streets to the climate it stands in. The comfort is entirely real and nobody who has it would give it up. But the adaptation that comfort replaces is also real, it takes decades, and it has not happened, which is why the same heatwave that empties an uncooled city now kills people in a cooled one.",
    options: [
      "profitable; visible; sell",
      "dangerous; relentlessly public; abandon",
      "unbearable; worse; heat",
      "habitable; invisible; adapt"
    ],
    answer: 3,
    explanation:
      "Signal: the second sentence, which lists what the city no longer has to change - buildings, hours, streets - and so fixes the third gap as a verb for adjusting to a climate." + "\n" +
      "Why the key fits: The paragraph is about a comfort that removes the pressure to adapt. The second sentence names the things that would otherwise have been altered, which fixes the third verb. The final sentence, with its uncooled city and its cooled one, requires the first two gaps to describe a workable surface with the underlying problem unaddressed." + "\n" +
      "Why the others fail: (c) says the heat became worse, which the passage does not claim and the list does not support. (a) makes the buildings the thing no longer sold, which nothing in the passage suggests. (b) has the city abandon its streets, which is far stronger than adjusting working hours.",
    evidence: "the second sentence, which lists what the city no longer has to change - buildings, hours, streets - and so fixes the third gap as a verb for adjusting to a climate",
    passage: ""
  };

  BANK["cz-14"] = {
    id: "cz-14",
    topic: "Verbal Ability — Cloze Passage",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the option that fills all three blanks, in order.\n\nPeer review is often described as a ____, and like most filters it removes the wrong things as well as the right ones. It reliably catches the paper that is careless about its method: the sample that does not fit the claim, the statistic that has been run twice. It is much less reliable against the paper that is careful about its method and wrong about its ____, because a reviewer with the right expertise is usually the one most committed to the assumption being ____, and a shared assumption is the one thing a competent reader does not think to check.",
    options: [
      "reward; field; funded",
      "formality; raw data; collected",
      "filter; question; challenged",
      "conversation; length; edited"
    ],
    answer: 2,
    explanation:
      "Signal: the appositive \"like most filters\", which names the first gap outright, and the contrast between careless-about-method and careful-about-method." + "\n" +
      "Why the key fits: The first gap is given away by the clause that follows it, which is a deliberate generosity. The third sentence contrasts two failures, so the second gap must name what the careful-but-wrong paper gets wrong - its framing rather than its numbers. The final clause then explains why that failure survives: the expert is the one who shares the assumption." + "\n" +
      "Why the others fail: (b) puts the data in the wrong slot, since the passage says the method is careful. (d) makes peer review a conversation, which the filter image then contradicts. (a) makes it a reward, which does not go with removing things.",
    evidence: "the appositive \"like most filters\", which names the first gap outright, and the contrast between careless-about-method and careful-about-method",
    passage: ""
  };

  BANK["cz-15"] = {
    id: "cz-15",
    topic: "Verbal Ability — Cloze Passage",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the option that fills all three blanks, in order.\n\nThe most useful word in a long argument is often ____. It tells the reader that the writer has noticed the objection and has decided to ____ it rather than answer it, and it does this while sounding like the opposite of what it is doing. A concession offered in that tone is not a concession at all; it is a ____, executed in full view of an audience that is meant to be impressed by the fairness of it. A reader who does not hear the difference will come away believing that the writer has been generous, when what the writer has been is careful.",
    options: [
      "perhaps; welcome; mistake",
      "however; acknowledge; manoeuvre",
      "therefore; safely ignore; conclusion",
      "and; repeat; summary"
    ],
    answer: 1,
    explanation:
      "Signal: the three-part structure - concede in appearance, then not answer, then be mistaken for generous - which requires a pivot word, a verb for noticing, and a noun for a move rather than a gift." + "\n" +
      "Why the key fits: The passage turns on a distinction between acknowledging an objection and answering it. A word that pivots is needed at the front, the verb must name the noticing without the answering, and the final noun must name the act for what it is: a move made in an argument." + "\n" +
      "Why the others fail: (c) makes the writer ignore the objection, which removes the appearance the passage depends on. (d) offers no pivot, so the sentence has nothing to turn on. (a) makes the writer welcome the objection, which is not a manoeuvre and would not impress anyone.",
    evidence: "the three-part structure - concede in appearance, then not answer, then be mistaken for generous - which requires a pivot word, a verb for noticing, and a noun for a move rather than a gift",
    passage: ""
  };

  BANK["cz-16"] = {
    id: "cz-16",
    topic: "Verbal Ability — Cloze Passage",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the option that fills all three blanks, in order.\n\nInsurance is a business built on ____, which is why it is so hard to run honestly and why every honest account of it sounds faintly insulting. A company that has correctly priced a risk will lose money to the handful of its customers who claim, and the temptation is to sell instead to the many who will not. The product is only worth buying if the buyer cannot ____ what the seller knows, and it is only profitable if the seller can. Both conditions are necessary, they point in opposite directions, and every regulator in the industry is trying to hold them ____.",
    options: [
      "ignorance; predict; together",
      "trust; check; apart",
      "statistics; afford; roughly constant",
      "risk; understand; separate"
    ],
    answer: 0,
    explanation:
      "Signal: the two requirements in the penultimate sentence, stated as both necessary and pointing in opposite directions, and the final sentence about a regulator." + "\n" +
      "Why the key fits: The passage sets out a genuine conflict: the buyer must not be able to work out the risk, and the seller must. Both are conditions of the business existing, so the last verb must be one of holding them simultaneously rather than separating them." + "\n" +
      "Why the others fail: (b) makes the buyer unable to check what the seller knows, which is the same requirement rather than the opposite one, and apart is what a regulator holding two things is trying to avoid. (c) makes the product depend on affordability, which no sentence supports. (d) has both parties understanding, which collapses the conflict entirely.",
    evidence: "the two requirements in the penultimate sentence, stated as both necessary and pointing in opposite directions, and the final sentence about a regulator",
    passage: ""
  };

  BANK["cz-17"] = {
    id: "cz-17",
    topic: "Verbal Ability — Cloze Passage",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the option that fills all three blanks, in order.\n\nA city's character is preserved by ____ rather than by rules, and the difference shows the moment the economy changes. The rule that forbids a tower is repealed in a single session; the fact that nobody has ever built above four storeys here is much harder to ____, because it is not written down anywhere and so there is nothing to repeal. What looks like regulation is usually the visible edge of something older, and the older thing is the one that ____. Planners discover this slowly, usually after they have spent a decade writing rules that everybody ignores.",
    options: [
      "law; enforce; changes",
      "money; always afford; falls",
      "habit; argue with; lasts",
      "design; defend; matters"
    ],
    answer: 2,
    explanation:
      "Signal: the contrast \"the rule that forbids a tower is repealed\" against \"nobody has ever built above four storeys\", which sets a written instrument against an unwritten one." + "\n" +
      "Why the key fits: The two examples separate a rule from a custom, and the second is described as harder to displace. The final sentence then names the custom as the durable thing, so the verb must be one of persisting rather than being enacted." + "\n" +
      "Why the others fail: (a) puts law in the durable slot, which the first sentence has already said is repealed in a session. (b) makes character a matter of money, which neither example supports. (d) keeps the discussion on argument, which is what the passage says is the weaker instrument.",
    evidence: "the contrast \"the rule that forbids a tower is repealed\" against \"nobody has ever built above four storeys\", which sets a written instrument against an unwritten one",
    passage: ""
  };

  BANK["cz-18"] = {
    id: "cz-18",
    topic: "Verbal Ability — Cloze Passage",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the option that fills all three blanks, in order.\n\nA measurement becomes a target and stops being a ____. The hospital judged on waiting times will treat the patients it can treat quickly and quietly move the rest down the corridor; the school judged on pass rates will enter the students who will pass. In each case the number is still accurate, nobody has falsified anything, and the thing it was built to ____ has moved somewhere the number cannot reach. This is not fraud. It is what happens when a proxy is asked to do the work of the thing it ____, and it is the ordinary fate of almost every good statistic that becomes a headline.",
    options: [
      "record; record; measured",
      "measure; measure; stood for",
      "number; improve; replaced again",
      "target; describe; produced"
    ],
    answer: 1,
    explanation:
      "Signal: the phrase \"the number is still accurate\" - which keeps the number honest - together with \"has moved\", which locates the failure in the thing represented." + "\n" +
      "Why the key fits: The passage insists nothing is falsified, so the failure is that the number and its subject have come apart. The first gap must name what a measurement is when it is not a target; the second must name the purpose the number was built for; and the third must name the relation between a proxy and its subject." + "\n" +
      "Why the others fail: (c) has the number improved, which contradicts \"still accurate and has moved\". (d) puts produced in the final slot, which does not fit the proxy relation at all. (a) is circular - a measure that stops being a measure, and the thing it was built to record has moved - and leaves the proxy unnamed.",
    evidence: "the phrase \"the number is still accurate\" - which keeps the number honest - together with \"has moved\", which locates the failure in the thing represented",
    passage: ""
  };

  BANK["cz-19"] = {
    id: "cz-19",
    topic: "Verbal Ability — Cloze Passage",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the option that fills all three blanks, in order.\n\nThe speed of a reply has come to stand in for its ____. An answer that arrives in seconds feels attentive, and one that takes a day feels like neglect, even when the second is the considered one and the first was typed while the sender was walking. Nobody decided this. The medium has ____ a value it never argued for, in the way that a road acquires a speed limit, and the reader has ____ it without noticing, in the way that a driver stops noticing the limit. The cost is paid by whoever takes the time to think, and the cost is paid in reputation.",
    options: [
      "length; invented; flatly rejected",
      "cost; lost; defended",
      "quality; acquired; absorbed",
      "tone; demanded; measured"
    ],
    answer: 2,
    explanation:
      "Signal: \"even when the second is the considered one\", which puts speed against quality, and the two parallel similes, which fix what the medium and the reader each did." + "\n" +
      "Why the key fits: The sentence contrasts a fast answer with a considered one, so the noun being stood in for is quality. The closing sentences distribute the process between the medium and the reader: the medium came to carry the value without arguing for it, and the reader took it in unexamined." + "\n" +
      "Why the others fail: (a) makes speed stand in for length, which the contrast with considered does not support. (b) has the medium losing a value, which reverses the point. (d) makes the reader measure the value, which is a deliberate act, and the passage says the reader did not notice.",
    evidence: "\"even when the second is the considered one\", which puts speed against quality, and the two parallel similes, which fix what the medium and the reader each did",
    passage: ""
  };

  BANK["cz-20"] = {
    id: "cz-20",
    topic: "Verbal Ability — Cloze Passage",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the option that fills all three blanks, in order.\n\nMost reforms fail in the ____, not in the design, and the failures are almost never anybody's fault. A policy is written for the case its authors had in mind and then handed to a department that has no ____ to make it work, because its budget was set two years earlier, and no ____ to say so, because saying so is a career risk. The failure surfaces years later, in an evaluation nobody commissioned, and is blamed on the policy rather than on the gap between the two. The authors are usually sincere, the department is usually competent, and the thing still does not happen.",
    options: [
      "implementation; incentive; reason",
      "evaluation; trained and willing staff; budget",
      "legislation; money; time",
      "election; clear authority; a settled plan"
    ],
    answer: 0,
    explanation:
      "Signal: \"handed to a department\" names the first gap, and the pairing \"no X to make it work ... and no Y to say so\" requires one word for motivation and one for a ground on which to object." + "\n" +
      "Why the key fits: The passage locates failure after design, in the handover, which is what implementation names. The department's problem is described twice and in parallel: it lacks a motive to make the policy work and a ground for admitting that it does not. The final clause then blames the wrong party because the gap is invisible." + "\n" +
      "Why the others fail: (c) makes the failure legislative, which contradicts \"not in the design\". (d) has the department lacking a plan, but the passage says the plan existed and was handed over. (b) puts the failure in evaluation, which the closing clause treats as the place it is discovered rather than made.",
    evidence: "\"handed to a department\" names the first gap, and the pairing \"no X to make it work ... and no Y to say so\" requires one word for motivation and one for a ground on which to object",
    passage: ""
  };

  BANK["cz-21"] = {
    id: "cz-21",
    topic: "Verbal Ability — Cloze Passage",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the option that fills all three blanks, in order.\n\nA library's catalogue is a claim about what exists, and the claim is made quietly, one subject heading at a time. A book that has never been catalogued is, for practical purposes, ____; a book catalogued under the wrong subject does not exist under the right one, and a reader looking for it will conclude that nothing of the kind has ever been written. This is why the cataloguer's ____ is a real power, and why libraries have argued about their own headings for a century. Nobody is ____ anything: no book is removed, no page is blacked out, and the collection still ends up with an edge that somebody drew.",
    options: [
      "catalogued; training; removing",
      "badly misplaced; a modest salary; reading",
      "unavailable; discretion; censoring",
      "rare; memory; buying"
    ],
    answer: 2,
    explanation:
      "Signal: \"does not exist under the right one\", which fixes the first gap as practical unavailability rather than physical loss, and the closing disclaimer \"nobody is ... anything\"." + "\n" +
      "Why the key fits: The paragraph is about an edge created without anyone drawing attention to a decision. A book nobody can find is unavailable rather than absent, the choice of subject heading is an exercise of discretion, and the final sentence must name something nobody is doing - which the passage then says has happened anyway." + "\n" +
      "Why the others fail: (b) has a book that has never been catalogued described as misplaced, which is a different fault. (d) makes it rare, which is a claim about holdings rather than about the catalogue. (a) is circular, and removing names the act the passage is careful to deny.",
    evidence: "\"does not exist under the right one\", which fixes the first gap as practical unavailability rather than physical loss, and the closing disclaimer \"nobody is ... anything\"",
    passage: ""
  };

  BANK["cz-22"] = {
    id: "cz-22",
    topic: "Verbal Ability — Cloze Passage",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the option that fills all three blanks, in order.\n\nTwo people can look at the same evidence and reasonably reach different conclusions, provided they ____ different things in advance, and in most disagreements about policy they do. What looks like a disagreement about facts is often a disagreement about which ____ count, and the two people are not being dishonest when they talk past each other. This is not a counsel of despair. It means the argument can be ____ rather than merely continued, but only by making the buried assumption explicit first, and buried assumptions are hard to see precisely because they are the ground the arguer is standing on.",
    options: [
      "assume; facts; joined",
      "read; books; won",
      "want; people; avoided",
      "remember; days; shortened"
    ],
    answer: 0,
    explanation:
      "Signal: the pivot \"this is not a counsel of despair\", which requires the last clause to offer a way forward rather than a verdict, and \"by making the buried assumption explicit first\", which names the way forward." + "\n" +
      "Why the key fits: The passage describes a disagreement that looks factual and is not. The first gap must be the prior commitments that produce the split, the second must be the things whose selection is in dispute, and the last must be an outcome that is achievable given the method named in the same sentence." + "\n" +
      "Why the others fail: (b) makes the two people read different books, which is not the situation described. (c) has them want different people and avoids the argument, which the closing clause contradicts. (d) is unserious and cannot be reconciled with the phrase buried assumption.",
    evidence: "the pivot \"this is not a counsel of despair\", which requires the last clause to offer a way forward rather than a verdict, and \"by making the buried assumption explicit first\", which names the way forward",
    passage: ""
  };

  BANK["cz-23"] = {
    id: "cz-23",
    topic: "Verbal Ability — Cloze Passage",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the option that fills all three blanks, in order.\n\nThe reason a rumour travels faster than a correction is not that people prefer ____, and it is not that they are careless. It is that the rumour explains something and the correction only ____ it. A claim that names a villain gives the reader a story with a shape, a beginning and an end, and something to do with the feeling the story produced. A statement that the villain was not involved leaves the reader holding an ____ and a blank where the explanation used to be, and the blank is harder to pass on than the story was.",
    options: [
      "gossip; confirms; excuse",
      "evidence; doubts; argument",
      "plain ordinary truth; repeats; answer of a sort",
      "falsehood; removes; absence"
    ],
    answer: 3,
    explanation:
      "Signal: \"the rumour explains something and the correction only X it\", which requires a verb for taking away, and \"a blank where the explanation used to be\"." + "\n" +
      "Why the key fits: The passage denies the easy explanation in its first sentence and supplies a structural one. The correction removes a story without replacing it, so the third gap must name what the reader is left holding - an absence rather than a rival account." + "\n" +
      "Why the others fail: (c) makes the correction repeat the claim, which the next sentence contradicts. (a) makes the rumour gossip, which is a category rather than a preference, and confirms does not fit the word only. (b) has the correction doubt the claim, which is not what removing a villain does.",
    evidence: "\"the rumour explains something and the correction only X it\", which requires a verb for taking away, and \"a blank where the explanation used to be\"",
    passage: ""
  };

  BANK["cz-24"] = {
    id: "cz-24",
    topic: "Verbal Ability — Cloze Passage",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the option that fills all three blanks, in order.\n\nA teacher's most valuable diagnostic tool is the ____ answer, which is why a test that everybody passes has told the tester almost nothing. A correct answer may have been reached by the intended route or by luck; a wrong answer reached by the intended route tells you ____ where the misunderstanding sits, and it tells you in a form you can act on before the next lesson. This is why a good question is designed to be ____ by a reasonable student who has not yet understood the point, and why a question that nobody fails is a question that has not been asked yet.",
    options: [
      "long; partly; graded",
      "model; often; written",
      "very best; roughly; marked",
      "wrong; exactly; failed"
    ],
    answer: 3,
    explanation:
      "Signal: the semicolon in the second sentence, which contrasts a correct answer with a wrong one reached by the intended route, and the closing claim about a test everyone passes." + "\n" +
      "Why the key fits: The paragraph argues for productive failure. The wrong answer is the instrument, the intended route is what makes it precise, and the final claim about a test everybody passes requires the design aim to be failure rather than success." + "\n" +
      "Why the others fail: (c) has the answer marked rather than failed, which leaves the closing sentence unconnected. (a) puts length and grading in slots the route argument does not fill. (b) makes the aim to be written, which says nothing about diagnosis at all.",
    evidence: "the semicolon in the second sentence, which contrasts a correct answer with a wrong one reached by the intended route, and the closing claim about a test everyone passes",
    passage: ""
  };

  BANK["cz-25"] = {
    id: "cz-25",
    topic: "Verbal Ability — Cloze Passage",
    qtype: "mcq",
    difficulty: "IPMAT Indore · exam standard",
    prompt: "Choose the option that fills all three blanks, in order.\n\nEvery institution has an official account of how decisions are made, and a working account that ____ it. The official account describes a committee, a quorum and a minute; the working account describes the two people who telephone each other on the Sunday before the committee meets. Neither account is a ____: the first is what the institution would defend in public, and the second is what actually ____. The trouble begins when the two are far enough apart that a new member cannot move from one to the other, and does not know which of them to believe.",
    options: [
      "contradicts; lie; happens",
      "merely copies; mistake; fails",
      "quietly supports; secret; matters",
      "improves on; a habit; changes"
    ],
    answer: 0,
    explanation:
      "Signal: \"neither account is a X\" followed by a defence of both accounts as true in different registers, and the closing clause about a new member moving between them." + "\n" +
      "Why the key fits: The passage is careful to say that both accounts are honest, so the second gap cannot be lie. The first gap must be the relation between an official and a working account, which is contradiction rather than support; and the closing image of a new member unable to move between the two requires the third gap to name what actually takes place." + "\n" +
      "Why the others fail: (c) has the working account support the official one, which makes the pair redundant. (d) makes the working account an improvement, which the passage's even-handedness does not support. (b) has the accounts copy each other, which leaves nothing for the final warning to be about.",
    evidence: "\"neither account is a X\" followed by a defence of both accounts as true in different registers, and the closing clause about a new member moving between them",
    passage: ""
  };

  var SETS = [
    {
      id: 'cloze-01',
      title: 'Cloze Passages 01',
      subtitle: 'Three gaps per passage, one combination per answer',
      note: "Twenty-five cloze passages. Each passage has three gaps and every option is a semicolon triple, so the answer is a combination. At least one gap in each passage is anchored by a word that comes AFTER it \u2014 a later noun that renames it, a contrast, or a consequence \u2014 so reading in order and filling as you go will produce a set that fits its own sentences and fails the passage.",
      durationMin: 25,
      ids: ['cz-01', 'cz-02', 'cz-03', 'cz-04', 'cz-05', 'cz-06', 'cz-07', 'cz-08', 'cz-09', 'cz-10', 'cz-11', 'cz-12', 'cz-13', 'cz-14', 'cz-15', 'cz-16', 'cz-17', 'cz-18', 'cz-19', 'cz-20', 'cz-21', 'cz-22', 'cz-23', 'cz-24', 'cz-25']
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

  var GROUP = 'Cloze Passages';

  var shelf = null;
  for (var g = 0; g < stream.groups.length; g++) {
    if (stream.groups[g].group === GROUP) { shelf = stream.groups[g]; break; }
  }
  if (!shelf) {
    shelf = {
      group: GROUP,
      blurb: 'A whole passage with three gaps. Some gaps are decided by a word that comes after them.',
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
      difficulty: 'IIM Indore level \u00b7 cloze \u00b7 MCQ only',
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

  window.ORBIT_CLOZE = { sets: SETS.length, questions: added };
})();
