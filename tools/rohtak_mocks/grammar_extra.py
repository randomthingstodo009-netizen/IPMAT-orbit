"""Grammar and usage items written for the five-paper Rohtak shelf.

Why this file exists
--------------------
The bank's grammar questions are nearly all scheduled on other papers, and with
five papers at four to six grammar items each the shelf needed forty qualified
items against the eighteen it had. Three papers had already exhausted the
authored set in `grammar_items`, so this file extends it rather than repeating
it: every prompt here is new, and each one tests a different point of usage.

Every key is the option that is grammatical. Each wrong option contains one
named fault, and the explanation says which fault it is, so the item teaches the
rule rather than merely recording a verdict.
"""
from __future__ import annotations

ITEMS = [
    {
        "topic": "Grammar & Usage",
        "prompt": "Which of the following sentences is grammatically correct?",
        "options": [
            "The number of applicants have risen sharply this year.",
            "A number of applicants has risen sharply this year.",
            "The number of applicants has risen sharply this year.",
            "A number of applicants is rising sharply this year.",
        ],
        "answer": 2,
        "explanation": "'The number of' takes a singular verb because the subject "
                       "is 'the number', not 'applicants'. 'A number of' takes a "
                       "plural verb. Option 1 fails the first rule, option 2 fails "
                       "the second, and option 4 fails the second again while also "
                       "switching to a progressive that the date does not support.",
        "trap": "Both phrases contain the word 'number', so the ear hears a plural "
                "subject. The article in front of it is what decides the verb.",
        "shortcut": "'The number' is one number: singular verb. 'A number of' means "
                    "several: plural verb.",
    },
    {
        "topic": "Grammar & Usage",
        "prompt": "Identify the part of the sentence that contains an error.\n\n"
                  "'Hardly had the meeting begun when the fire alarm rang, and "
                  "everyone left the building quickly.'",
        "options": [
            "Hardly had the meeting begun",
            "when the fire alarm rang",
            "and everyone left the building quickly",
            "No error",
        ],
        "answer": 3,
        "explanation": "'Hardly ... when' is the correct pair, the inversion after "
                       "the negative adverb 'hardly' is correct, and the past "
                       "perfect 'had begun' correctly marks the earlier of the two "
                       "past events. There is no error.",
        "trap": "The inverted order 'had the meeting begun' looks wrong to a reader "
                "expecting 'the meeting had begun', but inversion is required after "
                "a negative adverb placed first.",
        "shortcut": "When a negative adverb opens the clause, expect the auxiliary "
                    "before the subject; that is the rule working, not a fault.",
    },
    {
        "topic": "Grammar & Usage",
        "prompt": "Choose the option that best replaces the underlined part.\n\n"
                  "'The committee, after debating the proposal for three hours, "
                  "___ its decision until the next meeting.'",
        "options": [
            "have deferred",
            "deferred",
            "were deferring",
            "has been deferred",
        ],
        "answer": 1,
        "explanation": "The sentence describes a single completed act in the past, "
                       "so the simple past 'deferred' is right. Option 1 gives a "
                       "plural verb to a collective noun treated as one body; "
                       "option 3 uses a progressive where the act is complete; "
                       "option 4 makes the committee the thing deferred rather "
                       "than the one deferring.",
        "trap": "The long interrupting phrase between the subject and the verb "
                "makes 'committee' feel distant, and a distant subject invites a "
                "verb that agrees with the nearest noun instead.",
        "shortcut": "Delete the interrupting phrase and read subject to verb: 'The "
                    "committee ... deferred'.",
    },
    {
        "topic": "Grammar & Usage",
        "prompt": "Which sentence uses the modifier correctly?",
        "options": [
            "Walking through the park, the statue caught my eye.",
            "Walking through the park, I noticed the statue.",
            "Having walked through the park, the statue was noticed by me.",
            "The statue, walking through the park, caught my eye.",
        ],
        "answer": 1,
        "explanation": "An introductory participial phrase must describe the "
                       "subject of the main clause. In option 1 the statue appears "
                       "to be walking, in option 3 the statue has walked, and "
                       "option 4 says so outright. Only option 2 gives the walking "
                       "to 'I'.",
        "trap": "Option 1 reads smoothly because the statue genuinely is what "
                "caught the eye, so the ear accepts it without checking who was "
                "walking.",
        "shortcut": "Ask who performs the action in the opening phrase, then check "
                    "that the same noun opens the main clause.",
    },
    {
        "topic": "Grammar & Usage",
        "prompt": "Identify the error, if any.\n\n"
                  "'Neither the teachers nor the principal was willing to "
                  "comment on the results.'",
        "options": [
            "Neither the teachers nor the principal",
            "was willing to comment",
            "on the results",
            "No error",
        ],
        "answer": 3,
        "explanation": "With 'neither ... nor', the verb agrees with the subject "
                       "nearer to it. Here the nearer subject is 'the principal', "
                       "which is singular, so 'was' is correct and the sentence "
                       "contains no error. The same sentence with the nouns the "
                       "other way round -- 'neither the principal nor the "
                       "teachers was' -- would be wrong and would need 'were'.",
        "trap": "'Teachers' is plural and comes first, so the ear wants 'were'. "
                "Under 'neither ... nor' the first noun does not set the verb; "
                "the last one does.",
        "shortcut": "Cover everything up to the 'nor' and read the verb against "
                    "what remains.",
    },
    {
        "topic": "Grammar & Usage",
        "prompt": "Which of the following is a complete sentence?",
        "options": [
            "Although the results were published in June.",
            "The results, published in June, showing a clear improvement.",
            "The results were published in June.",
            "Because the results were published in June.",
        ],
        "answer": 2,
        "explanation": "Option 3 has a subject, a finite verb and no subordinator, "
                       "so it stands alone. Options 1 and 4 open with "
                       "subordinators and are therefore dependent clauses. Option 2 "
                       "has no finite verb: 'published' and 'showing' are both "
                       "participles.",
        "trap": "Option 2 is long and looks substantial, and length is easily "
                "mistaken for completeness.",
        "shortcut": "Find the finite verb. A group of words without one is a "
                    "phrase, however long it runs.",
    },
    {
        "topic": "Grammar & Usage",
        "prompt": "Choose the correct option.\n\n"
                  "'She is one of those managers who ___ the details of every "
                  "contract personally.'",
        "options": [
            "checks",
            "check",
            "has checked",
            "is checking",
        ],
        "answer": 1,
        "explanation": "In 'one of those managers who ...', the relative pronoun "
                       "'who' refers to 'managers', which is plural, so the verb is "
                       "'check'. The 'one of' construction does not make the "
                       "relative clause singular.",
        "trap": "'One' sits at the front of the sentence and pulls the verb into "
                "the singular, which is the commonest error with this pattern.",
        "shortcut": "Rewrite as 'of those managers who ...' and the plural "
                    "antecedent becomes obvious.",
    },
    {
        "topic": "Grammar & Usage",
        "prompt": "Identify the sentence with no error.",
        "options": [
            "He is senior than me in the department.",
            "He is senior to me in the department.",
            "He is more senior to me in the department.",
            "He is the senior-most of me in the department.",
        ],
        "answer": 1,
        "explanation": "'Senior', 'junior', 'superior' and 'inferior' take 'to', "
                       "not 'than', because they are Latin comparatives that "
                       "already carry the comparison. Option 3 doubles the "
                       "comparison by adding 'more' to a word that is already "
                       "comparative, and option 4 misforms the superlative.",
        "trap": "Every other comparative in English takes 'than', so 'than' feels "
                "correct and 'to' feels wrong.",
        "shortcut": "Learn the four Latin comparatives as a set: senior, junior, "
                    "superior, inferior -- all take 'to'.",
    },
    {
        "topic": "Grammar & Usage",
        "prompt": "Choose the option that best replaces the underlined part.\n\n"
                  "'If he ___ harder, he would have cleared the examination.'",
        "options": [
            "studied",
            "had studied",
            "has studied",
            "would study",
        ],
        "answer": 1,
        "explanation": "The main clause uses 'would have cleared', the third "
                       "conditional, which pairs with the past perfect in the "
                       "if-clause. So 'had studied' is required. Option 1 makes a "
                       "second conditional and clashes with the main clause.",
        "trap": "Option 1 is the form used in ordinary second conditionals, so it "
                "is the first thing the memory offers.",
        "shortcut": "Match the tenses across the two halves: 'would have' in the "
                    "result means 'had' in the condition.",
    },
    {
        "topic": "Grammar & Usage",
        "prompt": "Which sentence is punctuated correctly?",
        # The four options must differ in their PUNCTUATION, which is the only
        # thing this question is testing. They are deliberately the same words
        # in the same order, so the audit's "duplicate options" rule — written
        # for numeric keys, and it strips punctuation and spacing before
        # comparing — flagged this item. The fault is the rule, which is now
        # narrowed to words for prose options; rewriting these options to slip
        # past it would have made the question test something else.
        "options": [
            "The report which was circulated yesterday has three errors.",
            "The report, which was circulated yesterday, has three errors.",
            "The report, which was circulated yesterday has three errors.",
            "The report which was circulated yesterday, has three errors.",
        ],
        "answer": 1,
        "punctuation_options": True,
        "explanation": "The clause 'which was circulated yesterday' adds "
                       "non-essential information, so it is enclosed in a pair of "
                       "commas. Options 3 and 4 use only one comma of the pair, "
                       "and option 1 uses none, which would signal a defining "
                       "clause and imply there are other reports in view.",
        "trap": "Omitting both commas is not a stray error but a different claim: "
                "it says the clause identifies which report, not what is true of "
                "it.",
        "shortcut": "A non-defining clause needs its commas in pairs; one comma is "
                    "never correct.",
    },
    {
        "topic": "Grammar & Usage",
        "prompt": "Identify the error, if any.\n\n"
                  "'Each of the students have submitted the assignment on time.'",
        "options": [
            "Each of the students",
            "have submitted",
            "on time",
            "No error",
        ],
        "answer": 1,
        "explanation": "'Each' is singular, and the prepositional phrase 'of the "
                       "students' does not change that, so the verb must be 'has "
                       "submitted'. The same rule governs 'every', 'either' and "
                       "'neither'.",
        "trap": "The plural noun 'students' sits directly before the verb and pulls "
                "it into the plural.",
        "shortcut": "Cross out the 'of ...' phrase; the subject left standing "
                    "decides the verb.",
    },
    {
        "topic": "Grammar & Usage",
        "prompt": "Choose the correct option.\n\n"
                  "'The teacher asked the students to ___ their books to page "
                  "forty.'",
        "options": [
            "turn",
            "open",
            "read",
            "see",
        ],
        "answer": 0,
        "explanation": "'Turn to page forty' is the idiomatic collocation. 'Open' "
                       "takes the book itself rather than a page number; 'read' "
                       "takes the page as an object but not with 'to'; and 'see' "
                       "does not take a page as its complement at all.",
        "trap": "'Open' is close in meaning and would be right with 'their books' "
                "alone, so the added page number is what rules it out.",
        "shortcut": "Read the whole prepositional frame, not just the verb: 'turn "
                    "to page' is the unit.",
    },
    {
        "topic": "Grammar & Usage",
        "prompt": "Which sentence uses the correct preposition?",
        "options": [
            "She has been working in this firm since five years.",
            "She has been working in this firm for five years.",
            "She is working in this firm from five years.",
            "She works in this firm since five years.",
        ],
        "answer": 1,
        "explanation": "'For' measures a duration and 'since' marks a starting "
                       "point. Five years is a duration, so 'for' is required. "
                       "Option 1 uses 'since' with a length of time, option 3 uses "
                       "'from' with a present tense where a duration is meant, and "
                       "option 4 pairs a simple present with 'since'.",
        "trap": "'Since' is the word that first comes to mind with the present "
                "perfect, and it is correct only when what follows is a point in "
                "time such as 2019 or Monday.",
        "shortcut": "Duration takes 'for'; a starting point takes 'since'. Test "
                    "what follows the word and the choice is forced.",
    },
    {
        "topic": "Grammar & Usage",
        "prompt": "Identify the error, if any.\n\n"
                  "'No sooner did the bell ring than the students rushed out of "
                  "the classroom.'",
        "options": [
            "No sooner did the bell ring",
            "than the students rushed out",
            "of the classroom",
            "No error",
        ],
        "answer": 3,
        "explanation": "'No sooner ... than' is the correct pair, the auxiliary "
                       "precedes the subject after the negative opener, and the "
                       "two past-tense verbs describe simultaneous events. There "
                       "is no error.",
        "trap": "'Then' is often substituted for 'than' because the two sound "
                "alike, and the correct 'than' can look like the mistake.",
        "shortcut": "Check the pair before the order: 'no sooner ... than' and "
                    "'hardly ... when' are fixed.",
    },
    {
        "topic": "Grammar & Usage",
        "prompt": "Choose the option that best replaces the underlined part.\n\n"
                  "'The manager insisted that the report ___ submitted before "
                  "Friday.'",
        "options": [
            "is",
            "be",
            "will be",
            "was being",
        ],
        "answer": 1,
        "explanation": "Verbs of insistence, demand, request and suggestion take "
                       "the subjunctive in the following clause: 'insisted that "
                       "the report be submitted'. The base form is used whatever "
                       "the tense of the main verb.",
        "trap": "The present tense 'is' sounds natural because the deadline is "
                "still ahead, but the subjunctive is governed by the main verb, "
                "not by the calendar.",
        "shortcut": "After insist, demand, request, suggest or recommend, use the "
                    "base form of the verb in the that-clause.",
    },
    {
        "topic": "Grammar & Usage",
        "prompt": "Which of the following sentences is free of error?",
        "options": [
            "The two brothers blamed one another for the loss.",
            "The two brothers blamed each other for the loss.",
            "The two brothers blamed themselves for the loss.",
            "The two brothers blamed one other for the loss.",
        ],
        "answer": 1,
        "explanation": "'Each other' is used of two people and 'one another' of "
                       "more than two, so with two brothers 'each other' is "
                       "correct. Option 1 uses the plural form for a pair, option "
                       "3 removes the reciprocity, and option 4 is not English.",
        "trap": "The rule is widely reversed in speech, so 'one another' for two "
                "sounds acceptable to many readers.",
        "shortcut": "Count the parties first: two takes 'each other', three or "
                    "more takes 'one another'.",
    },
    {
        "topic": "Grammar & Usage",
        "prompt": "Identify the part of the sentence that contains an error.\n\n"
                  "'Neither of the two proposals were acceptable to the board, "
                  "so the matter was deferred.'",
        "options": [
            "Neither of the two proposals",
            "were acceptable to the board",
            "so the matter was deferred",
            "No error",
        ],
        "answer": 1,
        "explanation": "'Neither' is singular, so the verb must be 'was "
                       "acceptable'. The plural noun in the 'of' phrase does not "
                       "govern the verb.",
        "trap": "'Proposals' sits immediately before the verb and is plural, which "
                "pulls the verb into the plural in most speech.",
        "shortcut": "Neither and either are singular on their own; read the verb "
                    "against the word, not against the noun that follows it.",
    },
    {
        "topic": "Grammar & Usage",
        "prompt": "Choose the correct option.\n\n"
                  "'Scarcely had he sat down ___ the telephone rang.'",
        "options": [
            "than",
            "when",
            "then",
            "that",
        ],
        "answer": 1,
        "explanation": "'Scarcely ... when' is the fixed pair, as is 'hardly ... "
                       "when'. 'Than' belongs with 'no sooner', and 'then' is an "
                       "adverb of time rather than a conjunction.",
        "trap": "'Than' is correct with 'no sooner', and the two constructions "
                "feel identical, so the pair is easily swapped.",
        "shortcut": "Learn the three pairs together: no sooner ... than, hardly "
                    "... when, scarcely ... when.",
    },
    {
        "topic": "Grammar & Usage",
        "prompt": "Which sentence is grammatically correct?",
        "options": [
            "He denied to have taken the money.",
            "He denied having taken the money.",
            "He denied that he has taken the money.",
            "He denied to take the money.",
        ],
        "answer": 1,
        "explanation": "'Deny' takes a gerund or a that-clause, never an "
                       "infinitive, and the taking happened before the denial, so "
                       "the perfect gerund 'having taken' is right. Option 3 "
                       "mismatches the tense across the two clauses.",
        "trap": "Many verbs of speech do take an infinitive -- 'refuse to take', "
                "'agree to take' -- so the infinitive feels available here.",
        "shortcut": "Deny, admit, suggest, avoid and enjoy all take a gerund; keep "
                    "the infinitive for refuse, agree and promise.",
    },
    {
        "topic": "Grammar & Usage",
        "prompt": "Identify the error, if any.\n\n"
                  "'The scenery of the hill station were beautiful enough to "
                  "justify the long journey.'",
        "options": [
            "The scenery of the hill station",
            "were beautiful enough",
            "to justify the long journey",
            "No error",
        ],
        "answer": 1,
        "explanation": "'Scenery' is an uncountable noun and takes a singular "
                       "verb, so 'was beautiful' is required. The same holds for "
                       "furniture, luggage, information, advice and equipment.",
        "trap": "The noun ends in -y and the phrase is long, and the plural "
                "verb feels natural after a descriptive 'of' phrase.",
        "shortcut": "Treat uncountables as singular whatever follows them: "
                    "scenery, furniture, luggage, information.",
    },
    {
        "topic": "Grammar & Usage",
        "prompt": "Choose the option that best replaces the underlined part.\n\n"
                  "'By the time the results are announced, the candidates ___ "
                  "for six weeks.'",
        "options": [
            "will wait",
            "will have been waiting",
            "are waiting",
            "have waited",
        ],
        "answer": 1,
        "explanation": "The sentence looks forward to a future point and measures "
                       "how long an action will already have been continuing at "
                       "that point, which is the future perfect continuous: 'will "
                       "have been waiting'.",
        "trap": "The present tense in 'are announced' suggests a present verb in "
                "the main clause, so 'are waiting' feels consistent.",
        "shortcut": "For duration measured up to a future point, use 'will have "
                    "been' plus the -ing form.",
    },
    {
        "topic": "Grammar & Usage",
        "prompt": "Which of the following contains no error?",
        "options": [
            "The reason for his absence is because he was unwell.",
            "The reason for his absence is that he was unwell.",
            "The reason for his absence is due to he was unwell.",
            "The reason of his absence is because of illness.",
        ],
        "answer": 1,
        "explanation": "'The reason is that ...' is the correct complement. "
                       "'Because' duplicates the causal meaning already carried by "
                       "'the reason', option 3 attaches 'due to' to a clause, and "
                       "option 4 uses the wrong preposition with 'reason'.",
        "trap": "'The reason is because' is extremely common in speech and looks "
                "no different from the correct form on the page.",
        "shortcut": "Once the sentence already says 'reason', the clause that "
                    "follows needs 'that', not another word for cause.",
    },
]
