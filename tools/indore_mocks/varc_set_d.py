"""Verbal set D, for a fourth Indore-pattern mock.

The first three sets were written on state capacity, on libraries and expert
prediction, and on measurement, translation and mapping. This one stays away from
all three: its two reading passages are on **repair and maintenance** and on
**standardisation**, the conversation is a design review arguing about a
measurement, and the word blocks are built from a different lexical field, so no
stem, passage or transcript can overlap the other three sets.

Every item here was written against the shape recorded in
`docs/indore-mock-standard.md` and `EXAM_PATTERN_INDORE.md`:

    reading comprehension   12   two passages of six
    sentence completion      7   six multi-blank + one single-blank filler
    phrasal verbs            3
    idioms                   3
    conversation analysis    6   six questions on one transcript
    error correction         5   (a)-(d) + (e) No error
    para jumbles             5   typed as a five-digit string
    paragraph completion     4
                            ---
                            45

The pairs the other sets use -- a key whose distractor reverses it, an option
that is a near-miss idiom, a jumble whose first sentence is not the topic
sentence -- are used deliberately here as well, because those are the devices the
real paper uses, not because they are convenient.
"""

# ==========================================================================
# reading passage 1: repair and maintenance
# ==========================================================================
PASSAGE_7 = (
    "Engineering curricula are organised around design, and design is judged by "
    "what a thing does when it is new. Almost nothing is organised around what "
    "happens to a thing after it is installed, which is where it spends the whole "
    "of its working life. The consequences of this asymmetry are not abstract. A "
    "pump specified for a decade of service is maintained by whoever is on shift "
    "at the time, with whatever part is nearest, and the record of what was done "
    "is kept, if at all, in a form nobody reads.\n\n"
    "The interesting thing about maintenance is that it is the only engineering "
    "activity that reliably produces knowledge. A designer works from assumptions "
    "about load, duty and environment. A fitter works from what the machine "
    "actually did last Tuesday. The fitter is therefore in possession of evidence "
    "the designer never had, and the evidence is discarded as a matter of routine, "
    "not by malice but because no one is paid to collect it. When the same fault "
    "appears in the same model of pump in four different plants, nobody finds out, "
    "because the four records are in four handwriting styles in four drawers.\n\n"
    "There is a version of this argument that treats it as a problem of software, "
    "and software does make it easier to notice, because a fault can be counted. "
    "But the counting is not the point. The point is that a system which grades "
    "design and ignores upkeep will produce engineers who believe that the "
    "interesting part of a machine is the part that was drawn, and that the rest is "
    "somebody else's afternoon. That belief is not corrected by better software; it "
    "is corrected by examining students on what failed and why.\n\n"
    "The objection is that maintenance is local, unglamorous and impossible to "
    "examine fairly, since every site is different. This is true and irrelevant. "
    "Medicine is local and unglamorous and examines its students on cases, which is "
    "exactly the method being proposed: not a general theory of failure, but a "
    "habit of asking what this particular failure was evidence of. The habit is "
    "what is missing, and a habit is exactly what an examination rewards or "
    "punishes."
)

PASSAGE_8 = (
    "A standard is a bargain about how much difference to tolerate, and the "
    "bargain is always struck in somebody's favour. The width of a railway gauge "
    "is not a natural constant; it is the width that happened to be in use on the "
    "lines a particular parliament was buying, generalised afterwards into a rule "
    "and defended as though it had been derived. Once enough track exists at one "
    "width, the cost of moving to another is borne by everyone who already "
    "invested, which means the standard's advantage has very little to do with "
    "which width is better and a great deal to do with which width arrived first.\n\n"
    "This matters because the usual defence of standardisation is efficiency, and "
    "efficiency is the wrong word for what is happening. A standard reduces the "
    "cost of compatibility between parties who have already agreed to be "
    "compatible. It does nothing for the party who would have been better served "
    "by a different arrangement and now cannot afford to change. The benefit is "
    "real and it is unevenly distributed, and honest writing about standards says "
    "both things rather than describing the first as though it were the whole "
    "story.\n\n"
    "None of which argues against standards. The alternative to a settled "
    "convention is not freedom but a period in which every pair of parties must "
    "negotiate separately, which is more expensive for everyone and impossible for "
    "the smallest. The argument is about honesty, not about whether to have "
    "conventions. A standard presented as a neutral technical optimum will be "
    "defended long after it has stopped being optimal, because the people defending "
    "it believe they are defending a fact. A standard presented as a bargain can be "
    "reopened when the balance of costs changes, and the conversation about "
    "reopening it can at least be conducted on its merits.\n\n"
    "The practical form of this is unglamorous: record who argued for what, and on "
    "what estimate of cost, when the standard was set. Almost nobody does. The "
    "minutes are the only place where a settled convention still remembers that it "
    "was once a decision."
)

RC_SET_D = [
    {"passage": PASSAGE_7, "topic": "Reading Comprehension",
     "prompt": "The author's main complaint about engineering curricula is that they",
     "options": ["teach design badly.",
                 "attend to how a thing performs when new and not to what follows.",
                 "ignore the mathematics of load and duty.",
                 "employ too few practising fitters as teachers."],
     "answer": 1,
     "explanation": ("The passage's own statement is that curricula are 'organised around design, "
                     "and design is judged by what a thing does when it is new', while 'almost "
                     "nothing is organised around what happens to a thing after it is installed'. "
                     "That is option B. A misreads the complaint as quality of teaching rather "
                     "than subject; C is the reverse, since load and duty are named as what "
                     "designers do assume; D is never proposed — fitters are cited as a source of "
                     "evidence, not as teachers."),
     "shortcut": "The first paragraph's contrast is between 'when it is new' and 'after it is installed'.",
     "trap": "A feels like the safe reading of a complaint about a curriculum, but the author is not saying design is taught poorly."},
    {"passage": PASSAGE_7, "topic": "Reading Comprehension",
     "prompt": "The claim that maintenance 'reliably produces knowledge' rests on the point that",
     "options": ["fitters are better educated than designers.",
                 "machines fail more often than designers expect.",
                 "the fitter observes the machine's actual behaviour, which the designer could only assume.",
                 "records of maintenance are more reliable than design specifications."],
     "answer": 2,
     "explanation": ("The passage sets assumptions against observation: 'A designer works from "
                     "assumptions about load, duty and environment. A fitter works from what the "
                     "machine actually did last Tuesday.' The knowledge comes from that "
                     "observation, which is option C. A is a comparison of people the passage "
                     "never makes; B is not claimed — the argument does not turn on failure "
                     "rates; D is contradicted, since the records are exactly what is discarded."),
     "shortcut": "Assumption versus observation: the knowledge is in the observation.",
     "trap": "B follows from the word 'fault', but the argument would hold even if failures were rare."},
    {"passage": PASSAGE_7, "topic": "Reading Comprehension",
     "prompt": "The four plants with the same pump fault are mentioned to show that",
     "options": ["manufacturing quality has declined.",
                 "the same evidence exists in several places but is never brought together.",
                 "plants should share a single maintenance contractor.",
                 "faults spread between sites of the same design."],
     "answer": 1,
     "explanation": ("The passage says 'nobody finds out, because the four records are in four "
                     "handwriting styles in four drawers'. The evidence exists four times over "
                     "and is never combined, which is option B. A and D misunderstand the point "
                     "entirely — the passage is about records, not about manufacturing or "
                     "contagion. C proposes a solution the author does not offer."),
     "shortcut": "Four records in four drawers is an argument about aggregation, not about the fault.",
     "trap": "C is the practical-sounding fix, but the author's point is that nobody is paid to collect, not that contractors should be fewer."},
    {"passage": PASSAGE_7, "topic": "Reading Comprehension",
     "prompt": "The author's attitude to treating the problem as one of software is that",
     "options": ["software is the only part of the problem that can be solved.",
                 "software helps but mistakes the counting for the correction.",
                 "software makes maintenance harder to record.",
                 "software has already solved the problem where it has been tried."],
     "answer": 1,
     "explanation": ("The passage concedes that 'software does make it easier to notice, because a "
                     "fault can be counted', then says 'But the counting is not the point.' The "
                     "belief in question is 'not corrected by better software; it is corrected by "
                     "examining students'. That is option B. A overstates the concession; C is a "
                     "reversal; D is not claimed anywhere."),
     "shortcut": "After a concession, read the sentence beginning 'But' — that is the author's position.",
     "trap": "A seizes on the concession and misses that it is a concession."},
    {"passage": PASSAGE_7, "topic": "Reading Comprehension",
     "prompt": "The comparison with medicine is used to answer the objection that",
     "options": ["maintenance is too technical to teach.",
                 "engineers are not examined on practical subjects.",
                 "maintenance is local and therefore cannot be examined fairly.",
                 "medical training is more expensive than engineering training."],
     "answer": 2,
     "explanation": ("The objection is stated in full: 'maintenance is local, unglamorous and "
                     "impossible to examine fairly, since every site is different', and the "
                     "author calls it 'true and irrelevant' before producing medicine as a "
                     "discipline that examines local, unglamorous cases. That is option C. B is "
                     "the author's complaint, not the objection. A and D are not raised."),
     "shortcut": "Find the sentence that begins 'The objection is' and quote it back.",
     "trap": "B is close to what the author wants, so it looks like the answer, but the objection is the opposing view."},
    {"passage": PASSAGE_7, "topic": "Reading Comprehension",
     "prompt": "The phrase 'a habit of asking what this particular failure was evidence of' suggests that the author values",
     "options": ["a general theory that predicts all failures.",
                 "routine record-keeping as an end in itself.",
                 "treating each failure as a specific question with an answer.",
                 "replacing written examinations with site visits."],
     "answer": 2,
     "explanation": ("The author explicitly rejects 'a general theory of failure' and offers in its "
                     "place the habit of asking what *this* failure was evidence of — each case "
                     "treated as a question, which is option C. A is the position explicitly "
                     "declined. B mistakes the means for the end: records are what the author "
                     "wants collected, but the habit is the point. D is not proposed — "
                     "examinations are what the author wants used."),
     "shortcut": "The sentence sets up its own contrast: 'not a general theory … but a habit'.",
     "trap": "A is what 'engineering' usually means by rigour, and the author is arguing against exactly that here."},

    {"passage": PASSAGE_8, "topic": "Reading Comprehension",
     "prompt": "The example of the railway gauge is used to make the point that a standard",
     "options": ["is derived from the best available technical evidence.",
                 "reflects what was already in use rather than what is best.",
                 "is impossible to change once it has been set.",
                 "varies unavoidably between countries."],
     "answer": 1,
     "explanation": ("The passage says the gauge 'is the width that happened to be in use on the "
                     "lines a particular parliament was buying, generalised afterwards into a "
                     "rule and defended as though it had been derived'. That is option B. A is "
                     "the belief the passage is attacking. C overstates: the passage says change "
                     "is costly, not impossible. D is not the point — the example is about one "
                     "standard's origin."),
     "shortcut": "'Generalised afterwards … defended as though it had been derived' is the whole claim.",
     "trap": "A is what a standard is supposed to be, which is why the sentence says 'as though'."},
    {"passage": PASSAGE_8, "topic": "Reading Comprehension",
     "prompt": "According to the passage, the usual defence of standardisation is inadequate because it",
     "options": ["exaggerates the cost of incompatibility.",
                 "ignores the party who would have preferred a different arrangement.",
                 "applies only to railways and not to other industries.",
                 "confuses efficiency with profitability."],
     "answer": 1,
     "explanation": ("The passage says a standard 'does nothing for the party who would have been "
                     "better served by a different arrangement and now cannot afford to change', "
                     "and that the benefit is 'unevenly distributed'. That is option B. A "
                     "reverses the point, since the passage accepts that compatibility savings "
                     "are real. C narrows an argument the passage makes generally. D introduces "
                     "profit, which the passage never discusses."),
     "shortcut": "The sentence naming the party who 'cannot afford to change' is the answer.",
     "trap": "A sounds like scepticism about standards, but the author concedes the benefit is real."},
    {"passage": PASSAGE_8, "topic": "Reading Comprehension",
     "prompt": "The author's position on whether standards should exist is that",
     "options": ["they should be abolished in favour of case-by-case agreement.",
                 "they are necessary, and the argument is only about how they are described.",
                 "they should be reviewed by an international body.",
                 "their costs always exceed their benefits."],
     "answer": 1,
     "explanation": ("The passage is explicit: 'None of which argues against standards', and 'The "
                     "argument is about honesty, not about whether to have conventions.' That is "
                     "option B. A is the position the author considers and rejects in the same "
                     "paragraph. C proposes an institution never mentioned. D contradicts the "
                     "concession that the benefit is real."),
     "shortcut": "'The argument is about X, not about Y' tells you what the author is and is not claiming.",
     "trap": "After two paragraphs of criticism, A feels like the conclusion; the third paragraph turns it back."},
    {"passage": PASSAGE_8, "topic": "Reading Comprehension",
     "prompt": "The consequence of presenting a standard as a neutral technical optimum is that it",
     "options": ["is revised more often than a bargain would be.",
                 "cannot be defended by anyone.",
                 "is defended past the point where it remains optimal.",
                 "becomes more expensive for the smallest parties."],
     "answer": 2,
     "explanation": ("The passage says such a standard 'will be defended long after it has stopped "
                     "being optimal, because the people defending it believe they are defending a "
                     "fact'. That is option C. A is its opposite — a bargain 'can be reopened'. B "
                     "is wrong; the passage says it is defended vigorously. D is a cost the "
                     "passage attributes to the absence of a convention, not to how one is "
                     "described."),
     "shortcut": "The consequence is attached to the word 'long after'.",
     "trap": "D is a real point from paragraph three, but it belongs to a different question."},
    {"passage": PASSAGE_8, "topic": "Reading Comprehension",
     "prompt": "The recommendation about minutes is best described as",
     "options": ["a proposal to publish all standards freely.",
                 "a modest record-keeping step that preserves the memory of a decision.",
                 "a demand that standards be reopened every year.",
                 "a criticism of the people who set the first railway gauge."],
     "answer": 1,
     "explanation": ("The author calls the recommendation 'unglamorous: record who argued for what, "
                     "and on what estimate of cost', and ends by saying the minutes are 'the only "
                     "place where a settled convention still remembers that it was once a "
                     "decision'. That is option B. A and C are larger demands than anything "
                     "proposed. D is a criticism the author pointedly does not make — the gauge "
                     "example is structural, not personal."),
     "shortcut": "The author labels his own recommendation 'unglamorous' — take him at his word.",
     "trap": "C sounds proportionate to the argument's force, but the passage asks only that the decision be remembered."},
    {"passage": PASSAGE_8, "topic": "Reading Comprehension",
     "prompt": "Which statement would the author of the passage most likely reject?",
     "options": ["Compatibility savings from a standard are real.",
                 "A standard that has proved useful was necessarily chosen on technical merit.",
                 "Conventions are cheaper than negotiating separately every time.",
                 "A standard can be reopened if the costs shift."],
     "answer": 1,
     "explanation": ("The passage insists that a standard's advantage 'has very little to do with "
                     "which width is better and a great deal to do with which width arrived first', "
                     "so usefulness cannot be read back into merit — that is B, and it is the "
                     "statement the author rejects. A is conceded ('The benefit is real'). C is the "
                     "author's own comparison in the third paragraph. D is the outcome the author "
                     "wants and says a bargain makes possible."),
     "shortcut": "For a 'most likely reject' question, find the option that contradicts the passage's central distinction.",
     "trap": "A sounds like a concession the passage might regret, but the author states it plainly and keeps it."},
]

# ==========================================================================
# the single-blank filler that tops the sentence-completion block up to seven
# ==========================================================================
FILLER_D = {
    "topic": "Sentence Completion",
    "prompt": "The review was ___ rather than hostile: it listed every weakness and then said the book should still be read.",
    "options": ["adulatory", "censorious", "indifferent", "grudging"],
    "answer": 1,
    "explanation": ("'Rather than hostile' requires a word that is critical without being hostile, "
                    "and the colon confirms it: every weakness listed, yet the book still "
                    "recommended. 'Censorious' means severely critical, which fits the listing of "
                    "weaknesses and stops short of hostility. 'Adulatory' is the opposite. "
                    "'Indifferent' would mean the review did not care. 'Grudging' means reluctant, "
                    "which the recommendation does not suggest."),
    "shortcut": "The word after 'rather than' is excluded from the blank; find the critical-but-fair word.",
    "trap": "'Grudging' also implies a lack of enthusiasm, which reads like criticism, but the review is positive at the end."}

# ==========================================================================
# sentence completion: six multi-blank items
# ==========================================================================
MULTI_D = [
    {"topic": "Sentence Completion",
     "prompt": "The proposal was ___ in its ambition and ___ in its detail: it promised to reorganise the whole department and named no post, no budget and no date.",
     "options": ["grand ... thin", "thin ... grand", "modest ... precise", "grand ... exhaustive"],
     "answer": 0,
     "explanation": ("The colon maps the two blanks onto its two halves in order: the promise to "
                     "reorganise everything is ambition, and the absence of posts, budget and date "
                     "is thinness of detail. A keeps that order. B reverses it. C contradicts both "
                     "halves. D is wrong in the second blank only, which is the trap — the "
                     "ambition is indeed grand, and 'exhaustive' would suit a different sentence."),
     "shortcut": "Two clauses after a colon map onto the two blanks in the order they are printed.",
     "trap": "D gets the first blank right, so half the sentence validates it."},
    {"topic": "Sentence Completion",
     "prompt": "What the report lacks is not evidence but ___: the facts are all there and the conclusion they point to is never stated.",
     "options": ["argument", "data", "accuracy", "length"],
     "answer": 0,
     "explanation": ("'Not X but Y' puts something other than evidence in the blank, and the colon "
                     "says the facts are present while the conclusion is not drawn — the missing "
                     "thing is the reasoning that joins them, which is an argument. B repeats "
                     "evidence. C is contradicted by 'the facts are all there'. D is a property "
                     "the sentence neither mentions nor concerns."),
     "shortcut": "'Not evidence but ___' forbids the blank from meaning evidence.",
     "trap": "B is the word the sentence has just used, which makes it feel safe."},
    {"topic": "Sentence Completion",
     "prompt": "The committee's report is best read as a ___ rather than a ___: it describes what the department did, and stops short of saying whether it should have.",
     "options": ["narrative ... verdict", "verdict ... narrative", "defence ... indictment", "summary ... narrative"],
     "answer": 0,
     "explanation": ("The colon explains the contrast: the report describes and does not judge, so "
                     "it is a narrative rather than a verdict. A keeps that order. B reverses it, "
                     "and since the two words are the ones the sentence supplies, B is the "
                     "attractive wrong answer. C and D both put something other than description "
                     "first."),
     "shortcut": "Description without judgement is narrative; judgement is verdict.",
     "trap": "B uses the same two words in the other order and reads naturally if you skip the colon."},
    {"topic": "Sentence Completion",
     "prompt": "The scheme was ___ enough to survive the first review and ___ enough to fail the second: nobody could object to its aims, and nobody could cost it.",
     "options": ["vague ... bold", "bold ... vague", "cheap ... expensive", "clear ... obscure"],
     "answer": 0,
     "explanation": ("The colon maps the halves in order. Surviving a review because 'nobody could "
                     "object to its aims' is what vagueness buys; failing the next because 'nobody "
                     "could cost it' is a failure of substance rather than of boldness, and the "
                     "sentence sets the two against each other. A is the pair the colon describes. "
                     "B inverts it. C and D do not match the two clauses."),
     "shortcut": "Take the two clauses after the colon in order and name the quality each one shows.",
     "trap": "B inverts the order, and 'bold then vague' is the more flattering description of a scheme."},
    {"topic": "Sentence Completion",
     "prompt": "The objection is ___ rather than ___: it does not deny that the plan would work, only that the money could be better spent.",
     "options": ["about priority ... about feasibility", "about feasibility ... about priority",
                 "about cost ... about method", "about principle ... about practice"],
     "answer": 0,
     "explanation": ("The colon is decisive: the objection 'does not deny that the plan would "
                     "work' excludes feasibility, and 'the money could be better spent' is a claim "
                     "about priority. A matches. B reverses. C introduces method, which is not "
                     "raised. D uses a familiar pairing that the colon does not support."),
     "shortcut": "'Could be better spent' is an argument about priority, not about whether a plan works.",
     "trap": "B swaps the two and still sounds like a considered objection."},
    {"topic": "Sentence Completion",
     "prompt": "His account is ___ where it should be ___ : it supplies a date for every meeting and no explanation of why any of them happened.",
     "options": ["precise ... illuminating", "illuminating ... precise", "vague ... detailed",
                 "detailed ... accurate"],
     "answer": 0,
     "explanation": ("'Where it should be' sets up a contrast between what the account does and "
                     "what it ought to do. The colon says it dates every meeting and explains none, "
                     "so it is precise where it should be illuminating — A. B reverses the "
                     "contrast. C and D both fail the colon: the account is neither vague nor "
                     "inaccurate."),
     "shortcut": "'Where it should be' means the second blank is the quality that is missing.",
     "trap": "D keeps both words positive, which the sentence's complaint rules out."},
]

# ==========================================================================
# phrasal verbs and idioms
# ==========================================================================
PHRASAL_D = [
    {"topic": "Phrasal Verbs",
     "prompt": "The council has ___ the plan for another year, citing a consultation that has not yet begun.",
     "options": ["put off", "put out", "put up", "put by"],
     "answer": 0,
     "explanation": ("'Put off' means postponed, which is what a further year of delay is. 'Put "
                     "out' means extinguished or inconvenienced. 'Put up' needs an object such as "
                     "'with' to mean tolerated, or means accommodated. 'Put by' means saved, "
                     "usually money, and belongs to households rather than plans."),
     "shortcut": "A deferral is 'put off'; check the particle, not the verb.",
     "trap": "'Put by' sounds like setting something aside, which is close to delaying."},
    {"topic": "Phrasal Verbs",
     "prompt": "The two accounts of the meeting do not ___ : one has the decision taken at the start, the other at the end.",
     "options": ["bear out", "tally", "take in", "give in"],
     "answer": 1,
     "explanation": ("'Tally' means agree or correspond, and the colon gives the discrepancy that "
                     "makes them fail to correspond. 'Bear out' means confirm and would need an "
                     "object — one account bears out another. 'Take in' means deceive or "
                     "comprehend. 'Give in' means surrender."),
     "shortcut": "Two records that disagree 'do not tally'.",
     "trap": "'Bear out' is a verb of agreement, so it fits the meaning while failing the grammar."},
    {"topic": "Phrasal Verbs",
     "prompt": "The committee ___ the earlier recommendation without comment, and the minutes record no discussion at all.",
     "options": ["went back on", "fell back on", "ran up against", "looked in on"],
     "answer": 0,
     "explanation": ("'Went back on' means reversed or failed to honour a commitment, which matches "
                     "a recommendation dropped without discussion. 'Fell back on' means resorted "
                     "to as a fallback, which implies use rather than reversal. 'Ran up against' "
                     "means encountered as an obstacle. 'Looked in on' means paid a brief visit."),
     "shortcut": "A recommendation abandoned silently has been gone back on.",
     "trap": "'Fell back on' also describes a committee's relation to a recommendation, but it means adopting it."},
]

IDIOMS_D = [
    {"topic": "Idioms",
     "prompt": "The new evidence did not settle the dispute; it merely ___ , giving each side a fresh passage to quote.",
     "options": ["added fuel to the fire", "cleared the air", "set the record straight", "buried the hatchet"],
     "answer": 0,
     "explanation": ("The colon describes a dispute made worse by supplying both sides with "
                     "material, which is adding fuel to the fire. 'Cleared the air' means resolved "
                     "tension and contradicts it. 'Set the record straight' means corrected a "
                     "misapprehension. 'Buried the hatchet' means ended a quarrel."),
     "shortcut": "More ammunition for both sides is fuel, not resolution.",
     "trap": "'Cleared the air' is what one expects after 'did not settle', which is what makes it wrong."},
    {"topic": "Idioms",
     "prompt": "The minister's reply was ___ : it answered a question nobody had asked and left the original one untouched.",
     "options": ["wide of the mark", "on the money", "in the same breath", "beyond the pale"],
     "answer": 0,
     "explanation": ("'Wide of the mark' means inaccurate or irrelevant, which the colon spells out: "
                     "a different question answered, the real one untouched. 'On the money' means "
                     "exactly right and is the opposite. 'In the same breath' means immediately "
                     "after, usually of two inconsistent statements. 'Beyond the pale' means "
                     "unacceptable, which is a judgement about propriety rather than relevance."),
     "shortcut": "Answering the wrong question is missing the mark.",
     "trap": "'In the same breath' also describes speech and slips in on the sound of the sentence."},
    {"topic": "Idioms",
     "prompt": "For years the two departments worked ___ , duplicating the same survey without either knowing of the other.",
     "options": ["at cross purposes", "hand in glove", "in tandem", "to no avail"],
     "answer": 0,
     "explanation": ("'At cross purposes' means working towards different ends while believing they "
                     "are the same, which is exactly duplicating a survey in ignorance of each "
                     "other. 'Hand in glove' and 'in tandem' both mean close cooperation and are "
                     "the opposite. 'To no avail' means without success, which is a claim about "
                     "outcome rather than about mutual ignorance."),
     "shortcut": "Duplicated effort in mutual ignorance is the definition of cross purposes.",
     "trap": "'In tandem' describes two departments working in parallel, which is the arrangement without the misunderstanding."},
]

# ==========================================================================
# conversation analysis: one transcript, six questions on intent
# ==========================================================================
CONVERSATION_D = (
    "The following exchange is from a design review deciding whether to keep a "
    "measurement that nobody currently uses.\n\n"
    "ANALYST: The instrument logs a reading every ten seconds and nobody has opened "
    "the log since March. That is three hundred thousand rows a week to keep a record "
    "that no decision has ever depended on.\n\n"
    "ENGINEER: The reading is cheap. The alternative is discovering in two years that "
    "we needed it and cannot reconstruct it. Storage costs less than regret.\n\n"
    "ANALYST: Then let us be honest that we are buying insurance rather than "
    "information, and price it as insurance. My objection is not to the cost. It is "
    "that we describe the log as evidence when it has never been read.\n\n"
    "MANAGER: The regulator asks for a log. That is the reason it exists, and it is the "
    "reason nobody reads it.\n\n"
    "ANALYST: Then the regulator is the customer, and we should ask what the regulator "
    "actually requires, because it may not require ten-second resolution.\n\n"
    "ENGINEER: I would rather not ask. The last time we asked a regulator to narrow a "
    "requirement, we ended up with a wider one.\n\n"
    "MANAGER: That is an argument about appetite for risk, not about the log. You two "
    "are not disagreeing about the measurement at all."
)

CONVERSATION_QUESTIONS_D = [
    {"topic": "Conversation Analysis",
     "prompt": "The analyst's principal objection is that",
     "options": ["the storage cost is unjustified.",
                 "the log is described as evidence although nothing has been drawn from it.",
                 "the instrument is calibrated wrongly.",
                 "the regulator should be told about the cost."],
     "answer": 1,
     "explanation": ("The analyst states it plainly: 'My objection is not to the cost. It is that "
                     "we describe the log as evidence when it has never been read.' That is "
                     "option B. A is exactly what the analyst disclaims. C is never mentioned. D "
                     "concerns what should be asked, not the objection itself."),
     "shortcut": "When a speaker says 'my objection is not X', the next clause carries the objection.",
     "trap": "A is the opening complaint about three hundred thousand rows, so it reads like the objection."},
    {"topic": "Conversation Analysis",
     "prompt": "The engineer's remark that 'storage costs less than regret' is best understood as",
     "options": ["a cost calculation that settles the question.",
                 "a claim that the decision turns on risk rather than on value.",
                 "an admission that the log is never read.",
                 "an argument that the regulator is wrong."],
     "answer": 1,
     "explanation": ("The engineer is trading a known cost against an unknown future loss, which is "
                     "an argument about risk — and the manager later says as much. That is option "
                     "B. A mistakes a figure of speech for a computation; no numbers are given. C "
                     "is the analyst's point, not the engineer's. D is not claimed — the engineer "
                     "only doubts that asking will help."),
     "shortcut": "'Costs less than regret' is a bet on the future, not a sum.",
     "trap": "A takes the word 'costs' literally, which the sentence invites."},
    {"topic": "Conversation Analysis",
     "prompt": "The analyst's proposal that the regulator be asked what it requires is met with",
     "options": ["agreement that the requirement should be narrowed.",
                 "a refusal based on the speaker's expectation of the answer.",
                 "a procedural objection that the meeting lacks authority.",
                 "silence, which the manager then fills."],
     "answer": 1,
     "explanation": ("The engineer replies 'I would rather not ask' and explains why: last time "
                     "asking narrowed nothing and widened the requirement. That is a refusal "
                     "resting on an expectation of what the answer would be, option B. A is the "
                     "analyst's proposal, not the response. C is never raised. D is contradicted "
                     "by the reply existing."),
     "shortcut": "'I would rather not' is a refusal; the next clause is the reason.",
     "trap": "A restates the proposal and so looks like agreement."},
    {"topic": "Conversation Analysis",
     "prompt": "The manager's contribution about the regulator serves mainly to",
     "options": ["support the analyst's objection.",
                 "supply a reason the log exists that is independent of anyone using it.",
                 "end the discussion of the measurement.",
                 "question whether the log is required at all."],
     "answer": 1,
     "explanation": ("The manager says 'The regulator asks for a log' and adds that this is why "
                     "nobody reads it — an external reason for the log's existence that has "
                     "nothing to do with its usefulness. That is option B. A is wrong: the fact "
                     "does not answer the analyst's point about calling it evidence. C overstates, "
                     "since the manager later reframes the dispute rather than closing it. D is "
                     "not raised; the requirement is assumed."),
     "shortcut": "Ask what the sentence makes irrelevant: here, whether anyone uses the log.",
     "trap": "C looks right because the sentence is a flat statement of fact, but the manager keeps talking afterwards."},
    {"topic": "Conversation Analysis",
     "prompt": "The manager's closing remark implies that the analyst and the engineer",
     "options": ["have misunderstood the regulator's requirement.",
                 "are arguing about different things while appearing to argue about the log.",
                 "should settle the question by taking a vote.",
                 "have both been wrong about the cost."],
     "answer": 1,
     "explanation": ("The manager says 'You two are not disagreeing about the measurement at all' "
                     "and names what they are actually disagreeing about — appetite for risk. That "
                     "is option B. A is not the manager's claim. C proposes a procedure nobody "
                     "mentions. D is wrong: the cost was never in dispute, which the analyst said "
                     "explicitly earlier."),
     "shortcut": "'You are not disagreeing about X' tells you the real subject is something else.",
     "trap": "D matches the analyst's disclaimer about cost and so sounds supported."},
    {"topic": "Conversation Analysis",
     "prompt": "Which change would make the analyst's objection disappear while leaving the log in place?",
     "options": ["Reducing the logging interval to once an hour.",
                 "Producing one decision that uses a reading from the log.",
                 "Moving the log to cheaper storage.",
                 "Having the engineer read the log weekly."],
     "answer": 1,
     "explanation": ("The objection is that the log is called evidence though nothing has been "
                     "drawn from it. A single decision that rests on a logged reading makes the "
                     "word accurate, and the log stays, which is option B. A reduces cost, and "
                     "cost is not the objection. C repeats the change the analyst disclaims. D "
                     "would produce exactly the reading that answers the objection only if a "
                     "decision followed; on its own it is the same unused log with a reader."),
     "shortcut": "Convert the objection into a condition, then find the option that meets that condition.",
     "trap": "D feels like the obvious remedy and does not meet the condition the analyst set."},
]

# ==========================================================================
# error correction
# ==========================================================================
# Sentence correction, in the form the papers actually set.
#
# These five used to be a "part (a)-(e)" block with an option reading "No error".
# Counted over the bank, that form is this repo's own: seven of the thirty-three
# grammar items across the eight Indore papers 2019-2026 carry part labels, and
# the four papers that do are the four this file builds. Every other Indore
# grammar item is a faulty sentence with four rewritten alternatives and no
# "No error" key: 2019 6/6, 2023 5/5, 2024 5/5, 2025 5/5, 2026 5/5.
#
# Every prompt below is faulty and exactly one alternative repairs it. Two of the
# five print the sentence's own wording as an alternative, so a candidate cannot
# pick the longest or the most heavily reworded and be right.
#
# `answer` is always 0 here; `build_papers` rotates option order per paper and
# moves the key with it.

ERROR_D = [
    {
        "topic": "Error Correction",
        "prompt": (
            'Neither of the two proposals submitted were considered complete by the' 
            'reviewing panel, although both had been revised.'
        ),
        "options": [
            'was considered complete by the reviewing panel',
            'were considered complete by the reviewing panel',
            'was considered as to complete by the reviewing panel',
            'were considered complete from the reviewing panel',
        ],
        "answer": 0,
        "explanation": (
            "'Neither of' takes a singular verb: the subject is 'neither', not" 
            "'proposals'. So 'was considered complete' is required, and 'considered" 
            "complete' needs no 'as'. Contrast 'both of the proposals were" 
            "considered', where the plural subject takes the plural verb."
        ),
        "shortcut": "'Neither of' is singular; 'both of' is plural.",
        "trap": 'The plural noun beside it pulls the verb, which is why the error survives proofreading.',
    },
    {
        "topic": "Error Correction",
        "prompt": (
            'The report, together with its three appendices, were circulated to the' 
            'board a week before the meeting, which several members had requested.'
        ),
        "options": [
            'was circulated to the board a week before the meeting',
            'were circulated to the board a week before the meeting',
            'was circulated for the board a week before the meeting',
            'were circulated to the board the week before the meeting than',
        ],
        "answer": 0,
        "explanation": (
            "'Together with its three appendices' is a parenthetical addition, not" 
            "part of the subject. The subject is 'The report', which is singular, so" 
            "'was circulated' is required. 'As well as' and 'along with' behave the" 
            "same way; a comma and 'and' would not."
        ),
        "shortcut": 'Cut the phrase between the commas and read the sentence without it.',
        "trap": 'The appendices sit between the subject and the verb, which is where agreement errors hide.',
    },
    {
        "topic": "Error Correction",
        "prompt": (
            'The committee has decided to postpone the decision until such time that' 
            'the new members will have been appointed.'
        ),
        "options": [
            'until the new members have been appointed',
            'until such time that the new members will have been appointed',
            'until such time that the new members are being appointed',
            'until the new members will be appointing',
        ],
        "answer": 0,
        "explanation": (
            "The future perfect 'will have been appointed' names an action completed" 
            'before a point in the future, but the sentence only needs the plain' 
            "perfect: the appointment is what will happen. 'Until such time that' is" 
            "also wordy where 'until' will do, and the first alternative repairs" 
            'both.'
        ),
        "shortcut": 'Ask whether the tense names an action finished before another; if nothing else is happening, it does not.',
        "trap": "'Until such time that' sounds like the only fault, and it is merely verbose.",
    },
    {
        "topic": "Error Correction",
        "prompt": (
            'Every one of the trainees were given a printed schedule, and each of' 
            'them were asked to sign the register.'
        ),
        "options": [
            'were given a printed schedule, and each of them was asked to sign',
            'was given a printed schedule, and each of them were asked to sign',
            'were given a printed schedule, and each of them were being asked to sign',
            'were given a printed schedule, and each of them were asked for signing',
        ],
        "answer": 0,
        "explanation": (
            "'Every one of' is singular and takes 'was', and 'each of' is likewise" 
            "singular and takes 'was asked'. The sentence puts a plural verb with" 
            "'each'. 'Ask someone to do something' is the pairing, not 'ask for" 
            "doing'."
        ),
        "shortcut": "'Every one of' and 'each of' are singular however many the noun after them names.",
        "trap": "The plural 'trainees' immediately before 'were' makes the plural feel natural.",
    },
    {
        "topic": "Error Correction",
        "prompt": (
            'A number of applications was received before the deadline, and the' 
            'office has not yet finished sorting them.'
        ),
        "options": [
            'were received before the deadline',
            'was received before the deadline',
            'was being received before the deadline',
            'was received in advance of the deadline than',
        ],
        "answer": 0,
        "explanation": (
            "'A number of' takes a plural verb, because the subject is the" 
            "applications rather than the number. Contrast 'the number of" 
            "applications was small', where the subject is the number itself. Only" 
            "the first alternative puts the plural with 'a number of'."
        ),
        "shortcut": "'A number of' is plural; 'the number of' is singular.",
        "trap": "The singular feels right because 'number' is singular, which is the whole trap.",
    },
]

# ==========================================================================
# para jumbles
# ==========================================================================
JUMBLES_D = [
    {"topic": "Para-jumbles",
     "prompt": ("The sentences below belong to one paragraph. Type the order as a single five-digit string.\n\n"
                "1. The fix outlives the fault, and is eventually described as the way things are done.\n"
                "2. A fault appears, is repaired in whatever way is quickest, and the repair is copied.\n"
                "3. Nobody decides that this is how the system should work.\n"
                "4. This is how a great deal of operational practice is made, and why it is so hard to change.\n"
                "5. What gets copied is the repair, not the reasoning behind it."),
     "answerText": "23514",
     "explanation": ("Sentence 2 gives the sequence of events and opens, because every other sentence "
                     "refers back to the fault, the repair or the copying. Sentence 3 draws out what "
                     "is absent from that sequence. Sentence 5 makes the sharper point about what "
                     "exactly is copied, and 'the repair' in 1 requires 5. Sentence 4 closes by "
                     "naming the consequence. Order: 2 3 5 1 4."),
     "shortcut": "'This is how' at the front of a sentence marks it as a summary, so 4 closes.",
     "trap": "Sentence 3 reads like an opening remark, but 'this' in it needs the sequence in 2 first."},
    {"topic": "Para-jumbles",
     "prompt": ("The sentences below belong to one paragraph. Type the order as a single five-digit string.\n\n"
                "1. The measurement was accurate to a part in ten thousand and answered a question nobody had.\n"
                "2. Precision is often mistaken for usefulness, and the mistake is expensive.\n"
                "3. What the users wanted was a figure they could act on within the hour.\n"
                "4. A laboratory once spent two years improving an instrument of this kind.\n"
                "5. The instrument was better than it had ever been, and the users had stopped asking for it."),
     "answerText": "24135",
     "explanation": ("Sentence 2 states the general claim and opens. Sentence 4 gives the case that "
                     "instantiates it, and 1 continues the case with the detail of the measurement. "
                     "Sentence 3 contrasts what was wanted with what was supplied, and 'the "
                     "instrument' in 5 requires the case to be established. Order: 2 4 1 3 5."),
     "shortcut": "A sentence that states a general claim before the example is the opener, not the example.",
     "trap": "Sentence 4 reads like a topic sentence because it is concrete, but 2 is what makes 4 an example."},
    {"topic": "Para-jumbles",
     "prompt": ("The sentences below belong to one paragraph. Type the order as a single five-digit string.\n\n"
                "1. The choice is then defended as though it were forced.\n"
                "2. Every specification is a selection from a range of possibilities.\n"
                "3. What is left out is forgotten within a year.\n"
                "4. A specification that recorded its own exclusions would be far more useful, and almost nobody writes one.\n"
                "5. The selection is made quickly, by whoever is present, under whatever constraint applies that week."),
     "answerText": "25134",
     "explanation": ("Sentence 2 states the premise and opens. Sentence 5 describes how the "
                     "selection is actually made, and 1 follows directly from it: the choice is "
                     "then defended as forced. Sentence 3 turns to the omissions, and 4 closes by "
                     "proposing what would be better. Order: 2 5 1 3 4."),
     "shortcut": "'Then' in 1 needs the act of choosing to have just happened.",
     "trap": "Sentence 4 sounds like a conclusion and is one — but 3 must precede it, since 4 evaluates the forgetting."},
    {"topic": "Para-jumbles",
     "prompt": ("The sentences below belong to one paragraph. Type the order as a single five-digit string.\n\n"
                "1. A record that only one party keeps is evidence for that party.\n"
                "2. Agreements are usually written by the side with more lawyers.\n"
                "3. This is not dishonesty; it is what happens when drafting is done once, by one side, and never revisited.\n"
                "4. The imbalance is therefore built into the document rather than introduced later.\n"
                "5. The other side signs what it is given, having read it less carefully and later."),
     "answerText": "25143",
     "explanation": ("Sentence 2 opens with the fact. Sentence 5 describes the position of the other "
                     "side, and 1 draws the inference about evidence from that asymmetry. Sentence "
                     "4 states what follows for the document itself, and 3 closes by removing the "
                     "accusation. Order: 2 5 1 4 3."),
     "shortcut": "Sentence 3 begins 'This is not dishonesty', so it must follow something that could be read as an accusation.",
     "trap": "Sentence 1 looks like an opener because it is general, but it needs the two sides from 2 and 5."},
    {"topic": "Para-jumbles",
     # Printed out of reading order on purpose. The old numbering left one
     # sentence in place and typing the numbers as printed scored a free mark;
     # the first attempt at a fix still left two. This order leaves none.
     "prompt": ("The sentences below belong to one paragraph. Type the order as a single five-digit string.\n\n"
                "1. The habit is not stupidity; it is the reasonable behaviour of anyone who has been blamed for a rare event.\n"
                "2. The result is a system that is well defended against the failures it has already had.\n"
                "3. Investigations follow consequences, and consequences are unevenly distributed.\n"
                "4. Operators learn to avoid the failures that are investigated and to ignore the ones that are not.\n"
                "5. What gets investigated therefore shapes what gets avoided, which is not the same thing as what is dangerous."),
     "answerText": "34512",
     "explanation": ("Sentence 3 opens with the mechanism. Sentence 4 states the behaviour that "
                     "follows from it, and 5 draws out the consequence. Sentence 1 then defends the "
                     "behaviour against the obvious accusation, and 2 closes with the outcome. "
                     "Order: 3 4 5 1 2."),
     "shortcut": "'Therefore' in 5 needs the learning described in 4 to precede it.",
     "trap": "Sentence 1's 'not stupidity' sounds like a thesis statement, but it is a defence of something already described."},
]

# ==========================================================================
# paragraph completion
# ==========================================================================
COMPLETION_D = [
    {"topic": "Paragraph Completion",
     "prompt": "Every organisation says it wants to learn from its mistakes, and almost none can name one. ___. The failures are noticed by the people with the least authority to describe them, and the description that reaches the top has been through four people who each had a reason to soften it.",
     "options": ["Learning requires a budget that most organisations will not commit.",
                 "The obstacle is not willingness but the route the information has to travel.",
                 "Most mistakes are too small to be worth recording.",
                 "Failure is easier to describe than success."],
     "answer": 1,
     "explanation": ("The follow-on describes the path a failure takes upward and the softening at "
                     "each step, which is an account of a route rather than of unwillingness. That "
                     "is B. A introduces a budget the follow-on does not mention. C contradicts "
                     "the follow-on, which is about reporting rather than size. D is a general "
                     "claim the next sentence does not develop."),
     "shortcut": "If the follow-on describes a mechanism, the blank must announce a mechanism rather than a motive.",
     "trap": "A is the usual answer to a complaint about organisations, and the paragraph is making a narrower point."},
    {"topic": "Paragraph Completion",
     "prompt": "The case for publishing negative results has been made for thirty years and the practice has not changed. ___. A journal that printed them would be admitting, in public and permanently, that its pages are a selected sample of what was attempted.",
     "options": ["Researchers prefer to publish successes.",
                 "The resistance is not laziness but a statement the format cannot make.",
                 "Funding bodies have refused to support the practice.",
                 "Negative results are often more interesting than positive ones."],
     "answer": 1,
     "explanation": ("The colon explains what publishing negative results would force the journal to "
                     "admit about its own pages, which is a structural objection rather than a "
                     "matter of effort. That is B. A restates the outcome instead of explaining "
                     "it. C introduces funders, who are not mentioned. D is a claim about interest "
                     "that the follow-on does not address."),
     "shortcut": "A sentence about what a format 'cannot' do is an objection to the format, not to the people.",
     "trap": "A is true as a description and explains nothing, which is exactly what a completion must not be."},
    {"topic": "Paragraph Completion",
     "prompt": "A map is a claim about what matters, and its blank spaces are part of the claim. ___. The Sahara appears empty on a political map because political maps show boundaries, and there are none.",
     "options": ["Deserts are difficult to survey accurately.",
                 "An empty region means the map's question does not arise there.",
                 "Cartographers often omit data they cannot verify.",
                 "Blank spaces are usually a sign of poor drafting."],
     "answer": 1,
     "explanation": ("The Sahara example shows a region blank on a particular kind of map for a "
                     "particular reason — the category being mapped does not apply — which is B. A "
                     "offers a practical difficulty the example does not support. C is about "
                     "verification, and boundaries are not hard to verify, only absent. D "
                     "contradicts the first sentence, which treats blanks as meaningful."),
     "shortcut": "The example explains a blank by the absence of the mapped thing, not of data.",
     "trap": "C is a reasonable general claim about maps and is not what the Sahara is being used to show."},
    {"topic": "Paragraph Completion",
     "prompt": "Standards are written by the people who will have to comply with them, and this is usually described as a weakness. ___. A rule written by its users tends to be a rule its users can meet, and a rule that cannot be met is not enforced; it is evaded, and then it is ignored.",
     "options": ["It is better described as the reason they are obeyed.",
                 "Regulators should therefore write standards independently.",
                 "Small firms are disadvantaged by the arrangement.",
                 "Compliance costs are higher than they need to be."],
     "answer": 0,
     "explanation": ("The follow-on argues that user-written rules are meetable, enforced and "
                     "therefore obeyed, which reverses the alleged weakness — that is A. B takes "
                     "the weakness at face value and proposes a remedy the follow-on argues "
                     "against. C and D raise costs, which the next sentence does not discuss."),
     "shortcut": "If the follow-on defends what the blank has just called a weakness, the blank must announce the defence.",
     "trap": "B follows naturally from the word 'weakness' and is the opposite of the paragraph's position."},
]

RC_D = RC_SET_D
