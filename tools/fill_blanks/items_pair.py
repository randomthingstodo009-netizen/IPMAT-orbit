"""Two-blank items: sets 09 to 12, twenty-five each.

The two blanks are never two separate questions. One marker in the sentence --
a "while", a "though", a colon, a "rather than" -- fixes the relation between the
halves, and the right option is the pair that keeps that relation. Every
distractor is a pair that reads well in isolation and breaks the relation, so the
item cannot be answered by taking the blanks one at a time.

The option format is IPMAT Indore's own. Up to 2021 the papers printed a multi-blank
option comma-separated; from 2022 every multi-blank option is semicolon-separated
("indistinguishable; reversible", ind23-va-76). This shelf follows the current
convention, which is also what sets 01-04 already use.

Two blanks is the rarest shape in the papers -- five of the eight years carry one or
none -- so these sets are built to the same standard as the three-blank ones rather
than to a lighter one: each option is an independent pair, never a recombination of
another option's words.
"""

import model  # noqa: E402  (tools/fill_blanks is on the path when this is imported)

SHAPE = {'blanks': 2, 'mode': 'sentence'}

EXPL = ("Signal: {signal}.\n"
        "Why the key fits: {why}\n"
        "Why the others fail: {others}")

ITEMS = []


def add(qid, prompt, options, answer, signal, why, others):
    ITEMS.append({
        'id': qid,
        'topic': 'Verbal Ability — Two Blanks',
        'qtype': 'mcq',
        'difficulty': 'IPMAT Indore · exam standard',
        'prompt': prompt,
        'options': options,
        'answer': answer,
        'explanation': EXPL.format(signal=signal, why=why, others=others),
        'evidence': signal,
        'passage': '',
    })

# --- Set 09: contrast between two clauses ------------------------------------
add("fb9-01",
    "The scheme was ____ in design and ____ in execution: the plan was sound and the "
    "delivery was a shambles.",
    ["sound; chaotic", "flawed; assured", "impeccable; meticulous", "haphazard; slipshod"], 0,
    "the colon gives one half to each blank, in the order the blanks appear",
    "The colon says the plan was sound and the delivery a shambles, so the first blank must be a virtue and the second a vice. 'Sound; chaotic' keeps that order exactly.",
    "'Flawed' contradicts the soundness the colon states, 'assured' contradicts the shambles, and 'impeccable' with 'meticulous' or 'haphazard' with 'slipshod' gives two virtues or two vices where the colon describes a plan that was good and an execution that was not.")

add("fb9-02",
    "One who is ____ keeps working through obstacles, while one who is ____ gives up at "
    "the first setback.",
    ["assiduous; querulous", "querulous; assiduous", "dogged; sullen", "listless; stubborn"], 0,
    "'while' sets two opposed characters, and 'keeps working' fixes the first",
    "A person who works through obstacles is assiduous, and the contrasting figure who complains and quits is querulous. The 'while' promises opposition, and only one pair supplies a virtue and its opposite.",
    "The reversed pair attaches the complaining character to the clause about persistence, and 'sullen' and 'listless' describe moods rather than the persistence the first clause names.")

add("fb9-03",
    "The evidence was ____ and the prose ____, so the report was read by everyone and "
    "quoted by nobody.",
    ["thin; lucid", "slight; opaque", "ample; turgid", "copious; leaden"], 0,
    "'read by everyone' needs readable prose, and 'quoted by nobody' needs nothing worth quoting",
    "The two effects split: everyone read it, so the prose was clear, and nobody quoted it, so the substance was thin. 'Thin; lucid' is the only pair that explains both halves of the outcome.",
    "'Opaque' and 'leaden' prose would explain a report nobody read, and 'ample' or 'copious' evidence would explain one that was quoted; 'slight' at least leaves the prose unexplained, so each of the others accounts for one effect and contradicts the other.")

add("fb9-04",
    "The lecturer was ____ but ____: the hall was full and half of it had left before the "
    "end.",
    ["popular; tedious", "tedious; popular", "celebrated; brisk", "obscure; gripping"], 0,
    "'but' sets the full hall against the emptying one, so the two blanks pull apart",
    "A full hall shows popularity and an emptying one shows boredom; the 'but' requires one of each, in that order.",
    "The reversed pair makes the lecturer dull yet draws a full hall, which the second clause contradicts, and 'brisk' and 'gripping' would not empty a room.")

add("fb9-05",
    "The two accounts are ____ in their conclusions and ____ in their reasoning, which is "
    "why the reviewer read one and skimmed the other.",
    ["identical; different", "different; identical", "matching; parallel", "divergent; sound"], 0,
    "the reviewer's two treatments imply the accounts differed in one respect only",
    "Reading one and skimming the other means the second added nothing except its working; the conclusions were the same and the argument was not. 'Identical; different' gives that asymmetry.",
    "Matching pairs would leave no reason to treat the two accounts differently, and the reversed pair makes the reasoning the same and the conclusions different, which is exactly what would have made both worth reading.")

add("fb9-06",
    "The translation is ____ with the original's argument and ____ with its jokes, which "
    "is why it is used in philosophy seminars and not in the theatre.",
    ["faithful; careless", "careless; faithful", "scrupulous; boisterous", "sloppy; witty"], 0,
    "the two settings in the second half tell you which half was preserved",
    "Use in philosophy seminars shows the argument was carried over, and its absence from the theatre shows the humour was not. 'Faithful; careless' assigns the two in that order.",
    "'Careless' with the argument would keep the translation out of seminars, and a pair that is 'witty' towards the jokes would have made it stageable.")

add("fb9-07",
    "The witness was ____ but ____, so the court believed the account and doubted the "
    "identification.",
    ["credible; hesitant", "hesitant; credible", "convincing; certain", "doubtful; assured"], 0,
    "belief and doubt are attached to different things in the second half",
    "The court believed one part of the evidence and doubted another, so the blanks must split: the account was credible and the identification hesitant. Only that order supports both halves of the consequence.",
    "A wholly 'convincing' or wholly 'doubtful' witness leaves one half of the court's response unexplained, and the reversed pair attaches the doubt to the account the court believed.")

add("fb9-08",
    "The building is ____ and its fittings are ____, so the photographs flatter it and the "
    "residents complain.",
    ["handsome; shoddy", "shoddy; handsome", "imposing; luxurious", "drab; sturdy"], 0,
    "photographs flatter what is seen and residents suffer what is used",
    "A structure that photographs well and is complained about by those living in it must be attractive in appearance and poor in its fittings. 'Handsome; shoddy' assigns the two in the order the sentence needs.",
    "'Shoddy' would not flatter in a photograph, and 'luxurious' fittings would leave the residents nothing to complain about.")

add("fb9-09",
    "The plan was ____ but not ____: it named every step and set no date for any of them.",
    ["detailed; scheduled", "scheduled; detailed", "thorough; costed", "broad; timed"], 0,
    "'but not' with a colon separating content from timing",
    "Every step named is detail; no date for any is the absence of scheduling. The 'but not' frame asks for a quality and the further quality it lacks, in that order.",
    "'Scheduled' would claim the dates the colon denies, and 'costed' or 'timed' leave the first blank describing something other than the content the sentence supplies.")

add("fb9-10",
    "The committee was ____ in its findings and ____ in its tone: it named the failures "
    "plainly and apologised for none of them.",
    ["forthcoming; unsparing", "unsparing; forthcoming", "reticent; apologetic", "guarded; contrite"], 0,
    "the colon shows candour in content and no softening in manner",
    "Naming failures plainly is candour, and apologising for none is the absence of softening; both halves are severe. 'Forthcoming; unsparing' supplies frankness and severity in order.",
    "'Apologetic' and 'contrite' are what the second clause denies, and 'reticent' is what plainly naming the failures rules out.")

add("fb9-11",
    "The data were ____ and the analysis ____, so the paper was accepted and later "
    "withdrawn.",
    ["sound; flawed", "flawed; sound", "solid; impeccable", "shaky; careful"], 0,
    "acceptance followed by withdrawal needs something that passed one check and failed another",
    "The paper got past review and then failed afterwards, which means one half was defensible and the other was not. 'Sound; flawed' gives the data the review could accept and the analysis the later check could not.",
    "Two of a kind would make either the acceptance or the withdrawal hard to explain, and the reversed pair would have the review accept flawed data while the analysis was sound.")

add("fb9-12",
    "The speech was ____ but ____: it ran for two hours and made a single point.",
    ["long; thin", "thin; long", "brief; dense", "polished; moving"], 0,
    "'but' sets length against substance, in that order",
    "Two hours is length, and a single point in two hours is a lack of substance; the 'but' requires the two blanks to measure different things. 'Long; thin' does that.",
    "The reversed pair would call the speech short and substantial, which the colon denies, and 'dense' or 'moving' would supply a second merit instead of a contrast.")

add("fb9-13",
    "The proposal was ____ enough to be funded and ____ enough to be abandoned, which is "
    "why it survived for a year and then vanished.",
    ["plausible; vague", "vague; plausible", "credible; rigorous", "modest; concrete"], 0,
    "survival then collapse needs the qualities that make each stage possible",
    "It had to look credible to be funded and be loose enough to fall apart once examined; 'plausible; vague' supplies those in the order of the two stages.",
    "A wholly 'rigorous' proposal would not have collapsed, and a wholly 'vague' one would not have been funded; the reversed pair attaches plausibility to the stage of collapse.")

add("fb9-14",
    "The reviewer was ____ about the book and ____ about its author, which is why the "
    "publisher took the criticism quietly.",
    ["harsh; generous", "generous; harsh", "scathing; scathing", "lavish; rapturous"], 0,
    "the publisher's calm shows one half was softened",
    "Criticism the publisher could take quietly usually spares the person while attacking the work, so the book's verdict was severe and the author's treatment kind. 'Harsh; generous' gives that order.",
    "'Generous' about the book would give the publisher nothing to take quietly, and 'rapturous' praise would not read as criticism at all.")

add("fb9-15",
    "The theory is ____ in its predictions and ____ in its assumptions, which is why it is "
    "used and distrusted at once.",
    ["precise; arbitrary", "arbitrary; precise", "exact; elegant", "wobbly; ornate"], 0,
    "use and distrust attach to different halves of the theory",
    "Accuracy where it can be tested earns its use, and assumptions that were simply chosen explain the distrust; 'precise; arbitrary' splits the two in order.",
    "'Elegant' assumptions would be a virtue and so would not explain the distrust, 'ornate' is not an assumption a theory makes about its predictions, and the reversed pair makes a theory whose predictions are arbitrary.")

add("fb9-16",
    "The room was ____ but ____, so it photographed well and nobody wanted to work in it.",
    ["light; cramped", "cramped; light", "airy; spacious", "dim; draughty"], 0,
    "photographs register what the eye sees and not what the body feels",
    "A room that looks good in a photograph and is unwelcome to work in must be bright and too small. 'Light; cramped' assigns each to its blank in order.",
    "'Cramped' would not photograph well, and 'spacious' rooms would leave nobody a reason to refuse to work in them.")

add("fb9-17",
    "The report was ____ where the evidence was strong and ____ where it was thin, which "
    "is the reverse of what one expects.",
    ["cautious; bold", "bold; cautious", "confident; hesitant", "tentative; assured"], 0,
    "'the reverse of what one expects' fixes the inversion",
    "The expectation is boldness where the evidence is strong and caution where it is thin; the report does the opposite. 'Cautious; bold' is the inversion, in that order.",
    "'Bold; cautious' is the ordinary pattern, and the sentence says this report reverses it; 'confident; hesitant' describes the expected order, not the reported one.")

add("fb9-18",
    "The scheme is ____ in principle and ____ in practice, which is why it is praised in "
    "seminars and ignored in offices.",
    ["elegant; unwieldy", "unwieldy; elegant", "simple; graceful", "baroque; seamless"], 0,
    "praise in seminars and neglect in offices attach to different halves",
    "A scheme admired in the abstract and unusable at work is neat in conception and hard to handle in use. 'Elegant; unwieldy' supplies both in the order the sentence gives.",
    "'Unwieldy' in principle would not earn seminar praise, and a scheme that was 'graceful' or 'seamless' in practice would not be ignored in offices.")

add("fb9-19",
    "The witness was ____ about the times and ____ about the faces, which is why her "
    "statement was believed in part.",
    ["precise; vague", "vague; precise", "exact; reliable", "mistaken; alert"], 0,
    "belief in part means one half of the statement held up",
    "A statement believed in part rests on a part that was firm, so the times must have been precise and the faces not. 'Precise; vague' gives that order.",
    "A witness who was 'reliable' about the faces would be believed on both counts, and 'mistaken' would give nothing to believe.")

add("fb9-20",
    "The festival was ____ and its organisation ____, which is why it was well attended "
    "and widely criticised.",
    ["popular; chaotic", "chaotic; popular", "lavish; meticulous", "modest; efficient"], 0,
    "attendance and criticism attach to different aspects of the festival",
    "A festival that drew crowds and was criticised for its running had appeal and poor management; 'popular; chaotic' assigns those in order.",
    "Two chaotic words would not explain the crowds, and 'meticulous' organisation would leave nothing to criticise.")

add("fb9-21",
    "The editor was ____ with the writing and ____ with the writer, which is why the "
    "manuscript came back covered in notes and not in red ink.",
    ["severe; gentle", "gentle; severe", "harsh; cutting", "indulgent; patient"], 0,
    "many notes and no red ink separate the judgement from the manner",
    "Covered in notes means hard criticism of the text; no red ink means it was not delivered harshly. 'Severe; gentle' gives that pairing.",
    "Two gentle words would leave few notes, and 'cutting' or 'indulgent' collapse the distinction the red ink draws.")

add("fb9-22",
    "The two essays reach ____ conclusions by ____ routes, which is why they are printed "
    "together.",
    ["similar; different", "different; similar", "opposite; parallel", "rival; separate"], 0,
    "printing two essays together is worth doing when the journey differs",
    "Two pieces worth putting side by side usually arrive at the same place by different paths; 'similar; different' supplies that in order.",
    "Two different conclusions would make the pairing a debate rather than a comparison, and two similar routes would make the second essay redundant.")

add("fb9-23",
    "The town is ____ in summer and ____ in winter, which is why the hotels close in "
    "October.",
    ["crowded; deserted", "deserted; crowded", "thriving; brisk", "sleepy; cheerful"], 0,
    "closing in October follows from a summer peak and a winter trough",
    "Hotels that shut after the season depend on a busy summer and an empty winter, so the town must be full in summer and empty in winter. 'Crowded; deserted' gives that order.",
    "The reversed pair makes the town empty in summer and full in winter, and 'thriving; brisk' describes two busy seasons, which would keep the hotels open.")

add("fb9-24",
    "The medicine is ____ against the fever and ____ against the cause, which is why the "
    "patient improves and relapses.",
    ["effective; useless", "useless; effective", "potent; curative", "feeble; decisive"], 0,
    "improvement followed by relapse needs a treatment that works on one thing only",
    "A drug that brings the fever down and lets the illness return works on the symptom and not on what produces it: 'effective; useless' in that order.",
    "Two useless words would not explain the improvement, and 'curative' would have prevented the relapse.")

add("fb9-25",
    "The argument is ____ in its premises and ____ in its conclusion, which is why it "
    "persuades nobody who reads it twice.",
    ["sound; unsupported", "unsupported; sound", "flawed; valid", "steady; unanswerable"], 0,
    "a reader who returns to the argument finds the join, not the parts, at fault",
    "Premises that hold with a conclusion they do not carry produce an argument that fails on a second reading; 'sound; unsupported' gives that shape.",
    "Unsupported premises would fail a first reading, and 'unanswerable' would leave the second reading with nothing to find.")

# --- Set 10: cause and consequence ------------------------------------------
add("fb10-01",
    "Because the wells had been ____ for a decade, the village water was ____ by the time "
    "the survey arrived.",
    ["neglected; contaminated", "contaminated; neglected", "cleaned; filtered", "sealed; pure"], 0,
    "'because' makes the first blank the cause of the second",
    "A decade without maintenance lets pollution into a water supply, so neglect is the cause and contamination the effect. 'Neglected; contaminated' gives that order.",
    "The 'because' fixes which blank is the cause; 'filtered' and 'pure' describe water that the neglect would not have produced.")

add("fb10-02",
    "The road had been ____ so badly that the repairs were ____ within a year.",
    ["laid; needed", "needed; laid", "surfaced; completed", "maintained; postponed"], 0,
    "'so badly that' makes the quality of the first act the reason for the second",
    "Badly laid surfacing fails quickly, so repairs become necessary soon: 'laid; needed' supplies the act and its consequence.",
    "'Completed' repairs would mean the surfacing held, and 'postponed' would leave the timeline unexplained; the frame needs a consequence that follows.")

add("fb10-03",
    "The scheme had been ____ to so many committees that no single body felt ____ for it.",
    ["referred; responsible", "responsible; referred", "assigned; consulted", "copied; answerable"], 0,
    "diffusion of responsibility is the consequence the second blank must name",
    "When a matter passes through many committees, each assumes another is handling it, so accountability dissolves: 'referred; responsible' in order.",
    "'Consulted' describes a process rather than the loss of accountability, and 'answerable' with 'copied' does not follow from the number of committees.")

add("fb10-04",
    "The manuscript had been ____ in a damp cellar, so several pages were ____ by the time "
    "they were catalogued.",
    ["stored; illegible", "illegible; stored", "kept; catalogued", "bound; preserved"], 0,
    "damp storage is the cause and the state of the pages its effect",
    "Damp damages ink, so pages left in a cellar for years become unreadable: 'stored; illegible' gives cause and result in the order of the blanks.",
    "'Preserved' would mean the damp did no harm, and 'catalogued' repeats what the sentence says happened later rather than naming the damage.")

add("fb10-05",
    "The team had been ____ so rapidly that the manager could not ____ who was working on "
    "what.",
    ["expanded; track", "tracked; expand", "hired; train", "trained; hire"], 0,
    "'so rapidly that' makes the growth the reason for the loss of oversight",
    "Fast growth outruns supervision, so a manager loses track: 'expanded; track' states the change and its consequence.",
    "'Train' and 'hire' leave the consequence unrelated to the speed of growth, and the second blank must be a capacity the first has taken away.")

add("fb10-06",
    "The rumour had been ____ so often that the newspaper printed it as ____.",
    ["repeated; fact", "fact; repeated", "denied; rumour", "discussed; gossip"], 0,
    "repetition is offered as the reason for the paper's confidence",
    "A claim often repeated acquires the standing of fact, which is what the paper's printing shows: 'repeated; fact' in that order.",
    "'Denied' would make the paper less likely to print it as fact, and 'gossip' would not explain the paper's confidence.")

add("fb10-07",
    "The foundations had been ____ so poorly that the wing had to be ____ within five "
    "years.",
    ["laid; rebuilt", "rebuilt; laid", "poured; extended", "inspected; sold"], 0,
    "bad foundations force replacement rather than addition",
    "Foundations that cannot carry a structure mean the structure above must be taken down and made again: 'laid; rebuilt' gives the defective act and its consequence.",
    "The wing cannot have been rebuilt as the cause of the foundations being laid, and 'extended' or 'sold' would not follow from a structural failure.")

add("fb10-08",
    "The island had been ____ for so long that its language had ____ almost no loanwords.",
    ["isolated; absorbed", "absorbed; isolated", "settled; borrowed", "conquered; kept"], 0,
    "isolation is what keeps a language from borrowing",
    "A community cut off from others has little contact to borrow from, so its vocabulary stays its own: 'isolated; absorbed' names the state and the (absent) effect, in order.",
    "A language that was 'conquered' would have borrowed heavily, and 'kept' would reverse the effect the sentence establishes.")

add("fb10-09",
    "The firm had been ____ so heavily that the auditors could not ____ the accounts at "
    "all.",
    ["leveraged; certify", "certified; leverage", "audited; borrow", "fined; publish"], 0,
    "heavy borrowing is what prevents an auditor from signing off",
    "A balance sheet carrying too much debt leaves the auditor unable to vouch for the accounts: 'leveraged; certify' gives cause and effect.",
    "An auditing firm cannot be leveraged as the cause of its own inability to certify, and 'publish' would be a step after certification rather than a substitute for it.")

add("fb10-10",
    "The river had been ____ so much that the fields downstream were ____ every spring.",
    ["diverted; flooded", "flooded; diverted", "dredged; fertile", "straightened; dry"], 0,
    "upstream diversion is offered as the cause of the downstream water",
    "When a channel is changed, water arrives where it did not before, so fields flood each spring: 'diverted; flooded' in order.",
    "'Fertile' and 'dry' describe outcomes a diversion would not produce, and the fields cannot have been flooded as the cause of the river being diverted.")

add("fb10-11",
    "The terms had been ____ in such haste that the agreement ____ an entire category of "
    "claims.",
    ["drafted; excluded", "excluded; drafted", "signed; covered", "revised; included"], 0,
    "haste in drafting is offered as the reason for a gap in the document",
    "Rushed drafting leaves things out, so a class of claims falls outside the agreement: 'drafted; excluded' gives the haste and the omission.",
    "'Covered' and 'included' reverse the consequence, and the agreement cannot exclude claims as the cause of its own drafting.")

add("fb10-12",
    "The evidence had been ____ so carelessly that the jury could not ____ it.",
    ["handled; credit", "credited; handle", "presented; follow", "sealed; open"], 0,
    "careless handling of evidence is what destroys its reliability",
    "Evidence that has been mishandled can no longer be believed, so the jury cannot give it credit: 'handled; credit' in that order.",
    "'Follow' is about comprehension rather than believability, and the jury cannot have credited the evidence as the cause of its being mishandled.")

add("fb10-13",
    "The city had been ____ so fast that the drains could no longer ____ the flow.",
    ["built up; carry", "carried; build", "rebuilt; block", "drained; hold"], 0,
    "rapid construction is the cause of drainage capacity failing",
    "A city that grows quickly puts more water into pipes designed for a smaller place: 'built up; carry' gives the growth and the failure in order.",
    "'Block' and 'hold' describe what a broken drain does, not what a city's growth forces on it, and the second blank must be something the first has defeated.")

add("fb10-14",
    "The letter had been ____ so carefully that even its ____ was noted by the archivist.",
    ["folded; crease", "creased; fold", "typed; address", "copied; error"], 0,
    "care in folding is the cause of the archivist noticing the fold itself",
    "A letter folded with such care that its crease is worth recording is an object treated as important: 'folded; crease' in order.",
    "An 'error' would not be a mark of care, and a crease cannot have caused the letter to be folded.")

add("fb10-15",
    "The orchestra had been ____ so long with too few players that the hall's acoustics "
    "had been ____ around it.",
    ["performing; tuned", "tuned; performed", "rehearsing; rebuilt", "funded; designed"], 0,
    "the reduced ensemble is the cause, the adjusted hall the effect",
    "A hall whose sound was adjusted to a small orchestra shows that the small orchestra had become the norm: 'performing; tuned' gives the cause and the effect.",
    "The hall cannot have been tuned as the cause of the orchestra performing, and 'rebuilt' or 'designed' describe decisions taken before the shortage rather than after it.")

add("fb10-16",
    "The recipe had been ____ so many times that nobody could say which version was ____.",
    ["copied; original", "original; copied", "translated; authentic", "altered; accurate"], 0,
    "copying is what destroys the distinction between an original and its descendants",
    "After many copyings the first text can no longer be identified: 'copied; original' names the act and the loss.",
    "'Authentic' and 'accurate' leave the question of priority unaddressed, which is what 'which version' asks.")

add("fb10-17",
    "The route had been ____ so often that the ground was ____ along the whole length.",
    ["walked; bare", "bare; walked", "mapped; marked", "flooded; muddy"], 0,
    "repeated walking is the cause of worn ground",
    "Traffic wears vegetation away, so a much-used path shows bare earth along its length: 'walked; bare' in order.",
    "'Marked' describes an act of surveying rather than the wear the sentence describes, and ground cannot be bare as the cause of people walking it.")

add("fb10-18",
    "The clause had been ____ so narrowly that the courts ____ it in three separate "
    "judgments.",
    ["drafted; overturned", "overturned; drafted", "phrased; upheld", "published; ignored"], 0,
    "narrow drafting is offered as the reason for repeated reversal",
    "A provision drawn too tightly fails the cases it was meant to cover, so courts strike it down: 'drafted; overturned' gives the cause and the series of effects.",
    "'Upheld' would mean the clause survived, which contradicts the point of the sentence, and the courts cannot have overturned it as the cause of its drafting.")

add("fb10-19",
    "The room had been ____ so thoroughly that the smell of smoke had ____ from the "
    "curtains.",
    ["cleaned; vanished", "vanished; cleaned", "painted; returned", "aired; deepened"], 0,
    "thorough cleaning is the cause of the smell going",
    "Cleaning removes what holds the smell, so it disappears from the fabric: 'cleaned; vanished' in order.",
    "'Returned' and 'deepened' reverse the effect, and a smell cannot vanish as the cause of the room being cleaned.")

add("fb10-20",
    "The staff had been ____ so bluntly that several of them ____ within a month.",
    ["informed; resigned", "resigned; informed", "consulted; stayed", "flattered; complained"], 0,
    "the manner of the announcement is the cause of the departures",
    "News delivered without care produces resignations: 'informed; resigned' gives the act and its effect.",
    "'Stayed' and 'complained' are weaker than the departures the sentence reports, and staff cannot resign as the cause of being informed.")

add("fb10-21",
    "The dam had been ____ so long that the silt had ____ the reservoir's capacity by a "
    "third.",
    ["neglected; reduced", "reduced; neglected", "repaired; increased", "measured; filled"], 0,
    "neglect is the cause, silting is the effect",
    "A dam left alone lets sediment build up behind it, which takes away storage: 'neglected; reduced' in order.",
    "'Increased' capacity would not follow from silting, and the capacity cannot have been reduced as the cause of the dam being neglected.")

add("fb10-22",
    "The rules had been ____ so loosely that nobody could say what was ____.",
    ["written; permitted", "permitted; written", "enforced; expected", "translated; meant"], 0,
    "loose drafting is the cause of the uncertainty about permission",
    "Rules drawn without precision leave the boundary of what is allowed unclear: 'written; permitted' gives the cause and the uncertainty.",
    "What was 'expected' is a different question from what was allowed, and what was permitted cannot have caused the rules to be written.")

add("fb10-23",
    "The archive had been ____ so thoroughly that nobody could tell what had been ____.",
    ["weeded; removed", "removed; weeded", "catalogued; added", "moved; damaged"], 0,
    "thorough removal destroys the record of what was taken",
    "Disposal carried out completely leaves no trace of the material that went: 'weeded; removed' in order.",
    "'Added' and 'damaged' describe other acts, and what had been removed cannot be the cause of the weeding.")

add("fb10-24",
    "The bridge had been ____ so badly that the council ____ it to a single lane.",
    ["maintained; restricted", "restricted; maintained", "widened; closed", "painted; reopened"], 0,
    "poor maintenance is the cause of the restriction",
    "A structure kept in bad repair can no longer take full traffic, so the council limits it: 'maintained; restricted' gives cause and effect.",
    "'Closed' and 'reopened' describe a different decision, and the council cannot have restricted the bridge as the cause of its being maintained.")

add("fb10-25",
    "The recipe had been ____ so heavily that the dish no longer ____ like the original.",
    ["adapted; tasted", "tasted; adapted", "published; looked", "salted; smelled"], 0,
    "heavy adaptation is the cause of the loss of the original taste",
    "Enough changes to a recipe take it away from what it was: 'adapted; tasted' gives the alterations and the result.",
    "'Looked' and 'smelled' name other senses than the one 'the original' recalls, and a dish cannot taste like the original as the cause of its being adapted.")

# --- Set 11: definition and apposition --------------------------------------
add("fb11-01",
    "A ____ is a statement of what a word means, while an ____ is an example of the word "
    "in use.",
    ["definition; illustration", "illustration; definition", "entry; citation", "gloss; etymology"], 0,
    "the two clauses define the terms in the order the blanks appear",
    "A statement of meaning is a definition and an example of use is an illustration; the sentence gives one clause to each, in that order.",
    "'Citation' is an example of use but the first blank would then be the illustration, reversing the order the clauses take; 'gloss' and 'etymology' name a marginal note and a word's history.")

add("fb11-02",
    "A ____ clause can stand alone as a sentence, whereas a ____ clause cannot.",
    ["main; subordinate", "subordinate; main", "simple; complex", "finite; non-finite"], 1 if False else 0,
    "independence comes first in the sentence, dependence second",
    "A clause that can stand alone is main and one that cannot is subordinate; the 'whereas' sets the two in that order.",
    "The reversed pair calls the dependent clause independent, and 'finite' and 'non-finite' describe verb forms rather than whether a clause can stand.")

add("fb11-03",
    "An ____ is a word with the same meaning as another, whereas an ____ is a word with "
    "the opposite meaning.",
    ["synonym; antonym", "antonym; synonym", "acronym; homonym", "homophone; homograph"], 0,
    "same meaning is given first, so the first blank takes the same-meaning term",
    "A word of the same meaning is a synonym and one of opposite meaning is an antonym; the clauses give the two in that order.",
    "'Homonym' and 'homograph' concern shared spelling rather than opposed meaning, 'homophone' and 'acronym' are not about meaning at all, and the reversed pair attaches the opposite-meaning term to the clause about sameness.")

add("fb11-04",
    "A ____ is a charge on a person's income, whereas a ____ is a charge on the profit of "
    "a company.",
    ["income tax; corporation tax", "corporation tax; income tax",
     "property tax; sales tax", "excise duty; stamp duty"], 0,
    "individual income comes first, company profit second",
    "A charge on personal income is income tax and one on company profit is corporation tax; the clauses define them in that order.",
    "'Property tax' and 'excise duty' fall on land and on goods, neither on company profit, and the reversed pair gives the company term to the clause about a person.")

add("fb11-05",
    "The ____ of a word is its literal meaning, whereas its ____ is the feeling it carries.",
    ["denotation; connotation", "connotation; denotation", "definition; derivation", "spelling; sound"], 0,
    "literal meaning comes first in the sentence, feeling second",
    "A word's literal meaning is its denotation and the feeling it carries is its connotation; the clauses take them in that order.",
    "'Derivation' is a word's history and 'sound' is how it is spoken; the reversed pair gives the feeling to the literal meaning.")

add("fb11-06",
    "A ____ is a rule made by a legislature, whereas a ____ is a rule made by an "
    "administrative body.",
    ["statute; regulation", "regulation; statute", "bill; ruling", "mandate; verdict"], 0,
    "the legislature comes first in the sentence",
    "A rule made by a legislature is a statute and one made by an administrative body is a regulation; the clauses give them in that order.",
    "A 'bill' is a proposed statute rather than one made, and a 'verdict' is a finding in a case; the reversed pair credits administrative bodies with making statutes.")

add("fb11-07",
    "A ____ is a summary of a text's main points, as opposed to a ____, which is a critical "
    "assessment of it.",
    ["synopsis; review", "review; synopsis", "precis; paraphrase", "abstract; index"], 0,
    "summary comes first, assessment second",
    "A summary of main points is a synopsis and a critical assessment is a review; the sentence defines them in that order.",
    "A 'paraphrase' restates rather than assesses, and an 'index' locates passages; the reversed pair attaches the assessment to the clause about summary.")

add("fb11-08",
    "A ____ is a place where goods are stored before sale, whereas a ____ is a place where "
    "they are made.",
    ["warehouse; factory", "factory; warehouse", "depot; showroom", "market; workshop"], 0,
    "storage is defined first, manufacture second",
    "Storage before sale belongs to a warehouse and manufacture to a factory; the clauses take them in that order.",
    "A 'showroom' displays goods for sale rather than making them, and 'depot' is another storage term; the reversed pair makes the factory a place of storage.")

add("fb11-09",
    "The ____ of a story is the sequence of events, while its ____ is the order in which "
    "they are told.",
    ["plot; narrative", "narrative; plot", "setting; theme", "premise; climax"], 0,
    "events first, telling second",
    "The events in the order they happen are the plot and the order of telling is the narrative arrangement; the sentence gives them in that order.",
    "'Setting' and 'theme' concern place and subject rather than order, and the reversed pair swaps the two.")

add("fb11-10",
    "A ____ is a figure of speech that compares without using 'like', while a ____ compares "
    "by using it.",
    ["metaphor; simile", "simile; metaphor", "analogy; allegory", "hyperbole; idiom"], 0,
    "the comparison without 'like' is given first",
    "A comparison that does without 'like' is a metaphor and one that uses it is a simile; the clauses define them in that order.",
    "'Allegory' is a sustained narrative device and 'hyperbole' is exaggeration, so neither answers the definition; the reversed pair attaches the 'like'-less definition to simile.")

add("fb11-11",
    "A ____ is a legal order to appear in court, whereas a ____ is an order to produce "
    "documents.",
    ["summons; subpoena", "subpoena; summons", "warrant; injunction", "affidavit; verdict"], 0,
    "appearance is defined first, production of documents second",
    "An order to appear is a summons and an order to produce documents is a subpoena; the clauses take them in that order.",
    "An 'affidavit' is a sworn statement and a 'warrant' authorises an arrest or search; the reversed pair gives the documents order to appearance.")

add("fb11-12",
    "An ____ is a person who studies a subject for its own sake, whereas a ____ applies it "
    "for payment.",
    ["academic; practitioner", "practitioner; academic", "theorist; novice", "authority; apprentice"], 0,
    "study for its own sake comes first",
    "Study for its own sake is the academic's work and paid application is the practitioner's; the clauses define them in that order.",
    "An 'apprentice' is paid to learn rather than to apply, and a 'novice' is simply inexperienced; the reversed pair gives paid application to the clause about study.")

add("fb11-13",
    "The ____ of a drug is the dose at which it becomes harmful, while its ____ is the dose "
    "at which it works as intended.",
    ["toxicity; efficacy", "efficacy; toxicity", "dosage; potency", "shelf life; purity"], 0,
    "harm is defined first, intended effect second",
    "The dose at which harm begins is the toxicity and the dose that works is the efficacy; the clauses take them in that order.",
    "'Dosage' is a quantity of medicine rather than a threshold, and 'potency' concerns strength; the reversed pair attaches harm to the clause about intended effect.")

add("fb11-14",
    "A ____ is a period of work experience, whereas an ____ is a period of supervised "
    "training in a trade.",
    ["internship; apprenticeship", "apprenticeship; internship",
     "probation; residency", "placement; induction"], 0,
    "work experience is defined first",
    "A period of work experience is an internship and supervised training in a trade is an apprenticeship; the clauses give them in that order.",
    "'Probation' is a trial period after hiring and 'induction' an orientation, neither a course of trade training; the reversed pair gives the trade training to the clause about experience.")

add("fb11-15",
    "The ____ of an economy is the part owned by the state, whereas the ____ is the part "
    "owned privately.",
    ["public sector; private sector", "private sector; public sector",
     "formal sector; informal sector", "primary sector; service sector"], 0,
    "state ownership is given first",
    "State ownership defines the public sector and private ownership the private sector; the clauses take them in that order.",
    "The 'informal sector' is the part outside regulation, not the part owned by the state, and 'primary' and 'service' sectors divide the economy by activity; the reversed pair attaches private ownership to the state's part.")

add("fb11-16",
    "The ____ of a building is what it is made of, while its ____ is what it is used for.",
    ["fabric; function", "function; fabric", "frame; facade", "site; style"], 0,
    "material comes first, use second",
    "The material a building is made of is its fabric and its use is its function; the clauses define them in that order.",
    "A 'facade' is one face of a building and 'style' its manner, neither its use; the reversed pair gives use to the clause about material.")

add("fb11-17",
    "A ____ is a first draft submitted for comment, whereas a ____ is a text checked before "
    "printing.",
    ["manuscript; proof", "proof; manuscript", "typescript; abstract", "draft; blurb"], 0,
    "the draft is defined first",
    "A draft sent for comment is a manuscript and a text checked before printing is a proof; the clauses take them in that order.",
    "An 'abstract' is a summary and a 'blurb' a publisher's description; the reversed pair makes the proof the draft.")

add("fb11-18",
    "An ____ is a payment made before work is done, whereas a ____ is paid after it.",
    ["advance; fee", "fee; advance", "deposit; bonus", "retainer; royalty"], 0,
    "'before' comes first in the sentence, 'after' second",
    "Money paid before work is an advance and payment after it is a fee; the 'before ... after' contrast fixes the order.",
    "A 'bonus' is discretionary and a 'royalty' is paid per sale, neither simply after work; the reversed pair gives the after-payment term to the clause about payment in advance.")

add("fb11-19",
    "The ____ of an argument is its form, while its ____ is the truth of what it concludes.",
    ["validity; soundness", "soundness; validity", "structure; clarity", "premise; conclusion"], 0,
    "form is given first, truth second",
    "Validity concerns the form of an argument and soundness the truth of its premises and conclusion; the clauses take them in that order.",
    "'Clarity' is not truth, and 'premise' and 'conclusion' are the parts of an argument rather than its properties; the reversed pair gives truth to the clause about form.")

add("fb11-20",
    "A ____ is a word's history, whereas a ____ is a word's meaning in a particular "
    "context.",
    ["derivation; usage", "usage; derivation", "root; register", "prefix; idiom"], 0,
    "history is given first",
    "A word's history is its derivation and its meaning in context is its usage; the clauses take them in that order.",
    "A 'prefix' is part of a word and an 'idiom' is a fixed phrase; 'register' concerns formality rather than meaning, and the reversed pair attaches context to history.")

# --- Set 12: the same relation, one clause each ------------------------------
add("fb12-01",
    "The lecture was ____ enough for beginners and ____ enough for specialists, which is "
    "why the hall was full of both.",
    ["clear; substantial", "substantial; clear", "simple; entertaining", "advanced; thorough"], 0,
    "two different audiences need two different virtues, in the order given",
    "Beginners need clarity and specialists need substance; a hall full of both means the talk had each. 'Clear; substantial' assigns them in the order the sentence states.",
    "'Entertaining' would not satisfy specialists, and 'advanced' would lose the beginners; one virtue repeated would satisfy one audience only.")

add("fb12-02",
    "The garden is ____ rather than ____: it is planted to look after itself and needs "
    "nothing from a gardener.",
    ["wild; formal", "formal; wild", "sparse; lush", "tidy; neglected"], 0,
    "'rather than' with a colon describing self-sufficiency",
    "A garden planted to need no gardener has given up its formal arrangement, so the blank and its contrast are wildness and formality in that order.",
    "'Formal' would describe a garden that needs constant work, which the colon denies, and 'lush' or 'neglected' describe condition rather than design.")

add("fb12-03",
    "The report is ____ rather than ____: it states the failures and lets the reader draw "
    "the conclusion.",
    ["neutral; accusatory", "accusatory; neutral", "detailed; brief", "factual; inaccurate"], 0,
    "recording without concluding is an uncoloured manner, contrasted with a blaming one",
    "A report that lists failures and stops leaves the moral work to the reader, so it is neutral rather than accusatory; the frame takes them in that order.",
    "'Accusatory' names the tone the colon rules out, and 'brief' or 'inaccurate' answer questions the colon does not raise.")

add("fb12-04",
    "The method is ____ rather than ____: it works from a hundred cases towards a single "
    "rule.",
    ["inductive; deductive", "deductive; inductive", "empirical; theoretical", "qualitative; statistical"], 0,
    "many cases to one rule is the direction that names the method",
    "Reasoning from particulars to a general rule is induction, and the method it is set against moves the other way: 'inductive; deductive' in order.",
    "The reversed pair describes reasoning from a rule to cases; 'qualitative' and 'statistical' divide evidence by kind rather than by direction.")

add("fb12-05",
    "The evidence is ____ rather than ____: three witnesses describe the same event "
    "without having spoken to one another.",
    ["corroborative; circumstantial", "circumstantial; corroborative",
     "documentary; oral", "physical; testimonial"], 0,
    "independent accounts of one event are corroboration, not inference",
    "Three witnesses who never spoke giving the same account corroborate; the evidence is direct rather than inferred from surrounding facts, so 'corroborative; circumstantial' in order.",
    "'Circumstantial' is what the sentence denies, since three witnesses are direct, and 'documentary' and 'oral' divide evidence by medium rather than by kind of inference.")

add("fb12-06",
    "The style is ____ rather than ____: the sentences are short, the verbs active, and no "
    "image is used twice.",
    ["plain; ornate", "ornate; plain", "modern; archaic", "formal; colloquial"], 0,
    "short active sentences are the bare manner",
    "Sentences without ornament describe a plain style, and the form it is set against is the elaborated one; 'plain; ornate' takes them in the frame's order.",
    "'Ornate' is the opposite of everything the colon lists, and 'archaic' or 'colloquial' describe age and register rather than ornament.")

add("fb12-07",
    "The instruction is ____ rather than ____: it names the goal and leaves the method to "
    "you.",
    ["directive; prescriptive", "prescriptive; directive", "approximate; measured", "informal; formal"], 0,
    "naming an end without a method is direction, not prescription",
    "An instruction that sets the goal and leaves the means open directs without prescribing; the frame takes 'directive; prescriptive' in order.",
    "'Prescriptive' would mean the method was laid down, which the colon denies, and 'precise' would supply the very detail the colon says is missing.")

add("fb12-08",
    "The settlement is ____ rather than ____: it fixes the boundary and leaves ownership "
    "open.",
    ["partial; comprehensive", "comprehensive; partial", "provisional; final", "written; verbal"], 0,
    "one question settled and another left open measures coverage",
    "A settlement that resolves the boundary and not the ownership covers part of the dispute, so it is partial rather than complete; the frame takes them in that order.",
    "'Comprehensive' would mean everything was settled, and 'verbal' concerns the form the settlement took rather than what it covered.")

add("fb12-09",
    "The study is ____ rather than ____: it takes one snapshot of one group.",
    ["cross-sectional; longitudinal", "longitudinal; cross-sectional",
     "quantitative; qualitative", "controlled; observational"], 0,
    "a single moment of one group is the definition of the first term",
    "One snapshot from one group is cross-sectional, and the design it is set against follows subjects over years; the frame takes them in that order.",
    "'Longitudinal' would mean repeated measurement over time, which the snapshot rules out, and 'controlled' concerns comparison groups rather than time.")

add("fb12-10",
    "The argument is ____ rather than ____: it appeals to sympathy and offers no evidence.",
    ["rhetorical; evidential", "evidential; rhetorical", "persuasive; weak", "formal; informal"], 0,
    "appeal to feeling against appeal to proof",
    "An argument that works on sympathy without evidence persuades by rhetoric rather than by proof; the frame takes them in order.",
    "'Evidential' is what the colon denies, and 'weak' or 'informal' describe the argument's quality or register rather than its means of persuading.")

add("fb12-11",
    "The design is ____ rather than ____: every feature has a job, and nothing is there to "
    "be looked at.",
    ["functional; decorative", "decorative; functional", "modern; traditional", "cheap; luxurious"], 0,
    "work against ornament, in the order the colon gives",
    "A design in which each part works and none is ornamental is functional rather than decorative; the frame takes them in that order.",
    "'Decorative' is what the second clause denies, and 'cheap' and 'luxurious' name a price rather than a purpose.")

add("fb12-12",
    "His account is ____ rather than ____: he describes what he saw and never says what it "
    "meant.",
    ["descriptive; interpretative", "interpretative; descriptive",
     "detailed; impressionistic", "plain; false"], 0,
    "description without meaning is the distinction drawn",
    "An account that records what was seen and stops short of meaning is descriptive rather than interpretative; the frame takes them in order.",
    "'Interpretative' would mean he drew meaning, which the colon denies, and 'inaccurate' would be a fault rather than a mode.")

add("fb12-13",
    "The policy is ____ rather than ____: it applies to every firm, with no exemptions.",
    ["universal; selective", "selective; universal", "generous; stingy", "temporary; permanent"], 0,
    "no exemptions removes the possibility of choosing cases",
    "A rule that reaches every firm without exception is universal rather than selective; the frame takes them in that order.",
    "'Selective' is contradicted by the absence of exemptions, and 'temporary' concerns duration rather than reach.")

add("fb12-14",
    "The reform is ____ rather than ____: it changes how the tax is collected and leaves "
    "the rate alone.",
    ["procedural; substantive", "substantive; procedural", "popular; unpopular", "gradual; sudden"], 0,
    "machinery against burden, in the order the colon gives",
    "Changing collection while leaving the rate alone alters the machinery rather than the burden: 'procedural; substantive' in order.",
    "'Substantive' would mean the burden itself changed, and 'gradual' concerns pace rather than what was changed.")

add("fb12-15",
    "The response is ____ rather than ____: it treats the symptoms and never asks what "
    "caused them.",
    ["palliative; curative", "curative; palliative", "delayed; prompt", "cheap; costly"], 0,
    "relief without cause is the first term",
    "Easing symptoms without reaching the cause is the palliative response, set against the one that removes the cause; the frame takes them in order.",
    "'Curative' is what the colon denies, and 'delayed' and 'cheap' answer questions about timing and cost.")

add("fb12-16",
    "The criticism is ____ rather than ____: it names the exact sentences that fail and "
    "says why each fails.",
    ["specific; general", "general; specific", "harsh; gentle", "written; spoken"], 0,
    "named sentences with reasons are particulars",
    "Objections attached to particular sentences with reasons are specific rather than general; the frame takes them in order.",
    "'General' would mean the criticism stayed at the level of impression, and 'harsh' names a tone rather than a level of detail.")

add("fb12-17",
    "The letter is ____ rather than ____: it is addressed to the editor and meant to be "
    "printed.",
    ["public; private", "private; public", "formal; casual", "short; lengthy"], 0,
    "written for printing means written for anyone to read",
    "A letter sent for publication is addressed to the public rather than to one reader; the frame takes them in order.",
    "'Private' would mean one reader was intended, and 'casual' describes tone rather than audience.")

add("fb12-18",
    "The review is ____ rather than ____: it summarises the field and passes judgement on "
    "none of it.",
    ["descriptive; critical", "critical; descriptive", "long; short", "technical; accessible"], 0,
    "summary without verdict is the distinction drawn",
    "A review that gathers the work and passes no judgement is descriptive rather than critical; the frame takes them in order.",
    "'Critical' would mean it judged the work, and 'technical' and 'accessible' describe difficulty rather than stance.")

add("fb12-19",
    "The apology was ____ rather than ____: it named the harm and stopped short of naming "
    "who caused it.",
    ["partial; full", "full; partial", "early; late", "recorded; dictated"], 0,
    "the missing part is the point the colon makes",
    "Naming a harm while declining to name its author covers part of what an apology should, so it is partial rather than full; the frame takes them in order.",
    "'Full' would say everything was covered, and 'early' and 'written' concern timing and medium.")

add("fb12-20",
    "The building's faults are ____ rather than ____: the roof leaks and the wiring is old, "
    "but the frame is sound.",
    ["cosmetic; structural", "structural; cosmetic", "old; new", "visible; hidden"], 0,
    "a sound frame with failing surfaces is the distinction drawn",
    "With the frame sound and the failures in roof and wiring, the faults are to the surfaces rather than to what holds the building up; the frame takes them in order.",
    "'Structural' would mean the frame itself was failing, and 'hidden' would contradict the leaking roof.")

add("fb11-21",
    "The ____ of a disease is the number of new cases in a period, whereas its ____ is the "
    "total number of cases at one moment.",
    ["incidence; prevalence", "prevalence; incidence", "mortality; morbidity", "aetiology; prognosis"], 0,
    "new cases in a period come first in the sentence",
    "New cases arising over a period are the incidence and the whole burden at one instant is the prevalence; the clauses define them in that order.",
    "'Mortality' counts deaths and 'aetiology' the causes of disease, neither the stock of cases; the reversed pair gives the total burden to the clause about new cases.")

add("fb11-22",
    "A ____ is a tax on goods entering a country, whereas a ____ is a limit on how much may "
    "enter.",
    ["tariff; quota", "quota; tariff", "levy; subsidy", "duty; rebate"], 0,
    "a charge on entry is defined first, a ceiling second",
    "A charge on imports is a tariff and a ceiling on their number is a quota; the clauses take them in that order.",
    "A 'subsidy' and a 'rebate' are payments out rather than charges in, and the reversed pair gives the ceiling to the clause about the charge.")

add("fb11-23",
    "The ____ of a company is what it owns, whereas its ____ is what it owes.",
    ["assets; liabilities", "liabilities; assets", "capital; revenue", "equity; turnover"], 0,
    "what it owns is given first",
    "What a company owns are its assets and what it owes are its liabilities; the clauses define them in that order.",
    "'Revenue' and 'turnover' measure takings rather than obligations, and 'equity' is what remains after the two are set against each other; the reversed pair attaches owing to the clause about owning.")

add("fb11-24",
    "A ____ is a formal statement of the method and aim of a study, whereas an ____ is the "
    "study written up in full.",
    ["proposal; abstract", "abstract; proposal", "outline; appendix", "memorandum; monograph"], 0,
    "the plan is given first, the finished account second",
    "A statement of method and aim drawn up before the work is a proposal, and a study written up in full is the report itself; the clauses take the plan first.",
    "An 'appendix' is annexed to a finished text and a 'memorandum' is an internal note, neither a plan for research; the reversed pair makes the plan the finished account.")

add("fb11-25",
    "An ____ is a person who formally joins an institution, whereas a ____ is a person who "
    "uses its services.",
    ["member; client", "client; member", "trustee; donor", "founder; patron"], 0,
    "joining comes first in the sentence",
    "Someone who formally joins an institution is a member and someone who uses what it provides is a client; the clauses define them in that order.",
    "A 'trustee' governs and a 'founder' established it, neither simply joining or using it, and the reversed pair gives the formal joiner the clause about using services.")

# --- closes set 12 -----------------------------------------------------------
add("fb12-21",
    "The halt is ____ rather than ____: the trains stop and the track stays exactly where "
    "it is.",
    ["provisional; lasting", "permanent; temporary", "sudden; gradual", "total; partial"], 0,
    "stopping without removing anything is the distinction the colon draws",
    "If the trains stop but the track remains, the interruption can be undone, so it is temporary rather than permanent; the frame takes them in order.",
    "'Permanent' would mean the line was gone, and 'gradual' describes how the stop arrived rather than how long it lasts.")

add("fb12-22",
    "The complaint is ____ rather than ____: it asks for a refund and blames nobody.",
    ["procedural; personal", "personal; procedural", "urgent; routine", "recorded; spoken"], 0,
    "a request for a remedy without blame is the distinction drawn",
    "An objection that seeks a remedy and assigns no fault is procedural rather than personal; the frame takes them in order.",
    "'Personal' is what the second clause denies, and 'urgent' and 'written' answer questions about priority and medium.")

add("fb12-23",
    "The growth is ____ rather than ____: it came from the existing shops and no new branch "
    "opened.",
    ["organic; acquisitive", "acquisitive; organic", "rapid; slow", "profitable; costly"], 0,
    "growth without acquisition is the first term",
    "Growth that comes from what a firm already has, with no purchase of another, is organic rather than acquisitive; the frame takes them in order.",
    "'Acquisitive' would mean growth by buying, which the absence of new branches rules out, and 'slow' concerns pace rather than source.")

add("fb12-24",
    "The obligation is ____ rather than ____: it binds the conscience but no court will "
    "enforce it.",
    ["moral; legal", "legal; moral", "official; unofficial", "mutual; one-sided"], 0,
    "bending the conscience while a court will not act is the distinction drawn",
    "A duty that binds in conscience but cannot be enforced is moral rather than legal; the frame takes them in order.",
    "'Legal' would mean a court would enforce it, which the second clause denies, and 'mutual' concerns who owes whom rather than what kind of duty it is.")

add("fb12-25",
    "The evidence is ____ rather than ____: it comes from a handful of interviews and is "
    "offered as an illustration.",
    ["anecdotal; statistical", "statistical; anecdotal", "strong; weak", "recent; old"], 0,
    "a few interviews offered as illustration are the first term",
    "Material drawn from a few interviews and used to illustrate rather than to prove is anecdotal rather than statistical; the frame takes them in order.",
    "'Statistical' would mean a sample large enough to measure, and 'weak' is a verdict on strength rather than a description of what kind of evidence it is.")

# --- Set 22: two blanks, the relations the papers use most -------------------
# A two-blank item is a pair of words one relation holds together: cause and
# effect, a distinction drawn twice, a definition split across the two halves.
# Each option below is an independent pair; none is a recombination of another.
add("fb22-01",
    "The bridge was ____ for sixty years and ____ only once, in the year it was widened.",
    ["maintained; inspected", "inspected; maintained", "repaired; designed", "neglected; rebuilt"], 0,
    "'only once' attaches to the second blank, and a routine act is named first",
    "Upkeep over sixty years is maintenance, and the single event in the widening year is an inspection; 'maintained; inspected' puts the routine first and the one-off second.",
    "'Inspected; maintained' reverses the frequency the sentence gives, and 'repaired' or 'rebuilt' would be events rather than the sixty years of care the first half describes.")

add("fb22-02",
    "The professor was ____ in the lecture theatre and ____ in the seminar room, and the same "
    "students avoided him in one and sought him out in the other.",
    ["stilted; expansive", "expansive; stilted", "tedious; tedious", "formal; remote"], 0,
    "the students' two responses tell you which room got which manner",
    "A manner students avoid in one room and seek out in the other must differ in the two rooms, and 'stilted; expansive' is a contrast that explains both reactions in order.",
    "'Formal; remote' would have them avoiding him in both rooms, and 'tedious' twice leaves the different reactions unexplained.")

add("fb22-03",
    "The manuscript's argument is ____ but its apparatus is ____: the case is made in the "
    "first forty pages and the remaining three hundred are notes.",
    ["compact; sprawling", "sprawling; compact", "clear; lucid", "dense; rigorous"], 0,
    "forty pages of case against three hundred of notes is the ratio the pair must match",
    "An argument carried in a tenth of the book and buried under nine times as much annotation is compact in itself and sprawling in its apparatus; 'compact; sprawling' gives that shape.",
    "'Clear' and 'lucid' name the same virtue twice, which the contrast in 'but' forbids, and the reversed pair would put the argument in the notes.")

add("fb22-04",
    "The scheme was ____ by the ministry and ____ by the districts that had to carry it out, "
    "which is why it existed on paper for six years.",
    ["approved; resisted", "resisted; approved", "funded; praised", "drafted; welcomed"], 0,
    "existence on paper without delivery is the outcome the pair must explain",
    "A scheme assented to at the top and obstructed where it had to be executed survives only as a document, which is what 'approved; resisted' describes.",
    "'Funded' and 'praised' would have produced delivery, and 'welcomed' at the district level leaves the six years on paper unexplained.")

add("fb22-05",
    "The witness was ____ and the recording ____, so the court admitted both and believed "
    "neither entirely.",
    ["fluent; audible", "audible; fluent", "hostile; edited", "credible; damaged"], 0,
    "admission requires competence and belief requires something else",
    "Admitted but doubted means each was formally sound and substantively weak: a fluent witness and an audible recording pass the first test and fail the second.",
    "'Edited' and 'damaged' would raise a question of admissibility rather than belief, and the reversed pair gives the audible quality to the witness, which is not a property a witness has.")

add("fb22-06",
    "The medicine is ____ against pain and ____ against inflammation, which is why the swelling "
    "remained while the patient slept.",
    ["remedial; futile", "futile; remedial", "potent; potent", "harmless; costly"], 0,
    "the swelling remaining while sleep arrives splits the two effects",
    "Relief of pain with the swelling untouched is one effect working and the other not; 'remedial; futile' assigns the working half to the pain and the failure to the inflammation, in that order.",
    "Two 'potent' words would have reduced the swelling, and the reversed pair would have left the pain untreated while the swelling subsided, which is the opposite of what the clause reports.")

add("fb22-07",
    "The company's growth was ____ and its margins ____, which meant it was buying revenue with "
    "its own capital.",
    ["rapid; thin", "thin; rapid", "slow; healthy", "steady; expanding"], 0,
    "buying revenue with capital is a description of a trade-off the pair must supply",
    "Revenue that grows while margins compress is revenue bought at a cost; 'rapid; thin' gives the growth and the price of it in order.",
    "'Healthy' and 'expanding' margins would mean the growth was profitable, which the last clause denies, and 'thin; rapid' reverses which measure moved which way.")

add("fb22-08",
    "The evidence was ____ but the inference ____, and the paper is still cited for the first "
    "and not the second.",
    ["sound; hasty", "hasty; sound", "slight; careful", "ample; cautious"], 0,
    "citation for one half and not the other separates what survived from what did not",
    "Data that hold up and a conclusion drawn too quickly is what earns citation for the data alone; 'sound; hasty' gives the two in the order the sentence credits them.",
    "'Careful' and 'cautious' inferences would still be cited, and 'hasty; sound' would mean the inference was what lasted.")

add("fb22-09",
    "The two accounts are ____ in their dates and ____ in their explanations, which is why "
    "historians use one for chronology and the other for interpretation.",
    ["consistent; divergent", "divergent; consistent", "exhaustive; summary", "sketchy; exact"], 0,
    "the two uses named in the last clause tell you which half each account is good for",
    "Agreement on dates and disagreement on causes sends historians to the accounts for different purposes; 'consistent; divergent' matches the two uses in order.",
    "The reversed pair makes the dates the disputed part and the explanations the settled one, which the uses contradict, and 'detailed' and 'brief' describe length rather than agreement.")

add("fb22-10",
    "The town was ____ in 1900 and ____ in 2000, and the census figures describe a place that "
    "grew and then stopped.",
    ["industrial; derelict", "derelict; industrial", "prosperous; affluent", "rural; suburban"], 0,
    "growth followed by stoppage is the curve the pair must trace",
    "A century that ends in stagnation runs from a working economy to a decayed one; 'industrial; derelict' traces that in the order the dates are given.",
    "Two prosperous words would describe continued growth, and 'derelict; industrial' puts the decline before the industry.")

add("fb22-11",
    "The lecturer was ____ in his claims and ____ in his evidence, and the audience left "
    "convinced and unable to say why.",
    ["bold; thin", "thin; bold", "cautious; ample", "modest; detailed"], 0,
    "conviction without articulable grounds is the effect the pair must produce",
    "Large claims resting on little are what persuade a room and leave it without a reason; 'bold; thin' supplies the claims and their support in order.",
    "'Cautious' with 'ample' evidence would leave the audience able to say why, and the reversed pair describes weak claims strongly supported.")

add("fb22-12",
    "The scheme is ____ to the ministry and ____ to the districts, and neither will pay for "
    "the other's share.",
    ["attractive; costly", "costly; attractive", "familiar; novel", "central; peripheral"], 0,
    "the split between who benefits and who pays is what the refusal turns on",
    "A scheme whose benefits accrue at the top and whose costs fall below is one each party wants the other to fund; 'attractive; costly' names the two positions in order.",
    "'Familiar' and 'novel' do not describe a payment dispute, and the reversed pair puts the cost at the ministry, which would have it paying.")

add("fb22-13",
    "The translation is ____ where the original is concrete and ____ where it is abstract, and "
    "the effect is a book that reads as though two people wrote it.",
    ["weak; strong", "forceful; feeble", "literal; faithful", "careful; careless"], 0,
    "two authors in one book is the effect the pair must produce",
    "A version that shines in one register and fails in the other reads as though two hands made it; 'weak; strong' puts the failure where the original is concrete and the success where it is abstract.",
    "The reversed pair describes the opposite distribution, and 'literal' and 'faithful' are both descriptions of a translator's policy rather than a contrast in quality.")

add("fb22-14",
    "The cure was ____ and the disease ____, which is why nobody has been able to tell whether "
    "the treatment works.",
    ["slow; intermittent", "intermittent; slow", "quick; fatal", "mild; severe"], 0,
    "not being able to tell is the epistemic consequence the pair must explain",
    "A remedy that acts over years against an illness that comes and goes leaves no way to attribute a change to the drug; 'slow; intermittent' supplies both timescales in order.",
    "'Quick' and 'fatal' would make the outcome obvious, and the reversed pair gives the intermittency to the remedy rather than to the disease.")

add("fb22-15",
    "The committee's report is ____ on the facts and ____ on the causes, and the second is why "
    "it has been quoted in three different arguments.",
    ["specific; silent", "silent; specific", "lengthy; curt", "confident; tentative"], 0,
    "being quotable by three sides follows from what the report does not say",
    "A document precise about what happened and quiet about why can be cited by anyone; 'specific; silent' gives the facts and the omission in order.",
    "'Long' and 'short' describe length rather than coverage, and the reversed pair would have the report silent on the facts, which three arguments could not use.")

add("fb22-16",
    "He was ____ in his ambitions and ____ in his methods, and the combination made him "
    "difficult to dismiss and impossible to trust.",
    ["grand; petty", "petty; grand", "modest; careful", "vague; direct"], 0,
    "difficult to dismiss and impossible to trust pull in different directions",
    "Aims on a large scale pursued by small means is what makes a person both hard to wave away and unsafe to rely on; 'grand; petty' supplies the two in the sentence's order.",
    "'Modest' and 'careful' would make him both dismissible and trustworthy, and the reversed pair gives him small ambitions and large methods.")

add("fb22-17",
    "The data are ____ and the analysis ____, and the conclusion is therefore stronger than "
    "either of them.",
    ["noisy; ingenious", "ingenious; noisy", "clean; routine", "sparse; absent"], 0,
    "a conclusion stronger than its parts is what a good method on poor material produces",
    "Untidy measurements worked on by a clever method can yield more than either alone; 'noisy; ingenious' puts the material first and the treatment second.",
    "'Clean' and 'routine' would make the conclusion no stronger than its evidence, and 'sparse' with 'absent' would leave no conclusion at all.")

add("fb22-18",
    "The building is ____ to look at and ____ to be in, and the photographs never show the "
    "second.",
    ["striking; oppressive", "oppressive; striking", "plain; comfortable", "modern; cheap"], 0,
    "photographs capture appearance and not the experience of being inside",
    "A structure that photographs well and feels heavy to occupy is striking outside and oppressive within; 'striking; oppressive' gives them in the order the sentence's two clauses take.",
    "'Comfortable' would leave nothing for the photographs to hide, and the reversed pair makes the interior the photogenic half.")

add("fb22-19",
    "The apology was ____ in its wording and ____ in its timing, and it was read as neither an "
    "apology nor a delay.",
    ["careful; accidental", "accidental; careful", "warm; prompt", "formal; late"], 0,
    "read as neither is the odd outcome the pair must produce",
    "Wording that sounds rehearsed and timing that looks like an accident leaves a reader unable to classify the act; 'careful; accidental' is that combination in order.",
    "'Warm' and 'prompt' would be read as an apology, and 'formal' and 'late' as a calculation rather than an accident.")

add("fb22-20",
    "The infection is ____ in the young and ____ in the old, which is why the wards fill in "
    "one month and empty the next.",
    ["light; grave", "severe; mild", "common; rare", "brief; brief"], 0,
    "wards filling and emptying month by month is the pattern the pair must fit",
    "A disease that spares the young and strikes the old would not explain beds filling and emptying in alternate months, so the pair must describe a difference in severity across a population that turns over.",
    "'Brief; brief' gives no difference between the groups, and 'severe; mild' would concentrate the beds among the young, which the sentence's second clause does not support.")

add("fb22-21",
    "The proposal was ____ in its scope and ____ in its ambition, and the two were never "
    "reconciled.",
    ["vast; modest", "modest; vast", "clear; precise", "narrow; cautious"], 0,
    "scope and ambition are different measures, and the sentence says they did not fit",
    "A plan covering a great deal while aiming at very little is one whose reach and its purpose pull apart; 'vast; modest' names both in order.",
    "'Clear' and 'precise' describe the document rather than its extent, and 'narrow' with 'cautious' makes them agree instead of clashing.")

add("fb22-22",
    "The archive is ____ to scholars and ____ to the public, and the two catalogues describe "
    "different collections.",
    ["open; closed", "closed; open", "useful; useless", "large; small"], 0,
    "two catalogues describing different collections means two different kinds of access",
    "One audience admitted and another shut out, with a catalogue for each, is 'open; closed' in the order the sentence gives the audiences.",
    "'Useful' and 'useless' describe value rather than access, and the reversed pair would shut out the scholars who are said to use it.")

add("fb22-23",
    "The remedy was ____ and the diagnosis ____, and the patient improved for reasons nobody "
    "has been able to explain.",
    ["inert; wrong", "wrong; inert", "effective; correct", "cheap; obvious"], 0,
    "unexplained improvement follows from two things both being useless",
    "A treatment with no active effect given for a condition the patient did not have leaves the recovery unaccounted for; 'inert; wrong' puts the remedy first as the sentence does.",
    "'Effective' and 'correct' would explain the improvement, and 'cheap' and 'obvious' describe cost and clarity rather than efficacy.")

add("fb22-24",
    "The novel is ____ in its first half and ____ in its second, and readers who finish it "
    "remember only the first.",
    ["assured; uncertain", "uncertain; assured", "long; longer", "quiet; quieter"], 0,
    "remembering only the first half means the two halves differ in quality and the reader keeps the better one",
    "A confident opening and a faltering close is what leaves readers remembering the beginning; 'assured; uncertain' gives the halves in order.",
    "The reversed pair would have readers remembering the weaker half, and 'long' and 'longer' describe length rather than the quality the sentence reports.")

add("fb22-25",
    "The policy was ____ when it was announced and ____ by the time it was implemented, and "
    "nobody could say which version the ministry had intended.",
    ["generous; hollow", "hollow; generous", "welcome; resented", "plain; intricate"], 0,
    "the announcement and the implementation are different documents, which the pair must mark",
    "A promise that looked substantial at launch and arrived emptied out leaves no way to know which was meant; 'generous; hollow' traces that in the order the sentence gives.",
    "'Popular' and 'unpopular' describe reception rather than content, and the reversed pair would have the promise thin at the start and generous at delivery.")

SETS = [
    {'id': 'fill-blank-09', 'title': 'Two Blanks 09',
     'subtitle': 'Two clauses, one relation',
     'note': 'Twenty-five two-blank items in the exam\u2019s current option format, a semicolon between the words. The sentence itself supplies the relation \u2014 a colon dividing one quality from the other, a \u2018while\u2019 setting two characters against each other, a \u2018but\u2019 that turns on a contrast \u2014 and each option is a pair chosen for that relation, never a recombination of another option\u2019s words.',
     'durationMin': 18,
     'ids': ['fb9-%02d' % i for i in range(1, 26)]},
    {'id': 'fill-blank-10', 'title': 'Two Blanks 10',
     'subtitle': 'Cause in one blank, consequence in the other',
     'note': 'Twenty-five more, built on \u2018because\u2019, \u2018so \u2026 that\u2019 and \u2018which is why\u2019: the first blank names what was done and the second what followed from it, so the two words cannot be swapped and only one pair tells the story the consequence requires.',
     'durationMin': 18,
     'ids': ['fb10-%02d' % i for i in range(1, 26)]},
    {'id': 'fill-blank-11', 'title': 'Two Blanks 11',
     'subtitle': 'Defining one term against the other',
     'note': 'Twenty-five where the sentence defines two terms in its two halves \u2014 \u2018a definition is \u2026 while an illustration is \u2026\u2019. Both words must be right and in the right half, which is how the exam tests whether a candidate knows a pair rather than recognises one.',
     'durationMin': 18,
     'ids': ['fb11-%02d' % i for i in range(1, 26)]},
    {'id': 'fill-blank-12', 'title': 'Two Blanks 12',
     'subtitle': 'One distinction, stated twice',
     'note': 'Twenty-five more on the same relation, narrowed to a single opposition of kind: \u2018functional rather than decorative\u2019, \u2018temporary rather than permanent\u2019. The colon then gives a concrete test of which side the item falls on.',
     'durationMin': 18,
     'ids': ['fb12-%02d' % i for i in range(1, 26)]},

    {'id': 'fill-blank-22', 'title': 'Two Blanks 22',
     'subtitle': 'A pair held together by one relation',
     'note': 'Twenty-five two-blank items, semicolon-separated as the papers have printed them since 2022. Each sentence supplies the relation that ties the two words \u2014 cause and effect, a cost found where it was not expected, a virtue set against its opposite \u2014 so the pair has to be read as a pair rather than word by word.',
     'durationMin': 18,
     'ids': ['fb22-%02d' % i for i in range(1, 26)]},
]

# Deal the keys round A-D once every set is written.
model.balance(ITEMS)
