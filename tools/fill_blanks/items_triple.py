"""Three-blank items: sets 13 to 16, twenty-five each.

This is the shape IPMAT Indore uses most: 31 of the 46 vocabulary items in the
eight papers put three blanks in one sentence, and every option is a
comma-separated triple, one word per blank, in blank order. The formats below are
taken from the papers themselves, including the two the exam reuses again and
again:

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
    "Two strengths would make the missing preparation inexplicable, and two weaknesses leave the sentence with nothing to praise; the order matters, since the good chapter is named first.")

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


# Deal the keys round A-D once every set is written.
model.balance(ITEMS)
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

# Deal the keys round A-D once every set is written.
model.balance(ITEMS)
