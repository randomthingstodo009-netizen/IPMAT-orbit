"""Three-blank items: sets 13 to 16, twenty-five each (15 and 16 still to write).

This is the shape IPMAT Indore uses most: 31 of the 46 vocabulary items in the
eight papers put three blanks in one sentence, and since 2022 every paper prints
six multi-blank options semicolon-separated ("extensive; dysfunctional; agility").
Sets 15-16 use that separator, which is the format a candidate sitting the paper
now will see; sets 13-14 predate this note and still carry the comma.

The formats below are taken from the papers themselves, including the two the
exam reuses again and again:

  * one who is ____ does X, while one who is ____ does Y. The latter ____
  * The ____ of X, in times of Y, is what causes Z.

Settling an item means reading the contrast the sentence draws, not judging each
word on its own. Typically the second blank is what breaks an otherwise
plausible first one, which is why the explanations name the pair the sentence has
already chosen.
"""

import model  # noqa: E402  (tools/fill_blanks is on the path when this is imported)

SHAPE = {'blanks': 3, 'mode': 'sentence'}

EXPL = ("Signal: {signal}.\n"
        "Why the key fits: {why}\n"
        "Why the others fail: {others}")

ITEMS = []


def add(qid, prompt, options, answer, signal, why, others):
    ITEMS.append({
        'id': qid,
        'topic': 'Verbal Ability — Three Blanks',
        'qtype': 'mcq',
        'difficulty': 'IPMAT Indore · exam standard',
        'prompt': prompt,
        'options': options,
        'answer': answer,
        'explanation': EXPL.format(signal=signal, why=why, others=others),
        'evidence': signal,
        'passage': '',
    })


# --- Set 13: the exam's two-clause contrast format ---------------------------
# Every option here is four independent triples: no word repeats across options in
# any slot, so no option can be eliminated by looking at one blank alone.
add("fb13-01",
    "One who is ____ gets on with the work in spite of obstacles, while the one who is "
    "____ hardly makes any progress. The latter spends all his time ____ about his troubles.",
    ["artful, doubtful, speaking", "assiduous, querulous, whining",
     "energetic, dishonest, gossiping", "hotheaded, timid, crying"], 1,
    "'while' sets the two characters against each other, and 'the latter' ties the third blank to the second",
    "The first person works through obstacles, which is assiduous. The second does not progress, and the third clause says why: he complains instead of acting, which is querulous, and the complaining itself is whining. All three words hold one character together.",
    "'Doubtful' and 'timid' explain hesitation but not the complaint the third blank names, so 'speaking' and 'crying' leave the clause without its cause; 'dishonest' belongs to neither character, and 'gossiping' is talk about other people rather than complaint about one's own troubles.")

add("fb13-02",
    "The ____ of the reform, in times of economic ____, is that it asks for savings before "
    "it has produced any growth, which is what drives the ____ of support it now faces.",
    ["strength, growth, renewal", "paradox, distress, erosion",
     "success, decline, return", "merit, expansion, gain"], 1,
    "the clause after 'is that' describes a contradiction, and the last blank names the effect",
    "Asking for savings before any growth has appeared is a contradiction in the reform's timing, which is a paradox. The awkwardness is worst when money is short, which is distress. The result is support draining away, which is erosion.",
    "'Strength', 'success' and 'merit' all describe an advantage, but the clause that follows states a defect; 'growth' and 'expansion' also contradict 'in times of', which needs an unfavourable period, and 'renewal' and 'gain' describe support growing rather than the loss the sentence reports.")

add("fb13-03",
    "The committee's report was ____ in its findings, ____ in its recommendations, and "
    "____ in the end by a ministry that had asked for neither.",
    ["firm, timid, shelved", "decisive, sweeping, adopted",
     "vague, cautious, praised", "balanced, modest, published"], 0,
    "the ministry 'asked for neither' thing, so the report had to supply a finding it did not want and a recommendation it did not want",
    "A report that established the facts and asked for little is firm and timid, and a ministry that wanted neither evidence nor advice would put it aside, which is shelved. The three blanks describe one report from writing to reception.",
    "The third blank is decided by the ministry's attitude, so 'adopted' and 'published' describe the opposite reception; 'sweeping' recommendations are not timid, and 'vague' findings contradict the establishment of facts the sentence requires.")

add("fb13-04",
    "The evidence was ____, the argument was ____, and the conclusion was ____: three "
    "failures that between them explain why the paper was withdrawn.",
    ["ample, careful, modest", "thin, sloppy, overstated",
     "scanty, rigorous, cautious", "recent, sound, narrow"], 1,
    "every part of the paper is offered as a failure, and the colon says so",
    "If three failures explain the withdrawal, all three blanks must name faults: evidence in short supply, an argument badly made, a conclusion claimed beyond what it supports. 'Thin, sloppy, overstated' is the only option with three faults.",
    "'Ample', 'careful' and 'modest' are virtues, and any option containing them leaves part of the paper blameless, which 'three failures' denies; 'rigorous' and 'sound' name good work, and 'cautious' would not be a fault worth withdrawing a paper over.")

add("fb13-05",
    "In a market where every firm faces the same ____, the only ____ left to a company is "
    "how quickly it ____ to a price change.",
    ["costs, advantage, responds", "prices, problem, complains",
     "demand, choice, objects", "regulations, duty, submits"], 0,
    "the frame is 'the only X left is how Y', which needs a competitive benefit and a speed of action",
    "Firms facing identical costs can only compete on how fast they move, so the blanks are costs, advantage and responds: each word doing its own job in one argument.",
    "'Problem' and 'duty' are not things a firm exploits, so they cannot fill 'the only ___ left'; 'objects' and 'complains' describe a reaction to a price change rather than an adjustment to it, and 'prices' contradicts 'the same', which points at shared input costs.")

add("fb13-06",
    "The scheme was ____ enough to attract money, ____ enough to survive scrutiny, and "
    "____ enough to be abandoned without a public inquiry.",
    ["plausible, vague, small", "sound, robust, large",
     "credible, detailed, minor", "modest, precise, costly"], 0,
    "each stage of the scheme's life needs the quality that made it possible, including its quiet ending",
    "A scheme gets funded by looking credible, survives review by being loose enough to resist a single reading, and disappears without an inquiry only if it was small. 'Plausible, vague, small' carries the whole career.",
    "'Robust' and 'detailed' would fail the second stage, since a scheme that holds up under scrutiny does not survive by looseness; 'large' and 'costly' make a quiet abandonment unlikely, and 'precise' leaves the review nothing to miss.")

add("fb13-07",
    "The ____ of a good exam question is not that it is ____ but that it is ____: a "
    "candidate who has understood the idea should reach the answer by one route.",
    ["mark, long, easy", "test, difficult, fair",
     "point, short, tricky", "aim, novel, simple"], 1,
    "the clause after the colon defines the quality being praised",
    "The sentence sets difficulty against fairness and then defines fairness as reachable by one route for a candidate who understands. 'Test, difficult, fair' orders the two qualities so the colon's definition attaches to the third word.",
    "'Easy' and 'simple' as the third word are the opposite of what the colon describes, since the question is allowed to be difficult; 'mark', 'point' and 'aim' make the sentence about scoring, and 'tricky' names a different quality from the fairness the clause defines.")

add("fb13-08",
    "The village was ____ in winter, ____ in summer, and ____ all year by a bus that came "
    "twice a week at best.",
    ["empty, crowded, served", "crowded, empty, abandoned",
     "quiet, busy, reached", "deserted, lively, ignored"], 0,
    "the bus 'came at best' twice a week, so the third blank describes an inadequate service, not an absence of one",
    "A seasonal place is empty out of season and full in it, and a bus that runs twice weekly does reach it, however badly, which is served. The three blanks describe one village across the year.",
    "Two of a kind leave the seasons indistinguishable, and 'abandoned' or 'ignored' would mean no bus came, contradicting 'twice a week at best'; 'reached' is nearly right but drops the complaint about how badly the village is served, which is what the clause is making.")

add("fb13-09",
    "The ____ of a written constitution is that it is ____ to change, and the ____ is that "
    "it can be changed only by those who already hold power.",
    ["merit, difficult, danger", "danger, easy, merit",
     "advantage, slow, cost", "flaw, hard, benefit"], 0,
    "the first clause is offered as a benefit, the second names what that benefit lets happen",
    "Hard amendment is a strength, because it protects what was settled. The price is that amendment falls to those in power, which is a danger. 'Merit, difficult, danger' runs the sentence's own argument in order.",
    "Beginning with 'danger' or 'flaw' inverts the structure, since the first clause is a virtue; 'easy' contradicts a second clause that says change is hard, and 'benefit' would present the capture of amendment by the powerful as a good.")

add("fb13-10",
    "He was ____ about the figures, ____ about the sources and ____ about the conclusions, "
    "which is why his work was admired and never quoted.",
    ["careful, careful, cautious", "slapdash, careless, bold",
     "meticulous, haphazard, sweeping", "diligent, scrupulous, guarded"], 0,
    "admiration without quotation follows from rigour everywhere and a conclusion that claims too little",
    "A scholar thorough in every part and unwilling to claim anything in the end earns respect and no citations. All three qualities must be of the careful kind for the sentence's final clause to work.",
    "'Bold' and 'sweeping' conclusions would be quoted, which the sentence denies; 'slapdash' and 'haphazard' would leave the admiration unexplained, and 'guarded' conclusions are close to cautious but come with 'diligent' and 'scrupulous' in a triple whose first two words are already right, so the option turns on the one word the clause needed to be extreme.")

add("fb13-11",
    "The ____ of a good index is that it sends you to the page you want, and the ____ of a "
    "bad one is that it sends you to ____ pages instead.",
    ["purpose, shortcoming, five", "merit, defect, several",
     "benefit, drawback, irrelevant", "use, weakness, innumerable"], 3,
    "the parallel 'the X of a good one ... the Y of a bad one' needs terms that are opposites, and the last blank needs a quantity",
    "A good index works and a bad one fails; the words must be the opposed pair merit and defect, and the failure is measured in the number of wrong pages it sends you to.",
    "'Irrelevant' describes the pages rather than counting them, so the quantity reading fails; 'purpose' and 'use' are not virtues, and 'fault' and 'weakness' would need a first word that names a strength.")

add("fb13-12",
    "The lecture was ____, the notes were ____, and the reading list was ____, so the "
    "students learnt the subject without ever opening a book.",
    ["clear, thorough, empty", "lucid, copious, generous",
     "rambling, thin, thin", "engaging, sketchy, bare"], 0,
    "learning without books means the materials themselves carried the content, and the list had nothing on it",
    "Students who learn without opening a book had lectures and notes that supplied everything, and a reading list that offered nothing to open. 'Clear, thorough, empty' supplies that combination.",
    "A 'generous' list would have sent them to books, and a 'bare' one leaves the content unfound; 'rambling' and 'sketchy' lectures would not have taught the subject, and 'copious' notes with a 'generous' list describe a course that depended on reading.")

add("fb13-13",
    "The proposal was ____ in its ambition, ____ in its costing and ____ in its timetable, "
    "which is why it was approved in principle and never funded.",
    ["modest, precise, realistic", "vast, tight, unrealistic",
     "sweeping, sketchy, fanciful", "limited, unformed, plausible"], 2,
    "approval without funding follows from a project whose scale outran its planning",
    "A scheme approved in principle and never paid for is one whose ambition outstrips its figures and its schedule: sweeping, sketchy, fanciful in that order.",
    "'Precise' costing would invite funding rather than block it, so both pairs containing it fail; 'modest' and 'limited' describe a proposal nobody would refuse to pay for, and 'plausible' timetables are the opposite of the obstacle the sentence names.")

add("fb13-14",
    "The witness was ____, the record was ____ and the cross-examination was ____, which "
    "is why the conviction was quashed twenty years later.",
    ["credible, complete, brief", "trustworthy, exhaustive, cursory",
     "unreliable, incomplete, thorough", "dependable, intact, perfunctory"], 2,
    "a conviction overturned after twenty years needs a case that looked sound and was not",
    "For the conviction to fall later, the material must have been defective while the conduct of the trial looked adequate: an unreliable witness, a record with gaps, and a cross-examination thorough enough to appear as though nothing had been missed.",
    "'Credible', 'trustworthy' and 'dependable' describe a witness who would not have brought the conviction down, and 'brief', 'cursory' and 'perfunctory' describe a failing that would have been noticed at the time rather than twenty years on.")

add("fb13-15",
    "The ____ of the region is its rainfall, the ____ is its soil, and the ____ is that "
    "neither can be improved by anything the farmers can afford.",
    ["problem, blessing, difficulty", "blessing, problem, puzzle",
     "curse, asset, irony", "misfortune, handicap, obstacle"], 3,
    "the third clause says both features are unusable, so neither can be a blessing",
    "If neither can be improved, both the rainfall and the soil are handicaps, and the third blank names the position that follows: an obstacle no money can remove. All three words must belong to the same side.",
    "'Blessing' and 'asset' contradict the final clause, which says nothing available to the farmers can change either; the sentence is a list of obstacles, not of gifts, and a 'blessing' cannot fill either of the first two blanks.")

add("fb13-16",
    "The book is ____ to specialists, ____ to students and ____ to anyone who wants a "
    "story, which is why it sold badly and is still in print.",
    ["useful, useful, useful", "indispensable, helpful, useless",
     "essential, unhelpful, rewarding", "worthless, valuable, pointless"], 1,
    "bad sales with a long life needs a book that serves some readers and not the crowd",
    "A book that specialists cannot do without and that offers the general reader nothing will sell few copies and stay in print. The three blanks must divide the audiences rather than treat them alike.",
    "Three identical words make the sentence uniform and cannot explain both facts; 'essential, unhelpful, useful' keeps the general reader, who would then have bought it, and 'worthless, valuable, pointless' contradicts the specialists' reliance that keeps the book in print.")

add("fb13-17",
    "The ____ of the scheme was its simplicity, the ____ was its cost, and the ____ was "
    "that neither had been tested before the money was committed.",
    ["merit, flaw, danger", "flaw, merit, puzzle",
     "virtue, drawback, irony", "defect, advantage, failing"], 0,
    "the last clause names the cost of committing money to something untested",
    "Simplicity is offered as a virtue and expense as its price, and the third clause adds the failure that neither was examined before the commitment. The three blanks run merit, flaw, problem.",
    "Beginning with 'flaw' or 'defect' reverses the sentence's own order of praise and blame, since simplicity is named first as a good; a final 'merit' or 'advantage' would make an untested commitment a virtue.")

add("fb13-18",
    "The translation is ____ to the argument, ____ to the tone and ____ to the jokes, "
    "which is why it is read in seminars and never staged.",
    ["faithful, faithful, careless", "perfunctory, wooden, spirited",
     "accurate, sensitive, fluent", "literal, prosaic, wordy"], 0,
    "seminars use argument and tone; the stage needs the jokes",
    "A version that carries the argument and the tone and loses the humour is the one a seminar can use and a theatre cannot. The first two blanks must be satisfied and the third not.",
    "Losing the argument would keep it out of seminars, and keeping the jokes would make it stageable, which the sentence denies; 'insensitive' to the tone would also keep it out of a seminar that cares about the original's manner.")

add("fb13-19",
    "The ____ of the report is its length, the ____ is its evidence, and the ____ is that "
    "the second cannot make up for the first.",
    ["strength, weakness, conclusion", "weakness, strength, verdict",
     "blemish, security, finding", "flaw, virtue, admission"], 1,
    "'cannot make up for' requires one quality to be deficient and the other to be present",
    "A report long beyond its evidence is damaged by its length and helped by what evidence it has, and the third clause draws the consequence. The first two blanks must be opposite in value.",
    "Two strengths or two weaknesses leave 'cannot make up for' with nothing to weigh, since one quality would have nothing to compensate; length must be the fault and the evidence the asset.")

add("fb13-20",
    "The village was ____ to visitors, ____ to its own young people and ____ to the "
    "government that had funded the road, which is why the inn closed and the school stayed open.",
    ["attractive, unattractive, invisible", "unattractive, attractive, unnoticed",
     "uninviting, magnetic, noted", "welcoming, repellent, visible"], 1,
    "the inn closed and the school stayed, so visitors stopped coming and the young stayed",
    "An inn that closes has no visitors, and a school that stays open has children to fill it: the village drew nobody from outside and held its own. 'Unattractive, attractive, invisible' gives that in order.",
    "A 'welcoming' village would have kept its inn open, and 'repellent' to its own young people would have lost the school; 'visible' to the government also contradicts a village whose funding had already been spent.")

add("fb13-21",
    "The ____ of the argument is that it is ____, and its ____ is that the evidence on "
    "which it rests was gathered by the person making it.",
    ["strength, testable, weakness", "weakness, checkable, strength",
     "virtue, falsifiable, drawback", "flaw, unfalsifiable, merit"], 2,
    "the second clause names a self-interested source, which can only be a weakness",
    "An argument that can be tested is a strength, and evidence gathered by the person advancing the argument is the weakness that goes with it. The last clause fixes the third word.",
    "'Unfalsifiable' would make the first clause a weakness, which 'strength of the argument' denies, and 'merit' in the third slot would present self-interested evidence as an asset.")

add("fb13-22",
    "The ____ of the design is its economy, the ____ is its durability, and the ____ is "
    "that the two have never been achieved together in a building of this size.",
    ["merit, merit, puzzle", "advantage, advantage, triumph",
     "virtue, virtue, achievement", "defect, defect, problem"], 0,
    "the last clause says the two virtues have not coexisted, which is a difficulty",
    "Economy and durability are both offered as goods, and the final clause turns them into a problem by saying no building this size has had both. The first two blanks praise and the third concedes.",
    "'Triumph' and 'achievement' cannot follow a clause that says the two have never been achieved together; 'defect' denies the economy and durability their value.")

add("fb13-23",
    "The ____ of the novel is its first chapter, its ____ is the last, and the ____ is "
    "that nothing in between prepares you for either.",
    ["strength, weakness, irony", "weakness, strength, difficulty",
     "virtue, flaw, puzzle", "defect, merit, mystery"], 2,
    "a failure of preparation points at one good chapter and one bad",
    "A first chapter that works and a last chapter that does not, with nothing between them to connect the two, is a novel whose one virtue and one flaw are separated by filler. 'Virtue, flaw, puzzle' runs that judgement in order.",
    "Two strengths would make the missing preparation inexplicable, and two weaknesses leave the sentence with nothing to praise; the order matters, since the good chapter is named first. 'Difficulty' and 'mystery' name a reader's experience of the gap rather than the judgement the two chapters make on each other.")

add("fb13-24",
    "The ____ of the scheme was that it was ____, and the ____ was that nobody had asked "
    "for it: it was funded anyway.",
    ["merit, cheap, difficulty", "problem, economical, merit",
     "virtue, inexpensive, drawback", "defect, expensive, advantage"], 2,
    "an unrequested scheme that was funded anyway is a puzzle, and its cheapness explains the funding",
    "Low cost is the reason a scheme nobody wanted got money, which makes cheapness its one merit, the lack of demand its problem, and the whole sequence a puzzle. 'Virtue, inexpensive, drawback, puzzle' follows the sentence's own reckoning.",
    "'Costly' and 'expensive' would leave the funding unexplained, and beginning with 'problem' or 'defect' would make the sentence praise the scheme in its second clause instead.")

add("fb13-25",
    "The ____ of the lecture was its examples, the ____ was its length, and the ____ was "
    "that the examples arrived after the audience had stopped listening.",
    ["strength, weakness, irony", "weakness, strength, difficulty",
     "virtue, drawback, puzzle", "defect, asset, tragedy"], 2,
    "examples that arrive too late are a virtue undermined by the delay",
    "Good examples are what the lecture had, and its length is what lost the audience before they arrived, which makes the timing an irony rather than a plain fault. 'Virtue, drawback, irony' gives the three in the order the clauses give them.",
    "Two strengths leave the late arrival inexplicable, and 'defect' in the first slot ignores the examples the sentence calls good; 'tragedy' overstates a lecture that merely mistimed its material.")


# --- Set 14: the exam's 'In times of ___' abstract format -------------------
add("fb14-01",
    "In times of economic ____, the ____ of a welfare system is not its generosity but the "
    "speed with which it can ____ money to a household that has never claimed before.",
    ["growth, merit, deliver", "distress, value, withhold",
     "prosperity, cost, delay", "recession, purpose, refuse"], 1,
    "the frame asks what matters when money is short, and 'not its X but Y' fixes the second blank",
    "A welfare system is tested when need is greatest, so the period is one of distress. The sentence explicitly rejects generosity as the measure, leaving value, and what matters is getting money out quickly, which is delivering it.",
    "'Growth' and 'prosperity' remove the test the sentence sets up; 'cost' and 'withhold' contradict 'not its generosity but', which points at a virtue rather than an expense, and 'delay' and 'refuse' describe the failure the system is being measured against.")

add("fb14-02",
    "The ____ of a public apology is not the words but the ____: it must name the harm, "
    "and it must ____ before the harm is repeated rather than after.",
    ["test, timing, come", "purpose, grammar, wait",
     "measure, sincerity, arrive", "mark, phrasing, appear"], 0,
    "'not the words but' excludes wording, and 'rather than after' fixes the third blank",
    "An apology is judged by when it is made, and the sentence's comparison is between coming before the harm repeats and coming after. The second blank is timing and the third is come.",
    "'Grammar' and 'phrasing' are what the first clause explicitly sets aside, and 'wait' makes the apology arrive after the repetition, which the sentence calls the wrong outcome; 'arrive' and 'appear' leave the temporal contrast unstated.")

add("fb14-03",
    "The ____ of a good map is not that it shows everything but that it ____ what the "
    "reader needs and ____ everything else without apology.",
    ["virtue, includes, omits", "defect, keeps, drops",
     "benefit, omits, includes", "strength, labels, hides"], 0,
    "'not that it shows everything but that it' makes the second blank a selection",
    "A map earns its keep by choosing: it carries what the reader needs and drops the rest. The first blank names that as a virtue, and the last two words divide inclusion from omission.",
    "'Defect' would call the map's principle of selection a fault, and 'benefit, omits, includes' reverses the pair, giving a map that leaves out what is needed and keeps what is not; 'labels' and 'hides' name different acts from the including and omitting the clause describes.")

add("fb14-04",
    "The ____ of an exam is not that it is ____ but that it ____ what it claims to measure.",
    ["merit, hard, measures", "defect, punishing, ignores",
     "virtue, brief, exceeds", "purpose, easy, misstates"], 0,
    "the frame rejects difficulty as the standard and substitutes a claim about measurement",
    "An exam is worth what it measures, not how hard it feels: the sentence puts difficulty aside and asks whether the paper does what it says. 'Merit, hard, measures' follows that argument.",
    "'Ignores' would make the exam's virtue the abandoning of its own claim, and 'defect, hard' leaves no room for the 'but' clause to name a virtue; 'exceeds' and 'misstates' describe an exam that claims wrongly, which is the defect the clause is warning against rather than naming as the test.")

add("fb14-05",
    "In a ____ market, the ____ of a firm is not its size but the speed with which it can "
    "____ a decision it will later have to reverse.",
    ["stable, advantage, avoid", "volatile, strength, reverse",
     "predictable, cost, postpone", "growing, drawback, defend"], 1,
    "'have to reverse' is expected, so the firm's benefit is reversing quickly",
    "A market in which decisions will need reversing is one that keeps changing, which is volatile. What helps there is the ability to undo a choice fast, and that is the strength. The third blank repeats the verb the sentence has already used.",
    "'Stable' and 'predictable' remove the need for reversal the sentence presupposes, and 'avoid' and 'postpone' dodge the decision rather than undoing it; 'cost' and 'drawback' name the wrong side of the ledger, since the sentence is describing what helps.")

add("fb14-06",
    "The ____ of a teacher is not the ____ of the syllabus but the ____ to make a student "
    "want to know what happens next.",
    ["task, coverage, ability", "aim, speed, refusal",
     "reward, brightness, aptitude", "duty, depth, willingness"], 0,
    "the clause after 'but' names something the teacher does, so the third blank must allow it",
    "Teaching is defined by whether it creates appetite, not by how much of the syllabus is got through. The first blank names the work, the second what it is not, the third the capacity it requires.",
    "'Refusal' would make the teacher's virtue a refusal to do the thing the clause describes, and 'reward' answers a different question from the one the sentence asks; 'depth' is close to 'coverage' as another measure of ground covered, and 'willingness' softens the capacity the clause needs.")

add("fb14-07",
    "In times of ____, the ____ of a leader is not the ____ of a plan but the honesty with "
    "which its failures are reported.",
    ["calm, test, polish", "crisis, strength, breadth",
     "turmoil, cost, swiftness", "uncertainty, weakness, scope"], 1,
    "the sentence tests a leader by how failures are reported, which presupposes a hard period",
    "A leader is tested when things go wrong, so the period is a crisis, and the measure is candour about failure rather than the breadth of the plan. The third clause fixes both the second and third blanks.",
    "'Calm' gives the leader nothing to be tested by, and 'cost' answers a question about expense that the clause about honesty does not raise; 'uncertainty' is a fair period but 'weakness' and 'scope' do not name anything a plan has.")

add("fb14-08",
    "The ____ of a dictionary is not the number of words it holds but the ____ with which "
    "it tells you how a word is ____ used.",
    ["value, clarity, actually", "cost, precision, nowadays",
     "worth, brevity, never", "size, accuracy, usually"], 0,
    "'not the number of words' rules out the second blank being a count, and 'how a word is used' fixes the adverb",
    "A dictionary earns its place by explaining usage plainly, which is clarity, and it tells you how a word is actually used rather than how it ought to be. The first blank names that worth.",
    "'Brevity' and 'size' are properties of the book rather than of its explanation, and 'never' contradicts the description of a dictionary telling you how a word is used; 'cost' asks about price, and 'usually' weakens the claim about actual usage.")

add("fb14-09",
    "In a ____ economy, the ____ of a household is not its ____ but the number of "
    "different ways it could earn if the first one failed.",
    ["growing, security, savings", "fragile, resilience, inheritance",
     "collapsing, income, arrears", "exposed, safety, insurance"], 1,
    "the clause names a failure of the first source, which presupposes exposure",
    "A household whose first income may fail lives in a fragile economy, and what protects it is having alternatives rather than a cushion of inherited wealth. The last clause defines the resilience the second blank names.",
    "'Growing' removes the risk the sentence builds on, and 'income' repeats the thing the household already has rather than the protection it needs; 'wealth' and 'property' name a stock of value, which is what the clause is setting aside.")

add("fb14-10",
    "The ____ of a museum is not the ____ of its collection but the ____ with which it "
    "explains why each object is there.",
    ["job, size, care", "burden, bulk, haste",
     "cost, worth, dignity", "purpose, craze, speed"], 0,
    "'not the size' is explicitly rejected, and the clause after 'but' praises an effort",
    "A museum's work is to make its collection intelligible, which the last clause describes as done with care. Size is what the sentence sets aside.",
    "'Haste' and 'speed' would make the virtue a rushed explanation, and 'cost' or 'burden' asks an accounting question that the clause about explanation does not; 'rarity' and 'dignity' describe the objects and the manner rather than the work of explaining.")

add("fb14-11",
    "In times of ____, the ____ of a family is not what it ____ but what it can do without a second thought.",
    ["plenty, strength, owns", "scarcity, resilience, saves",
     "hardship, wealth, hoards", "abundance, unity, splurges"], 1,
    "'what it can do without' points at a period of shortage and a virtue in that period",
    "A family's resilience shows when there is little to go round, so the period is scarcity and the quality is resilience; the contrast is between possessions and needs.",
    "'Plenty' and 'abundance' make 'what it can do without' pointless, and 'wealth' would make the sentence measure a family by the thing it says does not matter; 'saves' describes building a stock rather than living without one, and 'splurges' is the opposite of the prudence implied.")

add("fb14-12",
    "The ____ of a road is not the ____ of its surface but the number of places it can "
    "take you ____ having to stop.",
    ["value, smoothness, without", "merit, width, before",
     "cost, length, after", "purpose, upkeep, during"], 0,
    "the last clause counts destinations reached without interruption, which names the third blank",
    "A road is worth the places it connects, not how smooth it is, and the test is reaching them without stopping. The first blank is value, the second smoothness, the third without.",
    "'Length' and 'upkeep' are tempting measures but the sentence's own measure is destinations, and 'after' reverses the comparison, making the road valuable for the stops it forces; 'before' and 'during' invert the test.")

add("fb14-13",
    "In a ____ profession, the ____ of a practitioner is not the ____ of cases handled but "
    "the number that were handled well enough to need no return.",
    ["crowded, reputation, number", "simple, standing, speed",
     "pressured, credibility, volume", "relaxed, income, seniority"], 2,
    "'not the number of cases' rejects a count, so the second blank must be something else",
    "A profession under pressure is one where standing rests on how few cases come back rather than how many were taken. The second blank names the standing, and the third what it is not measured by.",
    "'Speed', 'volume' and 'seniority' are further quantities the sentence rejects in favour of quality, and 'simple' or 'relaxed' removes the pressure the frame describes.")

add("fb14-14",
    "The ____ of a library is not the ____ of its shelves but the ____ of its books that "
    "can be found by someone who does not know what they want.",
    ["worth, height, proportion", "cost, length, price",
     "value, breadth, catalogue", "repute, era, index"], 0,
    "the last clause is about discoverability, which the first blank must be about too",
    "A library's worth lies in whether its contents can be found, not in how tall its shelves are. The sentence's own measure settles the first and third blanks.",
    "'Price' answers a question about cost that the clause about finding books does not ask, and 'cost' as the first blank does the same; 'breadth' is close to the size idea the sentence rejects, since a wider collection is not what makes a book findable.")

add("fb14-15",
    "In a ____ team, the ____ of a member is not how much they ____ but how much the team "
    "can do without them for a week.",
    ["strong, value, talk", "settled, worth, insist",
     "strained, merit, contribute", "hostile, popularity, shout"], 2,
    "'how much the team can do without them' measures contribution, which fixes the third blank",
    "A team under strain shows what each member is worth by whether it can manage a week without them. The first blank names the pressure, the second the measure, the third the input being weighed.",
    "'Talk', 'insist' and 'shout' measure speech or manner rather than work, and 'strong' or 'settled' removes the strain the sentence's test implies.")

add("fb14-16",
    "The ____ of a footnote is not the ____ it shows but the number of readers it saves "
    "from ____ the wrong book.",
    ["purpose, learning, buying", "function, reading, quoting",
     "length, erudition, citing", "cost, effort, mislaying"], 1,
    "the clause names a reader about to cite, so the third blank must be the error being prevented",
    "A footnote exists to stop readers citing the wrong source; its function is defined by that use rather than by the reading it displays. The three blanks follow the clause's own wording.",
    "'Buying' is a different error from the one the clause names, and 'length' or 'cost' measures the note instead of defining its job; 'mislaying' is a failure to find the book at all, which is a different problem from citing the wrong one.")

add("fb14-17",
    "In a ____ system of justice, the ____ of a judgment is not its ____ but the number of "
    "people who can understand why it was reached.",
    ["mature, quality, length", "failing, merit, severity",
     "settled, standing, complexity", "developed, weight, latitude"], 2,
    "'why it was reached' makes the test intelligibility, which excludes the length of the judgment",
    "A settled legal system is judged by whether its reasons can be followed, not by how complicated the judgment is. The first blank names maturity, the second the measure, the third what is explicitly not the measure.",
    "'Severity' is a different property of a sentence from the one the clause about reasoning addresses, and 'failing' would deny the system the quality the clause praises; 'latitude' and 'weight' introduce a discretion and an authority the clause does not discuss.")

add("fb14-18",
    "The ____ of a recipe is not the ____ of its ingredients but the number of things that "
    "can go wrong without the dish ____ ruined.",
    ["merit, price, being", "strength, expense, becoming",
     "value, scarcity, getting", "quality, cost, turning"], 0,
    "the last clause needs a passive construction, which fixes the third blank",
    "A recipe is worth what it can survive, not what it costs, so the first two blanks are merit and price and the third completes 'without the dish being ruined'.",
    "'Becoming', 'getting' and 'turning' break the construction after 'without the dish', and 'expense', 'scarcity' or 'cost' as a second blank makes the sentence about money rather than worth.")

add("fb14-19",
    "In a ____ organisation, the ____ of a rule is not how ____ it is written but how few "
    "exceptions it needs.",
    ["healthy, value, clearly", "stable, weight, tightly",
     "troubled, merit, clumsily", "settled, purpose, recently"], 0,
    "'how few exceptions it needs' is the measure, so the adverb in the third blank must concern clarity of drafting",
    "A well-run organisation values a rule by how little it needs qualifying, not by how plainly it is set out. The first blank names health, the second the measure, the third what is set aside.",
    "'Clumsily', 'tightly' and 'recently' are different properties of the writing, and 'troubled' would deny the organisation the health the clause praises; 'weight' and 'purpose' name the rule's standing rather than what is being set aside.")

add("fb14-20",
    "The ____ of a treaty is not the ____ of its clauses but the number of disputes it "
    "settles ____ anyone goes to war.",
    ["worth, number, before", "cost, volume, after",
     "value, length, prior", "merit, age, once"], 2,
    "the last clause is about disputes settled in advance, which names the third blank",
    "A treaty is worth the conflicts it prevents, not the length of its text, and prevention means settlement before war. The three blanks run value, length, prior.",
    "'Number' as the second blank repeats the sentence's own measure of clauses, and 'after' turns prevention into a settlement that comes too late; 'cost' asks about expense, and 'age' or 'once' say nothing about how many disputes were settled.")

add("fb14-21",
    "In a ____ school, the ____ of a timetable is not the ____ of its periods but the "
    "amount of time a teacher can give to one child without losing the room.",
    ["crowded, quality, number", "busy, strength, frequency",
     "well-run, merit, length", "overcrowded, worth, punctuality"], 0,
    "the measure is time given to one child, so the blank being rejected is a count",
    "A school under pressure is judged by how much individual attention is possible, not by how many periods there are. The first blank names the pressure, the second the measure, the third what it is not.",
    "'Length', 'frequency' and 'punctuality' measure the schedule by size rather than by what a teacher can give a child, and 'well-run' removes the crowding that makes the trade-off real.")

add("fb14-22",
    "The ____ of a translation is not its ____ to the original sentence by sentence but "
    "its ____ of the readers who begin it.",
    ["success, fidelity, adherence", "point, closeness, accuracy",
     "aim, literalism, loyalty", "test, precision, exactness"], 0,
    "'not ... but the number of readers who finish it' sets fidelity aside and substitutes an effect",
    "A translation succeeds when it is read to the end, and word-for-word closeness is what the sentence declines to treat as the standard. The first two blanks name that success and the closeness it rejects.",
    "'Exactness', 'literalism' and 'precision' are all versions of the same rejected standard, and 'point', 'aim' or 'test' as a first blank leave the sentence short of the judgement it is making.")

add("fb14-23",
    "In a ____ household, the ____ of a possession is not its ____ but the number of times "
    "a year it is actually used.",
    ["thrifty, value, age", "wealthy, merit, price",
     "careful, worth, cost", "frugal, standing, novelty"], 0,
    "a possession used often is valued by use, and 'in a ___ household' names the constraint",
    "A household that has to make things last judges an object by how often it is used rather than how old it is. The first blank names the constraint, the second the measure, the third what it is not.",
    "'Price', 'cost' and 'novelty' are other measures of an object's worth, and 'wealthy' removes the constraint that makes the calculation necessary; 'careful' and 'frugal' are close to the key's first word but pair with 'cost' and 'fashion'.")

add("fb14-24",
    "The ____ of a speech is not the ____ of its sentences but the ____ of people who can "
    "repeat its argument the next day.",
    ["test, length, brevity", "measure, beauty, volume",
     "merit, rhetoric, delivery", "purpose, syntax, diction"], 0,
    "'the number of people' is already the sentence's own measure, so the rejected property is the other one offered",
    "A speech is judged by whether its argument survives a night in the audience's memory, not by how long it ran. The blanks run test, length, brevity.",
    "'Beauty', 'rhetoric', 'grammar' and 'diction' introduce standards the clause does not mention, and 'volume' and 'delivery' describe the performance rather than the property being tested.")

add("fb14-25",
    "In a ____ market, the ____ of a brand is not what it ____ but what it can charge "
    "without losing the customer.",
    ["saturated, worth, promises", "growing, value, spends",
     "competitive, strength, advertises", "crowded, reputation, boasts"], 0,
    "the test is the price held without losing custom, which makes the third blank about what a brand claims",
    "In a crowded market, a brand is worth what customers will pay to stay with it, not what its advertising says. The first blank names the crowding, the second the measure, the third the promise.",
    "'Spends', 'advertises' and 'boasts' name the firm's own activities rather than the brand's promise to the customer, and 'growing' removes the competition that makes pricing power meaningful.")

# --- Set 15: the topical register the later papers use -----------------------
# 2023-2026 put the three-blank sentence into a subject -- a diagnosis, remote
# work, a supplement, a philosopher's beehive -- and settle each blank from the
# clause around it. Same construction as sets 13-14, semicolon separator.
add("fb15-01",
    "In its early stages the condition is often ____ from ordinary ageing, since the "
    "older brain may naturally show ____ signs of impairment; only a second test can "
    "make the difference ____.",
    ["indistinguishable; reversible; manage", "distinguishable; similar; clear",
     "differentiated; visible; apparent", "distinct; permanent; established"], 1,
    "'often' and the 'only a second test' clause say the first reading is misleading",
    "The sentence admits the resemblance before withdrawing it: the signs look like ageing, so they are distinguishable only with difficulty, they resemble the ordinary ones, and a second test is what settles it. The triple runs distinguishable, similar, clear on the strength of that last clause.",
    "'Indistinguishable' would make a second test no help at all, 'reversible' is not a property of a sign, and 'irreversible' and 'permanent' claim a prognosis the sentence never gives.")

add("fb15-02",
    "Working from home removed the ____ of a commute but replaced it with a ____ that the "
    "office had never imposed: the working day had no ____.",
    ["tedium; burden; end", "relief; licence; cost", "comfort; demand; purpose",
     "freedom; rule; boundary"], 3,
    "the colon names what an office supplies and the home arrangement does not",
    "A day without an end is what the office gave and the house does not, so the third blank is the boundary; the commute is offered as a tedium and what replaced it as a rule. The triple reads tedium, rule, boundary.",
    "'Licence' and 'freedom' name the opposite of a constraint, 'cost' and 'purpose' are not what a missing end supplies, and 'comfort' is not what a commute is usually called.")

add("fb15-03",
    "The supplement is ____ when taken with a curry and ____ when swallowed dry: the body "
    "absorbs it readily with fat and ____ almost none of it otherwise.",
    ["potent; inert; absorbs", "inert; potent; retains", "abundant; scarce; needs",
     "harmful; harmless; rejects"], 0,
    "the colon puts one substance in two vehicles and reports opposite results",
    "The first two blanks must be a pair the colon then explains, so the fat-soluble form works and the dry form does not; the triple runs potent, inert, absorbs.",
    "'Inert; potent' puts the working form second, which the colon reverses, and 'rejects' or 'retains' contradict the 'almost none' the sentence states.")

add("fb15-04",
    "The philosopher kept bees because the hive was ____ in a way an argument is not: every "
    "worker ____ its own task and the whole ____ without anyone deciding anything.",
    ["orderly; knows; results", "chaotic; chooses; collapses", "simple; repeats; suffers",
     "governed; obeys; changes"], 0,
    "'in a way an argument is not' makes the hive the orderly case",
    "Each part doing its own work and the whole coming out right with no decision at the top is what the sentence sets against argument; the triple runs orderly, knows, results.",
    "'Chaotic' and 'collapses' deny the point the 'because' is making, and 'obeys' and 'repeats' describe obedience and repetition rather than the self-direction the clause stresses.")

add("fb15-05",
    "The company's growth was ____ rather than ____: it came from the customers it already "
    "had and involved no ____ of another firm.",
    ["organic; acquisitive; purchase", "rapid; steady and well documented; merger",
     "profitable; costly; review", "modest; ambitious; sale"], 0,
    "'rather than' names two kinds of growth and the colon rules one of them out",
    "Growth that comes from existing customers and buys nothing grows itself, and the kind it is set against is growth by takeover; the triple runs organic, acquisitive, purchase.",
    "'Steady' and 'rapid' describe pace rather than kind, and the 'sale' of another firm is the opposite of buying one.")

add("fb15-06",
    "The complaint was ____ rather than ____: it asked for the fee to be ____ and blamed no "
    "one in particular.",
    ["procedural; personal; refunded", "personal; procedural; raised",
     "bitter; mild; reviewed at leisure", "formal; informal; waived"], 0,
    "'rather than' sets the kind of complaint and the colon supplies a request without blame",
    "A grievance that seeks a remedy and assigns no fault is about the process rather than the person; the triple runs procedural, personal, refunded.",
    "'Personal' is what the second clause denies, and 'raised', 'reviewed' and 'waived' name other outcomes than the one asked for.")

add("fb15-07",
    "The evidence was ____ rather than ____: it came from a dozen interviews and was offered "
    "to ____ a pattern, nothing more.",
    ["anecdotal; statistical; illustrate", "statistical; anecdotal and carefully weighted; prove",
     "strong; weak; settle", "recent; dated; repeat"], 0,
    "'a dozen interviews' and 'nothing more' set the weight of the evidence",
    "A small set of interviews used to show a pattern and no further is the illustrative rather than the measured kind; the triple runs anecdotal, statistical, illustrate.",
    "'Prove' claims more than the last clause allows, and 'strong', 'weak', 'recent' and 'dated' give a verdict or a date rather than a kind of evidence.")

add("fb15-08",
    "The policy was ____ rather than ____: it changed how the tax was collected, left the "
    "rate ____ and was sold as a reform.",
    ["procedural; substantive; untouched", "substantive; procedural; doubled",
     "popular and widely welcomed; unpopular; reduced", "temporary; permanent; fixed"], 0,
    "'how the tax was collected' against 'the rate' is the distinction the sentence draws",
    "Altering the machinery while the burden stays where it was is a change of procedure rather than of substance; the triple runs procedural, substantive, untouched.",
    "'Doubled' and 'reduced' contradict the clause that leaves the rate alone, and 'popular' and 'temporary' answer questions the colon does not raise.")

add("fb15-09",
    "The two accounts are ____ in their conclusions and ____ in their reasoning, which is why "
    "one was read closely and the other ____.",
    ["identical; different; skimmed", "different; identical; quoted at length",
     "matching; parallel; praised", "divergent; sound; ignored"], 0,
    "reading one closely and skimming the other explains itself only if they agree",
    "A second account worth only a skim adds nothing but its working, so the conclusions match and the arguments do not; the triple runs identical, different, skimmed.",
    "'Quoted' and 'praised' are not what a redundant account receives, and two parallel arguments would make both worth reading.")

add("fb15-10",
    "The village water was ____ by the time the survey arrived: the wells had been ____ for a "
    "decade and the pipes were ____.",
    ["contaminated; neglected; cracked", "filtered; cleaned; new",
     "scarce; deepened; sealed", "abundant; inspected; sound"], 0,
    "the colon gives the history that produced the state reported first",
    "Ten years without maintenance leaves cracks and lets pollution in, so the water is bad, the wells neglected and the pipes broken; the triple runs contaminated, neglected, cracked.",
    "'Cleaned', 'new', 'sealed' and 'sound' all describe upkeep the decade denies, and 'deepened' would not spoil water on its own.")

add("fb15-11",
    "The report was ____ where the evidence was strong and ____ where it was thin, which is "
    "the ____ of what a reader expects.",
    ["cautious; bold; reverse", "bold; cautious; pattern",
     "confident; hesitant; habit", "tentative; assured; logic"], 0,
    "'the reverse of what a reader expects' fixes the order of the first two blanks",
    "The expected pattern is boldness on strong evidence and caution on thin, so a report doing the opposite is cautious where it could be sure and bold where it has nothing; the triple runs cautious, bold, reverse.",
    "'Bold; cautious' is the ordinary pattern the sentence says is reversed, and 'pattern', 'habit' and 'logic' name what is expected rather than its opposite.")

add("fb15-12",
    "The manuscript had been ____ in a damp cellar for years, so several pages were ____ and "
    "the ink had ____.",
    ["stored; illegible; faded", "catalogued; legible; darkened",
     "bound; intact; spread", "sold; missing; dried"], 0,
    "'damp' and 'for years' are the cause, and the two effects follow from it",
    "Damp over years fades ink and makes pages unreadable, with the storage the cause; the triple runs stored, illegible, faded.",
    "'Legible', 'intact' and 'spread' describe the opposite of what damp does, and 'sold' introduces a transaction the sentence never mentions.")

add("fb15-13",
    "The scheme had been ____ to so many committees that no single body felt ____ for it, and "
    "the file had ____ between them for a year.",
    ["referred; responsible; circulated", "assigned; consulted; stalled",
     "copied; answerable; vanished", "sent; accountable and answerable; grown"], 0,
    "'so many committees' and 'no single body' describe a diffusion of responsibility",
    "A matter that passes through many hands leaves each assuming another has it, so nobody is answerable and the paper keeps moving; the triple runs referred, responsible, circulated.",
    "'Consulted' and 'answerable' do not follow from the number of committees, and 'stalled' and 'vanished' describe the file stopping rather than passing round.")

add("fb15-14",
    "The lease was ____ in such haste that it ____ an entire class of repairs and left the "
    "tenant ____ for the roof.",
    ["drafted; excluded; liable", "signed; included; exempt",
     "revised; covered; responsible", "read; omitted; insured"], 0,
    "haste in drawing the document is the reason for the gap",
    "Rushed drafting leaves things out, and what it leaves out falls on the party who would otherwise have been covered; the triple runs drafted, excluded, liable.",
    "'Included' and 'covered' deny the gap, and 'exempt' and 'insured' relieve the tenant of exactly the burden the sentence imposes, while 'responsible' leaves the roof clause without the one-sided exposure the haste created.")

add("fb15-15",
    "The lecturer was ____ but ____: the hall was full, half of it had left by the interval, "
    "and the notes were ____ for years afterwards.",
    ["popular; tedious; circulated", "tedious; popular; discarded after the term",
     "celebrated; brief; praised", "obscure; gripping; copied"], 0,
    "'but' sets the full hall against the emptying one, and the notes clause adds a third fact",
    "A full hall shows draw, an emptying one shows boredom, and notes passed round for years show the material was worth having; the triple runs popular, tedious, circulated.",
    "'Discarded' notes contradict their survival, and 'brief' and 'gripping' would not empty a room.")

add("fb15-16",
    "The bridge had been ____ so badly that the council ____ it to a single lane and ____ "
    "heavy vehicles altogether.",
    ["maintained; restricted; banned", "restricted; maintained; allowed",
     "widened; closed; opened", "painted; reopened; welcomed"], 0,
    "bad upkeep is the cause, and the two measures follow in order of severity",
    "A structure kept in poor repair cannot carry full traffic, so the council narrows and then prohibits; the triple runs maintained, restricted, banned.",
    "'Allowed' and 'welcomed' reverse the direction of the measures, and 'closed' and 'reopened' describe a different pair of decisions.")

add("fb15-17",
    "The island was ____ for so long that its language ____ almost no loanwords and its "
    "stories had ____ in the telling.",
    ["isolated; absorbed; settled", "settled; borrowed; changed",
     "conquered; kept; spread", "crowded and heavily visited; lost; ended"], 0,
    "isolation explains both the vocabulary and the fixing of the stories",
    "A community cut off from others borrows little, and stories told in one place stop being reshaped by strangers; the triple runs isolated, absorbed, settled.",
    "'Borrowed' and 'spread' describe the opposite of isolation's effect, and 'kept' and 'lost' do not follow from conquest or crowding.")

add("fb15-18",
    "The medicine is ____ against the fever and ____ against the cause, which is why the "
    "patient ____ a week after each course.",
    ["effective; useless; relapses", "useless; effective; recovers",
     "potent; curative; improves", "feeble; decisive; returns"], 0,
    "improvement followed by relapse needs a treatment that works on the symptom only",
    "A drug that brings a fever down and lets the illness come back treats the sign rather than its source; the triple runs effective, useless, relapses.",
    "'Recovers' and 'improves' deny the relapse, and 'curative' would have prevented it.")

add("fb15-19",
    "The archive had been ____ so thoroughly that nobody could tell what had been ____, and "
    "the catalogue was ____ with entries for files no longer there.",
    ["weeded; removed; crowded", "catalogued; added; empty",
     "moved; damaged; tidy", "sealed; copied; bound"], 0,
    "thorough disposal leaves the catalogue describing things that are gone",
    "Disposal carried out completely leaves no record of what went, and the catalogue keeps its entries; the triple runs weeded, removed, crowded.",
    "'Empty' contradicts a catalogue still full of entries, and 'added', 'damaged' and 'copied' name other acts than disposal.")

add("fb15-20",
    "The rumour had been ____ so often that the paper printed it as ____, and the corrections "
    "were ____ inside.",
    ["repeated; fact; buried", "denied; rumour; printed",
     "discussed; gossip; kept", "published; opinion; left"], 0,
    "repetition is why the paper was confident, and the last clause says what became of the checks",
    "A claim repeated until it is treated as established is what gets printed as fact, and the correction is tucked away; the triple runs repeated, fact, buried.",
    "'Rumour' and 'gossip' are what the paper would not print as fact, and 'printed' and 'left' describe placement without the concealment the sentence implies.")

add("fb15-21",
    "The room was ____ but ____, so it photographed well and nobody wanted to ____ in it.",
    ["light; cramped; work", "cramped; light and airy; pay",
     "airy; spacious; sit", "dim; draughty; stay"], 0,
    "a camera records light and a body records space",
    "Brightness registers in a photograph and a lack of space is felt by whoever has to stay, so the room is light and too small to work in; the triple runs light, cramped, work.",
    "'Cramped' would not photograph well, and 'spacious' rooms leave nobody a reason to refuse.")

add("fb15-22",
    "The committee was ____ in its findings and ____ in its tone: it named the failures "
    "plainly, apologised for none of them and left the chair ____.",
    ["forthcoming; unsparing; exposed", "reticent; apologetic; protected",
     "cautious; gentle; shielded", "guarded; contrite; covered"], 0,
    "the colon gives candour in content and no softening in manner",
    "Naming failures plainly and apologising for none leaves the person responsible with nothing in front of them; the triple runs forthcoming, unsparing, exposed.",
    "'Apologetic', 'gentle' and 'contrite' are the softness the second clause denies, and 'protected' and 'shielded' are the opposite of what plain naming does.")

add("fb15-23",
    "The theory is ____ in its predictions and ____ in its assumptions, which is why it is "
    "used constantly and ____ by everyone who uses it.",
    ["precise; arbitrary; distrusted", "arbitrary; exact; trusted",
     "generous; sweeping; praised", "loose; elegant and carefully argued; ignored"], 0,
    "use and distrust have to be explained by different halves of the theory",
    "Accuracy where it can be tested earns the use, and assumptions that were merely chosen explain the distrust; the triple runs precise, arbitrary, distrusted.",
    "'Trusted' and 'praised' contradict the distrust, 'ignored' denies the constant use the sentence reports, and 'generous' and 'sweeping' name an assumption's breadth rather than the arbitrariness the clause is about.")

add("fb15-24",
    "The new recruits were ____ so rapidly that the manager could not ____ who was working on "
    "what, and two of them were ____ to the same task for a month.",
    ["hired; track; assigned", "trained; hire; sent",
     "paid; count; moved", "screened; recall; promoted"], 0,
    "'so rapidly that' makes the growth the reason oversight was lost",
    "Hiring faster than the office can follow leaves the manager without a record and puts two people on one job; the triple runs hired, track, assigned.",
    "'Promoted' and 'moved' describe later decisions rather than the duplication, and 'count' is about numbers rather than allocation.")

add("fb15-25",
    "The festival was ____ and its organisation ____, which is why it was well ____ and "
    "widely criticised.",
    ["popular; chaotic; attended", "chaotic; popular; reviewed",
     "lavish; meticulous; funded", "modest; efficient; publicised"], 0,
    "attendance and criticism attach to different aspects of the same event",
    "An event that draws a crowd and is complained of must have appeal and poor management; the triple runs popular, chaotic, attended.",
    "'Meticulous' and 'efficient' leave nothing to criticise, and 'reviewed' and 'funded' do not pair with criticism the way attendance pairs with draw.")

# --- Set 16: the same constructions, second pass -----------------------------
add("fb16-01",
    "The translation is ____ with the argument and ____ with the jokes, which is why it is "
    "set in philosophy seminars and ____ in the theatre.",
    ["faithful; careless; unstageable", "careless; faithful; popular",
     "scrupulous; boisterous; welcomed", "sloppy; witty; performed"], 0,
    "the two settings divide the two halves of the original",
    "Use in a seminar shows the argument came across and absence from the stage shows the humour did not; the triple runs faithful, careless, unstageable.",
    "'Popular' and 'welcomed' contradict the theatre's neglect, and a translator who was 'witty' towards the jokes would have made the play stageable.")

add("fb16-02",
    "The foundations had been ____ so poorly that the wing had to be ____ within five years, "
    "and the contractor was never ____.",
    ["laid; rebuilt; prosecuted", "rebuilt; laid; paid",
     "poured; extended; consulted", "inspected; sold; informed"], 0,
    "bad foundations force replacement, and the last clause says what did not follow",
    "A structure on failing foundations is taken down and made again, and no prosecution followed; the triple runs laid, rebuilt, prosecuted.",
    "'Extended' and 'sold' do not follow from a structural failure, and 'paid' and 'consulted' are not what a failure invites.")

add("fb16-03",
    "The two essays reach ____ conclusions by ____ routes, which is why they are ____ side by "
    "side in the same volume.",
    ["similar; different; printed", "different; similar; banned",
     "opposite; parallel; sold", "rival; separate; withdrawn"], 0,
    "printing two pieces together is worth doing when the journeys differ",
    "Two essays arriving at the same place by different roads are worth putting together, which is the printing; the triple runs similar, different, printed.",
    "'Banned' and 'withdrawn' contradict the volume, and two parallel routes would make the second essay redundant.")

add("fb16-04",
    "The witness was ____ about the times and ____ about the faces, which is why the statement "
    "was ____ in part.",
    ["precise; vague; believed", "vague; precise; rejected",
     "exact; reliable; recorded", "mistaken; alert; signed"], 0,
    "belief in part requires one half of the statement to have held up",
    "A statement accepted where it was firm and doubted where it was not means the times were exact and the faces were not; the triple runs precise, vague, believed.",
    "'Rejected' denies the partial belief, and 'reliable' about the faces would leave nothing to doubt.")

add("fb16-05",
    "The garden is ____ rather than ____: it is planted to look after itself, needs ____ from "
    "a gardener and is at its best in August.",
    ["wild; formal; nothing", "formal; wild; attention",
     "sparse; lush; water", "tidy; neglected; pruning"], 0,
    "self-sufficiency is the test the colon sets",
    "A garden that looks after itself has given up the formal arrangement and asks for no work; the triple runs wild, formal, nothing.",
    "'Attention' and 'pruning' are what a self-sufficient garden does without, and 'formal' and 'tidy' describe exactly the arrangement the sentence rules out.")

add("fb16-06",
    "The study took one ____ of one group, which is why it is ____ rather than ____ and cannot "
    "speak to how the group changed.",
    ["snapshot; cross-sectional; longitudinal", "sample; longitudinal; cross-sectional",
     "interview; qualitative; quantitative", "reading; controlled; observational"], 0,
    "one moment of one group is what makes the design the first term",
    "A single measurement cannot describe change, which makes it cross-sectional rather than the design that follows subjects over years; the triple runs snapshot, cross-sectional, longitudinal.",
    "'Longitudinal' would mean repeated measurement, which one snapshot rules out, and 'controlled' concerns comparison groups rather than time.")

add("fb16-07",
    "The town is ____ in summer and ____ in winter, which is why the hotels ____ in October.",
    ["crowded; deserted; close", "deserted; crowded; open",
     "thriving; brisk; expand", "sleepy; cheerful; advertise"], 0,
    "closing after the season follows from a peak and a trough",
    "A town full in summer and empty in winter gives hotels a season and no reason to stay open; the triple runs crowded, deserted, close.",
    "'Open' and 'expand' contradict the October closure, and 'brisk' describes a second busy season.")

add("fb16-08",
    "The scheme is ____ in principle and ____ in practice, which is why it is praised in "
    "seminars, ____ in offices and never adopted.",
    ["elegant; unwieldy; ignored", "unwieldy; workable; praised",
     "simple; supple; copied", "clumsy; graceful; welcomed"], 0,
    "praise in one setting and neglect in the other attach to different halves of the scheme",
    "Admired in the abstract and unusable at work means the design is neat and the handling is not; the triple runs elegant, unwieldy, ignored.",
    "'Praised' and 'welcomed' contradict the neglect, and a scheme that was 'workable' or 'supple' in practice would have been adopted.")

add("fb16-09",
    "The data were ____ and the analysis ____, so the paper was ____ at review and withdrawn a "
    "year later.",
    ["sound; flawed; accepted", "flawed; sound; rejected",
     "solid; impeccable; praised", "shaky; careful; returned"], 0,
    "acceptance followed by withdrawal means one half passed a check the other later failed",
    "The data held up to the reviewers and the reasoning did not survive a second look; the triple runs sound, flawed, accepted.",
    "'Rejected' and 'returned' name the wrong decision at review, and two sound halves would leave nothing to withdraw.")

add("fb16-10",
    "The speech was ____ but ____: it ran two hours, made a single point and was ____ in every "
    "newspaper the next morning.",
    ["long; thin; quoted", "thin; long; ignored", "brief; dense; praised", "polished; moving; reprinted"], 0,
    "'but' measures length against substance, and the last clause says what the papers did",
    "Two hours for one point is length without content, and a single quotable line is what the papers carried; the triple runs long, thin, quoted.",
    "'Ignored' contradicts the newspapers, and 'dense' or 'moving' supply a second merit instead of a contrast.")

add("fb16-11",
    "The road had been ____ so badly that the repairs were ____ within a year and the contract "
    "was ____.",
    ["surfaced; needed; cancelled", "needed; surfaced; renewed",
     "laid; completed; praised", "maintained; postponed; extended"], 0,
    "'so badly that' makes the quality of the work the reason for what followed",
    "Surfacing that fails quickly forces fresh repairs and ends the contract; the triple runs surfaced, needed, cancelled.",
    "'Completed' and 'renewed' say the work held, and 'praised' contradicts a failure.")

add("fb16-12",
    "The river had been ____ so much upstream that the fields below were ____ every spring and "
    "the farmers had ____ to another crop.",
    ["diverted; flooded; switched", "flooded; diverted; returned",
     "dredged; fertile; stuck", "straightened; dry; committed"], 0,
    "a changed channel explains the water arriving where it did not before",
    "Diversion puts water on land that used to be out of its reach, and repeated flooding drives a change of crop; the triple runs diverted, flooded, switched.",
    "'Dry' and 'fertile' describe outcomes a diversion would not produce, and 'returned' and 'stuck' do not follow from flooding.")

add("fb16-13",
    "The evidence had been ____ so carelessly that the jury could not ____ it, and the "
    "conviction was ____ on appeal.",
    ["handled; credit; quashed", "credited; handled; upheld",
     "presented; follow; recorded", "sealed; open; delayed"], 0,
    "careless handling destroys the value of evidence, and the last clause is the legal consequence",
    "Mishandled exhibits lose their standing, so the jury cannot rely on them and the verdict falls; the triple runs handled, credit, quashed.",
    "'Upheld' and 'recorded' contradict the effect of mishandling, and 'delayed' names a postponement rather than a reversal.")

add("fb16-14",
    "The city had been ____ so fast that the drains could no longer ____ the flow, and the "
    "streets were ____ after every storm.",
    ["built up; carry; flooded", "carried; built; drained",
     "rebuilt; block; cleaned", "drained; hold; dry"], 0,
    "rapid construction is the cause of the drainage failing",
    "More roofs and roads send more water into pipes laid for a smaller town, so the streets fill; the triple runs built up, carry, flooded.",
    "'Cleaned' and 'dry' describe an outcome the failure denies, and 'block' names what a broken drain does rather than what the city did.")

add("fb16-15",
    "The clause had been ____ so narrowly that the courts ____ it three times and the "
    "draftsman was ____ to try again.",
    ["drafted; overturned; asked", "overturned; drafted; forbidden",
     "phrased; upheld; paid", "published; ignored; invited"], 0,
    "narrow drafting is the reason for repeated reversal, and the third fact follows from it",
    "A provision drawn too tightly fails the cases it was meant to cover, so it is struck down and the drafter sent back; the triple runs drafted, overturned, asked.",
    "'Upheld' would mean the clause survived, 'forbidden' would end the matter, and 'paid' is not a consequence of reversal.")

add("fb16-16",
    "The staff had been ____ so bluntly that several of them ____ within a month and the rest "
    "began to ____ their own positions.",
    ["informed; resigned; question", "resigned; informed; secure",
     "consulted; stayed; hold", "flattered; complained; fill"], 0,
    "the manner of the announcement is the cause of both what followed",
    "News given without care drives people out and makes the survivors doubt their footing; the triple runs informed, resigned, question.",
    "'Secure' and 'hold' contradict the unease, and 'complained' is weaker than the resignations the sentence reports.")

add("fb16-17",
    "The firm had been ____ so heavily that the auditors could not ____ the accounts and the "
    "shares were ____ within a fortnight.",
    ["leveraged; certify; suspended", "certified; leveraged; issued",
     "audited; borrow; sold", "fined; publish; split"], 0,
    "heavy borrowing is what stops an auditor signing off, and the market reacts next",
    "A balance sheet carrying too much debt leaves the auditor unable to vouch for it, and trading stops; the triple runs leveraged, certify, suspended.",
    "'Issued' and 'split' describe other corporate actions, and 'publish' is a step after certification rather than a substitute for it.")

add("fb16-18",
    "The terms had been ____ in such haste that the agreement ____ a class of claims and the "
    "dispute was ____ to the courts.",
    ["drafted; excluded; left", "excluded; drafted; referred",
     "signed; covered; brought", "revised; included; settled"], 0,
    "haste in drafting is the reason for the gap, and the gap explains where the dispute went",
    "Rushed terms leave a category of claims outside the agreement, so the matter falls to litigation; the triple runs drafted, excluded, left.",
    "'Covered' and 'included' deny the gap, and 'brought' and 'settled' describe the parties' choice rather than the effect of the omission.")

add("fb16-19",
    "The recipe had been ____ so many times that nobody could say which version was ____, and "
    "two households still ____ about it.",
    ["copied; original; argue", "original; copied; agree",
     "translated; authentic; write", "altered; accurate; joke"], 0,
    "copying destroys the distinction between an original and its descendants",
    "After many copyings the first text cannot be identified, which is what leaves room for a dispute; the triple runs copied, original, argue.",
    "'Agree' contradicts the ongoing argument, and 'authentic' and 'accurate' still leave the question of priority unanswered.")

add("fb16-20",
    "The dam had been ____ so long that silt had ____ a third of the reservoir and the "
    "irrigation department was ____ water.",
    ["neglected; filled; rationing", "filled; neglected; praised",
     "repaired; reduced; paid", "measured; dredged; thanked"], 0,
    "neglect is the cause, silting the effect, and the third clause the consequence",
    "A dam left alone lets sediment build up behind it, which takes storage away and forces rationing; the triple runs neglected, filled, rationing.",
    "'Reduced' does not follow from silting as the sentence describes it, and 'praised' and 'thanked' are the opposite of the response a shortage produces.")

add("fb16-21",
    "The rules had been ____ so loosely that nobody could say what was ____, and two "
    "departments had ____ opposite answers to the same question.",
    ["written; permitted; given", "permitted; written; received",
     "enforced; expected; avoided", "translated; meant; requested"], 0,
    "loose drafting is the cause of the uncertainty, and the third clause shows it in action",
    "Imprecise rules leave the boundary unclear, which is how two offices answer one question differently; the triple runs written, permitted, given.",
    "'Expected' is a different question from what is allowed, 'avoided' and 'requested' do not describe disagreement, and 'received' leaves the departments passive.")

add("fb16-22",
    "The scheme was ____ enough to be funded and ____ enough to fall apart under examination, "
    "which is why it ____ for a year and then vanished.",
    ["plausible; vague; survived", "vague; plausible; collapsed",
     "credible; rigorous; prospered", "modest; concrete; waited"], 0,
    "survival then collapse needs the qualities that make each stage possible",
    "It had to look credible to win money and be loose enough to fail once looked at closely; the triple runs plausible, vague, survived.",
    "'Collapsed' puts the failure first, which the time order forbids, and a 'rigorous' proposal would not have come apart.")

add("fb16-23",
    "The reviewer was ____ about the book and ____ about its author, which is why the publisher "
    "____ the criticism and passed it to the editor.",
    ["harsh; generous; accepted", "generous; harsh; rejected",
     "scathing; scathing; suppressed", "lavish; rapturous; forwarded"], 0,
    "the publisher's calm response shows one half of the notice was softened",
    "Criticism a publisher can take quietly spares the person while attacking the work; the triple runs harsh, generous, accepted.",
    "'Rejected' and 'suppressed' describe a different response, and 'rapturous' praise would not read as criticism at all.")

add("fb16-24",
    "The design is ____ rather than ____: every feature has a job, nothing is there to be "
    "looked at, and the parts can be ____ without special tools.",
    ["functional; decorative; replaced", "decorative; functional; displayed",
     "modern; traditional; sold", "cheap; luxurious; hidden"], 0,
    "work against ornament, and the last clause adds serviceability",
    "A design in which each part works and none is ornamental, and which can be repaired in the field, is functional rather than decorative; the triple runs functional, decorative, replaced.",
    "'Displayed' and 'hidden' do not follow from the absence of ornament, and 'cheap' and 'luxurious' name a price rather than a purpose.")

add("fb16-25",
    "The apology was ____ rather than ____: it named the harm, stopped short of naming who "
    "caused it and offered ____ compensation.",
    ["partial; full; no", "full; partial; generous",
     "early; late; some", "written; spoken; verbal"], 0,
    "the missing parts are what the colon lists",
    "An apology that names the injury, declines to name the author and pays nothing covers part of what an apology should; the triple runs partial, full, no.",
    "'Generous' and 'some' contradict the incompleteness, and 'early', 'late', 'written' and 'spoken' describe timing and medium rather than what was left out.")

# --- Set 23: three blanks, the paper's own construction, one pass more -------
# The three-blank item is a sentence with three words removed that each have to
# satisfy a different clause. The papers settle the third blank with a fact the
# first two have set up, which is what makes two right words insufficient.
add("fb23-01",
    "The treaty was ____ in its promises, ____ in its enforcement and ____ in its drafting, "
    "which is why it is still cited and no longer applied.",
    ["generous; weak; precise", "weak; generous; vague", "vague; precise; generous",
     "modest; firm; hasty"], 0,
    "a document can be cited for what it says and ignored for what it does, which the three blanks must divide between them",
    "Promises that read well, no machinery behind them and careful wording is a treaty lawyers can quote and nobody can use; the triple runs generous, weak, precise.",
    "'Vague' drafting would leave nothing quotable, 'firm' enforcement leaves no reason for its falling out of use, and 'hasty' contradicts the precision the citation depends on.")

add("fb23-02",
    "The animal is ____ in the north and ____ in the south, and the two populations are now "
    "____ enough to be counted as separate.",
    ["scarce; abundant; distinct", "abundant; scarce; identical", "common; common; threatened",
     "absent; present; merged"], 0,
    "being counted as separate requires both a difference in numbers and a difference in kind",
    "A species that thins in one region and thickens in another, with the two groups no longer interbreeding, is scarce, abundant and distinct; the third blank is the consequence the first two make possible.",
    "'Identical' populations could not be counted as separate, and 'absent; present' would make the southern group a different species rather than a separate population.")

add("fb23-03",
    "The lecture was ____ enough for a first-year audience and ____ enough for a specialist "
    "one, and the fact that it was ____ in both is why it is still shown to students.",
    ["clear; substantial; adequate", "simple; shallow; tolerable",
     "technical; vague; excellent", "elementary; trivial; praised"], 0,
    "two audiences with different needs, and a third blank judging the fit to both",
    "Clarity for beginners and substance for specialists, with each audience served, is a talk worth reusing; the triple runs clear, substantial, adequate.",
    "'Shallow' and 'trivial' fail the specialist audience, and 'technical' fails the first-year one, so neither could be adequate for both.")

add("fb23-04",
    "The measure was ____ to the ministry and ____ to the districts, and the cost fell on the "
    "____ of the two.",
    ["attractive; unattractive; poorer", "unattractive; attractive; richer",
     "familiar; novel; larger", "urgent; optional; smaller"], 0,
    "the split between who wants a measure and who pays for it is the sentence's whole subject",
    "A scheme that benefits the centre, costs the periphery and lands on the poorer of the two is one the rich can propose and the poor must fund; the triple runs attractive, unattractive, poorer.",
    "'Richer' would put the cost where it can be borne, which removes the complaint, and 'urgent' with 'optional' does not describe a division of benefit and burden.")

add("fb23-05",
    "The witness was ____ about the afternoon and ____ about the evening, and the court found "
    "the second account ____ enough to act on.",
    ["precise; vague; solid", "wordy; intense; faint",
     "silent; muddled; confused", "confident; silent; doubtful"], 0,
    "the third blank judges one of the two accounts, so the first two must locate the good one",
    "A firm account of one period and a hazy account of the other, with the firm one acted upon, is precise, vague and solid in the order the sentence gives them.",
    "'Silent' would leave nothing for the court to act on, and 'confident; silent; doubtful' puts the doubt in the wrong place.")

add("fb23-06",
    "The archive is ____ to researchers and ____ to the public, and the ____ between them is "
    "the subject of the report.",
    ["open; closed; asymmetry", "closed; open; symmetry",
     "useful; useless; resemblance", "large; small; difference"], 0,
    "one door open and one shut is itself the finding, which is what the third blank names",
    "Access granted to one audience and refused to another, with that difference made the object of study, is open, closed and asymmetric; the triple runs open, closed, asymmetry.",
    "'Symmetry' contradicts one door being open and the other shut, and 'resemblance' does not name a difference at all.")

add("fb23-07",
    "The medicine is ____ against the symptom and ____ against the cause, and the ____ is a "
    "patient who improves and relapses.",
    ["effective; useless; result", "useless; effective; exception",
     "potent; potent; precaution", "mild; severe; complication"], 0,
    "improvement followed by relapse is an outcome, not an exception",
    "A drug that works on what is felt and not on what produces it yields a recovery that does not hold; the triple runs effective, useless, result.",
    "'Exception' would make the relapse rare, which a treatment that never touches the cause would not, and two 'potent' words leave nothing to explain.")

add("fb23-08",
    "The two accounts agree about the ____, differ about the ____ and contradict each other "
    "about the ____, which is why both were accepted.",
    ["sequence; causes; lessons", "order; origins; verdicts",
     "lessons; sequence; causes", "verdicts; date; origins"], 0,
    "contradiction about conclusions is compatible with agreement about facts",
    "Histories that agree on what happened, differ on why and disagree about what follows can both stand; the triple runs sequence, causes, lessons.",
    "'Causes; sequence; lessons' would put the contradiction before the disagreement, and three 'dates' gives no difference at all.")

add("fb23-09",
    "The scheme was ____ when it was announced, ____ while it was funded and ____ by the time "
    "it was evaluated.",
    ["bold; cautious; invisible", "cautious; bold; audible",
     "visible; invisible; bold", "cheap; costly; free"], 0,
    "three stages and a traceable change across them, which the third blank must complete",
    "Announcements are bold, funding makes a scheme careful and evaluation finds it has left no mark; the triple runs bold, cautious, invisible.",
    "'Cautious; bold; invisible' reverses the first two stages, and a scheme cheap at the start and at the end would not need the middle blank.")

add("fb23-10",
    "The teacher was ____ with the able pupils and ____ with the others, and the gap between "
    "them was ____ by the end of the year.",
    ["patient; impatient; wider", "impatient; patient; narrower",
     "kind; kind; constant", "strict; lenient; milder"], 0,
    "a gap that changes over a year is the consequence of how the two groups were treated",
    "Attention going to one group and not the other widens a difference that was already there; the triple runs patient, impatient, wider.",
    "'Narrower' follows from the opposite treatment, which the first two blanks would then have to reverse; 'unchanged' removes the effect the sentence is describing.")

add("fb23-11",
    "The novel is ____ about its own cleverness, ____ about its characters and ____ in its "
    "last hundred pages, and the reviews were divided on which of the three mattered.",
    ["coy; careless; hurried", "earnest; diligent; steady",
     "wry; meticulous; brisk", "arch; indifferent; patient"], 0,
    "a divided reception follows from several distinct faults rather than one",
    "A book that plays with the reader, neglects its people and rushes its ending gives reviewers three grounds to disagree about; the triple runs coy, careless, hurried.",
    "'Earnest' and 'careful' would leave nothing for the reviews to divide over, and 'careful' in the second slot contradicts the fault the sentence is listing.")

add("fb23-12",
    "The evidence was ____ and the reasoning ____, and the conclusion, though ____, has "
    "survived every attempt to overturn it.",
    ["thin; sound; hasty", "weak; rigorous; overdue", "ample; sloppy; sketchy", "scanty; careful; reckless"], 0,
    "a conclusion that survives is one whose support was better than its speed suggests",
    "Little evidence handled well can produce a durable conclusion reached faster than the material warranted; the triple runs thin, sound, hasty.",
    "'Sound' evidence with thin reasoning would not survive scrutiny, and 'ample' with 'careful' leaves nothing for 'though' to concede.")

add("fb23-13",
    "The city is ____ to walk and ____ to drive, and the ____ has been the argument at every "
    "election since.",
    ["easy; hard; tension", "tough; simple; consensus", "kind; cruel; agreement", "flat; steep; dispute"], 0,
    "a standing election argument needs something the city cannot be good at twice",
    "A place pleasant on foot and hostile in a car poses a choice every candidate has to take a side on; the triple runs easy, hard, tension.",
    "'Agreement' would end the argument, and 'hard; hard' gives no choice to divide anyone over.")

add("fb23-14",
    "The translator was ____ with the argument and ____ with the idiom, and the version that "
    "reached the reader was ____ in both.",
    ["faithful; ruthless; strong", "ruthless; faithful; weak",
     "literal; loose; identical", "careless; careless; careful"], 0,
    "a good result in both places follows from two different kinds of care",
    "Fidelity to argument and severity towards idiom, with the result strong in both, is a translator who knew which to serve; the triple runs faithful, ruthless, strong.",
    "'Literal; loose; identical' contradicts itself, and 'careless' twice cannot produce a version strong in both.")

add("fb23-15",
    "The policy was ____ at the centre and ____ at the edges, and the ____ between the two is "
    "what the report was commissioned to explain.",
    ["clear; muddled; gap", "muddled; clear; void",
     "popular; popular; agreement", "cheap; costly; similarity"], 0,
    "a difference worth explaining is the third blank's job",
    "A rule understood by those who wrote it and misunderstood by those who apply it leaves a gap that needs explaining; the triple runs clear, muddled, gap.",
    "'Agreement' would leave nothing to explain, and 'similarity' names the absence of a gap.")

add("fb23-16",
    "The drug is ____ in trials and ____ in practice, and the ____ is what the regulator now "
    "has to account for.",
    ["effective; disappointing; discrepancy", "disappointing; effective; agreement",
     "safe; unsafe; hazard", "cheap; expensive; saving"], 0,
    "a regulator accounting for something has found a difference it did not expect",
    "Results in a controlled trial and results in the world seldom match, and the mismatch is what has to be explained; the triple runs effective, disappointing, discrepancy.",
    "'Similarity' is the absence of the problem, and 'cheap; expensive; economy' is about price rather than effect.")

add("fb23-17",
    "The memoir is ____ where the events are large and ____ where they are small, and the ____ "
    "is the wrong way round for a reader who wants the opposite.",
    ["vivid; vague; distribution", "vague; vivid; omission",
     "honest; honest; distortion", "brief; lengthy; selection"], 0,
    "a distribution that runs against expectation is what the third blank names",
    "Attention given to small occasions and withheld from large ones is the wrong way round, and that shape is a distribution; the triple runs vivid, vague, distribution.",
    "'Distortion' names a change in the facts rather than in where the attention falls, and 'vague; vivid' is the arrangement a reader would want.")

add("fb23-18",
    "The witness was ____ and the record ____, and the ____ was never resolved before the "
    "hearing closed.",
    ["confident; incomplete; conflict", "assured; patchy; deadlock", "hesitant; thorough; agreement", "silent; talkative; accord"], 0,
    "something left unresolved at the close of a hearing is a conflict, not an agreement",
    "A sure witness against a partial record leaves a contradiction outstanding; the triple runs confident, incomplete, conflict.",
    "'Agreement' would have been resolved by definition, and 'silent; talkative' describes willingness rather than the state of the evidence.")

add("fb23-19",
    "The scheme was ____ to the districts that ran it and ____ to the ministry that paid for "
    "it, and the ____ of the two is why it survived.",
    ["cheap; expensive; balance", "expensive; cheap; imbalance",
     "popular; unpopular; absence", "simple; complex; stalemate"], 0,
    "a scheme surviving is a settlement between two parties, which the third blank must name",
    "Costs borne by the centre and delivered by the periphery is a bargain that holds while the balance is acceptable to both; the triple runs cheap, expensive, balance.",
    "'Absence' of a relationship would not explain survival, and 'simple; complex' describes design rather than the bargain.")

add("fb23-20",
    "The data are ____ and the method ____, and the ____ is a result that neither would have "
    "produced alone.",
    ["noisy; sharp; product", "sharp; noisy; by-product",
     "sparse; absent; failure", "clean; routine; accident"], 0,
    "something neither part could produce alone is what the third blank has to name",
    "Untidy measurements and a precise method together yield something better than either; the triple runs noisy, sharp, product.",
    "'Failure' contradicts a result the sentence presents as an achievement, and 'sparse; absent' leaves no method to work with the data.")

add("fb23-21",
    "The building is ____ to look at, ____ to be in and ____ to maintain, and the council has "
    "now discovered all three.",
    ["striking; oppressive; expensive", "oppressive; striking; cheap",
     "plain; comfortable; economical", "modern; airless; costly"], 0,
    "a building's three separate costs, discovered in the order the sentence gives them",
    "Good photographs, a heavy interior and a large bill is a catalogue of three disappointments; the triple runs striking, oppressive, expensive.",
    "'Plain; comfortable; cheap' gives a building with nothing to discover, and the reversed pair makes the interior the photogenic part.")

add("fb23-22",
    "The speech was ____ at the start, ____ in the middle and ____ by the end, and the audience "
    "could not tell which of the three was the real man.",
    ["guarded; expansive; silent", "expansive; guarded; abrupt",
     "warm; warm; warm", "brief; long; brisk"], 0,
    "three different manners leave the audience unable to fix one, which the third blank must complete",
    "A speaker who begins carefully, opens up and then withdraws entirely leaves no single impression behind; the triple runs guarded, expansive, silent.",
    "'Warm' three times would give a single impression, and 'brief; long; brief' describes length rather than manner.")

add("fb23-23",
    "The disease is ____ in its early stage, ____ in its late stage and ____ in between, which "
    "is why it is found by accident.",
    ["silent; obvious; infectious", "obvious; silent; dormant",
     "mild; severe; harmless", "fatal; mild; latent"], 0,
    "being found by accident follows from the stages being unlike each other in a particular way",
    "An illness that shows nothing, then passes between people, then announces itself is one that no screening catches early; the triple runs silent, obvious, infectious.",
    "'Harmless' would give no reason for concern at the middle stage, and 'fatal; mild' puts the severity before the mildness.")

add("fb23-24",
    "The translation is ____ in its notes and ____ in its text, and the ____ has kept it in "
    "print for a century.",
    ["generous; sparing; combination", "sparing; generous; arrangement",
     "absent; present; gap", "long; short; balance"], 0,
    "keeping a book in print for a century is the effect of how two parts work together",
    "Heavy annotation and light revision of the prose is a division of labour that has lasted; the triple runs generous, sparing, combination.",
    "'Absence' of notes would leave nothing to explain the book's survival, and the reversed pair gives the generosity to the text.")

add("fb23-25",
    "The policy was ____ when written, ____ when debated and ____ when implemented, and each "
    "stage left less of it than the one before.",
    ["ambitious; narrowed; unrecognisable", "narrowed; ambitious; unaltered",
     "vague; vague; vague", "cheap; costly; free"], 0,
    "each stage leaving less is a sequence, which the third blank has to complete",
    "A proposal that begins large, is trimmed in argument and arrives unrecognisable traces that loss across three stages; the triple runs ambitious, narrowed, unrecognisable.",
    "'Vague' three times gives no reduction, and 'cheap; costly; free' describes money rather than scope.")

SETS = [
    {'id': 'fill-blank-13', 'title': 'Three Blanks 13',
     'subtitle': 'One who is \u2026 while one who is \u2026',
     'note': 'Twenty-five three-blank items built on the construction the exam reuses most: a contrast between two characters in the first two blanks and a consequence in the third. Comma-separated, which is how the papers printed these up to 2021; the format the papers use now is in sets 15 and 16.',
     'durationMin': 22,
     'ids': ['fb13-%02d' % i for i in range(1, 26)]},
    {'id': 'fill-blank-14', 'title': 'Three Blanks 14',
     'subtitle': 'The \u2026 of X, in times of Y, is what causes Z',
     'note': 'Twenty-five more on the paper\u2019s abstract construction, where the first blank names a property, the second the pressure acting on it and the third what follows. Getting two of the three words right is the usual way to lose the item.',
     'durationMin': 22,
     'ids': ['fb14-%02d' % i for i in range(1, 26)]},
    {'id': 'fill-blank-15', 'title': 'Three Blanks 15',
     'subtitle': 'The same construction, in the papers\u2019 later register',
     'note': 'Twenty-five three-blank items in the format the exam has used since 2022, semicolon-separated, one word per blank in blank order. Where sets 13 and 14 work in maxims, these take the subject matter of the recent papers \u2014 a diagnosis, remote work, a supplement absorbed with fat, a philosopher\u2019s beehive \u2014 and settle each blank from the clause around it.',
     'durationMin': 22,
     'ids': ['fb15-%02d' % i for i in range(1, 26)]},
    {'id': 'fill-blank-16', 'title': 'Three Blanks 16',
     'subtitle': 'Three terms, three relations',
     'note': 'Twenty-five more, where the third blank carries a fact the first two set up: what the contract did not lead to, what the market did next, what the survivors began to ask. Two words right is not enough, which is the standard the papers hold.',
     'durationMin': 22,
     'ids': ['fb16-%02d' % i for i in range(1, 26)]},

    {'id': 'fill-blank-23', 'title': 'Three Blanks 23',
     'subtitle': 'Three clauses, three obligations',
     'note': 'Twenty-five three-blank items in the semicolon format the papers have used since 2022. Each blank is settled by a different clause, and the third usually depends on the first two being right, so a candidate who settles two words has not yet reached the answer.',
     'durationMin': 22,
     'ids': ['fb23-%02d' % i for i in range(1, 26)]},
]

# Deal the keys round A-D once every set is written.
model.balance(ITEMS)
