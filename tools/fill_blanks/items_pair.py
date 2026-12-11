"""Two-blank items: sets 09 to 12, twenty-five each.

The two blanks are never two separate questions. One marker in the sentence --
a "while", a "though", a colon, a "rather than" -- fixes the relation between the
halves, and the right option is the pair that keeps that relation. Every
distractor is a pair that reads well in isolation and breaks the relation, so the
item cannot be answered by taking the blanks one at a time.

The option format is IPMAT Indore's own: comma-separated, one word per blank, in
blank order ("assiduous, querulous"). Six of the 46 vocabulary items in the eight
papers have two blanks, and this is how all of them are printed.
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
    ["sound, flawless", "sound, chaotic", "flawed, chaotic", "flawed, flawless"], 1,
    "the colon gives one half to each blank, in the order the blanks appear",
    "The colon says the plan was sound and the delivery a shambles, so the first blank must be a virtue and the second a vice. 'Sound, chaotic' keeps that order exactly.",
    "The colon assigns a verdict to each half, so any pair that repeats a verdict contradicts one clause; a pair with two vices or two virtues could not describe a plan that was good and an execution that was not.")

add("fb9-02",
    "One who is ____ keeps working through obstacles, while one who is ____ gives up at "
    "the first setback.",
    ["assiduous, querulous", "querulous, assiduous", "assiduous, assiduous", "querulous, querulous"], 0,
    "'while' sets two opposed characters, and 'keeps working' fixes the first",
    "A person who works through obstacles is assiduous, and the contrasting figure who complains and quits is querulous. The 'while' promises opposition, and only one pair supplies a virtue and its opposite.",
    "Both blanks are defined by their own clause, so a repeated word leaves one clause with no meaning; swapping the two attaches the complaining character to the clause about persistence.")

add("fb9-03",
    "The evidence was ____ and the prose ____, so the report was read by everyone and "
    "quoted by nobody.",
    ["thin, lucid", "thin, turgid", "ample, turgid", "ample, lucid"], 0,
    "'read by everyone' needs readable prose, and 'quoted by nobody' needs nothing worth quoting",
    "The two effects split: everyone read it, so the prose was clear, and nobody quoted it, so the substance was thin. 'Thin, lucid' is the only pair that explains both halves of the outcome.",
    "'Turgid' prose would explain the report not being read; 'ample' evidence would explain its being quoted. Each distractor accounts for one effect and contradicts the other.")

add("fb9-04",
    "The lecturer was ____ but ____: the hall was full and half of it had left before the "
    "end.",
    ["popular, tedious", "tedious, popular", "popular, popular", "tedious, tedious"], 0,
    "'but' sets the full hall against the emptying one, so the two blanks pull apart",
    "A full hall shows popularity and an emptying one shows boredom; the 'but' requires one of each, in that order.",
    "Two of the same leaves the 'but' with nothing to contrast, and the reversed pair makes the lecturer dull yet draws a full hall, which the second clause contradicts.")

add("fb9-05",
    "The two accounts are ____ in their conclusions and ____ in their reasoning, which is "
    "why the reviewer read one and skimmed the other.",
    ["identical, different", "different, identical", "identical, identical", "different, different"], 0,
    "the reviewer's two treatments imply the accounts differed in one respect only",
    "Reading one and skimming the other means the second added nothing except its working; the conclusions were the same and the argument was not. 'Identical, different' gives that asymmetry.",
    "Matching pairs would leave no reason to treat the two accounts differently, and the reversed pair makes the reasoning the same and the conclusions different, which is exactly what would have made both worth reading.")

add("fb9-06",
    "The translation is ____ with the original's argument and ____ with its jokes, which "
    "is why it is used in philosophy seminars and not in the theatre.",
    ["faithful, careless", "careless, faithful", "faithful, faithful", "careless, careless"], 0,
    "the two settings in the second half tell you which half was preserved",
    "Use in philosophy seminars shows the argument was carried over, and its absence from the theatre shows the humour was not. 'Faithful, careless' assigns the two in that order.",
    "'Careless' with the argument would keep the translation out of seminars, and two matching words would explain only one of the two settings.")

add("fb9-07",
    "The witness was ____ but ____, so the court believed the account and doubted the "
    "identification.",
    ["credible, hesitant", "hesitant, credible", "credible, credible", "hesitant, hesitant"], 0,
    "belief and doubt are attached to different things in the second half",
    "The court believed one part of the evidence and doubted another, so the blanks must split: the account was credible and the identification hesitant. Only that order supports both halves of the consequence.",
    "Repeating a word would make the whole testimony credible or wholly doubtful, and the reversed pair attaches the doubt to the account the court believed.")

add("fb9-08",
    "The building is ____ and its fittings are ____, so the photographs flatter it and the "
    "residents complain.",
    ["handsome, shoddy", "shoddy, handsome", "handsome, handsome", "shoddy, shoddy"], 0,
    "photographs flatter what is seen and residents suffer what is used",
    "A structure that photographs well and is complained about by those living in it must be attractive in appearance and poor in its fittings. 'Handsome, shoddy' assigns the two in the order the sentence needs.",
    "'Shoddy' would not flatter in a photograph, and two of a kind would make either the photographs or the complaints inexplicable.")

add("fb9-09",
    "The plan was ____ but not ____: it named every step and set no date for any of them.",
    ["detailed, scheduled", "scheduled, detailed", "detailed, detailed", "scheduled, scheduled"], 0,
    "'but not' with a colon separating content from timing",
    "Every step named is detail; no date for any is the absence of scheduling. The 'but not' frame asks for a quality and the further quality it lacks, in that order.",
    "'Scheduled' would claim the dates the colon denies, and two matching words leave one half of the sentence with nothing to describe.")

add("fb9-10",
    "The committee was ____ in its findings and ____ in its tone: it named the failures "
    "plainly and apologised for none of them.",
    ["forthcoming, apologetic", "forthcoming, unsparing", "reticent, unsparing", "reticent, apologetic"], 1,
    "the colon shows candour in content and no softening in manner",
    "Naming failures plainly is candour, and apologising for none is the absence of softening; both halves are severe. 'Forthcoming, unsparing' supplies frankness and severity in order.",
    "'Apologetic' is what the second clause denies; 'reticent' is what plainly naming the failures rules out.")

add("fb9-11",
    "The data were ____ and the analysis ____, so the paper was accepted and later "
    "withdrawn.",
    ["sound, flawed", "flawed, sound", "sound, sound", "flawed, flawed"], 0,
    "acceptance followed by withdrawal needs something that passed one check and failed another",
    "The paper got past review and then failed afterwards, which means one half was defensible and the other was not. 'Sound, flawed' gives the data the review could accept and the analysis the later check could not.",
    "Two of a kind would make either the acceptance or the withdrawal hard to explain, and the reversed pair would have the review accept a flawed dataset while the analysis was sound.")

add("fb9-12",
    "The speech was ____ but ____: it ran for two hours and made a single point.",
    ["long, thin", "thin, long", "long, long", "thin, thin"], 0,
    "'but' sets length against substance, in that order",
    "Two hours is length, and a single point in two hours is a lack of substance; the 'but' requires the two blanks to measure different things. 'Long, thin' does that.",
    "Two words of the same kind leave the 'but' doing nothing, and the reversed pair would call the speech short and substantial, which the colon denies.")

add("fb9-13",
    "The proposal was ____ enough to be funded and ____ enough to be abandoned, which is "
    "why it survived for a year and then vanished.",
    ["plausible, vague", "vague, plausible", "plausible, plausible", "vague, vague"], 0,
    "survival then collapse needs the qualities that make each stage possible",
    "It had to look credible to be funded and be loose enough to fall apart once examined; 'plausible, vague' supplies those in the order of the two stages.",
    "A wholly vague proposal would not have been funded, and a wholly plausible one would not have collapsed; the reversed pair attaches plausibility to the stage of collapse.")

add("fb9-14",
    "The reviewer was ____ about the book and ____ about its author, which is why the "
    "publisher took the criticism quietly.",
    ["harsh, generous", "generous, harsh", "harsh, harsh", "generous, generous"], 0,
    "the publisher's calm shows one half was softened",
    "Criticism the publisher could take quietly usually spares the person while attacking the work, so the book's verdict was severe and the author's treatment kind. 'Harsh, generous' gives that order.",
    "'Generous' about the book would give the publisher nothing to take quietly, and two harsh words would have produced a different reaction.")

add("fb9-15",
    "The theory is ____ in its predictions and ____ in its assumptions, which is why it is "
    "used and distrusted at once.",
    ["precise, arbitrary", "arbitrary, precise", "precise, precise", "arbitrary, arbitrary"], 0,
    "use and distrust attach to different halves of the theory",
    "Accuracy where it can be tested earns its use, and assumptions that were simply chosen explain the distrust; 'precise, arbitrary' splits the two in order.",
    "Repeated words leave one half of the sentence unaccounted for, and the reversed pair makes a theory whose predictions are arbitrary but whose assumptions are exact.")

add("fb9-16",
    "The room was ____ but ____, so it photographed well and nobody wanted to work in it.",
    ["light, cramped", "cramped, light", "light, light", "cramped, cramped"], 0,
    "photographs register what the eye sees and not what the body feels",
    "A room that looks good in a photograph and is unwelcome to work in must be bright and too small. 'Light, cramped' assigns each to its blank in order.",
    "'Cramped' would not photograph well, and two bright words would not explain why nobody would work there.")

add("fb9-17",
    "The report was ____ where the evidence was strong and ____ where it was thin, which "
    "is the reverse of what one expects.",
    ["cautious, bold", "bold, cautious", "cautious, cautious", "bold, bold"], 0,
    "'the reverse of what one expects' fixes the inversion",
    "The expectation is boldness where the evidence is strong and caution where it is thin; the report does the opposite. 'Cautious, bold' is the inversion, in that order.",
    "'Bold, cautious' is the ordinary pattern, and the sentence says this report reverses it; two matching words describe no inversion at all.")

add("fb9-18",
    "The scheme is ____ in principle and ____ in practice, which is why it is praised in "
    "seminars and ignored in offices.",
    ["elegant, unwieldy", "unwieldy, elegant", "elegant, elegant", "unwieldy, unwieldy"], 0,
    "praise in seminars and neglect in offices attach to different halves",
    "A scheme admired in the abstract and unusable at work is neat in conception and hard to handle in use. 'Elegant, unwieldy' supplies both in the order the sentence gives.",
    "'Unwieldy' in principle would not earn seminar praise, and two elegant words would not explain why offices ignore it.")

add("fb9-19",
    "The witness was ____ about the times and ____ about the faces, which is why her "
    "statement was believed in part.",
    ["precise, vague", "vague, precise", "precise, precise", "vague, vague"], 0,
    "belief in part means one half of the statement held up",
    "A statement believed in part rests on a part that was firm, so the times must have been precise and the faces not. 'Precise, vague' gives that order.",
    "Two vague answers would leave nothing to believe, and the reversed pair makes her unclear about times and exact about faces, which the sentence's partial belief does not require.")

add("fb9-20",
    "The festival was ____ and its organisation ____, which is why it was well attended "
    "and widely criticised.",
    ["popular, chaotic", "chaotic, popular", "popular, popular", "chaotic, chaotic"], 0,
    "attendance and criticism attach to different aspects of the festival",
    "A festival that drew crowds and was criticised for its running had appeal and poor management; 'popular, chaotic' assigns those in order.",
    "Two chaotic words would not explain the crowds, and two popular ones would not explain the criticism.")

add("fb9-21",
    "The editor was ____ with the writing and ____ with the writer, which is why the "
    "manuscript came back covered in notes and not in red ink.",
    ["severe, gentle", "gentle, severe", "severe, severe", "gentle, gentle"], 0,
    "many notes and no red ink separate the judgement from the manner",
    "Covered in notes means hard criticism of the text; no red ink means it was not delivered harshly. 'Severe, gentle' gives that pairing.",
    "Two gentle words would leave few notes, and two severe ones would have produced the red ink the sentence denies.")

add("fb9-22",
    "The two essays reach ____ conclusions by ____ routes, which is why they are printed "
    "together.",
    ["similar, different", "different, similar", "similar, similar", "different, different"], 0,
    "printing two essays together is worth doing when the journey differs",
    "Two pieces worth putting side by side usually arrive at the same place by different paths; 'similar, different' supplies that in order.",
    "Two different conclusions would make the pairing a debate rather than a comparison, and two similar routes would make the second essay redundant.")

add("fb9-23",
    "The town is ____ in summer and ____ in winter, which is why the hotels close in "
    "October.",
    ["crowded, deserted", "deserted, crowded", "crowded, crowded", "deserted, deserted"], 0,
    "closing in October follows from a summer peak and a winter trough",
    "Hotels that shut after the season depend on a busy summer and an empty winter, so the town must be full in summer and empty in winter. 'Crowded, deserted' gives that order.",
    "The reversed pair makes the town empty in summer and full in winter, and two crowded seasons would keep the hotels open.")

add("fb9-24",
    "The medicine is ____ against the fever and ____ against the cause, which is why the "
    "patient improves and relapses.",
    ["effective, useless", "useless, effective", "effective, effective", "useless, useless"], 0,
    "improvement followed by relapse needs a treatment that works on one thing only",
    "A drug that brings the fever down and lets the illness return works on the symptom and not on what produces it: 'effective, useless' in that order.",
    "Two useless words would not explain the improvement, and two effective ones would not explain the relapse.")

add("fb9-25",
    "The argument is ____ in its premises and ____ in its conclusion, which is why it "
    "persuades nobody who reads it twice.",
    ["sound, unsupported", "unsupported, sound", "sound, sound", "unsupported, unsupported"], 0,
    "a reader who returns to the argument finds the join, not the parts, at fault",
    "Premises that hold with a conclusion they do not carry produce an argument that fails on a second reading; 'sound, unsupported' gives that shape.",
    "Unsupported premises would fail a first reading, and two sound words would leave nothing to find on the second.")

# --- Set 10: cause and consequence ------------------------------------------
add("fb10-01",
    "Because the wells had been ____ for a decade, the village water was ____ by the time "
    "the survey arrived.",
    ["neglected, contaminated", "contaminated, neglected", "neglected, neglected", "contaminated, contaminated"], 0,
    "'because' makes the first blank the cause of the second",
    "A decade without maintenance lets pollution into a water supply, so neglect is the cause and contamination the effect. 'Neglected, contaminated' gives that order.",
    "The 'because' fixes which blank is the cause, and 'contaminated' wells would mean the neglect had already happened elsewhere; two neglected words leave nothing for the survey to find.")

add("fb10-02",
    "The road had been ____ so badly that the repairs were ____ within a year.",
    ["laid, needed", "needed, laid", "laid, laid", "needed, needed"], 0,
    "'so badly that' makes the quality of the first act the reason for the second",
    "Badly laid surfacing fails quickly, so repairs become necessary soon: 'laid, needed' supplies the act and its consequence.",
    "Repairs that were laid is not a construction that follows from poor surfacing, and two 'needed' words leave nothing to explain the timeline.")

add("fb10-03",
    "The scheme had been ____ to so many committees that no single body felt ____ for it.",
    ["referred, responsible", "responsible, referred", "referred, referred", "responsible, responsible"], 0,
    "diffusion of responsibility is the consequence the second blank must name",
    "When a matter passes through many committees, each assumes another is handling it, so accountability dissolves: 'referred, responsible' in order.",
    "The 'so many ... that' frame makes the referral the cause and the missing accountability the effect; two referred words do not name an effect at all.")

add("fb10-04",
    "The manuscript had been ____ in a damp cellar, so several pages were ____ by the "
    "time they were catalogued.",
    ["stored, illegible", "illegible, stored", "stored, stored", "illegible, illegible"], 0,
    "damp storage is the cause and the state of the pages its effect",
    "Damp damages ink, so pages left in a cellar for years become unreadable: 'stored, illegible' gives cause and result in the order of the blanks.",
    "The verb 'stored' must carry the cause, since the pages' legibility is what the damp produced; two illegible words leave the cellar unexplained.")

add("fb10-05",
    "The team had been ____ so rapidly that the manager could not ____ who was working on "
    "what.",
    ["expanded, track", "tracked, expand", "expanded, expand", "tracked, track"], 0,
    "'so rapidly that' makes the growth the reason for the loss of oversight",
    "Fast growth outruns supervision, so a manager loses track: 'expanded, track' states the change and its consequence.",
    "The second blank must be a capacity the first has taken away, and 'expand' cannot be prevented by expanding; two 'tracked' words leave nothing to explain.")

add("fb10-06",
    "The rumour had been ____ so often that the newspaper printed it as ____.",
    ["repeated, fact", "fact, repeated", "repeated, repeated", "fact, fact"], 0,
    "repetition is offered as the reason for the paper's confidence",
    "A claim often repeated acquires the standing of fact, which is what the paper's printing shows: 'repeated, fact' in that order.",
    "'Fact, repeated' would mean the paper printed something that was already established, removing the reason for the sentence; two repeated words do not name what the paper treated it as.")

add("fb10-07",
    "The foundations had been ____ so poorly that the wing had to be ____ within five "
    "years.",
    ["laid, rebuilt", "rebuilt, laid", "laid, laid", "rebuilt, rebuilt"], 0,
    "bad foundations force replacement rather than addition",
    "Foundations that cannot carry a structure mean the structure above must be taken down and made again: 'laid, rebuilt' gives the defective act and its consequence.",
    "The wing cannot have been rebuilt as the cause of the foundations being laid; the order is fixed by the 'so poorly that'.")

add("fb10-08",
    "The island had been ____ for so long that its language had ____ almost no loanwords.",
    ["isolated, absorbed", "absorbed, isolated", "isolated, isolated", "absorbed, absorbed"], 0,
    "isolation is what keeps a language from borrowing",
    "A community cut off from others has little contact to borrow from, so its vocabulary stays its own: 'isolated, absorbed' names the state and the (absent) effect, in order.",
    "A language that was absorbed by another would not keep its own words; two isolated words leave the second blank with nothing to describe.")

add("fb10-09",
    "The firm had been ____ so heavily that the auditors could not ____ the accounts at "
    "all.",
    ["leveraged, certify", "certified, leverage", "leveraged, leverage", "certified, certify"], 0,
    "heavy borrowing is what prevents an auditor from signing off",
    "A balance sheet carrying too much debt leaves the auditor unable to vouch for the accounts: 'leveraged, certify' gives cause and effect.",
    "An auditing firm cannot be leveraged as the cause of its own inability to certify; two certified words make the sentence circular.")

add("fb10-10",
    "The river had been ____ so much that the fields downstream were ____ every spring.",
    ["diverted, flooded", "flooded, diverted", "diverted, diverted", "flooded, flooded"], 0,
    "upstream diversion is offered as the cause of the downstream water",
    "When a channel is changed, water arrives where it did not before, so fields flood each spring: 'diverted, flooded' in order.",
    "The fields cannot have been flooded as the cause of the river being diverted; the 'so much that' fixes the direction.")

add("fb10-11",
    "The terms had been ____ in such haste that the agreement ____ an entire category of "
    "claims.",
    ["drafted, excluded", "excluded, drafted", "drafted, drafted", "excluded, excluded"], 0,
    "haste in drafting is offered as the reason for a gap in the document",
    "Rushed drafting leaves things out, so a class of claims falls outside the agreement: 'drafted, excluded' gives the haste and the omission.",
    "The agreement cannot exclude claims as the cause of its own drafting; two drafted words leave the consequence unnamed.")

add("fb10-12",
    "The evidence had been ____ so carelessly that the jury could not ____ it.",
    ["handled, credit", "credited, handle", "handled, handle", "credited, credit"], 0,
    "careless handling of evidence is what destroys its reliability",
    "Evidence that has been mishandled can no longer be believed, so the jury cannot give it credit: 'handled, credit' in that order.",
    "The jury cannot have credited the evidence as the cause of its being mishandled; two handled words leave the verdict unstated.")

add("fb10-13",
    "The city had been ____ so fast that the drains could no longer ____ the flow.",
    ["built up, carry", "carried, build", "built up, build", "carried, carry"], 0,
    "rapid construction is the cause of drainage capacity failing",
    "A city that grows quickly puts more water into pipes designed for a smaller place: 'built up, carry' gives the growth and the failure in order.",
    "The second blank must be something the first has defeated, and 'build' is not defeated by building; two carried words leave the growth unmentioned.")

add("fb10-14",
    "The letter had been ____ so carefully that even its ____ was noted by the archivist.",
    ["folded, crease", "creased, fold", "folded, fold", "creased, crease"], 0,
    "care in folding is the cause of the archivist noticing the fold itself",
    "A letter folded with such care that its crease is worth recording is an object treated as important: 'folded, crease' in order.",
    "A crease cannot have been the cause of the letter being folded; two folded words leave the archivist with nothing to note.")

add("fb10-15",
    "The orchestra had been ____ so long with too few players that the hall's acoustics "
    "had been ____ around it.",
    ["performing, tuned", "tuned, performed", "performing, performed", "tuned, tuned"], 0,
    "the reduced ensemble is the cause, the adjusted hall the effect",
    "A hall whose sound was adjusted to a small orchestra shows that the small orchestra had become the norm: 'performing, tuned' gives the cause and the effect.",
    "The hall cannot have been tuned as the cause of the orchestra performing; the 'so long that' fixes the direction.")

add("fb10-16",
    "The recipe had been ____ so many times that nobody could say which version was ____.",
    ["copied, original", "original, copied", "copied, copied", "original, original"], 0,
    "copying is what destroys the distinction between an original and its descendants",
    "After many copyings the first text can no longer be identified: 'copied, original' names the act and the loss.",
    "An original that was many times original is meaningless, and two copied words leave the question of the first version unanswered.")

add("fb10-17",
    "The route had been ____ so often that the ground was ____ along the whole length.",
    ["walked, bare", "bare, walked", "walked, walked", "bare, bare"], 0,
    "repeated walking is the cause of worn ground",
    "Traffic wears vegetation away, so a much-used path shows bare earth along its length: 'walked, bare' in order.",
    "Ground cannot be bare as the cause of people walking it; two walked words leave the state of the ground undescribed.")

add("fb10-18",
    "The clause had been ____ so narrowly that the courts ____ it in three separate "
    "judgments.",
    ["drafted, overturned", "overturned, drafted", "drafted, drafted", "overturned, overturned"], 0,
    "narrow drafting is offered as the reason for repeated reversal",
    "A provision drawn too tightly fails the cases it was meant to cover, so courts strike it down: 'drafted, overturned' gives the cause and the series of effects.",
    "The courts cannot have overturned the clause as the cause of its drafting; two drafted words leave the judgments unexplained.")

add("fb10-19",
    "The room had been ____ so thoroughly that the smell of smoke had ____ from the "
    "curtains.",
    ["cleaned, vanished", "vanished, cleaned", "cleaned, cleaned", "vanished, vanished"], 0,
    "thorough cleaning is the cause of the smell going",
    "Cleaning removes what holds the smell, so it disappears from the fabric: 'cleaned, vanished' in order.",
    "A smell cannot vanish as the cause of the room being cleaned; two cleaned words leave the outcome unstated.")

add("fb10-20",
    "The staff had been ____ so bluntly that several of them ____ within a month.",
    ["informed, resigned", "resigned, informed", "informed, informed", "resigned, resigned"], 0,
    "the manner of the announcement is the cause of the departures",
    "News delivered without care produces resignations: 'informed, resigned' gives the act and its effect.",
    "Staff cannot resign as the cause of being informed; two informed words leave the departures unexplained.")

add("fb10-21",
    "The dam had been ____ so long that the silt had ____ the reservoir's capacity by a "
    "third.",
    ["neglected, reduced", "reduced, neglected", "neglected, neglected", "reduced, reduced"], 0,
    "neglect is the cause, silting is the effect",
    "A dam left alone lets sediment build up behind it, which takes away storage: 'neglected, reduced' in order.",
    "The capacity cannot have been reduced as the cause of the dam being neglected; two neglected words leave the reservoir unchanged.")

add("fb10-22",
    "The rules had been ____ so loosely that nobody could say what was ____.",
    ["written, permitted", "permitted, written", "written, written", "permitted, permitted"], 0,
    "loose drafting is the cause of the uncertainty about permission",
    "Rules drawn without precision leave the boundary of what is allowed unclear: 'written, permitted' gives the cause and the uncertainty.",
    "What was permitted cannot have been the cause of the rules being written; two written words leave the uncertainty unexplained.")

add("fb10-23",
    "The archive had been ____ so thoroughly that nobody could tell what had been ____.",
    ["weeded, removed", "removed, weeded", "weeded, weeded", "removed, removed"], 0,
    "thorough removal destroys the record of what was taken",
    "Disposal carried out completely leaves no trace of the material that went: 'weeded, removed' in order.",
    "What had been removed cannot be the cause of the weeding; two weeded words leave the second blank with nothing to say.")

add("fb10-24",
    "The bridge had been ____ so badly that the council ____ it to a single lane.",
    ["maintained, restricted", "restricted, maintained", "maintained, maintained", "restricted, restricted"], 0,
    "poor maintenance is the cause of the restriction",
    "A structure kept in bad repair can no longer take full traffic, so the council limits it: 'maintained, restricted' gives cause and effect.",
    "The council cannot have restricted the bridge as the cause of its being maintained; two maintained words leave the closure unexplained.")

add("fb10-25",
    "The recipe had been ____ so heavily that the dish no longer ____ like the original.",
    ["adapted, tasted", "tasted, adapted", "adapted, adapted", "tasted, tasted"], 0,
    "heavy adaptation is the cause of the loss of the original taste",
    "Enough changes to a recipe take it away from what it was: 'adapted, tasted' gives the alterations and the result.",
    "A dish cannot taste like the original as the cause of its being adapted; two adapted words leave the comparison unexplained.")

# --- Set 11: definition and apposition --------------------------------------
add("fb11-01",
    "A ____ is a statement of what a word means, while an ____ is an example of the word "
    "in use.",
    ["definition, illustration", "illustration, definition", "definition, definition", "illustration, illustration"], 0,
    "the two clauses define the terms in the order the blanks appear",
    "A statement of meaning is a definition and an example of use is an illustration; the sentence gives one clause to each, in that order.",
    "The reversed pair attaches the example to the clause about meaning, and two of a kind leave one clause with nothing to define.")

add("fb11-02",
    "A ____ clause can stand alone as a sentence, whereas a ____ clause cannot.",
    ["main, subordinate", "subordinate, main", "main, main", "subordinate, subordinate"], 0,
    "independence comes first in the sentence, dependence second",
    "A clause that can stand alone is main and one that cannot is subordinate; the 'whereas' sets the two in that order.",
    "The reversed pair calls the dependent clause independent, and two matching words contradict the 'whereas'.")

add("fb11-03",
    "An ____ is a word with the same meaning as another, whereas an ____ is a word with "
    "the opposite meaning.",
    ["synonym, antonym", "antonym, synonym", "synonym, synonym", "antonym, antonym"], 0,
    "same meaning is given first, so the first blank takes the same-meaning term",
    "A word of the same meaning is a synonym and one of opposite meaning is an antonym; the clauses give the two in that order.",
    "The reversed pair attaches the opposite-meaning term to the clause about sameness, and two of a kind make one definition false.")

add("fb11-04",
    "A ____ is a charge on a person's income, whereas a ____ is a charge on the profit of "
    "a company.",
    ["income tax, corporation tax", "corporation tax, income tax",
     "income tax, property tax", "corporation tax, property tax"], 0,
    "individual income comes first, company profit second",
    "A charge on personal income is income tax and one on company profit is corporation tax; the clauses define them in that order.",
    "'Property tax' falls on land rather than on profit, and the reversed pair gives the company term to the clause about a person.")

add("fb11-05",
    "The ____ of a word is its literal meaning, whereas its ____ is the feeling it carries.",
    ["denotation, connotation", "connotation, denotation", "denotation, denotation", "connotation, connotation"], 0,
    "literal meaning comes first in the sentence, feeling second",
    "A word's literal meaning is its denotation and the feeling it carries is its connotation; the clauses take them in that order.",
    "The reversed pair gives the feeling to the literal meaning, and two of a kind make the sentence contradict itself.")

add("fb11-06",
    "A ____ is a rule made by a legislature, whereas a ____ is a rule made by an "
    "administrative body.",
    ["statute, regulation", "regulation, statute", "statute, statute", "regulation, regulation"], 0,
    "the legislature comes first in the sentence",
    "A rule made by a legislature is a statute and one made by an administrative body is a regulation; the clauses give them in that order.",
    "The reversed pair credits administrative bodies with making statutes, and two of a kind leave one clause with no distinct term.")

add("fb11-07",
    "A ____ is a summary of a text's main points, as opposed to a ____, which is a critical "
    "assessment of it.",
    ["synopsis, review", "review, synopsis", "synopsis, synopsis", "review, review"], 0,
    "summary comes first, assessment second",
    "A summary of main points is a synopsis and a critical assessment is a review; the sentence defines them in that order.",
    "The reversed pair attaches the assessment to the clause about summary, and two of a kind make one clause false.")

add("fb11-08",
    "A ____ is a place where goods are stored before sale, whereas a ____ is a place where "
    "they are made.",
    ["warehouse, factory", "factory, warehouse", "warehouse, warehouse", "factory, factory"], 0,
    "storage is defined first, manufacture second",
    "Storage before sale belongs to a warehouse and manufacture to a factory; the clauses take them in that order.",
    "The reversed pair makes the factory a place of storage, and two of a kind leave one clause without a term.")

add("fb11-09",
    "The ____ of a story is the sequence of events, while its ____ is the order in which "
    "they are told.",
    ["plot, narrative", "narrative, plot", "plot, plot", "narrative, narrative"], 0,
    "events first, telling second",
    "The events in the order they happen are the plot and the order of telling is the narrative arrangement; the sentence gives them in that order.",
    "The reversed pair swaps the two, and two of a kind make the distinction the sentence draws collapse.")

add("fb11-10",
    "A ____ is a figure of speech that compares without using 'like', while a ____ compares "
    "by using it.",
    ["metaphor, simile", "simile, metaphor", "metaphor, metaphor", "simile, simile"], 0,
    "the comparison without 'like' is given first",
    "A comparison that does without 'like' is a metaphor and one that uses it is a simile; the clauses define them in that order.",
    "The reversed pair attaches the 'like'-less definition to simile, and two of a kind make one clause wrong.")

add("fb11-11",
    "A ____ is a legal order to appear in court, whereas a ____ is an order to produce "
    "documents.",
    ["summons, subpoena", "subpoena, summons", "summons, summons", "subpoena, subpoena"], 0,
    "appearance is defined first, production of documents second",
    "An order to appear is a summons and an order to produce documents is a subpoena; the clauses take them in that order.",
    "The reversed pair swears the appearance order to documents, and two of a kind make the contrast vanish.")

add("fb11-12",
    "An ____ is a person who studies a subject for its own sake, whereas a ____ applies it "
    "for payment.",
    ["academic, practitioner", "practitioner, academic", "academic, academic", "practitioner, practitioner"], 0,
    "study for its own sake comes first",
    "Study for its own sake is the academic's work and paid application is the practitioner's; the clauses define them in that order.",
    "The reversed pair gives paid application to the clause about study, and two of a kind make one clause false.")

add("fb11-13",
    "The ____ of a drug is the dose at which it becomes harmful, while its ____ is the dose "
    "at which it works as intended.",
    ["toxicity, efficacy", "efficacy, toxicity", "toxicity, toxicity", "efficacy, efficacy"], 0,
    "harm is defined first, intended effect second",
    "The dose at which harm begins is the toxicity and the dose that works is the efficacy; the clauses take them in that order.",
    "The reversed pair attaches harm to the clause about intended effect, and two of a kind make one clause false.")

add("fb11-14",
    "A ____ is a period of work experience, whereas an ____ is a period of supervised "
    "training in a trade.",
    ["internship, apprenticeship", "apprenticeship, internship",
     "internship, internship", "apprenticeship, apprenticeship"], 0,
    "work experience is defined first",
    "A period of work experience is an internship and supervised training in a trade is an apprenticeship; the clauses give them in that order.",
    "The reversed pair gives the trade training to the clause about experience, and two of a kind make the distinction meaningless.")

add("fb11-15",
    "The ____ of an economy is the part owned by the state, whereas the ____ is the part "
    "owned privately.",
    ["public sector, private sector", "private sector, public sector",
     "public sector, public sector", "private sector, private sector"], 0,
    "state ownership is given first",
    "State ownership defines the public sector and private ownership the private sector; the clauses take them in that order.",
    "The reversed pair attaches private ownership to the state's part, and two of a kind make one clause false.")

add("fb11-16",
    "The ____ of a building is what it is made of, while its ____ is what it is used for.",
    ["fabric, function", "function, fabric", "fabric, fabric", "function, function"], 0,
    "material comes first, use second",
    "The material a building is made of is its fabric and its use is its function; the clauses define them in that order.",
    "The reversed pair gives use to the clause about material, and two of a kind collapse the distinction.")

add("fb11-17",
    "A ____ is a first draft submitted for comment, whereas a ____ is a text checked "
    "before printing.",
    ["manuscript, proof", "proof, manuscript", "manuscript, manuscript", "proof, proof"], 0,
    "the draft is defined first",
    "A draft sent for comment is a manuscript and a text checked before printing is a proof; the clauses take them in that order.",
    "The reversed pair makes the proof the draft, and two of a kind make one clause false.")

add("fb11-18",
    "An ____ is a payment made before work is done, whereas a ____ is paid after it.",
    ["advance, fee", "fee, advance", "advance, advance", "fee, fee"], 0,
    "'before' comes first in the sentence, 'after' second",
    "Money paid before work is an advance and payment after it is a fee; the 'before ... after' contrast fixes the order.",
    "The reversed pair gives the after-payment term to the clause about payment in advance, and two of a kind contradict the contrast.")

add("fb11-19",
    "The ____ of an argument is its form, while its ____ is the truth of what it concludes.",
    ["validity, soundness", "soundness, validity", "validity, validity", "soundness, soundness"], 0,
    "form is given first, truth second",
    "Validity concerns the form of an argument and soundness the truth of its premises and conclusion; the clauses take them in that order.",
    "The reversed pair gives truth to the clause about form, and two of a kind make one clause false.")

add("fb11-20",
    "A ____ is a word's history, whereas a ____ is a word's meaning in a particular "
    "context.",
    ["derivation, usage", "usage, derivation", "derivation, derivation", "usage, usage"], 0,
    "history is given first",
    "A word's history is its derivation and its meaning in context is its usage; the clauses take them in that order.",
    "The reversed pair attaches context to history, and two of a kind make the contrast disappear.")

# --- Set 12: the same relation, one clause each ------------------------------
add("fb12-01",
    "The lecture was ____ enough for beginners and ____ enough for specialists, which is "
    "why the hall was full of both.",
    ["clear, substantial", "substantial, clear", "clear, clear", "substantial, substantial"], 0,
    "two different audiences need two different virtues, in the order given",
    "Beginners need clarity and specialists need substance; a hall full of both means the talk had each. 'Clear, substantial' assigns them in the order the sentence states.",
    "One virtue repeated would satisfy one audience only, and the reversed pair gives substance to the beginners and clarity to the specialists.")

add("fb12-02",
    "The garden is ____ rather than ____: it is planted to look after itself and needs "
    "nothing from a gardener.",
    ["wild, formal", "formal, wild", "wild, wild", "formal, formal"], 0,
    "'rather than' with a colon describing self-sufficiency",
    "A garden planted to need no gardener has given up its formal arrangement, so the blank and its contrast are wildness and formality in that order.",
    "'Formal' would describe a garden that needs constant work, which the colon denies, and two of a kind leave the 'rather than' with nothing to hold.")

add("fb12-03",
    "The report is ____ rather than ____: it states the failures and lets the reader draw "
    "the conclusion.",
    ["neutral, accusatory", "accusatory, neutral", "neutral, neutral", "accusatory, accusatory"], 0,
    "recording without concluding is an uncoloured manner, contrasted with a blaming one",
    "A report that lists failures and stops leaves the moral work to the reader, so it is neutral rather than accusatory; the frame takes them in that order.",
    "'Accusatory' names the tone the colon rules out, and two of a kind leave the contrast empty.")

add("fb12-04",
    "The method is ____ rather than ____: it works from a hundred cases towards a single "
    "rule.",
    ["inductive, deductive", "deductive, inductive", "inductive, inductive", "deductive, deductive"], 0,
    "many cases to one rule is the direction that names the method",
    "Reasoning from particulars to a general rule is induction, and the method it is set against moves the other way: 'inductive, deductive' in order.",
    "The reversed pair describes reasoning from a rule to cases, which is not what the colon says, and two of a kind describe no contrast.")

add("fb12-05",
    "The evidence is ____ rather than ____: three witnesses describe the same event "
    "without having spoken to one another.",
    ["corroborative, circumstantial", "circumstantial, corroborative",
     "corroborative, corroborative", "circumstantial, circumstantial"], 0,
    "independent accounts of one event are corroboration, not inference",
    "Three witnesses who never spoke giving the same account corroborate; the evidence is direct rather than inferred from surrounding facts, so 'corroborative, circumstantial' in order.",
    "'Circumstantial' is what the sentence denies, since three witnesses are direct, and two of a kind leave the contrast with no content.")

add("fb12-06",
    "The style is ____ rather than ____: the sentences are short, the verbs active, and no "
    "image is used twice.",
    ["plain, ornate", "ornate, plain", "plain, plain", "ornate, ornate"], 0,
    "short active sentences are the bare manner",
    "Sentences without ornament describe a plain style, and the form it is set against is the elaborated one; 'plain, ornate' takes them in the frame's order.",
    "'Ornate' is the opposite of everything the colon lists, and two of a kind leave nothing for the contrast to do.")

add("fb12-07",
    "The instruction is ____ rather than ____: it names the goal and leaves the method to "
    "you.",
    ["directive, prescriptive", "prescriptive, directive", "directive, directive", "prescriptive, prescriptive"], 0,
    "naming an end without a method is direction, not prescription",
    "An instruction that sets the goal and leaves the means open directs without prescribing; the frame takes 'directive, prescriptive' in order.",
    "'Prescriptive' would mean the method was laid down, which the colon denies, and two of a kind make the sentence say nothing.")

add("fb12-08",
    "The settlement is ____ rather than ____: it fixes the boundary and leaves ownership "
    "open.",
    ["partial, comprehensive", "comprehensive, partial", "partial, partial", "comprehensive, comprehensive"], 0,
    "one question settled and another left open measures coverage",
    "A settlement that resolves the boundary and not the ownership covers part of the dispute, so it is partial rather than complete; the frame takes them in that order.",
    "'Comprehensive' would mean everything was settled, and two of a kind leave the open question unexplained.")

add("fb12-09",
    "The study is ____ rather than ____: it takes one snapshot of one group.",
    ["cross-sectional, longitudinal", "longitudinal, cross-sectional",
     "cross-sectional, cross-sectional", "longitudinal, longitudinal"], 0,
    "a single moment of one group is the definition of the first term",
    "One snapshot from one group is cross-sectional, and the design it is set against follows subjects over years; the frame takes them in that order.",
    "'Longitudinal' would mean repeated measurement over time, which the snapshot rules out, and two of a kind describe no contrast.")

add("fb12-10",
    "The argument is ____ rather than ____: it appeals to sympathy and offers no evidence.",
    ["rhetorical, evidential", "evidential, rhetorical", "rhetorical, rhetorical", "evidential, evidential"], 0,
    "appeal to feeling against appeal to proof",
    "An argument that works on sympathy without evidence persuades by rhetoric rather than by proof; the frame takes them in order.",
    "'Evidential' is what the colon denies, and two of a kind leave the contrast empty.")

add("fb11-21",
    "A ____ is the speed of something in a stated direction, whereas a ____ is only how "
    "fast it moves.",
    ["velocity, speed", "speed, velocity", "velocity, velocity", "speed, speed"], 0,
    "direction comes first in the sentence",
    "Speed with a stated direction is velocity and speed alone is speed; the clauses define them in that order.",
    "The reversed pair gives direction to the clause that excludes it, and two of a kind make one clause false.")

add("fb11-22",
    "An ____ is goods sold abroad, whereas an ____ is goods brought in from abroad.",
    ["export, import", "import, export", "export, export", "import, import"], 0,
    "goods sold abroad are given first",
    "Goods sent out of a country are exports and goods brought in are imports; the clauses take them in that order.",
    "The reversed pair turns an export into a delivery from abroad, and two of a kind make the contrast disappear.")

add("fb11-23",
    "A ____ is a claim put forward to be tested, whereas a ____ is an explanation that has "
    "survived testing.",
    ["hypothesis, theory", "theory, hypothesis", "hypothesis, hypothesis", "theory, theory"], 0,
    "the untested claim is defined first",
    "A claim offered for testing is a hypothesis and an explanation that has held up is a theory; the clauses take them in that order.",
    "The reversed pair calls the untested claim a theory, and two of a kind make one clause false.")

add("fb11-24",
    "A ____ gives temporary possession of property, whereas a ____ gives permission to use "
    "a right.",
    ["lease, licence", "licence, lease", "lease, lease", "licence, licence"], 0,
    "possession of property is given first",
    "Temporary possession of property is granted by a lease and permission to exercise a right by a licence; the clauses take them in that order.",
    "The reversed pair gives a licence to the clause about possession, and two of a kind make the distinction vanish.")

add("fb11-25",
    "The ____ of a survey is the group it set out to describe, while its ____ is the group "
    "it actually reached.",
    ["population, sample", "sample, population", "population, population", "sample, sample"], 0,
    "the intended group is given first",
    "The group a survey aims to describe is its population and the group it actually reached is its sample; the clauses take them in that order.",
    "The reversed pair makes the sample the intended group, and two of a kind leave the second clause with nothing to say.")

add("fb12-11",
    "The design is ____ rather than ____: every feature has a job, and nothing is there to "
    "be looked at.",
    ["functional, decorative", "decorative, functional", "functional, functional", "decorative, decorative"], 0,
    "work against ornament, in the order the colon gives",
    "A design in which each part works and none is ornamental is functional rather than decorative; the frame takes them in that order.",
    "'Decorative' is what the second clause denies, and two of a kind leave the 'rather than' empty.")

add("fb12-12",
    "His account is ____ rather than ____: he describes what he saw and never says what it "
    "meant.",
    ["descriptive, interpretative", "interpretative, descriptive",
     "descriptive, descriptive", "interpretative, interpretative"], 0,
    "description without meaning is the distinction drawn",
    "An account that records what was seen and stops short of meaning is descriptive rather than interpretative; the frame takes them in order.",
    "'Interpretative' would mean he drew meaning, which the colon denies, and two of a kind leave the contrast with nothing in it.")

add("fb12-13",
    "The policy is ____ rather than ____: it applies to every firm, with no exemptions.",
    ["universal, selective", "selective, universal", "universal, universal", "selective, selective"], 0,
    "no exemptions removes the possibility of choosing cases",
    "A rule that reaches every firm without exception is universal rather than selective; the frame takes them in that order.",
    "'Selective' is contradicted by the absence of exemptions, and two of a kind make the sentence say nothing.")

add("fb12-14",
    "The reform is ____ rather than ____: it changes how the tax is collected and leaves "
    "the rate alone.",
    ["procedural, substantive", "substantive, procedural", "procedural, procedural", "substantive, substantive"], 0,
    "machinery against burden, in the order the colon gives",
    "Changing collection while leaving the rate alone alters the machinery rather than the burden: 'procedural, substantive' in order.",
    "'Substantive' would mean the burden itself changed, and two of a kind leave the rate change unaccounted for.")

add("fb12-15",
    "The response is ____ rather than ____: it treats the symptoms and never asks what "
    "caused them.",
    ["palliative, curative", "curative, palliative", "palliative, palliative", "curative, curative"], 0,
    "relief without cause is the first term",
    "Easing symptoms without reaching the cause is the palliative response, set against the one that removes the cause; the frame takes them in order.",
    "'Curative' is what the colon denies, and two of a kind leave the contrast empty.")

add("fb12-16",
    "The criticism is ____ rather than ____: it names the exact sentences that fail and "
    "says why each fails.",
    ["specific, general", "general, specific", "specific, specific", "general, general"], 0,
    "named sentences with reasons are particulars",
    "Objections attached to particular sentences with reasons are specific rather than general; the frame takes them in order.",
    "'General' would mean the criticism stayed at the level of impression, and two of a kind leave the colon with nothing to illustrate.")

add("fb12-17",
    "The letter is ____ rather than ____: it is addressed to the editor and meant to be "
    "printed.",
    ["public, private", "private, public", "public, public", "private, private"], 0,
    "written for printing means written for anyone to read",
    "A letter sent for publication is addressed to the public rather than to one reader; the frame takes them in order.",
    "'Private' would mean one reader was intended, and two of a kind leave the printing unexplained.")

add("fb12-18",
    "The review is ____ rather than ____: it summarises the field and passes judgement on "
    "none of it.",
    ["descriptive, critical", "critical, descriptive", "descriptive, descriptive", "critical, critical"], 0,
    "summary without verdict is the distinction drawn",
    "A review that gathers the work and passes no judgement is descriptive rather than critical; the frame takes them in order.",
    "'Critical' would mean it judged the work, and two of a kind leave the colon with no work to do.")

add("fb12-19",
    "The apology was ____ rather than ____: it named the harm and stopped short of naming "
    "who caused it.",
    ["partial, full", "full, partial", "partial, partial", "full, full"], 0,
    "the missing part is the point the colon makes",
    "Naming a harm while declining to name its author covers part of what an apology should, so it is partial rather than full; the frame takes them in order.",
    "'Full' would say everything was covered, and two of a kind leave the omission unexplained.")

add("fb12-20",
    "The building's faults are ____ rather than ____: the roof leaks and the wiring is old, "
    "but the frame is sound.",
    ["cosmetic, structural", "structural, cosmetic", "cosmetic, cosmetic", "structural, structural"], 0,
    "a sound frame with failing surfaces is the distinction drawn",
    "With the frame sound and the failures in roof and wiring, the faults are to the surfaces rather than to what holds the building up; the frame takes them in order.",
    "'Structural' would mean the frame itself was failing, and two of a kind leave the sentence contradicting itself.")

add("fb12-21",
    "Her influence was ____ rather than ____: she held no office, but no appointment was "
    "made without her being asked.",
    ["personal, formal", "formal, personal", "personal, personal", "formal, formal"], 0,
    "no office excludes formal authority",
    "Holding no office while every appointment passes through her is influence that runs through acquaintance rather than position: 'personal, formal' in order.",
    "'Formal' is excluded by the absence of office, and two of a kind leave the sentence self-contradictory.")

add("fb12-22",
    "The mistake was ____ rather than ____: the figures were checked three times and the "
    "error was in the source table.",
    ["systematic, careless", "careless, systematic", "systematic, systematic", "careless, careless"], 0,
    "diligent checking with an error in the source makes the fault one of method, not of attention",
    "Three checks with the error upstream means the failure was built into the material rather than produced by inattention: 'systematic, careless' in order.",
    "'Careless' would be contradicted by the three checks, and two of a kind leave one clause false.")

add("fb12-23",
    "The old vessel was a ____ rather than a ____: a flat barge with no means of "
    "propulsion, towed from lock to lock.",
    ["hulk, cutter", "cutter, hulk", "hulk, hulk", "cutter, cutter"], 0,
    "unpowered and always towed is the description that decides it",
    "A hull kept for use rather than sailing, towed everywhere, is a hulk; a cutter sails or rows itself, which the description denies: 'hulk, cutter' in order.",
    "'Cutter' is contradicted by the absence of any means of propulsion, and two of a kind leave the description with nothing to define.")

add("fb12-24",
    "The notes are ____ rather than ____: they mark what puzzled the reader and ask no "
    "judgement of the text.",
    ["quizzical, critical", "critical, quizzical", "quizzical, quizzical", "critical, critical"], 0,
    "puzzlement against judgement, in the order the colon gives",
    "Marking what puzzled and withholding judgement is a reader asking rather than assessing: 'quizzical, critical' in order.",
    "'Critical' is what the colon denies, and two of a kind leave the contrast with nothing in it.")

add("fb12-25",
    "The evidence is ____ rather than ____: no witness saw the meeting, but three letters "
    "place both men in the same town that week.",
    ["circumstantial, direct", "direct, circumstantial", "circumstantial, circumstantial", "direct, direct"], 0,
    "inference from surrounding facts against eyewitness proof",
    "Letters establishing opportunity are facts from which the meeting is inferred, not facts that show it: 'circumstantial, direct' in order.",
    "'Direct' would require someone who saw it, and the sentence says nobody did; two of a kind leave the contrast empty.")

# Two-blank sets, in the exam's comma-pair format.
SETS = [
    {'id': 'fill-blank-09', 'title': 'Two Blanks 09',
     'subtitle': 'One relation, two words',
     'note': 'Twenty-five two-blank items where a single marker \u2014 a "while", a "but", a colon \u2014 fixes the relation between the halves, and each option is a comma pair in blank order, as the exam prints them.',
     'durationMin': 20,
     'ids': ['fb9-%02d' % i for i in range(1, 26)]},
    {'id': 'fill-blank-10', 'title': 'Two Blanks 10',
     'subtitle': 'Cause and consequence',
     'note': 'Twenty-five items in which the first word is the cause and the second its effect. The frame "because", "so that" or "too ... to" fixes which blank carries which.',
     'durationMin': 20,
     'ids': ['fb10-%02d' % i for i in range(1, 26)]},
    {'id': 'fill-blank-11', 'title': 'Two Blanks 11',
     'subtitle': 'Definition and apposition',
     'note': 'Twenty-five items that define two terms in one sentence, so the blanks must be filled in the order the definitions appear. Getting one word right and the other wrong is the common failure.',
     'durationMin': 20,
     'ids': ['fb11-%02d' % i for i in range(1, 26)]},
    {'id': 'fill-blank-12', 'title': 'Two Blanks 12',
     'subtitle': 'The same relation, one clause each',
     'note': 'Twenty-five items where each clause points at one blank and the pair has to be read against a frame such as "X rather than Y".',
     'durationMin': 20,
     'ids': ['fb12-%02d' % i for i in range(1, 26)]},
]

# Deal the keys round A-D once every set is written.
model.balance(ITEMS)
