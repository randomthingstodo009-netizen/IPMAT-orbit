"""Verbal sets B and C for Indore-pattern mocks 04 and 05.

Set A is the default in varc_engine.py. Writing three genuinely different
verbal papers is unavoidable: any two papers sharing a passage would fail the
duplicate gate, and reusing stems across papers is the exact defect the
Notion checklist calls out.
"""

PASSAGE_3 = (
    "Every account of the origin of a public library system eventually has to "
    "explain the same oddity: the institutions were founded, in most cities, by "
    "people who did not themselves read much. The merchants and manufacturers "
    "who paid for the first municipal libraries were practical men, and their "
    "stated reasons were practical too - a sober and informed workforce, a town "
    "that would attract clerks, a collection that would keep young men out of "
    "the public house. None of that anticipates what the library actually "
    "became.\n\n"
    "The usual way to handle the oddity is to call it hypocrisy, and there is "
    "something in that: the recorded speeches are heavy with the improvement of "
    "other people. But hypocrisy is a poor explanation of an institution that "
    "outlived its founders' intentions so thoroughly. A better one is that the "
    "founders were buying a public good they could not themselves consume and "
    "knew it. The library was intended, from the beginning, to be used by people "
    "who were not in the room when it was debated. That is an unusual thing for "
    "a nineteenth-century institution to be designed for, and it explains why "
    "the borrowing records of the first decades are full of exactly the readers "
    "the founders had in mind and did not know.\n\n"
    "I would not push this too far. The libraries were also instruments of "
    "control, and the same committees that bought the books vetted them; the "
    "first catalogues are as notable for what is absent as for what is there. "
    "The point is not that the founders were secretly generous but that an "
    "institution can be built for one purpose and turned to another by the "
    "people who use it, and that this is not a failure of the design. It is what "
    "a public institution is: a structure that outlasts the argument that "
    "produced it.\n\n"
    "Which is why the current fashion for measuring such institutions by the "
    "intentions of their funders is a category error. A library's value is not "
    "established by asking what its founders wanted, any more than a road's "
    "value is established by asking who paid for it. The question that matters "
    "is what the people who arrive are able to do, and that question has to be "
    "answered by counting them and asking them, not by reading the minutes."
)

PASSAGE_4 = (
    "The case against expert prediction is by now itself a kind of prediction, "
    "and it has the same weakness as the thing it attacks: it is more confident "
    "than the evidence allows. The famous studies showing that experts do no "
    "better than chance on long-range questions are real and the effect is "
    "large. What they do not show is that expertise is worthless, and the "
    "inference from one to the other is the step almost everybody takes.\n\n"
    "Consider what the studies actually measure. A forecaster is asked for a "
    "point estimate on a question with a long horizon and a discrete outcome, "
    "and is scored on whether the outcome occurred. Expertise is being asked to "
    "express itself in a format that discards most of what it consists of. A "
    "good doctor is not good because she can name the diagnosis before the test "
    "comes back; she is good because she knows which test to order and what the "
    "result would rule out. Strip the test away and ask her to guess, and you "
    "have measured something real but it is not her expertise.\n\n"
    "There is a second and less discussed problem. The scoring rule rewards "
    "confidence and punishes hedging, because a hedged prediction is easy to "
    "score as wrong. So the studies select for the forecasters who are willing "
    "to commit, and willingness to commit is negatively correlated with the "
    "calibration that expertise is supposed to supply. The result is a "
    "measurement of overconfidence that is then reported as a measurement of "
    "expertise, and the two are not the same quantity.\n\n"
    "None of this rescues the confident expert, and it should not. The studies "
    "are right that a great deal of long-range forecasting is worthless, and the "
    "people who make it should be treated with suspicion. But suspicion is a "
    "disposition, not a finding, and a literature that has been read as proof "
    "that nobody knows anything has in fact shown something narrower and more "
    "useful: that a particular way of asking experts for answers produces "
    "answers worth very little."
)

RC_SET_B = [
    {"passage": PASSAGE_3, "topic": "Reading Comprehension",
     "prompt": "The author's central claim about the first municipal libraries is that they",
     "options": ["were founded for reasons their founders did not honestly hold.",
                 "were designed to serve people absent from the debate that created them.",
                 "failed to achieve the purposes their founders intended.",
                 "were primarily instruments of social control."],
     "answer": 1,
     "explanation": ("The passage's own formulation is that the library 'was intended, from the "
                     "beginning, to be used by people who were not in the room when it was "
                     "debated'. That is option B. A is the hypocrisy reading the author considers "
                     "and moves past. C is contradicted: the author says turning to another "
                     "purpose 'is not a failure of the design'. D is a concession, not the claim."),
     "shortcut": "Separate the author's thesis from the view the author raises in order to qualify.",
     "trap": "D is stated in the passage, but as a limit the author places on his own argument."},
    {"passage": PASSAGE_3, "topic": "Reading Comprehension",
     "prompt": "The author treats the charge of hypocrisy as",
     "options": ["decisive, and the main reason to distrust the founders.",
                 "partly justified but an inadequate explanation.",
                 "entirely mistaken.",
                 "irrelevant to the question of the libraries' value."],
     "answer": 1,
     "explanation": ("The author concedes 'there is something in that' and that the speeches are "
                     "'heavy with the improvement of other people', then says hypocrisy is 'a poor "
                     "explanation of an institution that outlived its founders' intentions'. That "
                     "is partial acceptance with a rejection of its explanatory power. A and C "
                     "overstate in opposite directions. D is the author's conclusion about "
                     "measurement, not about the charge itself."),
     "shortcut": "Look for 'there is something in that' - it marks a concession, not agreement.",
     "trap": "D borrows the passage's final point, which concerns how to judge libraries now."},
    {"passage": PASSAGE_3, "topic": "Reading Comprehension",
     "prompt": "The borrowing records of the first decades are mentioned in order to",
     "options": ["prove that the founders' practical motives were insincere.",
                 "show that the libraries were used by readers the founders never met.",
                 "demonstrate that early librarians kept unusually good records.",
                 "argue that reading was more widespread than is often thought."],
     "answer": 1,
     "explanation": ("The records are introduced as evidence that the library served 'exactly the "
                     "readers the founders had in mind and did not know', which supports the claim "
                     "that the design anticipated absent users. A misreads the point: the author "
                     "does not deny the motives were practical. C and D are not claimed."),
     "shortcut": "Evidence sentences support the claim immediately before them.",
     "trap": "The phrase 'founders had in mind' makes A sound supported, but the sentence says the founders did not know these readers."},
    {"passage": PASSAGE_3, "topic": "Reading Comprehension",
     "prompt": "Which of the following would the author most likely reject?",
     "options": ["An institution's value can be judged by the intentions of the people who funded it.",
                 "Institutions are often turned to purposes their designers did not foresee.",
                 "Some libraries were used to exclude as well as to include.",
                 "Counting users is a legitimate way to assess a public institution."],
     "answer": 0,
     "explanation": ("The final paragraph calls judging institutions by their funders' intentions "
                     "'a category error'. B, C and D are all positions the author states or grants: "
                     "B is the main argument, C is conceded in the third paragraph, and D is "
                     "recommended in the last sentence."),
     "shortcut": "A 'most likely to reject' question is answered by the passage's explicit verdict.",
     "trap": "C looks critical of libraries and so unlike the author's tone, but the author concedes it."},
    {"passage": PASSAGE_3, "topic": "Reading Comprehension",
     "prompt": "The author's attitude towards the founders is best described as",
     "options": ["contemptuous", "reverent", "qualified respect", "indifference"],
     "answer": 2,
     "explanation": ("The author credits the founders with buying a good they could not consume, "
                     "which is respect, while also noting that they vetted the catalogues and "
                     "spoke of improving others, which qualifies it. A and B ignore one half. D is "
                     "wrong: the author's argument depends on taking their motives seriously."),
     "shortcut": "When an author both credits and criticises, the attitude is qualified.",
     "trap": "The passage's criticism of the founders is vivid, which pushes toward 'contemptuous'."},
    {"passage": PASSAGE_3, "topic": "Reading Comprehension",
     "prompt": "All of the following are reasons the author gives for the libraries' early support EXCEPT",
     "options": ["a sober and informed workforce.",
                 "a town more attractive to clerks.",
                 "keeping young men out of the public house.",
                 "a belief that reading improved the founders themselves."],
     "answer": 3,
     "explanation": ("The first paragraph lists the practical reasons: a sober workforce, a town "
                     "that would attract clerks, and keeping young men out of the public house. "
                     "The fourth option is the opposite of the passage's point: the author says "
                     "the founders did not read much themselves."),
     "shortcut": "In an EXCEPT question, find the option that inverts something the passage asserts.",
     "trap": "The option is worded as a plausible Victorian motive, which makes it feel listed."},

    {"passage": PASSAGE_4, "topic": "Reading Comprehension",
     "prompt": "The author's main point is that the studies of expert prediction",
     "options": ["are methodologically fraudulent.",
                 "show that expertise has no value.",
                 "measure a narrow format of forecasting rather than expertise as such.",
                 "have been replicated too few times to be trusted."],
     "answer": 2,
     "explanation": ("The passage repeatedly narrows the claim: the studies show 'something "
                     "narrower and more useful' and 'a particular way of asking experts for "
                     "answers produces answers worth very little'. A is a stronger charge than "
                     "the author makes. B is the inference the author says is wrong. D is never "
                     "mentioned."),
     "shortcut": "Watch for the author narrowing a claim; the narrowed version is the thesis.",
     "trap": "B is what the studies are popularly taken to show, which is the reading under attack."},
    {"passage": PASSAGE_4, "topic": "Reading Comprehension",
     "prompt": "The example of the doctor is used to show that",
     "options": ["doctors are better forecasters than other experts.",
                 "expertise can consist in choosing what evidence to gather rather than in guessing outcomes.",
                 "medical tests are more reliable than clinical judgement.",
                 "long-range predictions are impossible in medicine."],
     "answer": 1,
     "explanation": ("The doctor 'is good because she knows which test to order and what the result "
                     "would rule out', and the point is that removing the test discards most of "
                     "what her expertise is. That is option B. A and D are not claimed. C inverts "
                     "the example, which is about the test being part of the expertise."),
     "shortcut": "An example is doing its job if you can state the claim it supports in one sentence.",
     "trap": "C sounds like a fair reading of the example's content but misses that the test is the expertise, not a rival to it."},
    {"passage": PASSAGE_4, "topic": "Reading Comprehension",
     "prompt": "According to the passage, the scoring rule used in such studies tends to",
     "options": ["reward forecasters who hedge their answers.",
                 "select for confidence rather than for calibration.",
                 "measure accuracy more precisely than confidence.",
                 "favour experts over non-experts."],
     "answer": 1,
     "explanation": ("The passage states that the rule 'rewards confidence and punishes hedging' "
                     "and so 'selects for the forecasters who are willing to commit', while "
                     "willingness to commit is negatively correlated with calibration. A is the "
                     "reverse. C and D are not claimed."),
     "shortcut": "Where the passage says a method selects for X, X is the answer.",
     "trap": "A inverts a single word - hedging is punished, not rewarded."},
    {"passage": PASSAGE_4, "topic": "Reading Comprehension",
     "prompt": "The phrase 'suspicion is a disposition, not a finding' implies that",
     "options": ["all suspicion of experts is irrational.",
                 "distrusting experts is a stance rather than a conclusion drawn from the studies.",
                 "the studies have been properly refuted.",
                 "experts should be trusted more than they are."],
     "answer": 1,
     "explanation": ("The author separates a general attitude of distrust from the specific, "
                     "limited result the studies actually establish. B states that separation. "
                     "A is too strong: the author shares some suspicion. C is not claimed - the "
                     "studies stand. D is not the author's recommendation."),
     "shortcut": "When an author distinguishes two things, the answer is the distinction.",
     "trap": "D is the natural opposite of distrust, but the author never argues for greater trust."},
    {"passage": PASSAGE_4, "topic": "Reading Comprehension",
     "prompt": "The author concedes that 'a great deal of long-range forecasting is worthless' in order to",
     "options": ["withdraw the earlier criticism of the studies.",
                 "show that the argument is not a defence of confident experts.",
                 "suggest the studies measured the wrong forecasters.",
                 "support the view that experts should not be consulted."],
     "answer": 1,
     "explanation": ("The concession appears immediately before 'None of this rescues the confident "
                     "expert, and it should not', so its function is to mark the limit of the "
                     "author's defence. A is wrong: the author's criticism is of the reception, "
                     "not of the studies' findings, which he accepts. C is a different point made "
                     "earlier. D is a conclusion the author explicitly does not draw."),
     "shortcut": "A concession placed just before 'none of this rescues X' exists to mark what the author is not defending.",
     "trap": "A reads like consistency with the studies, but the author never retracted his objection."},
    {"passage": PASSAGE_4, "topic": "Reading Comprehension",
     "prompt": "Which of the following best captures the author's conclusion?",
     "options": ["The studies are wrong and should be disregarded.",
                 "Forecasting is impossible beyond short horizons.",
                 "The studies are sound but their scope is much narrower than their reputation.",
                 "Expertise should be measured by outcomes alone."],
     "answer": 2,
     "explanation": ("The author accepts that the studies show something real and useful, and "
                     "insists only that it is narrower than the popular reading. That is option C. "
                     "A contradicts 'the effect is large' and 'the studies are right'. B is a "
                     "stronger claim than the passage makes. D is the practice the passage is "
                     "criticising."),
     "shortcut": "An author who grants the evidence and disputes the inference wants a narrower claim.",
     "trap": "A is tempting because the passage criticises the studies' reception, but the author defends the studies themselves."},
]

# --------------------------------------------------------------------------- #
# Vocabulary and idiom, set B: in context, near-miss distractors.
# --------------------------------------------------------------------------- #

VOCAB_B = [
    {"topic": "Vocabulary in Context",
     "prompt": "The witness's account was ___ : it changed in three small ways between the two hearings.",
     "options": ["capacious", "provisional", "vehement", "germane"],
     "answer": 1,
     "explanation": ("The colon supplies the definition - an account that changes is provisional, "
                     "held subject to revision. 'Capacious' means roomy and applies to space or "
                     "mind. 'Vehement' describes force of expression. 'Germane' means relevant, "
                     "which the sentence does not question."),
     "shortcut": "After a colon, the second clause defines the blank.",
     "trap": "All four are formal-sounding adjectives; only one names mutability."},
    {"topic": "Vocabulary in Context",
     "prompt": "Far from being ___, the committee's report was so guarded that its own members could not say what it recommended.",
     "options": ["opaque", "candid", "verbose", "partisan"],
     "answer": 1,
     "explanation": ("'Far from being X' means the rest of the sentence shows the opposite of X. The "
                     "report was so guarded that nobody could extract a recommendation, which is "
                     "the opposite of candid. 'Opaque' is what the report actually was, so it "
                     "cannot be the thing it is far from being. 'Verbose' concerns length and "
                     "'partisan' concerns bias."),
     "shortcut": "'Far from being X' means X is precisely what the sentence then denies.",
     "trap": "'Opaque' fits the sentence's meaning perfectly, which is exactly why it is wrong."},
    {"topic": "Vocabulary in Context",
     "prompt": "His manner in the interview was ___ rather than hostile: he asked hard questions without ever raising his voice.",
     "options": ["belligerent", "impassive", "persistent", "curt"],
     "answer": 2,
     "explanation": ("'Rather than hostile' excludes belligerence, and the clause after the colon "
                     "describes someone who keeps pressing without aggression, which is "
                     "persistent. 'Belligerent' is close to hostile and so cannot sit in the "
                     "contrast position. 'Impassive' means showing no feeling, which does not "
                     "explain the hard questions. 'Curt' means rudely brief."),
     "shortcut": "The word after 'rather than' rules out its synonyms in the blank.",
     "trap": "'Belligerent' is the natural partner of 'hostile', which is why it cannot go in the blank."},
    {"topic": "Idioms",
     "prompt": "The two teams had shared the same training ground for years and were ___ about each other's methods.",
     "options": ["in the dark", "at daggers drawn", "on a level playing field", "in each other's pockets"],
     "answer": 3,
     "explanation": ("'In each other's pockets' means too close, with no separation of interest, "
                     "which fits teams that have shared a ground for years. 'In the dark' means "
                     "uninformed, and the sentence says they knew each other's methods. 'At "
                     "daggers drawn' means in open enmity. 'On a level playing field' means fair "
                     "conditions, which is a different claim."),
     "shortcut": "Match the idiom to the situation described, not to the general topic of sport.",
     "trap": "'On a level playing field' is a sports idiom, which makes it feel right in a sentence about teams."},
    {"topic": "Idioms",
     "prompt": "When the funding was withdrawn, the project's lead ___ and submitted the same proposal to a different foundation.",
     "options": ["took the bull by the horns", "burnt her boats", "belled the cat", "went back to the drawing board"],
     "answer": 0,
     "explanation": ("'Took the bull by the horns' means confronted a difficulty directly and acted, "
                     "which is what resubmitting the proposal does. 'Burnt her boats' means "
                     "destroyed any possibility of retreat, and she kept her options. 'Belled the "
                     "cat' means took on a dangerous task on others' behalf. 'Went back to the "
                     "drawing board' means started again from scratch, and the proposal was reused "
                     "unchanged."),
     "shortcut": "Match the direction of the idiom: did she act, retreat, or start over?",
     "trap": "'Went back to the drawing board' is the idiom most associated with a setback, but the sentence says the proposal was resubmitted unchanged."},
    {"topic": "Vocabulary in Context",
     "prompt": "The historian is ___ about the attribution: she notes that three catalogues disagree and declines to pick one.",
     "options": ["dogmatic", "exhaustive", "circumspect", "dismissive"],
     "answer": 2,
     "explanation": ("Noting disagreement and declining to choose is caution, which is circumspect. "
                     "'Dogmatic' is the opposite - asserting without weighing evidence. "
                     "'Exhaustive' would describe a treatment that covers everything, and the "
                     "sentence describes a refusal rather than a survey. 'Dismissive' would mean "
                     "treating the question as unimportant, but she engages with it."),
     "shortcut": "Refusing to choose in the face of conflicting evidence is caution, not ignorance.",
     "trap": "'Exhaustive' sounds like good scholarship and is used of historians, but the sentence praises restraint."},
    {"topic": "Vocabulary in Context",
     "prompt": "The proposal was neither rejected nor approved; it was ___ until the next budget cycle.",
     "options": ["rescinded", "ratified", "deferred", "canvassed"],
     "answer": 2,
     "explanation": ("Being left undecided until a stated later date is deferral. 'Rescinded' means "
                     "cancelled, and 'ratified' means formally approved - both contradict 'neither "
                     "rejected nor approved'. 'Canvassed' means surveyed, which is an action taken "
                     "on a proposal, not a state it is left in."),
     "shortcut": "'Neither X nor Y; Z' means find the third state.",
     "trap": "'Rescinded' and 'ratified' are the two outcomes the sentence explicitly rules out."},
]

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

ERROR_B = [
    {
        "topic": "Error Correction",
        "prompt": (
            'Neither the supervisor nor the two technicians was responsible for the' 
            'missing files in the strongroom.'
        ),
        "options": [
            'were responsible for the missing files in the strongroom',
            'was responsible for the missing files in the strongroom',
            'was being responsible for the missing files in the strongroom',
            'were responsible of the missing files in the strongroom',
        ],
        "answer": 0,
        "explanation": (
            "'Neither ... nor' takes the verb of the subject nearer to it, which is" 
            "the plural 'technicians', so 'were responsible' is required. The first" 
            'alternative is the only one that makes the verb plural and keeps' 
            "'responsible for'."
        ),
        "shortcut": 'Neither/nor: the nearer subject decides the verb.',
        "trap": 'Agreeing with the first, singular subject is the natural reading and is wrong here.',
    },
    {
        "topic": "Error Correction",
        "prompt": (
            'A list of the candidates were published on the noticeboard on Monday' 
            'morning.'
        ),
        "options": [
            'was published on the noticeboard on Monday morning',
            'were published on the noticeboard on Monday morning',
            'were being published on the noticeboard on Monday morning',
            'was published over the noticeboard on Monday morning',
        ],
        "answer": 0,
        "explanation": (
            "'A list' is the subject and it is singular; 'of the candidates' is a" 
            "prepositional phrase modifying it. The verb must be 'was published'. The" 
            "plural 'candidates' sits immediately before the verb and is what" 
            "misleads. 'Over the noticeboard' is also wrong: things are published on" 
            'it.'
        ),
        "shortcut": 'Delete the prepositional phrase and read the subject against its verb.',
        "trap": 'The plural noun comes just before the verb, where agreement faults live.',
    },
    {
        "topic": "Error Correction",
        "prompt": (
            'Written in haste at the end of a long session, the letter contained' 
            'several errors that was obvious to the editor, who returned it within' 
            'the hour.'
        ),
        "options": [
            'that were obvious to the editor, who returned it within the hour',
            'that was obvious to the editor, who returned it within the hour',
            'which was obvious to the editor, who returned it within the hour',
            'that were obvious to the editor, which returned it within the hour',
        ],
        "answer": 0,
        "explanation": (
            "The relative clause refers to the plural 'errors', so it needs 'that" 
            "were'. The opening participial phrase is correctly attached: the letter" 
            'is what was written in haste, and it is the subject of the main clause.' 
            'The last alternative calls the editor a thing.'
        ),
        "shortcut": "Check the number of the noun the relative clause refers to, and keep 'who' for people.",
        "trap": 'The modifier looks dangling and is not, so the fault is in the second clause.',
    },
    {
        "topic": "Error Correction",
        "prompt": (
            'The two sets of figures do not agree, and the auditors has asked for the' 
            'underlying records.'
        ),
        "options": [
            'have asked for the underlying records',
            'has asked for the underlying records',
            'have asked after the underlying records',
            'have been asking after the underlying records',
        ],
        "answer": 0,
        "explanation": (
            "'The auditors' is plural and takes 'have asked'. 'Ask for something' is" 
            "the correct pairing; 'ask after' means to inquire about a person's" 
            "welfare. 'The two sets of figures do not agree' in the first clause is" 
            "already right, since 'sets' is the head noun."
        ),
        "shortcut": "Two things to check: the verb's number, and the preposition the verb takes.",
        "trap": "'Ask after' is fluent English, so it survives a reading that only checks agreement.",
    },
    {
        "topic": "Error Correction",
        "prompt": (
            'The head of the department, together with the three lecturers, have' 
            'agreed to supervise the new intake from July.'
        ),
        "options": [
            'has agreed to supervise the new intake from July',
            'have agreed to supervise the new intake from July',
            'have agreed to supervising the new intake from July',
            'has agreed for supervising the new intake from July',
        ],
        "answer": 0,
        "explanation": (
            "'Together with' is a parenthetical addition, not a conjunction, so the" 
            "subject remains the singular 'head' and the verb must be 'has agreed'." 
            "'Agree to do' takes the infinitive. Contrast 'the head and the three" 
            "lecturers have agreed', where the subject is genuinely compound."
        ),
        "shortcut": "'Together with', 'as well as' and 'along with' do not pluralise a subject.",
        "trap": 'Three more people are named immediately before the verb.',
    },
]

COMPLETION_B = [
    {"topic": "Paragraph Completion",
     "prompt": "Most school systems decide what to teach by committee, and committees converge on what can be agreed. ___. The topics that survive the process are usually the ones nobody objects to, and those are rarely the ones that change a student's mind.",
     "options": ["The result is a curriculum of the inoffensive.",
                 "Teachers are therefore paid less than they should be.",
                 "Textbooks have become more expensive in real terms.",
                 "Parents are usually excluded from the process."],
     "answer": 0,
     "explanation": ("The sentence after the blank explains that surviving topics are the ones "
                     "nobody objects to, which is the mechanism behind a claim about the result. "
                     "The blank must state that result. B, C and D are unrelated to the "
                     "explanation that follows."),
     "shortcut": "The sentence after the blank explains a mechanism; the blank summarises its effect.",
     "trap": "D concerns the committee and reads like a continuation of the first sentence, but the second sentence explains something else."},
    {"topic": "Paragraph Completion",
     "prompt": "Economists once assumed that a firm's costs fell steadily as it grew. ___. Beyond a certain size the layers of management needed to coordinate the work cost more than the scale saves, and the curve turns upward.",
     "options": ["That assumption is now known to be backwards for large firms.",
                 "Competition has reduced margins across the sector.",
                 "Accounting standards were revised in the 1990s.",
                 "Small firms are more innovative than large ones."],
     "answer": 0,
     "explanation": ("The sentence after the blank describes the curve turning upward beyond a "
                     "certain size, which contradicts steady decline. The blank must mark that "
                     "contrast. B, C and D do not connect to a claim about the shape of the cost "
                     "curve."),
     "shortcut": "If the next sentence states the opposite of what preceded the blank, the blank announces the reversal.",
     "trap": "D is a familiar claim about firm size and feels adjacent, but it is about innovation, not cost."},
    {"topic": "Paragraph Completion",
     "prompt": "A museum's labels are written by the people who know the objects best, which is not the same as the people who know the visitors. ___. A case note that answers a curator's question can leave a family of four standing in silence, and the fix is usually a sentence rather than a wall.",
     "options": ["The gap shows up most clearly in the case notes.",
                 "Museums should therefore employ fewer curators.",
                 "Visitors rarely read any label in full.",
                 "Object labels have become shorter since the 1970s."],
     "answer": 0,
     "explanation": ("The sentence after the blank gives a concrete instance of curators' and "
                     "visitors' questions diverging, so the blank must announce that this "
                     "divergence is visible in the labels. B is a staffing recommendation the "
                     "paragraph does not support. C and D are not what the follow-on illustrates."),
     "shortcut": "The follow-on gives an example, so the blank must name the category the example belongs to.",
     "trap": "C sounds like visitor research and so feels consistent, but the follow-on shows visitors unable to use a label rather than unwilling to read one."},
    {"topic": "Paragraph Completion",
     "prompt": "The advice to 'write what you know' has survived because it is easy to say and hard to disprove. ___. A novelist who has never left her county can write a convincing voyage if she has read enough, and a novelist who has sailed one may still write it badly.",
     "options": ["It is nevertheless the most useful rule for beginners.",
                 "As a rule about evidence it turns out to be almost empty.",
                 "Most novels are in fact autobiographical.",
                 "Publishers prefer writers with unusual biographies."],
     "answer": 1,
     "explanation": ("The follow-on gives two cases in which experience and convincing writing come "
                     "apart, which shows the rule does not predict anything. The blank must "
                     "therefore say the rule is uninformative. A endorses the rule, which the "
                     "evidence then contradicts. C and D are not claimed."),
     "shortcut": "Two examples that break a rule mean the blank said the rule does not predict.",
     "trap": "A sounds balanced and generous, but the two examples that follow refute it."},
]

MULTI_B = [
    {"topic": "Sentence Completion",
     "prompt": "The new edition is ___ rather than ___: it corrects the errors of the first printing without adding a single new chapter.",
     "options": ["expanded ... corrected", "revised ... enlarged", "enlarged ... revised", "abridged ... corrected"],
     "answer": 1,
     "explanation": ("The clause after the colon separates what the edition did - correcting errors "
                     "- from what it did not do, which was grow. So the first blank is revised and "
                     "the second enlarged. A reverses the order. C is the same pair the wrong way "
                     "round. D's 'abridged' means shortened, which is not the same as unchanged "
                     "in length."),
     "shortcut": "Map each blank to a clause of the explanation, in order.",
     "trap": "A and C contain the right two words and the wrong order."},
    {"topic": "Sentence Completion",
     "prompt": "Far from being ___, the reforms were so ___ that the opposition claimed credit for them.",
     "options": ["radical ... modest", "modest ... conciliatory", "popular ... radical", "hasty ... deliberate"],
     "answer": 1,
     "explanation": ("'Far from being X' means the second half proves the opposite of X. Opposition "
                     "claiming credit indicates a conciliatory package, so the blank it is set "
                     "against is modest. A pairs radical with modest but then calls the reforms "
                     "modest in the second blank too, collapsing the contrast. C and D do not "
                     "produce the relation the sentence needs."),
     "shortcut": "'Far from being X, it was Y' makes X and Y opposites.",
     "trap": "A looks like a clean opposition but puts the same direction in both blanks."},
    {"topic": "Sentence Completion",
     "prompt": "The survey's sample was ___ but not ___: it was drawn from every district, though only eleven households responded in each.",
     "options": ["representative ... large", "large ... representative", "random ... anonymous", "careful ... accurate"],
     "answer": 0,
     "explanation": ("The clause after the colon gives coverage of every district, which is what "
                     "makes a sample representative, and eleven households per district, which is "
                     "what makes it small. So the first blank is representative and the second "
                     "large. B swaps them. C and D do not follow from the explanation."),
     "shortcut": "Each half of the explanation maps to one blank, in order.",
     "trap": "B uses the same two words with the order reversed and reads almost as well."},
    {"topic": "Sentence Completion",
     "prompt": "Her memoir is ___ rather than ___: it records what happened without ever telling you what to feel about it.",
     "options": ["reported ... interpreted", "interpreted ... reported", "vivid ... accurate", "candid ... guarded"],
     "answer": 0,
     "explanation": ("'Rather than' demands opposites, and the colon defines them: recording what "
                     "happened is report, and telling the reader what to feel is interpretation. So "
                     "reported comes first. C is not a pair of opposites, so it cannot fill the "
                     "frame. D is a pair of opposites but neither matches the definition given."),
     "shortcut": "In an 'X rather than Y' frame, both options must be opposites and must match the definition.",
     "trap": "D is a genuine opposition and tempts because memoirs are often judged on candour, but the colon defines something else."},
    {"topic": "Sentence Completion",
     "prompt": "The bridge's design was ___ in ambition and ___ in execution: it proposed to span a kilometre and was finished four years late and over budget.",
     "options": ["modest ... flawless", "vast ... flawed", "vast ... flawless", "narrow ... flawed"],
     "answer": 1,
     "explanation": ("The colon maps the blanks onto the two clauses: spanning a kilometre is vast "
                     "in ambition, and finishing late and over budget is flawed in execution. A "
                     "reverses the first blank. C gets the ambition right and then contradicts the "
                     "delay. D's 'narrow' contradicts the kilometre span."),
     "shortcut": "Two clauses after a colon map to the two blanks in order.",
     "trap": "C matches the first half well, which makes the second half easy to skim."},
    {"topic": "Sentence Completion",
     "prompt": "The objection was ___ rather than ___: it did not deny the finding, but it showed that the method could not have produced it.",
     "options": ["methodological ... substantive", "substantive ... methodological", "hostile ... technical", "minor ... serious"],
     "answer": 0,
     "explanation": ("'Rather than' demands opposites, and the clause after the colon rules out a "
                     "denial of the finding while asserting a problem with the method. That makes "
                     "the objection methodological rather than substantive. B reverses it. C and D "
                     "are not opposites of the kind the sentence defines."),
     "shortcut": "The clause after the colon tells you which of the pair belongs first.",
     "trap": "C contains 'technical', which is close to methodological, but 'hostile' does not match the definition."},
]

CONVERSATION_B = (
    "The following exchange is taken from a planning meeting about whether to allow a "
    "supermarket to open on the edge of a town centre.\n\n"
    "OFFICER: The application is for a store of two thousand square metres on the "
    "ring road, with four hundred parking spaces. The applicant's traffic assessment "
    "predicts a four per cent increase in peak-hour movements.\n\n"
    "COUNCILLOR HAYES: Four per cent of what, and measured when? I am not being "
    "difficult. The last assessment we saw counted movements in the school holidays "
    "and concluded there was no problem.\n\n"
    "APPLICANT: The count was taken over six weeks in term time, and the raw data is "
    "in appendix three. I accept that the modelling of the junction is optimistic. "
    "What I would say is that the store also removes about a third of the car trips "
    "that currently drive into the centre to shop, because those shoppers would stop "
    "at the ring road instead.\n\n"
    "COUNCILLOR HAYES: Then we are being asked to trade a certain increase in traffic "
    "for an uncertain reduction. I would want the reduction modelled before I could "
    "weigh the two, and at the moment only one side of the ledger has been modelled.\n\n"
    "OFFICER: I can ask for that. It would add six weeks to the determination period "
    "and the applicant is entitled to a decision within thirteen.\n\n"
    "COUNCILLOR HAYES: Then I would rather have the six weeks than the precedent."
)

CONVERSATION_QUESTIONS_B = [
    {"topic": "Conversation Analysis",
     "prompt": "Councillor Hayes's objection is essentially that",
     "options": ["the traffic figures are fabricated.",
                 "only the costs of the scheme have been modelled, not its benefits.",
                 "the store is too large for the site.",
                 "the applicant has missed the determination deadline."],
     "answer": 1,
     "explanation": ("Hayes's final substantive turn states the objection precisely: 'only one "
                     "side of the ledger has been modelled'. A is stronger than her position - "
                     "she questions the method, and the applicant concedes the modelling is "
                     "optimistic. C is never raised. D is the officer's point, not hers."),
     "shortcut": "Look for the speaker's own summary sentence; it usually states the objection in one line.",
     "trap": "A is available in her opening challenge, but she explicitly says she is not being difficult and the applicant concedes her point."},
    {"topic": "Conversation Analysis",
     "prompt": "The applicant's position changes during the exchange in that he",
     "options": ["withdraws the application.",
                 "concedes a weakness in the modelling and introduces a countervailing benefit.",
                 "agrees that the store should be smaller.",
                 "accepts that the count was taken in the school holidays."],
     "answer": 1,
     "explanation": ("He concedes 'the modelling of the junction is optimistic' and then offers the "
                     "reduction in centre-bound trips. That is a concession followed by an offset. "
                     "A and C do not happen. D is exactly what he denies in his first sentence."),
     "shortcut": "'I accept that ... What I would say is ...' is the concession-plus-offset pattern.",
     "trap": "D is what Hayes implies and what the applicant explicitly refutes."},
    {"topic": "Conversation Analysis",
     "prompt": "The officer's contribution to the exchange is mainly to",
     "options": ["support the application.",
                 "supply the procedural constraint that shapes the decision.",
                 "agree with Councillor Hayes's reasoning.",
                 "correct the applicant's traffic figures."],
     "answer": 1,
     "explanation": ("The officer reports the application's contents, then notes that the extra "
                     "modelling would add six weeks against a thirteen-week limit. That is a "
                     "procedural fact, offered without a view on the merits. A and C would commit "
                     "the officer to a side. D is Hayes's concern, not the officer's."),
     "shortcut": "An official who states timelines and entitlements is supplying procedure, not opinion.",
     "trap": "The officer's final line sounds like agreement, but it states what can be done, not what should be."},
    {"topic": "Conversation Analysis",
     "prompt": "Which of the following, if true, would most strengthen Councillor Hayes's position?",
     "options": ["Similar stores elsewhere have reduced town-centre footfall by more than a third.",
                 "The applicant has completed other developments on time.",
                 "The traffic count was taken over six weeks in term time.",
                 "The determination period can be extended by agreement."],
     "answer": 0,
     "explanation": ("Hayes wants to weigh a certain cost against an uncertain benefit. Evidence "
                     "that the claimed benefit does not materialise - and that the cost to the "
                     "centre is larger - supports treating only the cost as established. B is "
                     "irrelevant to traffic. C is the applicant's claim and concedes nothing to "
                     "her. D helps the officer's procedural route, not her substantive point."),
     "shortcut": "Strengthen the specific claim, not the general scepticism.",
     "trap": "C looks like supporting evidence because it confirms a fact in dispute, but that fact is the applicant's own."},
    {"topic": "Conversation Analysis",
     "prompt": "Hayes's remark 'I am not being difficult' functions to",
     "options": ["concede that her objection is minor.",
                 "signal that her challenge is procedural rather than obstructive.",
                 "withdraw the request for the traffic data.",
                 "suggest the officer has misled the meeting."],
     "answer": 1,
     "explanation": ("The phrase precedes a request for the basis of the figures, and it exists to "
                     "separate a demand for evidence from an attempt to delay. That is option B. "
                     "A understates it - she presses the point through the meeting. C is the "
                     "opposite of what she does. D would be an accusation, and she makes none."),
     "shortcut": "A disclaimer about motive usually marks a distinction between method and obstruction.",
     "trap": "A is tempting because the phrase sounds conciliatory, but she does not concede anything."},
    {"topic": "Conversation Analysis",
     "prompt": "The disagreement between Hayes and the applicant is best described as a dispute about",
     "options": ["whether the store should be built.",
                 "which effects must be evidenced before a decision is taken.",
                 "who is entitled to decide the application.",
                 "whether traffic counts are ever reliable."],
     "answer": 1,
     "explanation": ("Neither party argues the store should not be built as such; the argument is "
                     "about whether the reduction in trips must be modelled before the trade can "
                     "be weighed. That is a dispute about the standard of evidence. C is settled "
                     "by the officer's reference to the determination period. D is far broader "
                     "than either speaker claims."),
     "shortcut": "When both sides accept the facts and argue about proof, the dispute is evidential.",
     "trap": "A is the question the meeting nominally decides, but neither speaker argues it on the merits."},
]

JUMBLES_B = [
    {"topic": "Para-jumbles",
     "prompt": ("The sentences below belong to one paragraph. Type the order as a single five-digit string.\n\n1. The county therefore declined to widen it, on the grounds that the cost could not be justified.\n2. The bridge was designed to carry carts, and it carried them for a century.\n3. It survives today as a footpath, which is the only reason it survives at all.\n4. When it was built, the river it crossed was the busiest crossing point in the county.\n5. By the time motor traffic arrived, the road had been rerouted twice and the bridge carried almost nothing."),
     "answerText": "42513",
     "explanation": ("Sentence 4 gives the original circumstance and opens, since 'When it was built' needs no antecedent. Sentence 2 follows with what the design was for. Sentence 5 advances the chronology and introduces the change in traffic, and 'the bridge' and 'the road' refer back to 2. Sentence 1 gives the decision that follows from 5, and 'therefore' requires 5 immediately before it. Sentence 3 closes with the present outcome, and 'it survives ... which is the only reason it survives' is a summary that must come last. Order: 4 2 5 1 3."),
     "shortcut": "Find the sentence that can only be a conclusion, then check the referents behind it.",
     "trap": "Sentence 2 reads like an opening because it names the bridge, but 'When it was built' must come first."},
    {"topic": "Para-jumbles",
     "prompt": ("The sentences below belong to one paragraph. Type the order as a single five-digit string.\n\n1. A preprint claiming that a common additive affected sleep was posted last spring.\n2. Two journals then declined it, citing the impossibility of finding impartial reviewers.\n3. That difficulty was itself a consequence of the coverage, not of the science.\n4. By the time a reviewer was found, the original authors had withdrawn it.\n5. The finding was reported in three newspapers before the paper had been reviewed."),
     "answerText": "15234",
     "explanation": ("Sentence 1 introduces the preprint and opens. Sentence 5 reports the publicity, which must follow the thing publicised. Sentence 2 gives the consequence for publication, and 'then' marks the sequence after coverage. Sentence 3 explains why reviewers were hard to find, and 'That difficulty' refers only to 2. Sentence 4 closes the story with the withdrawal, and 'By the time a reviewer was found' concludes the sequence begun in 2. Order: 1 5 2 3 4."),
     "shortcut": "'That difficulty' and 'then' are forward references: each pins the sentence before it.",
     "trap": "Sentence 2 reads like the end of the story, but 4 depends on it having happened."},
    {"topic": "Para-jumbles",
     "prompt": ("The sentences below belong to one paragraph. Type the order as a single five-digit string.\n\n1. What both cities did, in effect, was buy the consent of the group that would otherwise have blocked the scheme.\n2. Almost every city that has tried to price road use has met the same objection.\n3. Stockholm and London both answered it by exempting certain vehicles and recycling the revenue into public transport.\n4. The charge falls hardest on drivers who cannot change when they travel.\n5. The objection is real, and it is the reason several schemes have been abandoned."),
     "answerText": "24531",
     "explanation": ("Sentence 2 states the pattern and opens. Sentence 4 specifies the objection the pattern produces, so it follows immediately. Sentence 5 assesses the objection - real, and fatal in several cases - which must come before the examples that answered it. Sentence 3 introduces those examples, and 'it' refers to the objection just discussed. Sentence 1 interprets the examples, and 'What both cities did' needs both named. Order: 2 4 5 3 1."),
     "shortcut": "'Both cities' forces the sentence with two named cities to precede it.",
     "trap": "Sentence 5 sounds like a conclusion and tempts you to place it near the end."},
    {"topic": "Para-jumbles",
     "prompt": (
         "The sentences below belong to one paragraph. Type the order as a "
         "single five-digit string.\n"
         "\n"
         "1. The sentence says that the library will acquire such media where"
         " the medium is stable.\n"
         "2. The library's collection policy was written in 1954 and has been"
         " amended once.\n"
         "3. In practice the policy has been read to exclude everything "
         "published on a disk.\n"
         "4. That amendment, in 1988, added a single sentence about "
         "electronic media.\n"
         "5. Nobody has ever defined what stable means in this context."
     ),
     "answerText": "24153",
     "explanation": ((
         "The paragraph proceeds strictly by anaphora, each sentence picking "
         "up the last thing mentioned: the policy, then 'That amendment', "
         "then 'The sentence', then the undefined word 'stable', then the "
         "practical reading. Any other order leaves a pronoun or a definite "
         "article with no antecedent, so the natural order is the only valid "
         "one. Order: 2 4 1 5 3."
     )),
     "shortcut": "If every sentence after the first starts with a referring phrase, the order is fixed.",
     "trap": "The apparent ease invites a search for a trick; here the text is genuinely sequential."},
    {"topic": "Para-jumbles",
     "prompt": (
         "The sentences below belong to one paragraph. Type the order as a single five-digit string.\n\n1. A language with no written form is not thereby a language with no history.\n2. Those accounts are the problem, because they were made by outsiders with their own purposes.\n3. Its history is carried in loanwords, in place names, and in the accounts of the people who tried to write it down.\n4. It is a poor method, and it is not a reason to say the history does not exist.\n5. Reading them against each other is the only method available."
     ),
     "answerText": "13254",
     "explanation": ((
         "Sentence 1 makes the claim and opens. Sentence 3 lists where the history lives, which elaborates on 1. Sentence 2 turns on 'Those accounts', which can only refer to 3's accounts. Sentence 5 proposes the method, and 'them' refers to 2's accounts. Sentence 4 evaluates that method and restates the opening claim, which is what closes a paragraph of this shape. Order: 1 3 2 5 4."
     )),
     "shortcut": "'Those' and 'them' both point back at the same noun, which fixes three gaps at once.",
     "trap": "Sentence 5 looks like a conclusion, but 4 comments on it and must follow."},
]

RC_B = RC_SET_B
