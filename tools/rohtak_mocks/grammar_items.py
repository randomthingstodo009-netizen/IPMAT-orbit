"""Grammar items written for the Rohtak mocks.

The bank holds plenty of grammar questions, but almost all of them already sit
on another paper, and only eight were free. Three papers of six grammar items
need eighteen, so the shelf was printing the same six in all three mocks -- the
bank audit flagged exactly that. These are new, written to the pattern the
Rohtak paper uses (error spotting, sentence improvement, agreement, modifiers)
and each carries an explanation plus a note on the trap.

Every key below is the option that is grammatical; the other three each contain
a named fault, which is what the explanation says.
"""

ITEMS = [
    {
        "topic": "Grammar & Usage",
        "prompt": "Which of the following sentences is grammatically correct?",
        "options": [
            "Neither the manager nor the clerks was aware of the change.",
            "Neither the manager nor the clerks were aware of the change.",
            "Neither the manager or the clerks were aware of the change.",
            "Neither the manager nor the clerks was being aware of the change.",
        ],
        "answer": 1,
        "explanation": "With 'neither ... nor', the verb agrees with the nearer "
                       "subject. 'Clerks' is plural, so the verb is 'were'. "
                       "Option 3 uses 'or' after 'neither', and option 4 puts a "
                       "stative verb in the progressive, which English does not "
                       "do here.",
        "trap": "Option 1 is the commonest error: the singular 'manager' is "
                "nearer the eye than the ear and pulls the verb to 'was'.",
        "shortcut": "Find the subject nearest the verb after 'neither/nor' and "
                    "match the verb to that one alone.",
    },
    {
        "topic": "Grammar & Usage",
        "prompt": "Identify the error, if any, in the sentence below.\n\n"
                  "'The data collected over three years suggest that the trend "
                  "is real.'",
        "options": [
            "No error",
            "'data' should take a singular verb, 'suggests'",
            "'collected' should be 'collecting'",
            "'the trend' should be 'a trend'",
        ],
        "answer": 0,
        "explanation": "In formal written English 'data' is the plural of "
                       "'datum' and takes a plural verb, so 'suggest' is "
                       "correct. The sentence contains no fault.",
        "trap": "Many candidates mark option 2 because 'data' feels like a mass "
                "noun; the paper follows the formal convention.",
        "shortcut": "If a sentence has no obvious fault, check whether the "
                    "apparent fault is a genuine rule or a habit of speech.",
    },
    {
        "topic": "Grammar & Usage",
        "prompt": "Choose the option that corrects the sentence.\n\n"
                  "'Walking through the market, the prices seemed very high.'",
        "options": [
            "Walking through the market, the prices seemed very high to me.",
            "Walking through the market, I found the prices very high.",
            "The prices, walking through the market, seemed very high.",
            "Walking through the market and the prices seemed very high.",
        ],
        "answer": 1,
        "explanation": "The opening participle must describe the subject of the "
                       "main clause. Prices cannot walk through a market, so the "
                       "subject has to be the person walking: 'I found ...'.",
        "trap": "Option 1 keeps the same dangling participle and only adds 'to "
                "me', which does not supply a subject for 'walking'.",
        "shortcut": "Ask who is doing the -ing action; if the answer is not the "
                    "subject of the main clause, the modifier is dangling.",
    },
    {
        "topic": "Grammar & Usage",
        "prompt": "One of these sentences is faultless. Choose it.",
        "options": [
            "She is one of those managers who is never late.",
            "She is one of those managers who are never late.",
            "She is one of those manager who are never late.",
            "She is one of those managers whom is never late.",
        ],
        "answer": 1,
        "explanation": "'Who' refers to 'managers', the nearer plural noun, so "
                       "the verb is 'are'. Option 1 makes the relative clause "
                       "agree with 'one', option 3 uses a singular noun where a "
                       "plural is required, and option 4 uses the object form "
                       "'whom' as a subject.",
        "trap": "'One of those ...' invites agreement with 'one'. The relative "
                "pronoun attaches to the plural noun that follows 'of'.",
        "shortcut": "Rebuild it: 'of those managers who are never late' — the "
                    "relative clause belongs to 'managers'.",
    },
    {
        "topic": "Grammar & Usage",
        "prompt": "Choose the correct form to fill the blank.\n\n"
                  "If he ______ the timetable, he would not have missed the "
                  "train.",
        "options": [
            "checked",
            "had checked",
            "has checked",
            "would check",
        ],
        "answer": 1,
        "explanation": "The main clause uses 'would not have missed', a "
                       "third-conditional result, so the if-clause takes the "
                       "past perfect: 'had checked'.",
        "trap": "Option 1 is the second conditional form and pairs with 'would "
                "not miss', not with 'would not have missed'.",
        "shortcut": "Match the tenses across the two halves: 'had ... would "
                    "have' is the third conditional pair.",
    },
    {
        "topic": "Grammar & Usage",
        "prompt": "In which sentence is the comparison drawn between things that cannot be compared?",
        "options": [
            "The new engine is more efficient than the old one.",
            "The new engine is more efficient than the old engine was.",
            "The new engine is more efficient than any engine in the fleet.",
            "The new engine consumes less fuel than the old engine.",
        ],
        "answer": 2,
        "explanation": "'Any engine in the fleet' includes the new engine "
                       "itself, which cannot be more efficient than itself. It "
                       "should read 'any other engine'. The other three compare "
                       "like with like.",
        "trap": "The sentence looks well formed and the fault is in what the "
                "comparison includes, not in its grammar.",
        "shortcut": "In a superlative-style comparison, check whether the thing "
                    "being praised has been included in the group it beats.",
    },
    {
        "topic": "Grammar & Usage",
        "prompt": "Select the sentence that contains no grammatical error.",
        "options": [
            "The committee have decided and they have informed the staff.",
            "The committee has decided and it has informed the staff.",
            "The committee has decided and they has informed the staff.",
            "The committee have decided and it have informed the staff.",
        ],
        "answer": 1,
        "explanation": "When a collective noun acts as a single body, it takes a "
                       "singular verb and a singular pronoun through the whole "
                       "sentence. Option 1 mixes a plural verb with 'they'; "
                       "options 3 and 4 disagree within themselves.",
        "trap": "British usage allows 'the committee have decided' when the "
                "members act individually, but the second clause here speaks of "
                "one body informing the staff, so the singular runs throughout.",
        "shortcut": "Pick one number for the collective noun and keep the verb "
                    "and the pronoun in that number to the end.",
    },
    {
        "topic": "Grammar & Usage",
        # The original sentence is already correct, so it must not sit among the
        # options: "correct it" with the answer being the sentence unchanged asks
        # the candidate to notice nothing. The paper's own format handles this
        # with "No improvement", so that is the key and the rest are faults.
        "prompt": "Choose the option that best improves the underlined part of "
                  "the sentence.\n\n"
                  "'Hardly had the meeting begun when the power failed.' "
                  "(Underlined part: 'Hardly had the meeting begun')",
        "options": [
            "Hardly the meeting had begun",
            "Hardly had begun the meeting",
            "Scarcely the meeting had begun",
            "No improvement",
        ],
        "answer": 3,
        "explanation": "The printed sentence is already correct: 'hardly' in the "
                       "inverted position takes 'when', not 'than', and the subject "
                       "follows the auxiliary. 'Hardly the meeting had begun' puts "
                       "the subject first and loses the inversion; 'Hardly had begun "
                       "the meeting' inverts the wrong element; 'Scarcely the meeting "
                       "had begun' changes the word but keeps the same broken order.",
        "trap": "'Hardly ... than' is the commonest wrong pull here because it echoes "
                "'no sooner ... than'; the two constructions do not share a "
                "conjunction.",
        "shortcut": "Learn the pairings: 'no sooner ... than', 'hardly ... "
                    "when', 'scarcely ... when'.",
    },
]

ITEMS += [
    {
        "topic": "Grammar & Usage",
        "prompt": "Which sentence is free of error?",
        "options": [
            "Each of the proposals have merit and deserve a hearing.",
            "Each of the proposals has merit and deserves a hearing.",
            "Each of the proposals have merit and deserves a hearing.",
            "Each of the proposal has merit and deserve a hearing.",
        ],
        "answer": 1,
        "explanation": "'Each' is singular, so both verbs are singular: 'has' "
                       "and 'deserves'. Options 1 and 3 use a plural verb "
                       "somewhere, and option 4 makes 'proposal' singular after "
                       "'of the' and then breaks agreement in the second verb.",
        "trap": "'Of the proposals' is plural and pulls the verb the wrong way, "
                "which is why option 1 is the commonest answer given.",
        "shortcut": "Cross out the prepositional phrase: 'Each ... has merit and "
                    "deserves a hearing'.",
    },
    {
        "topic": "Grammar & Usage",
        "prompt": "Choose the correct option for the blank.\n\n"
                  "The report, together with its annexures, ______ been "
                  "submitted to the board.",
        "options": [
            "have",
            "has",
            "having",
            "are",
        ],
        "answer": 1,
        "explanation": "'Together with its annexures' is a parenthetical phrase "
                       "and does not change the number of the subject, which is "
                       "the singular 'report'. The verb is therefore 'has'.",
        "trap": "'Annexures' sits next to the blank and is plural, so 'have' "
                "looks right by proximity.",
        "shortcut": "Phrases inside commas, like 'along with', 'as well as' and "
                    "'together with', never change the number of the subject.",
    },
    {
        "topic": "Grammar & Usage",
        "prompt": "Choose the option that makes the sentence correct.\n\n"
                  "No sooner ______ the results arrived than the office filled "
                  "with reporters.",
        "options": [
            "have",
            "had",
            "has",
            "having",
        ],
        "answer": 1,
        "explanation": "'No sooner ... than' takes the past perfect and inverts, "
                       "giving 'No sooner had the results arrived'. The clause "
                       "that follows is in the past simple.",
        "trap": "The present tense of the second clause is not repeated in the "
                "first; the first action is completed before the second begins.",
        "shortcut": "'No sooner had ... than' — the pair is fixed, and both "
                    "halves are past.",
    },
    {
        "topic": "Grammar & Usage",
        # Four spellings of one sentence differ only in their punctuation, and
        # the option-collision gate strips punctuation before comparing, so that
        # item was four identical options. This one varies the wording too, and
        # asks about the colon through a rewritten sentence instead.
        "prompt": "Choose the option that is punctuated correctly.",
        "options": [
            "The team needed three things, namely a striker, a goalkeeper and a captain.",
            "The team needed three things: a striker, a captain and a goalkeeper.",
            "The team needed three things; it needed a striker, a captain and a goalkeeper.",
            "The team needed three things and these were a striker a goalkeeper and a captain.",
        ],
        "answer": 1,
        "explanation": "A colon introduces a list that expands on the complete "
                       "clause before it. Option 1 uses a comma before 'namely', "
                       "which needs a colon or a dash; option 3 puts a full "
                       "clause after the semicolon but has already listed the "
                       "items in the first clause, so the two halves do not "
                       "balance; option 4 is unpunctuated.",
        "trap": "Option 1 is the version most candidates accept, since 'namely' "
                "feels like enough of a signal without a colon.",
        "shortcut": "A finished clause followed by a list takes a colon, not a "
                    "comma and not a semicolon.",
    },
    {
        "topic": "Grammar & Usage",
        "prompt": "Choose the option that corrects the underlined part.\n\n"
                  "'Scarcely had she sat down when the telephone rang.' "
                  "(Underlined part: 'when the telephone rang')",
        # Same fault as item 7: the sentence was already right, so printing it
        # among the options made the item answer itself. The paper's own
        # format gives "No correction required" for exactly this, so that is
        # the key and the three faults are the distractors.
        "options": [
            "than the telephone rang",
            "then the telephone rang",
            "that the telephone rang",
            "No correction required",
        ],
        "answer": 3,
        "explanation": "The underlined part needs no change. 'Scarcely ... when' "
                       "is a fixed pair, exactly as 'no sooner ... than' is; "
                       "'than' belongs to the second pair and is the trap here. "
                       "'then' is a time adverb and cannot join the clauses, and "
                       "'that' follows 'so/such ... that', not 'scarcely'.",
        "trap": "Candidates over-correct here because the sentence looks like it "
                "needs fixing, and 'than' is strongly primed by 'no sooner ... "
                "than'. The underlined part is the correct one.",
        "shortcut": "On improve-the-underlined-part items, check for a no-change "
                    "option first and test it before rejecting it.",
    },
    {
        "topic": "Grammar & Usage",
        # "Choose the correct sentence" was used as the rubric by two items, and
        # the grader dedupes on the stem, so the two collided and one paper
        # reprinted the other's question. The rubric now names what it tests.
        "prompt": "Choose the sentence in which the verb is followed by the "
                  "preposition English requires.",
        "options": [
            "He prefers coffee than tea.",
            "He prefers coffee to tea.",
            "He prefers coffee over than tea.",
            "He prefers coffee more than tea is preferred.",
        ],
        "answer": 1,
        "explanation": "'Prefer' takes 'to', not 'than': 'prefers coffee to tea'. "
                       "The first option uses the comparison word that belongs "
                       "with 'rather', the third doubles the comparison, and the "
                       "fourth is not English.",
        "trap": "'More than' is the ordinary comparison and makes the first "
                "option feel natural after 'prefers'.",
        "shortcut": "Learn the verb pairs: prefer X to Y, superior to, inferior "
                    "to, different from.",
    },
    {
        "topic": "Grammar & Usage",
        "prompt": "Choose the option that makes the sentence correct.\n\n"
                  "The manager insisted that the report ______ submitted by "
                  "Friday.",
        "options": [
            "is",
            "be",
            "will be",
            "was being",
        ],
        "answer": 1,
        "explanation": "Verbs of insistence and demand take the subjunctive: "
                       "'insisted that the report be submitted'. The base form is "
                       "used whatever the tense of the main verb.",
        "trap": "Option 1 is grammatical in casual speech but the paper tests "
                "the formal subjunctive after 'insist', 'demand' and 'request'.",
        "shortcut": "After insist, demand, request, suggest, recommend — use the "
                    "base form of the verb, with no 'to'.",
    },
    {
        "topic": "Grammar & Usage",
        "prompt": "In which sentence does a modifier fail to describe the right noun?",
        "options": [
            "Having finished the report, she sent it to the board.",
            "Having finished the report, it was sent to the board.",
            "She finished the report and sent it to the board.",
            "After finishing the report, she sent it to the board.",
        ],
        "answer": 1,
        "explanation": "'Having finished the report' must describe the subject of "
                       "the main clause. In option 2 the subject is 'it', the "
                       "report, which did not finish itself.",
        "trap": "The passive construction sounds formal and therefore correct, "
                "but it removes the person who did the finishing.",
        "shortcut": "For a passive main clause, check whether the opening "
                    "participle can describe the grammatical subject.",
    },
]
