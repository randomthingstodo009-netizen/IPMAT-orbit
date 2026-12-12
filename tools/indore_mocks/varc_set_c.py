"""Verbal set C, for Indore-pattern Mock 05.

Written last and deliberately different in subject from set A (state capacity)
and set B (libraries, expert prediction): this one is about measurement,
translation and mapping, so no passage or stem can overlap either.
"""

PASSAGE_5 = (
    "The first maps of a coastline were made by people who could not see it from "
    "above, and the errors they left are therefore informative. A surveyor "
    "walking a shore records distance along the path he walked; a map needs "
    "distance across the page. The two are not the same quantity wherever the "
    "coast bends, and the discrepancy grows with every headland. What survives "
    "in an old chart is not a picture of the coast but a record of the route "
    "somebody took along it.\n\n"
    "This is why the history of cartography is less a history of instruments "
    "than a history of decisions about what to leave out. A map that reproduced "
    "everything would be useless at the scale of the page, and the choice of "
    "what to omit is made by whoever is paying. Harbour charts mark depths and "
    "omit hills, because a ship needs one and not the other; parish maps mark "
    "boundaries and omit depths, because a tithe does not float. Neither is "
    "wrong. They answer different questions, and the answers are not "
    "interchangeable.\n\n"
    "The mistake, and it is a common one in the reading of old maps, is to treat "
    "the omissions as ignorance. A chart with no hills is not a chart by "
    "somebody who had not noticed hills. It is a chart by somebody who had "
    "decided, or been told, that hills did not matter to the question in hand. "
    "Reading the omission as a gap in knowledge rather than a judgement about "
    "relevance turns a document about priorities into a document about "
    "stupidity, and it flatters the reader at the expense of the source.\n\n"
    "The practical consequence is that an old map can only be compared with a "
    "modern one after you know what each was for. Put a harbour chart beside a "
    "satellite image and the chart will look wrong everywhere the image is "
    "detailed, which tells you nothing except that the two were answering "
    "different questions. Put it beside another harbour chart and it becomes "
    "legible, including its errors, because now the questions match."
)

PASSAGE_6 = (
    "Nobody who has tried to translate a legal document believes that "
    "translation is a matter of substituting words. The interesting question is "
    "what a translator does when the target language has no institution "
    "corresponding to the source's term, and the honest answer is that the "
    "translator stops translating and starts explaining.\n\n"
    "Consider a word for a kind of landholding that carries obligations no "
    "other legal system recognises. There is no equivalent because there is no "
    "equivalent institution. The translator has three options and they are all "
    "lossy in different directions. A near-neighbour term imports the target "
    "system's assumptions along with its vocabulary, which is a quiet way of "
    "rewriting the source. A literal calque produces a word nobody can act on. "
    "A descriptive gloss is accurate and unusable in a contract, because a "
    "contract cannot run to a paragraph every time it names the thing.\n\n"
    "What translators actually do is choose per document rather than per word, "
    "and the choice is governed by what the translation is for. A statute "
    "destined for a court needs a term the court can operate, and will accept "
    "the imported assumptions as the price of usability. A scholarly edition "
    "needs the assumptions visible, and will accept a gloss. The same word in "
    "the same source text will therefore come out differently in the two, and "
    "this is not inconsistency. It is the only way either translation can be "
    "correct.\n\n"
    "The corollary is uncomfortable for anyone who wants a single authoritative "
    "version. There is no version that is correct for all purposes, because "
    "correctness here is relative to a use. What can be demanded is that the "
    "translator say which use was served, so that the reader knows what has "
    "been traded away. A translation that hides its own choices is worse than "
    "one that makes the wrong choice openly."
)

RC_SET_C = [
    {"passage": PASSAGE_5, "topic": "Reading Comprehension",
     "prompt": "The author's claim about early coastal maps is that they",
     "options": ["record the route of the surveyor rather than the shape of the coast.",
                 "were drawn by people who had never seen the sea.",
                 "are more accurate than they are usually thought to be.",
                 "were produced without any instruments at all."],
     "answer": 0,
     "explanation": ("The passage's own formulation is that what survives 'is not a picture "
                     "of the coast but a record of the route somebody took along it'. That is "
                     "option A. B distorts 'could not see it from above', which is about the "
                     "absence of aerial view. C and D are not claimed; the author says the "
                     "errors are informative, not that the maps are accurate."),
     "shortcut": "Distinguish 'could not see it from above' from 'had never seen it'.",
     "trap": "B is a natural misreading of the opening clause, which is about viewpoint, not ignorance."},
    {"passage": PASSAGE_5, "topic": "Reading Comprehension",
     "prompt": "According to the passage, the discrepancy between path distance and map distance",
     "options": ["is caused by faulty instruments.",
                 "increases wherever the coast deviates from a straight line.",
                 "is constant along any one coastline.",
                 "was eliminated by the invention of the theodolite."],
     "answer": 1,
     "explanation": ("The passage says the two quantities differ 'wherever the coast bends' "
                     "and 'the discrepancy grows with every headland'. That is option B. A is "
                     "explicitly rejected later, where the author says the history is not a "
                     "history of instruments. C contradicts 'grows with every headland'. D is "
                     "never mentioned."),
     "shortcut": "Where the passage states a relation ('grows with'), answer from the relation.",
     "trap": "C sounds like the conservative reading of a technical claim but is the opposite of what is said."},
    {"passage": PASSAGE_5, "topic": "Reading Comprehension",
     "prompt": "The harbour chart and the parish map are offered as examples of",
     "options": ["maps that are inaccurate in different ways.",
                 "documents produced for different questions, neither being wrong.",
                 "the declining standards of early map-making.",
                 "the influence of the church on cartography."],
     "answer": 1,
     "explanation": ("The passage says of the two that 'Neither is wrong. They answer "
                     "different questions, and the answers are not interchangeable'. That is "
                     "option B. A concedes error the author denies. C and D import concerns the "
                     "passage does not raise; the church appears only as the source of tithes."),
     "shortcut": "When an author says of two examples 'neither is wrong', the example is about difference, not error.",
     "trap": "A is tempting because the passage does discuss omissions, but it treats them as choices rather than faults."},
    {"passage": PASSAGE_5, "topic": "Reading Comprehension",
     "prompt": "The author describes treating omissions as ignorance as a mistake because it",
     "options": ["underestimates how much early map-makers knew, when the surviving "
                 "pilots show that they knew a great deal about the coasts they sailed.",
                 "converts a record of priorities into a charge of stupidity and flatters the reader.",
                 "prevents the maps from being used at all, since a map whose gaps are read "
                 "as failure tells a later navigator nothing he can act on.",
                 "ignores the role of the paying patron, whose interests decided which "
                 "stretches of coast were drawn and which were left blank."],
     "answer": 1,
     "explanation": ("The passage says this reading 'turns a document about priorities into a "
                     "document about stupidity, and it flatters the reader at the expense of the "
                     "source'. Option B restates that. A is close but incomplete: the author's "
                     "objection is to what the misreading does to the document, not only to the "
                     "estimate of knowledge. C is too strong. D names a factor from paragraph two "
                     "but not the stated reason."),
     "shortcut": "The sentence carrying the judgement usually states the reason in the same clause.",
     "trap": "A is true to the passage's sympathies but misses the 'flatters the reader' half of the objection."},
    {"passage": PASSAGE_5, "topic": "Reading Comprehension",
     "prompt": "The final paragraph's advice can best be summarised as",
     "options": ["old maps should not be compared with modern ones.",
                 "comparisons are meaningful only between maps answering the same question.",
                 "satellite imagery has made old charts obsolete.",
                 "harbour charts are the most reliable early maps."],
     "answer": 1,
     "explanation": ("The paragraph says an old map can be compared with a modern one only "
                     "after you know what each was for, and that the chart becomes legible "
                     "beside another harbour chart 'because now the questions match'. Option B "
                     "states the condition. A is stronger than the passage: comparison is "
                     "possible, just conditional. C and D are not claimed."),
     "shortcut": "'Only after you know X' is a condition, not a prohibition.",
     "trap": "A is the tempting over-reading of a sentence that restricts rather than forbids."},
    {"passage": PASSAGE_5, "topic": "Reading Comprehension",
     "prompt": "Which of the following would the author most likely accept?",
     "options": ["A map's omissions reveal what its maker was asked to record.",
                 "A map containing every feature would be the most useful.",
                 "Accuracy is the only measure of a map's worth.",
                 "Early map-makers made errors mainly from carelessness."],
     "answer": 0,
     "explanation": ("The passage says the choice of what to omit 'is made by whoever is "
                     "paying', so omissions record the purpose. Option A follows. B is "
                     "contradicted: such a map 'would be useless at the scale of the page'. C "
                     "is contradicted by the argument that relevance governs. D is the "
                     "misreading the passage attacks."),
     "shortcut": "An 'accept' question is answered by the passage's own causal claim about omission.",
     "trap": "B sounds like an ideal of completeness, which the passage treats as a practical impossibility."},

    {"passage": PASSAGE_6, "topic": "Reading Comprehension",
     "prompt": "The author's main point about legal translation is that",
     "options": ["it is impossible between legal systems with different institutions.",
                 "correctness is relative to the use the translation will serve.",
                 "literal translation is always preferable to paraphrase.",
                 "translators should standardise terminology across documents."],
     "answer": 1,
     "explanation": ("The passage says 'correctness here is relative to a use' and that the "
                     "same word comes out differently in a statute and a scholarly edition "
                     "'and this is not inconsistency'. Option B. A overstates: the passage says "
                     "the options are lossy, not that translation is impossible. C and D are "
                     "both rejected in the last two paragraphs."),
     "shortcut": "An author who says 'this is not inconsistency' is relativising correctness.",
     "trap": "A follows from 'there is no equivalent', but the passage goes on to describe how translators cope."},
    {"passage": PASSAGE_6, "topic": "Reading Comprehension",
     "prompt": "The three options open to a translator are described as",
     "options": ["equally acceptable.",
                 "lossy in different directions.",
                 "arranged in order of increasing accuracy.",
                 "available only for statutes."],
     "answer": 1,
     "explanation": ("The passage says 'they are all lossy in different directions'. A "
                     "contradicts 'all lossy'. C is wrong because the passage refuses to rank "
                     "them, choosing instead by purpose. D is wrong because the statute is one "
                     "of two uses discussed."),
     "shortcut": "Where an author lists options and then characterises them in one clause, quote the clause.",
     "trap": "The passage does say one option is accurate, which tempts a reading that they are ranked."},
    {"passage": PASSAGE_6, "topic": "Reading Comprehension",
     "prompt": "A near-neighbour term is objectionable because it",
     "options": ["is difficult to pronounce.",
                 "carries the target system's assumptions into the source.",
                 "cannot be found in a dictionary.",
                 "is always longer than the original."],
     "answer": 1,
     "explanation": ("The passage says a near-neighbour term 'imports the target system's "
                     "assumptions along with its vocabulary, which is a quiet way of rewriting "
                     "the source'. Option B. C and D are not claimed. A is not mentioned at all."),
     "shortcut": "Follow the appositive: 'which is a quiet way of...' explains the objection.",
     "trap": "C is plausible because unusual terms are hard to look up, but the passage's reason is conceptual."},
    {"passage": PASSAGE_6, "topic": "Reading Comprehension",
     "prompt": "According to the passage, a descriptive gloss is unsuitable for a contract because",
     "options": ["it is less accurate than a calque.",
                 "a contract cannot expand the term into a paragraph at every mention.",
                 "courts refuse to read glosses.",
                 "the source language has no equivalent institution."],
     "answer": 1,
     "explanation": ("The gloss 'is accurate and unusable in a contract, because a contract "
                     "cannot run to a paragraph every time it names the thing'. Option B. A "
                     "inverts the passage, which calls the gloss accurate. C is not claimed; the "
                     "passage says the court needs an operable term. D is the underlying "
                     "problem, not the reason the gloss fails in a contract."),
     "shortcut": "'Because' after a judgement supplies the answer directly.",
     "trap": "D is true of the situation as a whole, which makes it feel like the explanation."},
    {"passage": PASSAGE_6, "topic": "Reading Comprehension",
     "prompt": "The phrase 'a quiet way of rewriting the source' suggests that the translator who uses a near-neighbour term",
     "options": ["is aware of altering the text and says so.",
                 "alters the text without the alteration being visible as one.",
                 "deliberately misrepresents the original.",
                 "has misunderstood the source institution."],
     "answer": 1,
     "explanation": ("'Quiet' is doing the work: the substitution looks like ordinary "
                     "translation, so the rewriting of the source's assumptions is not flagged. "
                     "Option B. A says the opposite of quiet. C overstates, since the translator "
                     "may be choosing usability rather than deceiving. D is a possibility the "
                     "passage does not assert."),
     "shortcut": "When an author calls something 'quiet', the point is that it is not audible as a change.",
     "trap": "C follows from 'rewriting', but the passage's objection is that the rewriting is concealed rather than deliberate."},
    {"passage": PASSAGE_6, "topic": "Reading Comprehension",
     "prompt": "The author's final demand of a translator is that the translator",
     "options": ["choose the same option in every document.",
                 "disclose which use the translation was written to serve.",
                 "avoid translating institutional terms altogether.",
                 "produce a single authoritative version."],
     "answer": 1,
     "explanation": ("The closing sentence asks 'that the translator say which use was served, "
                     "so that the reader knows what has been traded away'. Option B. A "
                     "contradicts the argument for choosing per document. C is not proposed. D "
                     "is the demand the passage calls uncomfortable and impossible."),
     "shortcut": "A final sentence beginning 'What can be demanded' states the requirement.",
     "trap": "D is the thing readers want, which is exactly what the passage says cannot be had."},
]

VOCAB_C = [
    {"topic": "Vocabulary in Context",
     "prompt": "The editor's note was ___ : it corrected the date without acknowledging that the article had been wrong.",
     "options": ["disinterested", "perfunctory", "exhaustive", "cordial"],
     "answer": 1,
     "explanation": ("The colon explains the note: a date fixed and nothing acknowledged. That is "
                     "perfunctory, done as a routine formality. 'Disinterested' means impartial, "
                     "which is a virtue the sentence is not describing. 'Exhaustive' is the "
                     "opposite of what is described, and 'cordial' concerns warmth."),
     "shortcut": "The clause after the colon defines the blank; match it literally.",
     "trap": "'Disinterested' is often confused with 'uninterested', and neither fits."},
    {"topic": "Vocabulary in Context",
     "prompt": "The evidence was ___ : three separate laboratories reached the same result without knowing of each other.",
     "options": ["anecdotal", "circumstantial", "corroborated", "contested"],
     "answer": 2,
     "explanation": ("Independent laboratories reaching the same result is corroboration. "
                     "'Anecdotal' means based on isolated reports, which is the opposite of three "
                     "labs. 'Circumstantial' describes indirect inference, and the sentence "
                     "describes direct replication. 'Contested' would mean disputed."),
     "shortcut": "Independent agreement is corroboration, whatever the field.",
     "trap": "'Anecdotal' and 'circumstantial' are both evidence words, so they feel at home in the sentence."},
    {"topic": "Vocabulary in Context",
     "prompt": "His refusal was ___ rather than rude: he simply said he would not discuss it and changed the subject.",
     "options": ["abrupt", "tactful", "grudging", "vehement"],
     "answer": 1,
     "explanation": ("'Rather than rude' demands the opposite of rudeness, and the clause after "
                     "the colon shows a refusal delivered without offence, which is tactful. "
                     "'Abrupt' is close to rude and so cannot occupy the contrast position. "
                     "'Grudging' means reluctant, and nothing suggests reluctance. 'Vehement' "
                     "means forceful, which the calm refusal contradicts."),
     "shortcut": "The word after 'rather than' excludes its own synonyms from the blank.",
     "trap": "'Abrupt' describes the brevity accurately, which is why it cannot be the contrast to rudeness."},
    {"topic": "Idioms",
     "prompt": "The committee's report was long on diagnosis and ___ on remedies: it identified every failing and proposed nothing.",
     "options": ["long", "short", "silent", "generous"],
     "answer": 1,
     "explanation": ("The frame is 'long on X and ___ on Y', with the colon establishing that "
                     "the remedies were absent, so the idiom requires 'short'. 'Long' would "
                     "repeat the frame. 'Silent on' is possible in ordinary English but breaks "
                     "the paired idiom the sentence sets up. 'Generous on remedies' contradicts "
                     "the colon."),
     "shortcut": "A paired frame of the form 'long on X and ___ on Y' fixes the second word.",
     "trap": "'Silent on' is idiomatic and fits the meaning, but the paired construction requires its partner."},
    {"topic": "Idioms",
     "prompt": "Rather than settle the question, the new evidence only ___ : both sides now had material to cite.",
     "options": ["muddied the waters", "turned the tide", "cleared the air", "held the fort"],
     "answer": 0,
     "explanation": ("'Muddied the waters' means made a situation less clear, which is what "
                     "supplying both sides with material does. 'Turned the tide' means reversed "
                     "the outcome. 'Cleared the air' means resolved tension, contradicting the "
                     "colon. 'Held the fort' means maintained a position in someone's absence."),
     "shortcut": "Match the idiom to the effect described after the colon: more material for both sides.",
     "trap": "'Cleared the air' is the idiom one expects after 'rather than settle', which makes it the wrong choice."},
    {"topic": "Vocabulary in Context",
     "prompt": "The two accounts are not contradictory so much as ___ : each is accurate within its own terms.",
     "options": ["redundant", "commensurable", "incommensurable", "derivative"],
     "answer": 2,
     "explanation": ("The clause after the colon says each is accurate 'within its own terms', "
                     "which is the mark of accounts that cannot be measured against each other: "
                     "incommensurable. 'Commensurable' is the exact opposite and is the trap. "
                     "'Redundant' would mean repeating one another, and 'derivative' would mean "
                     "one copied the other."),
     "shortcut": "'Not X so much as Y' puts Y in the blank, and the colon describes Y.",
     "trap": "'Commensurable' differs from the answer by two letters and reverses the meaning."},
    {"topic": "Vocabulary in Context",
     "prompt": "The plan was ___ from the start: it depended on a supplier who had already gone out of business.",
     "options": ["viable", "doomed", "ambitious", "provisional"],
     "answer": 1,
     "explanation": ("A plan resting on a supplier that no longer exists cannot succeed, so it "
                     "was doomed from the start. 'Viable' is the opposite. 'Ambitious' concerns "
                     "scale rather than impossibility, and 'provisional' means temporary, which "
                     "the sentence does not say."),
     "shortcut": "If the stated dependency is impossible, the plan is not merely ambitious.",
     "trap": "'Ambitious' is the word usually applied to plans and would let the sentence stand, but the colon rules it out."},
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

ERROR_C = [
    {
        "topic": "Error Correction",
        "prompt": (
            'The number of applications received this year have already exceeded the' 
            'total for the previous three years combined.'
        ),
        "options": [
            'has already exceeded the total for the previous three years combined',
            'have already exceeded the total for the previous three years combined',
            'have already been exceeding the total for the previous three years combined',
            'has already been exceeded the total for the previous three years combined',
        ],
        "answer": 0,
        "explanation": (
            "'The number of' takes a singular verb, because the subject is the number" 
            "and not the applications. 'Has already exceeded' is required. Contrast" 
            "'a number of applications have exceeded', where the subject is the" 
            'applications and the plural is right.'
        ),
        "shortcut": "'The number of' is singular; 'a number of' is plural.",
        "trap": 'The two constructions differ only in the article, so read it before the verb.',
    },
    {
        "topic": "Error Correction",
        "prompt": (
            'Neither the warden nor the resident tutors was willing to accept' 
            'responsibility for the missing files, which had not been seen since' 
            'June.'
        ),
        "options": [
            'were willing to accept responsibility for the missing files',
            'was willing to accept responsibility for the missing files',
            'was willing to accept responsibility of the missing files',
            'were willing for accepting responsibility for the missing files',
        ],
        "answer": 0,
        "explanation": (
            "With 'neither ... nor' the verb agrees with the subject nearer to it." 
            "That subject is the plural 'resident tutors', so 'were willing' is" 
            "required. 'Responsibility for' is the correct pairing, not" 
            "'responsibility of', and 'willing to' takes the infinitive."
        ),
        "shortcut": 'Neither/nor: the nearer subject decides the verb.',
        "trap": 'Agreeing with the first, singular subject is the natural reading and is wrong here.',
    },
    {
        "topic": "Error Correction",
        "prompt": (
            "Returning to the question of cost, the committee's decision was" 
            'announced to the whole school in the end of term.'
        ),
        "options": [
            'to the whole school at the end of term',
            'to the whole school in the end of term',
            'for the whole school at the end of term',
            "to the whole school at the end of the term's",
        ],
        "answer": 0,
        "explanation": (
            "Time is expressed as 'at the end of term'; 'in the end' means finally" 
            "and takes no 'of'. The preposition 'announced to' is right, since the" 
            'school is who heard it. The opening participial phrase is an absolute' 
            'and needs no doer, so it is not the fault.'
        ),
        "shortcut": "'At the end of' a period; 'in the end' means eventually.",
        "trap": 'The dangling-modifier reading is the attractive one, and the phrase is an absolute.',
    },
    {
        "topic": "Error Correction",
        "prompt": (
            'Hardly had the announcement been made than the questions began, and by' 
            'the end of the hour there were more of them than answers.'
        ),
        "options": [
            'when the questions began, and by the end of the hour there were',
            'than the questions began, and by the end of the hour there were',
            'when the questions begun, and by the end of the hour there was',
            'that the questions began, and by the end of the hour there were',
        ],
        "answer": 0,
        "explanation": (
            "'Hardly' pairs with 'when', or with 'than' only after 'no sooner'. The" 
            "inverted 'had the announcement been made' is correct as it stands." 
            "'There were more of them' agrees with the plural 'them'."
        ),
        "shortcut": "'Hardly/scarcely ... when'; 'no sooner ... than'.",
        "trap": "'Hardly ... than' is a very common error, so the second alternative looks safe.",
    },
    {
        "topic": "Error Correction",
        "prompt": (
            'The instructions were sufficiently clear as for the trainees to complete' 
            'the exercise without assistance, which surprised the trainers.'
        ),
        "options": [
            'so clear as for the trainees to complete the exercise',
            'sufficiently clear as for the trainees to complete the exercise',
            'sufficiently clear as to the trainees completing the exercise',
            'so clearly as for the trainees to complete the exercise',
        ],
        "answer": 0,
        "explanation": (
            "'So ... as to' is a set pairing and needs 'so', with the adjective: 'so" 
            "clear as for the trainees to complete'. 'Sufficiently' pairs with a" 
            "plain infinitive, not with 'as for'. The adverbial 'so clearly' would" 
            "modify the verb, not the adjective 'clear'."
        ),
        "shortcut": "Pair-check the connectors: 'so ... as to', 'too ... to', 'sufficiently ... to'.",
        "trap": "'As for' is a real phrase meaning 'regarding', so the faulty clause reads as idiomatic.",
    },
]

COMPLETION_C = [
    {"topic": "Paragraph Completion",
     "prompt": "A town that builds a bypass expects the traffic to disappear from its centre, and it usually does at first. ___. Within a few years the freed capacity fills with journeys that were previously made elsewhere or not made at all, and the centre returns to roughly its former volume.",
     "options": ["That expectation is generally borne out.",
                 "The relief is temporary.",
                 "Bypasses are expensive to maintain.",
                 "Residents usually oppose the scheme."],
     "answer": 1,
     "explanation": ("The follow-on describes the traffic returning within a few years, which "
                     "makes the relief temporary. A contradicts it. C introduces maintenance "
                     "costs, which the follow-on does not discuss. D concerns opposition, which "
                     "is a different question."),
     "shortcut": "If the follow-on reverses the first sentence's outcome, the blank must mark the reversal's duration.",
     "trap": "A reads as a fair summary of 'it usually does at first', but the next sentence overturns it."},
    {"topic": "Paragraph Completion",
     "prompt": "Reading aloud to a child is recommended so often that the recommendation has stopped being examined. ___. The studies that do exist find an effect, but it is smaller than the advice implies, and it disappears when the parents are the kind who would have read to the child anyway.",
     "options": ["It remains the single best use of a parent's time.",
                 "The evidence behind it is thinner than its reputation suggests.",
                 "Most parents do not read to their children at all.",
                 "Children prefer screens to books."],
     "answer": 1,
     "explanation": ("The follow-on reports a small effect that vanishes once a confounding "
                     "factor is removed, which shows the evidence is weak relative to the "
                     "advice's confidence. A contradicts it. C and D are not supported by "
                     "anything in the paragraph."),
     "shortcut": "The follow-on criticises the evidence, so the blank must say the evidence is weak.",
     "trap": "A echoes the familiar advice and so feels continuous with the first sentence, but the third sentence refutes it."},
    {"topic": "Paragraph Completion",
     "prompt": "Every organisation has two structures: the one on the chart and the one that decides things. ___. A decision that the chart says belongs to a committee will often have been settled in a corridor conversation the week before, and the meeting ratifies rather than resolves.",
     "options": ["The second is the more important of the two.",
                 "The chart is usually out of date.",
                 "Neither structure can be changed.",
                 "Committees rarely meet often enough."],
     "answer": 0,
     "explanation": ("The follow-on shows the corridor conversation doing the deciding while the "
                     "committee ratifies, which establishes the informal structure as the one "
                     "that matters. B is a different claim about currency. C is too strong and "
                     "unsupported. D concerns frequency, which the follow-on does not address."),
     "shortcut": "The example shows which of two named things does the work, so the blank ranks them.",
     "trap": "B is a common observation about org charts and reads plausibly, but the follow-on is about who decides, not how current the chart is."},
    {"topic": "Paragraph Completion",
     "prompt": "Peer review is often defended as a filter, which it is not. A filter removes bad work; review removes some bad work and some good work, in proportions nobody has measured. ___. Treating it as a guarantee rather than a check is what turns a useful institution into a misleading one.",
     "options": ["It is better described as a tax on everyone who submits.",
                 "Most reviewers are unpaid.",
                 "It should therefore be abolished.",
                 "Editors sometimes override reviewers."],
     "answer": 0,
     "explanation": ("The blank follows a sentence establishing that review removes good work as "
                     "well as bad, indiscriminately, so a tax on everyone who submits extends the "
                     "metaphor accurately. B is true of the system but unconnected to the "
                     "argument. C overstates the conclusion - the last sentence still calls it "
                     "useful. D concerns editorial practice, not the filter comparison."),
     "shortcut": "The blank must extend the metaphor the paragraph has been building.",
     "trap": "C follows from criticism and tempts, but the final sentence calls the institution useful."},
]

MULTI_C = [
    {"topic": "Sentence Completion",
     "prompt": "The two accounts were ___ rather than ___: each described the same events from a position the other could not occupy.",
     "options": ["complementary ... contradictory", "contradictory ... complementary", "hostile ... neutral", "detailed ... vague"],
     "answer": 0,
     "explanation": ("'Rather than' demands opposites, and the colon explains that each account "
                     "occupied a position the other could not, which is what makes accounts "
                     "complementary rather than contradictory. B reverses them. C is a pair of "
                     "opposites that the colon does not describe. D is neither a clear opposition "
                     "nor supported."),
     "shortcut": "Map each blank to the clause after the colon, in order.",
     "trap": "B uses the same two words in the reverse order and reads almost as naturally."},
    {"topic": "Sentence Completion",
     "prompt": "The scheme was ___ in principle and ___ in practice: everyone agreed it should exist, and nobody could say who would run it.",
     "options": ["sound ... unworkable", "unworkable ... sound", "popular ... expensive", "vague ... precise"],
     "answer": 0,
     "explanation": ("The colon maps the blanks onto the two clauses: agreement that it should "
                     "exist is soundness in principle, and the absence of anybody to run it is "
                     "unworkability in practice. B reverses them. C and D do not match the two "
                     "clauses."),
     "shortcut": "Two clauses after a colon map to the two blanks in order.",
     "trap": "B is the same pair reversed and is the commonest error on this item type."},
    {"topic": "Sentence Completion",
     "prompt": "Far from being ___, the review was so ___ that the author wrote to thank the reviewer.",
     "options": ["hostile ... generous", "generous ... hostile", "brief ... detailed", "accurate ... careless"],
     "answer": 0,
     "explanation": ("'Far from being X' means the second half shows the opposite of X, and an "
                     "author thanking a reviewer indicates a generous review. So the blank it is "
                     "set against is hostile. B puts the same relation backwards. C and D are "
                     "oppositions that do not produce gratitude."),
     "shortcut": "'Far from being X, it was Y' makes X and Y opposites.",
     "trap": "B contains both correct words in the wrong order."},
    {"topic": "Sentence Completion",
     "prompt": "The archive is ___ but not ___: it holds every document the office produced, and almost none of it has been catalogued.",
     "options": ["complete ... accessible", "accessible ... complete", "large ... useful", "organised ... indexed"],
     "answer": 0,
     "explanation": ("The colon gives the two facts: everything is held, and almost nothing is "
                     "catalogued. Holding everything is completeness, and the absence of a "
                     "catalogue is inaccessibility. B reverses them. C and D do not correspond "
                     "to the two clauses."),
     "shortcut": "Each half of the explanation maps to one blank, in order.",
     "trap": "B is the same pair reversed, and outside the sentence it is the more common pairing."},
    {"topic": "Sentence Completion",
     "prompt": "Her conclusion was ___ but not ___: the evidence supported it only for the years she had studied, and she said so.",
     "options": ["defensible ... universal", "universal ... defensible", "novel ... interesting", "certain ... probable"],
     "answer": 0,
     "explanation": ("The colon says the evidence supports the conclusion only for a limited "
                     "period, which makes it defensible within that limit and not universal. B "
                     "reverses them. C is not supported by the explanation. D is a different "
                     "pair and does not match 'only for the years she had studied'."),
     "shortcut": "A stated limit in the explanation defines what the conclusion is not.",
     "trap": "D is a real opposition and tempts, but nothing in the explanation concerns certainty."},
    {"topic": "Sentence Completion",
     "prompt": "The objection was ___ rather than ___: it did not dispute the finding, and it showed the finding did not apply here.",
     "options": ["relevance-based ... evidentiary", "evidentiary ... relevance-based", "polite ... formal", "technical ... trivial"],
     "answer": 0,
     "explanation": ("'Rather than' demands opposites. The colon says the finding was not "
                     "disputed but was shown not to apply, which attacks relevance rather than "
                     "the evidence. So relevance-based comes first. B reverses them. C and D do "
                     "not fit the definition given."),
     "shortcut": "The clause after the colon tells you which side of the pair belongs first.",
     "trap": "B is the same pair reversed, and 'evidentiary' is close to the word 'evidence' that appears in the sentence."},
]

CONVERSATION_C = (
    "The following exchange is from a meeting about whether to replace a footbridge that "
    "floods twice a year.\n\n"
    "ENGINEER: The existing bridge has a hundred-year design life and is fifty years "
    "old. Raising the deck by a metre would cost about four hundred thousand and would "
    "keep it open in all but the worst floods.\n\n"
    "RESIDENT: Twice a year is not a crisis. I have lived here thirty years and I have "
    "walked round by the road every time. The question nobody has asked is how many "
    "people actually use it.\n\n"
    "ENGINEER: Our count was six hundred crossings a week in summer, lower in winter.\n\n"
    "RESIDENT: Then four hundred thousand is about thirteen pounds per crossing a year "
    "for the next thirty years, and I would rather the money went on the school "
    "crossing, where children are actually at risk.\n\n"
    "COUNCILLOR: The school crossing is a separate budget. I should say that now, "
    "because it is the objection that always comes up and it never changes the answer.\n\n"
    "RESIDENT: Then it should. Two budgets are still one pot of council tax."
)

CONVERSATION_QUESTIONS_C = [
    {"topic": "Conversation Analysis",
     "prompt": "The resident's objection is principally that",
     "options": ["the bridge is structurally unsafe.",
                 "the cost is disproportionate to the use and better spent elsewhere.",
                 "the engineer's count is fabricated.",
                 "the council has no legal power to raise the deck."],
     "answer": 1,
     "explanation": ("The resident converts the cost into a per-crossing figure and names an "
                     "alternative use, which is an argument about proportionality and "
                     "opportunity cost. A is not claimed - the bridge floods, it does not fail. "
                     "C overstates: she asks how many use it, and the engineer's count is the "
                     "answer she works from. D is never raised."),
     "shortcut": "A speaker who divides cost by usage is arguing proportion, not safety.",
     "trap": "C is suggested by her challenge to the premises, but she accepts the count once given and builds on it."},
    {"topic": "Conversation Analysis",
     "prompt": "The resident's calculation of thirteen pounds per crossing a year is offered in order to",
     "options": ["show that the engineer's figures are wrong.",
                 "make the cost legible as a rate rather than a total.",
                 "prove that the bridge is unnecessary.",
                 "support the engineer's proposal."],
     "answer": 1,
     "explanation": ("The total of four hundred thousand sounds large or small depending on "
                     "temperament; the per-crossing figure converts it into a rate that can be "
                     "judged. That is option B. A is wrong: she uses the engineer's own count. C "
                     "is stronger than her position, which concerns where the money should go. D "
                     "inverts her purpose."),
     "shortcut": "When a figure is converted into another unit, ask what the new unit makes visible.",
     "trap": "A is tempting because she disagrees with the engineer's conclusion, but she accepts his numbers."},
    {"topic": "Conversation Analysis",
     "prompt": "The councillor's intervention functions to",
     "options": ["reject the resident's arithmetic.",
                 "agree with the resident's priority.",
                 "explain that the objection does not bear on the decision because the budgets are separate.",
                 "propose a compromise on the funding."],
     "answer": 2,
     "explanation": ("The councillor says the school crossing 'is a separate budget' and that "
                     "this is 'the objection that always comes up and it never changes the "
                     "answer', which is a procedural point. Option C. A is wrong: the arithmetic "
                     "is untouched. B is not offered. D is not proposed - the councillor "
                     "forecloses the comparison rather than negotiating it."),
     "shortcut": "A speaker who cites budget lines and prior objections is making a procedural point.",
     "trap": "The councillor sounds sympathetic to the school crossing, which makes B tempting, but the sentence is about budgets."},
    {"topic": "Conversation Analysis",
     "prompt": "Which of the following, if true, would most strengthen the resident's position?",
     "options": ["The bridge is used mainly by tourists in summer.",
                 "The deck can be raised for a third of the quoted cost.",
                 "The school crossing has had two near-misses this year.",
                 "The county has a legal duty to maintain the footbridge."],
     "answer": 2,
     "explanation": ("Her argument is that the money would do more good at the school crossing, "
                     "so evidence of actual danger there supports the comparison. A weakens her, "
                     "since seasonal use makes the per-crossing cost worse. B concerns the "
                     "bridge's cost, not the comparison. D establishes a duty, which cuts "
                     "against deferring the work."),
     "shortcut": "Strengthen the speaker's specific comparison, not the general complaint.",
     "trap": "A concerns usage, which is central to her argument, but it makes her own figure look worse."},
    {"topic": "Conversation Analysis",
     "prompt": "The resident's final remark, 'Two budgets are still one pot of council tax', is best read as",
     "options": ["an acceptance of the councillor's procedural point.",
                 "a refusal to accept that separating budgets settles the question.",
                 "a suggestion that the bridge should be privately funded.",
                 "a claim that the engineer has misled the meeting."],
     "answer": 1,
     "explanation": ("The councillor says the separate budget 'never changes the answer'; the "
                     "resident replies 'Then it should', and the final line gives the reason: the "
                     "money is ultimately the same. That is a rejection of the procedural "
                     "settlement. A is the opposite. C introduces private funding, which nobody "
                     "mentions. D is an accusation not made."),
     "shortcut": "A reply beginning 'Then it should' rejects the point just made.",
     "trap": "A reads the final line as conceding the budget distinction, but 'still one pot' denies it."},
    {"topic": "Conversation Analysis",
     "prompt": "The disagreement between the councillor and the resident is best described as one about",
     "options": ["the condition of the footbridge.",
                 "whether the allocation of budgets is a proper answer to a question of priority.",
                 "the accuracy of the crossing count.",
                 "who is responsible for the school crossing."],
     "answer": 1,
     "explanation": ("The councillor treats the budget split as settling the matter and the "
                     "resident treats it as irrelevant to what should be funded first, so the "
                     "dispute is about whether procedure answers a question about priorities. A "
                     "is the engineer's subject. C is settled early, since the resident works "
                     "from the count. D is not in dispute."),
     "shortcut": "When one speaker cites procedure and the other answers with principle, the dispute is about procedure's authority.",
     "trap": "C looks like the obvious quarrel, but the resident accepts the count without challenge."},
]

JUMBLES_C = [
    {"topic": "Para-jumbles",
     "prompt": ("The sentences below belong to one paragraph. Type the order as a single five-digit string.\n\n1. That is not ignorance so much as how vocabulary works: the word outlives the institution and becomes a name for the post.\n2. Nobody who uses it today knows what the tax was.\n3. The English word for the officer who collected a tax that was abolished in 1555 is still in use.\n4. What the word preserves is the shape of an office, not the reach of a treasury.\n5. A word can survive for centuries in a language that has stopped needing the thing it names."),
     "answerText": "35214",
     "explanation": ("Sentence 3 gives the concrete case, and it must come before any sentence that refers to 'the word'. Sentence 5 states the general principle that 3 illustrates, so 3 comes first and 5 generalises it. Sentence 2 continues from 3's word, and 1 explains 2's fact with 'That'. Sentence 4 closes by restating the point. Order: 3 5 2 1 4."),
     "shortcut": "'That is not ignorance so much as' must follow the observation it explains.",
     "trap": "Sentence 5 reads like a topic sentence, but the referent of 'the word' in 2 needs 3 first."},
    {"topic": "Para-jumbles",
     "prompt": (
         "The sentences below belong to one paragraph. Type the order as a "
         "single five-digit string.\n"
         "\n"
         "1. The benefit is real, felt by many people, and attached to no "
         "transaction.\n"
         "2. The result is a number that is probably too high and is still "
         "better than zero.\n"
         "3. Every attempt to measure the value of a park has run into the "
         "same difficulty.\n"
         "4. Economists answer with surveys that ask what people would pay to"
         " keep it.\n"
         "5. Those answers are hypothetical, and hypothetical answers are "
         "known to be generous."
     ),
     "answerText": "31452",
     "explanation": ((
         "Sentence 3 states the difficulty and opens. Sentence 1 says what "
         "the difficulty is - a real benefit with no transaction. Sentence 4 "
         "gives the response, and 'those answers' in 5 requires 4. Sentence 2"
         " evaluates the whole procedure and closes. Every sentence after the"
         " first picks up a referent from its predecessor, so the order is "
         "fixed. Order: 3 1 4 5 2."
     )),
     "shortcut": "'Those answers' points back to the survey answers, which pins 5 behind 4.",
     "trap": "Sentence 2 sounds like it could be a summary placed early, but its 'The result' needs the survey."},
    {"topic": "Para-jumbles",
     "prompt": (
         "The sentences below belong to one paragraph. Type the order as a "
         "single five-digit string.\n"
         "\n"
         "1. It was nevertheless adopted nationally within two decades, which"
         " is fast for a change of that kind.\n"
         "2. The first railway timetables were printed in local time, of "
         "which there were several.\n"
         "3. The railways solved it by imposing a single time on every "
         "station they served.\n"
         "4. A passenger changing trains could therefore find that his "
         "arrival preceded his departure.\n"
         "5. That solution was resisted for years by towns that resented the "
         "imposition."
     ),
     "answerText": "24351",
     "explanation": ((
         "Sentence 2 establishes the plurality of local times. Sentence 4 "
         "draws the consequence, and 'therefore' requires 2. Sentence 3 gives"
         " the remedy, whose 'it' is the problem in 4. Sentence 5 records the"
         " resistance, whose 'That solution' is 3's. Sentence 1 closes with "
         "the eventual outcome and comments on its speed. Order: 2 4 3 5 1."
     )),
     "shortcut": "'Therefore' and 'That solution' each lock a sentence behind the one before it.",
     "trap": "Sentence 5 looks like a closing caveat, but 1 explicitly answers the resistance it describes."},
    {"topic": "Para-jumbles",
     "prompt": (
         "The sentences below belong to one paragraph. Type the order as a "
         "single five-digit string.\n"
         "\n"
         "1. The editor asked all three to comment on that ground.\n"
         "2. The paper was rejected, and the file records that the decision "
         "was unanimous.\n"
         "3. The third recommended rejection on a ground the other two had "
         "not considered.\n"
         "4. Two then withdrew their recommendations and the third hardened "
         "hers.\n"
         "5. Two of the three reviewers recommended acceptance."
     ),
     "answerText": "53142",
     "explanation": ((
         "The paragraph is a strict narrative, each sentence advancing one "
         "step: the majority, the dissent, the editor's response, the changed"
         " positions, the outcome. 'The third', 'that ground' and 'then' all "
         "refer backwards, so no other order is available. Order: 5 3 1 4 2."
     )),
     "shortcut": "Ordinal references (the third, the other two) depend on their antecedents being already stated.",
     "trap": "The final sentence's 'unanimous' looks inconsistent, but it is the point of the paragraph."},
    {"topic": "Para-jumbles",
     "prompt": (
         "The sentences below belong to one paragraph. Type the order as a "
         "single five-digit string.\n"
         "\n"
         "1. Assets are harder to value than income, and harder still to "
         "compare across households.\n"
         "2. A definition of poverty that counts only income will always "
         "misdescribe a household with savings.\n"
         "3. Broader measures add assets, and they immediately raise a "
         "different problem.\n"
         "4. The choice between the two is therefore not between a right "
         "measure and a wrong one.\n"
         "5. The household can be above the line and still unable to meet a "
         "sudden expense."
     ),
     "answerText": "25314",
     "explanation": ((
         "The paragraph proceeds by critique and counter-critique: the income"
         " measure's flaw, its consequence, the broader measure, the broader "
         "measure's own flaw, then the conclusion that neither is simply "
         "right. 'The household', 'a different problem' and 'the two' all "
         "depend on what precedes, so the order is fixed. Order: 2 5 3 1 4."
     )),
     "shortcut": "A paragraph that criticises two options in turn ends by declining to choose.",
     "trap": "Sentence 3's 'different problem' invites placing it before 2, but the problem is different from the one 2 and 5 describe."},
]

RC_C = RC_SET_C
