"""Verbal set H for Exam Mock 10 (paper id indore-exam-12).

The 2026 split, measured block by block: two passages of six, a six-question
conversation, seven sentence completions (three of them single-blank with four
candidates), three phrasal verbs, three idioms, five error corrections, five
typed para-jumbles and four paragraph completions. Forty-five items.

The shift the analysis records is what shapes this set. Through 2024 the verbal
section was 45-60% word items; by 2025 it was 13% and by 2026 16%, and the
weight moved into completion and conversation analysis. So the vocabulary here
is the smallest block in the paper rather than the largest, and the two
passages are argumentative -- each defends a position a candidate is likely to
hold against it, because that is what makes an RC question cost more than
location.

Both passages carry their questions via the loop at the foot of the file. Set F
shipped without that loop and printed twelve bare questions with no passage
above them, and no gate caught it.
"""

# --------------------------------------------------------------------------- #
# Passage 1 -- against the idea that a queue is simply a failure of supply
# --------------------------------------------------------------------------- #

PASSAGE_H1 = (
    "Waiting is usually treated as a symptom. A queue at a hospital, a delay at "
    "a passport office, a backlog of cases: each is read as a shortfall of "
    "capacity, and the remedy proposed is always more of it. The diagnosis is "
    "often right and the inference from it is not, because a queue is also a "
    "way of allocating something scarce without anybody deciding who gets it. "
    "Remove the queue and the allocation has to happen some other way -- by "
    "price, by favour, by who arrives first with the right form -- and every "
    "one of those alternatives has its own losers.\n"
    "\n"
    "The point is easiest to see where the queue has been formally abolished. "
    "When a service begins selling priority, the waiting time of those who can "
    "pay falls and the waiting time of those who cannot rises, often by more "
    "than the first group's saving. Nobody has been made worse off in a way "
    "the accounts can see, because the second group's loss is measured in time "
    "and time is not on the invoice. An administrator comparing total minutes "
    "waited across the system may find that the total has barely moved, and "
    "conclude that nothing has happened.\n"
    "\n"
    "There is a second reason the queue attracts the wrong remedy. Waiting is "
    "visible and capacity is not. A minister can be photographed beside a "
    "newly opened ward; nobody can be photographed beside the queue that did "
    "not form. This asymmetry rewards building and punishes the quieter work "
    "of making an existing process faster, which is usually cheaper and "
    "sometimes impossible to announce. The queue that gets abolished is "
    "therefore often the one with a photograph attached to it, not the one "
    "that costs the most to keep.\n"
    "\n"
    "None of this is an argument for queues. It is an argument for being "
    "precise about what abolishing one would do, and for noticing that the "
    "people who benefit from a queue's removal and the people who bear its "
    "cost are not always the same people. A society that decided, explicitly, "
    "who should wait would probably not choose the arrangement it currently "
    "has. That it has never made the choice is the strongest evidence that the "
    "queue has been making it instead."
)

RC_H1 = [
    {"topic": "Reading Comprehension",
     "prompt": "The first passage is chiefly concerned to",
     "options": ["argue that queues should be preserved wherever they exist.",
                 "show that a queue allocates a scarce good, so abolishing one moves the loss rather than removing it.",
                 "demonstrate that administrators cannot measure waiting time.",
                 "explain why priority pricing is more efficient than a waiting list."],
     "answer": 1,
     "explanation": (
         "The passage twice refuses the position the first option names: 'None of this is an "
         "argument for queues', and the closing sentence's regret that the choice was never made "
         "explicitly. Its own claim is that a queue 'is also a way of allocating something scarce "
         "without anybody deciding who gets it', and that the alternatives have their own losers "
         "-- the second option. The third overstates a point the author makes about invoices, not "
         "about measurement in general. The fourth is the opposite of the passage's example, in "
         "which priority pricing makes those who cannot pay worse off."),
     "shortcut": "Two explicit disclaimers ('None of this is an argument for queues') tell you "
                 "which options to eliminate before you read the body of the argument.",
     "trap": "The first option is the mirror image of the author's conclusion, and three paragraphs "
             "of criticism of capacity-building make an anti-reform reading feel right."},

    {"topic": "Reading Comprehension",
     "prompt": "The priority-pricing example is used to show that",
     "options": ["selling priority raises the total time waited across the system.",
                 "a cost can fall on one group while the system's aggregate looks unchanged.",
                 "administrators deliberately conceal the effects of pricing.",
                 "poorer users place less value on their time than richer ones."],
     "answer": 1,
     "explanation": (
         "The paragraph's own summary is that 'the second group's loss is measured in time and "
         "time is not on the invoice', and that an administrator 'may find that the total has "
         "barely moved' -- a redistribution invisible in the aggregate, which is the second "
         "option. The first contradicts the text: the total may barely move; it is not said to "
         "rise. The third converts an accounting limitation into a motive, which the passage never "
         "asserts. The fourth is never claimed -- the passage says the group cannot pay, not that "
         "it values time less."),
     "shortcut": "The example is followed by the sentence that states its moral. Read forward from "
                 "the example, not backward into the diagnosis.",
     "trap": "Option one is attractive because 'the queue got longer for someone' feels like the "
             "point, but the paragraph is careful to say the total may not move at all."},

    {"topic": "Reading Comprehension",
     "prompt": "The 'asymmetry' referred to in the third paragraph is between",
     "options": ["the cost of building capacity and the cost of making a process faster.",
                 "what can be shown to have been done and what can only be observed as absent.",
                 "the waiting times of rich and poor users of the same service.",
                 "what ministers promise and what administrators deliver."],
     "answer": 1,
     "explanation": (
         "The paragraph defines it in two sentences: 'Waiting is visible and capacity is not', "
         "and 'nobody can be photographed beside the queue that did not form'. That is the contrast "
         "between a visible act and a visible absence, which is the second option. The first is a "
         "cost comparison the paragraph does make, but it is offered as a reason the quieter work "
         "is neglected, not as the asymmetry itself. The third belongs to the previous paragraph. "
         "The fourth is not in the passage at all."),
     "shortcut": "The word 'asymmetry' is defined by the two sentences that follow it. The first "
                 "gives one side, the second gives the other.",
     "trap": "The opening sentence of the paragraph mentions capacity and the paragraph later "
             "mentions cost, so an option built from those two words reads plausibly."},

    {"topic": "Reading Comprehension",
     "prompt": "Which of the following would the author be most likely to regard as a "
               "sound reason for abolishing a particular queue?",
     "options": ["that the queue is the most visible sign of a shortage in the service.",
                 "that the queue's total cost, including time that never reaches an invoice, "
                 "exceeds the cost of the alternative.",
                 "that a photograph of the abolished queue would attract favourable attention.",
                 "that the people waiting in it are disproportionately poor."],
     "answer": 1,
     "explanation": (
         "The author's complaint is not that queues are good but that they are abolished for "
         "reasons that do not count the right costs. A calculation that did count the time cost "
         "would meet the objection the passage actually makes, which is the second option. The "
         "first and third are exactly the visibility-driven reasoning the third paragraph "
         "criticises. The fourth names a real feature of a queue but the passage treats it as a "
         "reason to be careful, not as a reason to abolish -- indeed the queue is described as "
         "already allocating to that group."),
     "shortcut": "Ask what would satisfy the author's objection, not what the author approves of. "
                 "The objection is that the wrong costs are counted, so the right answer counts "
                 "the right ones.",
     "trap": "The last option sounds like the author's concern and is the opposite of a solution: "
             "the author's point is that abolishing the queue would hurt exactly those people."},

    {"topic": "Reading Comprehension",
     "prompt": "The final sentence ('That it has never made the choice...') suggests that the "
               "author regards the present arrangement as",
     "options": ["the product of a decision that was made but never acknowledged.",
                 "an accident that could be corrected by better administration.",
                 "a compromise that satisfies both those who wait and those who do not.",
                 "preferable to any arrangement that could be chosen explicitly."],
     "answer": 0,
     "explanation": (
         "The sentence contrasts a society that decided explicitly with one that has never made "
         "the choice, and concludes that the queue 'has been making it instead' -- an allocation "
         "that is real but undeliberated, which is the first option. The second reverses the "
         "author's point that the arrangement is functioning as a decision. The third is "
         "contradicted by the passage's insistence that there are losers. The fourth goes further "
         "than the text: the author says an explicit choice would 'probably' differ, not that the "
         "present one is best."),
     "shortcut": "The word 'instead' carries the argument. Something is doing the choosing, and it "
                 "is the queue.",
     "trap": "The sentence is grammatically about an absence -- a choice never made -- and it is "
             "easy to read as saying that no decision exists."},

    {"topic": "Reading Comprehension",
     "prompt": "The author would most likely agree that a proposal to reduce waiting times by "
               "making an existing process faster would",
     "options": ["be adopted more readily than a proposal to build new capacity.",
                 "face a disadvantage in being harder to publicise than a new building.",
                 "be rejected because it does not change who waits.",
                 "raise the total time waited elsewhere in the system."],
     "answer": 1,
     "explanation": (
         "The third paragraph says the visibility asymmetry 'rewards building and punishes the "
         "quieter work of making an existing process faster', which is the second option. The "
         "first states the reverse of that. The third imports a criterion the passage never "
         "applies to this proposal. The fourth is a claim about time that the passage makes only "
         "about priority pricing, and does not generalise."),
     "shortcut": "The paragraph names this exact proposal and says what happens to it. The word "
                 "'punishes' settles the direction.",
     "trap": "The passage is generally sceptical of reform, so it is tempting to make the author "
             "oppose this proposal too -- but this is the reform the author approves of."},
]

# --------------------------------------------------------------------------- #
# Passage 2 -- against the idea that a model's opacity is the main problem
# --------------------------------------------------------------------------- #

PASSAGE_H2 = (
    "The standard complaint about automated decisions is that they are opaque. A "
    "model assigns a credit limit, a school place, a risk score, and no one can "
    "say why. The remedy follows from the diagnosis: explain the model, publish "
    "its weights, and the wrong will be righted. It is a reasonable demand and "
    "it is aimed at the wrong target, because the decisive choice in these "
    "systems is made before any model exists.\n"
    "\n"
    "Consider what a lending model is asked to predict. It is asked to predict "
    "repayment, but repayment is not the same thing as creditworthiness, and the "
    "gap between them is a decision about what the lender wants. If the training "
    "data records who repaid, the model will learn to reproduce the lending "
    "practices that produced the data, including the ones that excluded people "
    "who would have repaid had they been lent to. An explanation of that model "
    "can be perfect and still tell you nothing about whether the target was the "
    "right one. The model is a faithful answer to a question nobody examined.\n"
    "\n"
    "This is why the most useful documents in a well-run system are not the model "
    "cards but the data definitions. A definition that counts a person as a "
    "defaulter after thirty days' delay, in a system where payments arrive on the "
    "thirty-first, measures the payment calendar and not the borrower. Nobody "
    "chose that; a definition was inherited, or copied from a vendor, or written "
    "when the system processed far fewer accounts. The choice is real and it is "
    "made, but it is made in a meeting about data quality rather than a meeting "
    "about fairness, and so it is not recognised as a choice at all.\n"
    "\n"
    "None of this makes transparency worthless. An explanation is what lets an "
    "outsider discover that the target was wrong in the first place, and a system "
    "that cannot be questioned at all is worse than one that can. But the demand "
    "for explainability has a tendency to become a demand for a particular kind "
    "of artefact -- a chart, a feature list, a sentence in plain English -- and "
    "the artefact can be produced for a system whose real problem was settled "
    "long before, in a definition that no chart will show."
)

RC_H2 = [
    {"topic": "Reading Comprehension",
     "prompt": "The second passage argues that the decisive choice in an automated decision",
     "options": ["explainability requirements are unnecessary because models are accurate.",
                 "the choice that matters most in an automated decision is made before the model is built.",
                 "lenders should not use models to decide whom to lend to.",
                 "data definitions are always written by vendors."],
     "answer": 1,
     "explanation": (
         "The first paragraph states it almost verbatim -- 'the decisive choice in these systems is "
         "made before any model exists' -- and the rest of the passage elaborates it, which is the "
         "second option. The first is explicitly refused: 'None of this makes transparency "
         "worthless'. The third is far beyond the passage, which uses lending as an illustration "
         "and never proposes abandoning models. The fourth is one of three origins the passage "
         "offers for a definition, offered as a possibility, not a rule."),
     "shortcut": "The thesis arrives in the first paragraph's final clause, before any example. "
                 "Read the paragraph's last sentence before choosing.",
     "trap": "Three paragraphs of criticism of model opacity make 'explainability is unnecessary' "
             "feel like the conclusion, but the author concedes its value directly."},

    {"topic": "Reading Comprehension",
     "prompt": "The gap between 'repayment' and 'creditworthiness' is important because it",
     "options": ["shows that training data is frequently recorded inaccurately.",
                 "means a model can be accurate about the wrong question.",
                 "proves that lenders intend to exclude certain groups.",
                 "explains why lending models cannot be explained."],
     "answer": 1,
     "explanation": (
         "The passage's sentence is that 'the model is a faithful answer to a question nobody "
         "examined' -- accuracy preserved, target unexamined, which is the second option. The first "
         "misreads the point: the data need not be inaccurate, it need only record past practice. "
         "The third turns a structural effect into an intention, and the passage says of a related "
         "case that 'nobody chose that'. The fourth contradicts the passage, which says an "
         "explanation of such a model 'can be perfect'."),
     "shortcut": "The paragraph's closing metaphor does the work: a faithful answer to the wrong "
                 "question is still a right answer.",
     "trap": "The phrase 'learn to reproduce the lending practices' invites a story about bias in "
             "the data, when the point is that the data are a record of decisions, not errors."},

    {"topic": "Reading Comprehension",
     "prompt": "The example of the thirty-day default definition illustrates",
     "options": ["a decision that is real but is not recognised as a decision.",
                 "a case where the model has been deliberately miscalibrated.",
                 "the impossibility of defining default consistently.",
                 "the value of publishing model cards alongside data definitions."],
     "answer": 0,
     "explanation": (
         "The paragraph's own gloss is that 'the choice is real and it is made, but it is made in a "
         "meeting about data quality rather than a meeting about fairness', which is the first "
         "option. The second assumes a model exists and was tampered with; the example is about a "
         "definition that predates any model. The third generalises far past the example, which "
         "shows only that a particular definition measures the calendar. The fourth inverts the "
         "passage: model cards are what the author says are *not* the most useful documents."),
     "shortcut": "The sentence beginning 'Nobody chose that' is immediately corrected by 'The "
                 "choice is real and it is made'. That turn is the point of the example.",
     "trap": "The example is about a mistake in a system, so an option describing a technical "
             "error looks like the answer, when the example is about a decision that went "
             "unremarked."},

    {"topic": "Reading Comprehension",
     "prompt": "The author's attitude to explainability requirements is best described as",
     "options": ["hostile, because they distract attention from data definitions.",
                 "supportive in principle but doubtful about the form the demand usually takes.",
                 "indifferent, since explanations change nothing about outcomes.",
                 "enthusiastic, provided the explanations are published in plain English."],
     "answer": 1,
     "explanation": (
         "The concession is explicit -- 'An explanation is what lets an outsider discover that the "
         "target was wrong' -- and so is the reservation, that the demand 'has a tendency to become "
         "a demand for a particular kind of artefact'. That pairing is the second option. The first "
         "picks up the criticism and drops the concession. The third contradicts 'worse than one "
         "that can be' and 'None of this makes transparency worthless'. The fourth endorses exactly "
         "the artefact-fixation the last paragraph warns against."),
     "shortcut": "Look for the concession sentence. 'None of this makes X worthless' is the "
                 "author telling you not to over-read the criticism.",
     "trap": "The passage's final paragraph is entirely critical, so the last thing read suggests a "
             "hostile attitude."},

    {"topic": "Reading Comprehension",
     "prompt": "Which statement would the author of the second passage be LEAST likely to accept?",
     "options": ["A model can reproduce past lending practice without anyone intending it to.",
                 "Publishing a model's feature list is a sufficient remedy for unfair automated decisions.",
                 "Data definitions are sometimes inherited rather than chosen deliberately.",
                 "A faithful model can answer a question that was never examined."],
     "answer": 1,
     "explanation": (
         "The whole passage argues that a published artefact can describe a system 'whose real "
         "problem was settled long before', so sufficiency is precisely what is denied -- the second "
         "option. The others are close paraphrases of sentences the author writes: reproduction of "
         "past practice, definitions that are 'inherited, or copied from a vendor', and 'a faithful "
         "answer to a question nobody examined'."),
     "shortcut": "For a LEAST-likely question, find the one option the passage explicitly argues "
                 "against, not the one it merely fails to mention.",
     "trap": "Three of the four options are paraphrases, so the odd one out is the one that "
             "sounds like the author's own proposed remedy."},

    {"topic": "Reading Comprehension",
     "prompt": "The two passages share the view that",
     "options": ["technical artefacts are less important than the decisions that precede them.",
                 "public institutions are the main source of unfairness in modern systems.",
                 "measurement is valuable only when it is published.",
                 "the people who design systems intend the harms those systems cause."],
     "answer": 0,
     "explanation": (
         "Passage 1 locates the real choice in whether to allocate by a queue or by price, not in "
         "the queue's management; passage 2 locates it in the choice of target and definition, not "
         "in the model. Both therefore place the decisive moment before the artefact, which is the "
         "first option. The second is only passage 1's setting. The third is contrary to both: "
         "passage 1 notes that aggregate measurement hides the loss, and passage 2 that a chart "
         "will not show the definition. The fourth is denied by both -- 'nobody chose that' in "
         "passage 2, and the photograph in passage 1."),
     "shortcut": "For a shared-view question, find the sentence in each passage that states where "
                 "the author thinks the real decision is. Both put it upstream.",
     "trap": "Both passages discuss unfairness to identifiable groups, so an option about "
             "institutional unfairness looks shared, but neither passage blames institutions as "
             "such."},
]

# --------------------------------------------------------------------------- #
# Conversation analysis -- six questions on one transcript
# --------------------------------------------------------------------------- #

CONVERSATION_H = (
    "The following is an edited transcript of a radio interview with a "
    "cartographer who has spent a decade mapping coastal change.\n\n"
    "Interviewer: Your maps show the coastline moving. Isn't that just erosion?\n\n"
    "Cartographer: It is erosion in some places and accretion in others, and the "
    "difficulty is that a single line on a map cannot carry that distinction. "
    "When we draw one line, we have already decided which side of it counts as "
    "land. That decision is the map.\n\n"
    "Interviewer: But the line has to go somewhere.\n\n"
    "Cartographer: Of course it does, and I would not want to be understood as "
    "saying otherwise. What I object to is the confidence with which the line is "
    "then used. A surveyor's line is one measurement on one tide on one day; a "
    "hundred-year trend drawn through a series of such lines is a different kind "
    "of object, and we present them in the same visual language.\n\n"
    "Interviewer: Doesn't the uncertainty band solve that? You can draw the "
    "error margins.\n\n"
    "Cartographer: The band tells a careful reader how much to distrust the line. "
    "It does not tell a planning committee, which reads the line and not the "
    "band, and it does not survive being reduced to a black-and-white figure in "
    "a council report. I have sat in those rooms. Nobody leans forward to look "
    "at the shading.\n\n"
    "Interviewer: So should we stop producing the maps?\n\n"
    "Cartographer: No, and that is a false alternative. The map is the only thing "
    "that lets a coastal community and a national agency argue about the same "
    "object. What I would change is the claim we make for it. If a map were "
    "presented as an argument about where the coast should be said to be, rather "
    "than as a record of where it is, the argument would move to the place it "
    "belongs, which is the meeting where the money is decided."
)

CONV_QUESTIONS_H = [
    {"topic": "Conversation Analysis",
     "prompt": "When the Cartographer says 'That decision is the map', she means that",
     "options": ["the map is a record of a decision that was taken elsewhere.",
                 "drawing the line is itself the act that the map represents.",
                 "maps are decided upon by committees rather than by cartographers.",
                 "a coastline has no position independent of a map."],
     "answer": 1,
     "explanation": (
         "She has just said that 'we have already decided which side of it counts as land' and that "
         "'that decision is the map' -- the drawing and the deciding are the same act, which is the "
         "second option. The first removes the decision from the map-making, which is what she is "
         "denying. The third imports the committee from the end of the transcript and misreads "
         "'decided' as 'decided upon'. The fourth is stronger than her claim: she says the line "
         "encodes a choice, not that the coast has no position."),
     "shortcut": "The sentence before the phrase does the work. 'We have already decided' plus "
                 "'is' makes an identity claim, not a causal one.",
     "trap": "The first option keeps the same words and reverses the direction of the identity, so "
             "it reads as a restatement."},

    {"topic": "Conversation Analysis",
     "prompt": "The Cartographer's response to 'the line has to go somewhere' is best described as",
     "options": ["a concession that the Interviewer has identified a practical constraint.",
                 "a rejection of the Interviewer's premise as irrelevant.",
                 "a restatement of her original claim with an additional complaint.",
                 "a change of subject from mapping technique to committee behaviour."],
     "answer": 0,
     "explanation": (
         "She agrees at once -- 'Of course it does, and I would not want to be understood as saying "
         "otherwise' -- and then moves to a separate objection about confidence, which is the first "
         "option. The second is the opposite of 'of course'. The third is too strong: she concedes "
         "rather than restating. The fourth anticipates the ending but the objection she raises is "
         "about how survey lines are presented, not yet about committees."),
     "shortcut": "'Of course it does' is a concession marker. When a speaker concedes and then says "
                 "'what I object to', the concession and the objection are about different things.",
     "trap": "Because her reply goes on to criticise something, it is easy to read the whole "
             "utterance as a rebuttal, when the first clause is agreement."},

    {"topic": "Conversation Analysis",
     "prompt": "The comparison between 'a surveyor's line' and 'a hundred-year trend' is made to "
               "show that",
     "options": ["long-term records are less reliable than single surveys.",
                 "two objects of different evidential status are presented as though they were "
                 "the same kind of thing.",
                 "surveyors are insufficiently trained in trend analysis.",
                 "the sea has changed more in a century than in a day."],
     "answer": 1,
     "explanation": (
         "Her words are that the trend 'is a different kind of object, and we present them in the "
         "same visual language' -- a claim about presentation and evidential type, which is the "
         "second option. The first ranks them, which she does not. The third blames training, which "
         "is not mentioned. The fourth states a truism about tides and time that misses the point "
         "about display."),
     "shortcut": "'A different kind of object' together with 'the same visual language' names the "
                 "mismatch directly. The point is the presentation, not the reliability.",
     "trap": "The first option sounds like the natural upshot of the comparison, but she never says "
             "the trend is worse -- she says it is treated as though it were the same."},

    {"topic": "Conversation Analysis",
     "prompt": "The Cartographer's answer about the uncertainty band suggests that she believes",
     "options": ["uncertainty cannot be estimated reliably enough to be worth showing.",
                 "the band is adequate for careful readers but not for the audiences that decide.",
                 "planning committees are incapable of understanding maps.",
                 "error margins should be replaced by written caveats."],
     "answer": 1,
     "explanation": (
         "She grants the band's purpose -- 'tells a careful reader how much to distrust the line' -- "
         "and then describes its failure in the rooms where it is used, which is the second option. "
         "The first contradicts her first clause. The third is more contemptuous than her evidence: "
         "she reports what a committee reads, not what it can understand. The fourth proposes a "
         "remedy she never mentions."),
     "shortcut": "Her answer has a two-part structure: what the band does, then what it fails to "
                 "do. The option that preserves both halves is the answer.",
     "trap": "The anecdote about the council report is vivid, and it is easy to over-read it into a "
             "claim about the competence of the people in the room."},

    {"topic": "Conversation Analysis",
     "prompt": "'Nobody leans forward to look at the shading' functions in the transcript as",
     "options": ["evidence supporting the claim that the band does not survive its audience.",
                 "a rhetorical aside with no bearing on the argument.",
                 "an admission that the Cartographer's own maps are poorly designed.",
                 "a complaint about the physical conditions of committee rooms."],
     "answer": 0,
     "explanation": (
         "It follows 'I have sat in those rooms' and supplies the observation behind her earlier "
         "generalisation -- the band is disregarded in practice -- which is the first option. The "
         "second is contradicted by its placement immediately after the assertion it supports. The "
         "third is not implied: she attributes the failure to the audience and the format, not the "
         "design. The fourth takes a concrete image literally and drops its argumentative role."),
     "shortcut": "Ask what claim the sentence is evidence for. The sentence before it, 'I have sat "
                 "in those rooms', marks it as testimony.",
     "trap": "The sentence is concrete and slightly wry, which makes it read as colour rather than "
             "as the support for the paragraph's claim."},

    {"topic": "Conversation Analysis",
     "prompt": "The Cartographer's final answer implies that the most important change would be",
     "options": ["in the accuracy with which coastlines are surveyed.",
                 "in the claim a map makes for itself when it is presented.",
                 "in the composition of the committees that read the maps.",
                 "in the decision to stop producing maps altogether."],
     "answer": 1,
     "explanation": (
         "She names it: 'What I would change is the claim we make for it', and proposes presenting "
         "the map 'as an argument about where the coast should be said to be, rather than as a "
         "record of where it is' -- the second option. The first is a technical improvement she "
         "never proposes. The third is where she wants the argument to be heard, not what she wants "
         "changed. The fourth she explicitly rejects as 'a false alternative'."),
     "shortcut": "The phrase 'what I would change' is the speaker answering the question directly. "
                 "Everything after it is the content of the change.",
     "trap": "The final clause is about the meeting where money is decided, so an option about "
             "committees looks like her conclusion, when the committee is where she wants the "
             "argument to land."},
]

# --------------------------------------------------------------------------- #
# Phrasal verbs (3)
# --------------------------------------------------------------------------- #

PHRASAL_H = [
    {"topic": "Phrasal Verbs",
     "prompt": "The auditor refused to ______ the discrepancy, insisting that it be traced to a "
               "specific transaction.",
     "options": ["gloss over", "gloss up", "gloss in", "gloss upon"],
     "answer": 0,
     "explanation": (
         "To gloss over something is to pass over it with a brief or misleading explanation, which "
         "is what a refusal to trace a discrepancy amounts to. 'Gloss up' is not a standard "
         "phrasal verb; 'gloss in' and 'gloss upon' do not exist as idiomatic forms with this "
         "meaning. The particle that carries concealment is 'over'."),
     "shortcut": "The refusal in the main clause tells you the action is one of concealment. Match "
                 "the particle to the meaning, not the verb to the noun.",
     "trap": "'Gloss up' sounds plausible because 'up' often intensifies a verb, but with 'gloss' "
             "it is not an English idiom."},

    {"topic": "Phrasal Verbs",
     "prompt": "The committee was asked to ______ the proposal until the costings had been "
               "independently checked.",
     "options": ["hold over", "hold out", "hold down", "hold back"],
     "answer": 0,
     "explanation": (
         "To hold something over is to postpone it, which is what waiting for checked costings "
         "requires. 'Hold out' means to resist or to last; 'hold down' means to keep a job or to "
         "suppress; 'hold back' means to restrain, usually a person or a feeling, and does not "
         "idiomatically take a proposal as its object in this sense."),
     "shortcut": "'Until' signals a delay with a fixed end point. Find the particle that means 'to "
                 "a later occasion'.",
     "trap": "'Hold back' is the most familiar of the four and is close in meaning, but it "
             "restrains rather than postpones."},

    {"topic": "Phrasal Verbs",
     "prompt": "The two accounts of the incident simply do not ______: one places the meeting on "
               "Tuesday and the other on Thursday.",
     "options": ["square up", "square with", "square off", "square away"],
     "answer": 1,
     "explanation": (
         "Two things square with each other when they are consistent, so 'do not square with' is "
         "the standard form for accounts that conflict. 'Square up' means to settle a debt or to "
         "take up a fighting stance; 'square off' means to prepare for a contest; 'square away' "
         "means to put in order. Only 'with' expresses consistency between two accounts."),
     "shortcut": "The subject is two accounts and the question is consistency. The preposition that "
                 "means 'in agreement with' is the answer.",
     "trap": "'Square up' is the most common of the four and is used in financial contexts, which "
             "makes it feel neutral here."},
]

# --------------------------------------------------------------------------- #
# Idioms (3)
# --------------------------------------------------------------------------- #

IDIOMS_H = [
    {"topic": "Idioms",
     "prompt": "The ministry's assurance that spending was under control was ______: the same "
               "figures had been revised twice that year.",
     "options": ["a leap in the dark", "cold comfort", "a shot across the bows",
                 "a finger in the pie"],
     "answer": 1,
     "explanation": (
         "Cold comfort is an assurance that gives little or no consolation, which fits an "
         "assurance undercut by two revisions. A leap in the dark is an action taken without "
         "knowing the outcome; a shot across the bows is a warning to an opponent; a finger in the "
         "pie is unwelcome involvement in something. Only cold comfort names the quality of a "
         "reassurance that fails to reassure."),
     "shortcut": "The colon supplies the reason. A reassurance followed by evidence against it is "
                 "a reassurance that does not work.",
     "trap": "'A shot across the bows' shares the note of warning and sounds appropriately "
             "adversarial, but nothing here is being warned."},

    {"topic": "Idioms",
     "prompt": "For three years the project had been described as a pilot; when the funding was "
               "withdrawn, it emerged that the pilot had been ______ for the whole of its life.",
     "options": ["the thin end of the wedge", "the only game in town", "a flash in the pan",
                 "a wolf in sheep's clothing"],
     "answer": 1,
     "explanation": (
         "If a project called a pilot was in fact the only thing operating, then 'the only game in "
         "town' -- the sole available option -- is what it had been. The thin end of the wedge is a "
         "small first step towards something larger; a flash in the pan is a brief success that "
         "does not last; a wolf in sheep's clothing is a dangerous thing disguised as harmless. "
         "The sentence turns on a status word concealing the project's actual role."),
     "shortcut": "'Pilot' implies something small and provisional. The revelation must be that it "
                 "was neither, and the only option meaning 'the sole option' is the answer.",
     "trap": "'A wolf in sheep's clothing' captures the idea of concealment and is the most "
             "familiar idiom of the four, but nothing here is dangerous."},

    {"topic": "Idioms",
     "prompt": "The review praised the first half of the report and then, ______, devoted a single "
               "clause to the recommendations that were the report's entire purpose.",
     "options": ["by the same token", "as an afterthought", "in the same breath",
                 "for good measure"],
     "answer": 1,
     "explanation": (
         "The contrast is between a generous first half and a single clause on the substantive "
         "part, so the treatment was perfunctory -- 'as an afterthought'. 'By the same token' "
         "introduces a parallel point, which this is not. 'In the same breath' means immediately "
         "and within one utterance, which fits the timing but not the dismissiveness. 'For good "
         "measure' means as an addition, usually a generous one, which reverses the tone."),
     "shortcut": "The phrase 'a single clause' does the work. Whatever fills the blank must "
                 "explain why so little was said about so much.",
     "trap": "'In the same breath' is close in sense and is the idiom most often used with "
             "quickly-passed-over items, but it describes adjacency rather than neglect."},

]

# --------------------------------------------------------------------------- #
# Error correction (5)
# --------------------------------------------------------------------------- #

ERROR_H = [
    {"topic": "Error Correction",
     "prompt": "The panel was asked to adjudicate between the two accounts, each of which "
               "contradicted the other in almost every particular.",
     "options": ["adjudicate between the two accounts, each of which contradicted the other",
                 "adjudicate among the two accounts, each of which contradicted the other",
                 "adjudicate between the two accounts, each of which contradicted one another",
                 "adjudicate between the two accounts, both of which contradicted each other"],
     "answer": 0,
     "explanation": (
         "The sentence is correct as printed. 'Between' is right for two parties, and 'each of "
         "which contradicted the other' is the standard reciprocal form for two. The second "
         "option replaces 'between' with 'among', which takes three or more. The third keeps "
         "'between' but pairs 'each' with 'one another', mixing two reciprocal constructions. The "
         "fourth pairs 'both' with 'each other' in a clause whose subject is already 'both', "
         "doubling the reference."),
     "shortcut": "When an error-correction item offers sentences that all look grammatical, check "
                 "the number-agreement of the reciprocal: two takes 'each ... the other'.",
     "trap": "'Among' sounds more formal than 'between' and is wrong with exactly two parties."},

    {"topic": "Error Correction",
     "prompt": "The number of applications received this year are substantially higher than the "
               "number received last year.",
     "options": ["The number of applications received this year is substantially higher than the "
                 "number received last year",
                 "The number of applications received this year are substantially higher than "
                 "those received last year",
                 "A number of applications received this year is substantially higher than the "
                 "number received last year",
                 "The number of applications received this year are substantially high than the "
                 "number received last year"],
     "answer": 0,
     "explanation": (
         "'The number of' takes a singular verb, because the subject is the number and not the "
         "applications, so 'is' is correct. The second keeps 'are' and mismatches 'those' with "
         "'the number'. The third changes the subject to 'a number of', which is plural in sense "
         "and takes a plural verb, so it introduces the same error. The fourth keeps 'are' and "
         "replaces the comparative 'higher' with the positive 'high'."),
     "shortcut": "Test 'the number' against 'a number of'. The first is singular and takes 'is'; "
                 "the second is plural and takes 'are'.",
     "trap": "'Applications' sits immediately before the verb and is plural, so the ear accepts "
             "'are'."},

    {"topic": "Error Correction",
     "prompt": "Having completed the survey in record time, the findings were presented to the "
               "board by the research team.",
     "options": ["Having completed the survey in record time, the research team presented the "
                 "findings to the board",
                 "Having completed the survey in record time, the findings were presented by the "
                 "research team to the board",
                 "Having been completed in record time, the research team presented the findings "
                 "to the board",
                 "Completing the survey in record time, the findings were presented to the board "
                 "by the research team"],
     "answer": 0,
     "explanation": (
         "The opening participle must attach to the subject of the main clause, and it is the "
         "research team that completed the survey, so the team must be the subject. The second "
         "leaves the findings as the subject and the participle dangling. The third makes the "
         "team the thing that was completed. The fourth leaves the findings completing the "
         "survey."),
     "shortcut": "Ask who performed the action in the opening phrase, then check that the same "
                 "party is the subject of the clause that follows.",
     "trap": "The passive version is grammatical in its own right and reads smoothly, which is "
             "why the dangling participle survives proofreading."},

    {"topic": "Error Correction",
     "prompt": "The committee discussed about the proposal for three hours before reaching a "
               "decision.",
     "options": ["The committee discussed the proposal for three hours before reaching a decision",
                 "The committee discussed about the proposal for three hours before reaching at a "
                 "decision",
                 "The committee discussed on the proposal for three hours before reaching a "
                 "decision",
                 "The committee discussed about proposal for three hours before reaching a "
                 "decision"],
     "answer": 0,
     "explanation": (
         "'Discuss' is transitive and takes a direct object without a preposition, so 'discussed "
         "about' is wrong and 'discussed the proposal' is right. The second keeps the redundant "
         "'about' and adds a redundant 'at'. The third replaces 'about' with 'on', which is the "
         "same error in another form. The fourth keeps 'about' and drops the article."),
     "shortcut": "Test whether the verb takes a direct object. 'Discuss', 'enter' and 'reach' do; "
                 "'debate about' and 'argue about' do not.",
     "trap": "'Discuss about' is extremely common in speech, and the near-synonym 'debate about' "
             "licenses the preposition, which makes it sound correct."},

    {"topic": "Error Correction",
     "prompt": "One of the reasons cited by the review committee were that the data had not been "
               "independently verified.",
     "options": ["One of the reasons cited by the review committee was that the data had not been "
                 "independently verified",
                 "One of the reasons cited by the review committee were that the data has not been "
                 "independently verified",
                 "One of the reason cited by the review committee was that the data had not been "
                 "independently verified",
                 "One of the reasons cited by the review committee were that the data had not "
                 "independently verified"],
     "answer": 0,
     "explanation": (
         "The subject is 'one', which is singular, so the verb must be 'was'. The second leaves "
         "'were' and also shifts to 'has not been', which conflicts with the past reporting "
         "frame. The third leaves the singular noun 'reason' where 'reasons' is required after "
         "'one of the'. The fourth leaves 'were' and drops the auxiliary 'been'."),
     "shortcut": "Delete the prepositional phrase: 'One ... was'. The verb belongs to 'one', not "
                 "to 'reasons'.",
     "trap": "'Reasons' is the last plural noun before the verb, and the intervening phrase is "
             "long enough that the ear loses the subject."},
]

# --------------------------------------------------------------------------- #
# Paragraph completion (4)
# --------------------------------------------------------------------------- #

COMPLETION_H = [
    {"topic": "Paragraph Completion",
     "prompt": "The department's clearance rate rose from 61% to 88% in a single year. The number "
               "of applications did not change, the staff did not change, and no new categories "
               "were opened. What did change was the practice of closing an application once the "
               "applicant had been asked for more documents. The clearance rate measured the "
               "department's own paperwork: ______",
     "options": ["a case that had been queried was recorded as one that had been cleared.",
                 "the department had become genuinely faster at processing applications.",
                 "the applicant numbers had been understated in the earlier year.",
                 "the new categories should have been opened sooner."],
     "answer": 0,
     "explanation": (
         "The paragraph traces the improvement to a change in what counted as closed, so the blank "
         "must say that the count moved without the work moving -- the first option. The second "
         "contradicts the paragraph's own account, which finds the change in a recording practice "
         "and not in processing. The third and fourth are denied by the paragraph: the numbers and "
         "the categories were both unchanged."),
     "shortcut": "The colon asks for the reason the rate rose while nothing else did. The paragraph "
                 "has already named the only thing that changed.",
     "trap": "The second option is what a rising clearance rate normally means, and the paragraph "
             "is written to show that it does not mean that here."},

    {"topic": "Paragraph Completion",
     "prompt": "Every railway timetable in the country was built from the same survey, and the "
               "survey was commissioned in 1971. Since then the track has been realigned in "
               "eleven places and no station has been added. The timetable is accurate to the "
               "minute and wrong about the route: ______",
     "options": ["precision of timing is not the same thing as accuracy of place.",
                 "the survey should be repeated every year to keep timings reliable.",
                 "the railway has become less punctual since the survey was taken.",
                 "realigning track has no effect on journey times."],
     "answer": 0,
     "explanation": (
         "The paragraph sets a precise artefact against a stale fact, and the colon asks for the "
         "general statement that reconciles them -- the first option. The second addresses a "
         "timing problem the passage says does not exist. The third contradicts 'accurate to the "
         "minute'. The fourth is false on the paragraph's own evidence and is not the point about "
         "the artefact's relationship to reality."),
     "shortcut": "Two clauses before the colon set up a contrast between precision and "
                 "correctness. The blank should name that contrast in general terms.",
     "trap": "The 1971 survey date invites a recommendation to update it, but the paragraph's "
             "complaint is conceptual, not procedural."},

    {"topic": "Paragraph Completion",
     "prompt": "The charity's annual report described its spending as 'transparent to the last "
               "rupee'. The accounts did add to the last rupee. They also recorded a grant of "
               "eleven lakh as 'programme support' when it had paid for the director's travel. "
               "Arithmetic can be exact and still conceal: ______",
     "options": ["a category, not a sum, is where a misstatement usually lives.",
                 "the director should not have travelled at the charity's expense.",
                 "the accounts were not in fact arithmetically correct.",
                 "annual reports rarely add up to the rupee."],
     "answer": 0,
     "explanation": (
         "The contrast is between a total that adds and a label that misleads, so what conceals "
         "is the classification -- the first option. The second is a judgement about conduct that "
         "the paragraph neither makes nor needs. The third contradicts 'did add to the last "
         "rupee'. The fourth is a generalisation about reports, not an explanation of how this "
         "one concealed."),
     "shortcut": "The colon asks how exact arithmetic can still conceal. The paragraph has just "
                 "shown a correct sum under a wrong heading.",
     "trap": "The travel anecdote is ethically charged, and the option that condemns it feels like "
             "the paragraph's point."},

    {"topic": "Paragraph Completion",
     "prompt": "A hospital's waiting-time statistics fell sharply in the quarter after the new "
               "triage system was introduced. Admission numbers were flat and staffing was "
               "unchanged. Patients who would once have waited in the corridor were now "
               "classified as 'under observation' and counted from a different starting point. "
               "The system had not made anyone wait less: ______",
     "options": ["it had changed where the clock began.",
                 "it had increased the number of admissions.",
                 "it had reduced staffing without anyone noticing.",
                 "it had been introduced too quickly to be evaluated."],
     "answer": 0,
     "explanation": (
         "The paragraph locates the improvement in the starting point of the measurement -- "
         "'counted from a different starting point' -- so the blank names the change of origin "
         "rather than a change in experience, which is the first option. The second is denied by "
         "'admission numbers were flat'. The third by 'staffing was unchanged'. The fourth "
         "concerns the pace of the rollout, which the paragraph does not discuss."),
     "shortcut": "The sentence repeated just before the colon is the answer's content. Look for "
                 "the option that paraphrases 'counted from a different starting point'.",
     "trap": "'Introduced too quickly to be evaluated' sounds like a cautious methodological "
             "objection and has nothing to do with the evidence given."},
]

# --------------------------------------------------------------------------- #
# Para jumbles (5) -- typed as a five-digit order
# --------------------------------------------------------------------------- #

JUMBLES_H = [
    # The first entry is a five-sentence paragraph on the measurement of unmet
    # need. An earlier draft used the objectivity paragraph and shipped it as a
    # verbatim copy of Mock 09's jumble 35, key included: the escaped newlines
    # below had been written as a literal backslash-n, so the two prompts were
    # not byte-identical and no duplicate check could see the copy.
    {"topic": "Para Jumbles",
     "prompt": "The sentences below belong to one paragraph. Type the order as a five-digit "
               "number.\n"
               "1. A waiting list records demand, and a hospital that clears its list has "
               "recorded less demand than one that does not.\n"
               "2. Every measure of unmet need is also a measure of how loudly the need was "
               "expressed.\n"
               "3. So the trust that answers its letters fastest appears to have the largest "
               "problem.\n"
               "4. Staff learn this within a year and stop counting the requests they cannot "
               "answer.\n"
               "5. What then looks like progress is partly the disappearance of the evidence.",
     "answerText": "21453",
     "explanation": (
         "Sentence 2 states the principle and 1 gives the case that follows from it: a list "
         "counts only what was asked for. Sentence 4 describes how staff respond once they "
         "have understood that, and 5 gives the consequence for the numbers. Sentence 3 draws "
         "the conclusion with 'So' and closes. The order is 2-1-4-5-3."),
     "shortcut": "Sentence 4 needs a lesson already stated, so it follows 1. Sentence 5's "
                 "'then' points back to the counting stopping in 4. Sentence 3 opens with 'So' "
                 "and closes the argument.",
     "trap": "Opening with 1, because a concrete hospital reads like a scene-setter; the "
             "principle in 2 is what the case is an instance of, and 1's 'and' assumes 2 has "
             "already been said."},

    {"topic": "Para Jumbles",
     "prompt": "The sentences below belong to one paragraph. Type the order as a five-digit "
               "number.\n"
               "1. The repair was cheap and the bridge reopened within a fortnight.\n"
               "2. For forty years the bridge carried more traffic than its designers had "
               "envisaged.\n"
               "3. The inspection that followed found a crack no one had recorded before.\n"
               "4. That fortnight, however, was the last time the bridge was described as safe.\n"
               "5. In its forty-first year a routine inspection was ordered after a lorry broke an "
               "axle on it.",
     "answerText": "35214",
     "explanation": (
         "Sentence 3 introduces the inspection, and 5 explains why it was ordered, so 5 must "
         "precede 3. Sentence 1 reports the repair that followed the crack, and 4 turns on the "
         "'fortnight' introduced in 1, so 1 precedes 4. Sentence 2 supplies the background that "
         "must come first. The order is 2-5-3-1-4."),
     "shortcut": "Find the two pairs joined by an explicit link. 'The inspection that followed' "
                 "needs an inspection already mentioned, and 'That fortnight' needs a fortnight "
                 "already given.",
     "trap": "Beginning with the forty years of traffic, because a long span reads like "
             "background; sentence 5's 'forty-first year' picks up 'forty years' and fixes the "
             "order."},

    {"topic": "Para Jumbles",
     "prompt": "The sentences below belong to one paragraph. Type the order as a five-digit "
               "number.\n"
               "1. The result is a literature in which nothing is ever quite withdrawn.\n"
               "2. A retraction is an admission that a claim was wrong.\n"
               "3. Journals, however, are judged on what they publish and not on what they "
               "retract.\n"
               "4. It follows that the incentive to retract is weaker than the incentive to "
               "publish.\n"
               "5. So a retraction is announced quietly, if it is announced at all.",
     "answerText": "23451",
     "explanation": (
         "Sentence 2 defines the act, and 3 introduces the institutional fact that bears on it, so "
         "2 precedes 3. Sentence 4 draws the consequence of 3, and 5 gives the behavioural result "
         "of 4, so 3-4-5. Sentence 1 states the effect on the literature as a whole and must come "
         "last. The order is 2-3-4-5-1."),
     "shortcut": "The connectives fix it: 'however' after the definition, 'It follows' after the "
                 "incentive comparison, 'So' after the consequence, and a closing summary with no "
                 "connective at all.",
     "trap": "Sentence 1 mentions 'the result', so it looks like a consequence that belongs after "
             "4 -- but it summarises the whole chain and closes the paragraph."},

    {"topic": "Para Jumbles",
     "prompt": "The sentences below belong to one paragraph. Type the order as a five-digit "
               "number.\n"
               "1. A village that paid no tax appears in the register only as a gap.\n"
               "2. What the archive records is therefore a history of who was worth recording.\n"
               "3. That is a different history from the one the register seems to offer.\n"
               "4. The registers were compiled for revenue, and a clerk wrote down what revenue "
               "required.\n"
               "5. Historians have learned to read those gaps as evidence, though of what is "
               "disputed.",
     "answerText": "41253",
     "explanation": (
         "Sentence 4 gives the origin of the registers and 1 gives the instance that follows "
         "from it, so 4 precedes 1. Sentence 2 generalises the instance into a claim about the "
         "archive, and 3 draws the contrast that claim sets up, so 2 precedes 3. Sentence 5 is "
         "the historian's response and closes. The order is 4-1-2-5-3."),
     "shortcut": "'Therefore' in sentence 1 needs the gap to have been established, and 'That is a "
                 "different history' needs the claim to have been stated.",
     "trap": "Ending on 5 feels right because it is a contrast, but 4 introduces a new party -- the "
             "historians -- and a paragraph does not usually return to an abstraction after "
             "introducing one."},

    {"topic": "Para Jumbles",
     "prompt": "The sentences below belong to one paragraph. Type the order as a five-digit "
               "number.\n"
               "1. Accidents rose for six years before anyone connected them to the rule.\n"
               "2. Every safety rule encodes an assumption about the scale at which it will be "
               "used.\n"
               "3. It continued to work, in the sense that the paperwork was completed.\n"
               "4. Nobody revisited the assumption, because the rule had worked.\n"
               "5. The rule was written for a fleet of twelve ships and applied to a fleet of "
               "four hundred.",
     "answerText": "25413",
     "explanation": (
         "Sentence 2 states the general principle and 5 gives the case that exposes it, so 2 "
         "precedes 5. Sentence 4 explains why the mismatch persisted and 3 qualifies 'worked', "
         "so 4 precedes 3. Sentence 1 gives the consequence and closes. The order is "
         "2-5-4-1-3."),
     "shortcut": "The general principle comes before the case, and 'It continued to work' needs the "
                 "rule to have been described as working already.",
     "trap": "Opening with the twelve-ship fleet, because concrete detail feels like a better "
             "opening than an abstraction."},
]

# --------------------------------------------------------------------------- #
# Sentence completion (7) -- three single-blank, four two-blank
# --------------------------------------------------------------------------- #

COMP_SINGLE_H = [
    {"topic": "Sentence Completion",
     "prompt": "The evidence was ______ enough to convict and ______ enough to leave the jury "
               "uneasy, which is why the verdict was unanimous and the sentence was not.",
     "options": ["firm ... thin", "thin ... firm", "strong ... firm", "weak ... faint"],
     "answer": 0,
     "explanation": (
         "A unanimous verdict needs firm evidence and an uneasy jury needs a thin case, so the "
         "pair must be strong then weak -- the first option. The second reverses it; the third "
         "gives two strong words, which would not leave a jury uneasy; the fourth gives two weak "
         "words and could not convict anyone."),
     "shortcut": "Two outcomes, two blanks: the verdict fixes the first word and the unease fixes "
                 "the second.",
     "trap": "The reversed pair is grammatical and produces a sentence that contradicts itself "
             "only on a second reading."},

    {"topic": "Sentence Completion",
     "prompt": "The report was ______ in its conclusions and ______ in its evidence: it asserted a "
               "great deal and demonstrated almost nothing.",
     "options": ["emphatic ... thin", "cautious ... abundant", "vague ... copious",
                 "tentative ... sparse"],
     "answer": 0,
     "explanation": (
         "The colon supplies the test: much assertion, little demonstration. That requires a "
         "strong first word and a weak second -- the first option. The second reverses it; the "
         "third pairs vagueness with abundance, which removes the contrast; the fourth makes both "
         "halves weak, so there is no assertion to speak of."),
     "shortcut": "The colon restates the pair. 'Asserted a great deal' fixes the first word and "
                 "'demonstrated almost nothing' the second.",
     "trap": "The fourth option sounds suitably critical and loses the contrast the sentence is "
             "built on."},

    {"topic": "Sentence Completion",
     "prompt": "Far from being ______, the new evidence was so ______ that the original hypothesis "
               "had to be abandoned altogether.",
     "options": ["conclusive ... marginal", "marginal ... conclusive", "dismissible ... slight",
                 "decisive ... negligible"],
     "answer": 1,
     "explanation": (
         "'Far from being X' sets up a reversal, so the second blank must contradict the first and "
         "explain an abandonment. Marginal then conclusive does that -- the second option. The "
         "first reverses the logic and would make abandonment inexplicable; the third gives two "
         "weak words; the fourth pairs two strong words, so nothing is reversed."),
     "shortcut": "'Far from being' guarantees the two blanks are opposites. Find the pair, then "
                 "check which order explains abandoning a hypothesis.",
     "trap": "The first option's words are opposites and the sentence reads smoothly, but a "
             "conclusive finding followed by a marginal one would not end a hypothesis."},
]

# `COMPLETION_H` is the four paragraph-completion items above. `MULTI_H` is the
# remaining four sentence completions and `FILLER_H` the seventh, which travels in
# the `vocab` slot the way sets D, E, F and G carry theirs. Keeping the names the
# engine expects (`ERROR_H`, `COMPLETION_H`, `MULTI_H`, `JUMBLES_H`, `FILLER_H`)
# means `_set_for` reads exactly like the earlier sets.
FILLER_H = COMP_SINGLE_H[0]
# `multi` in the engine is a 7-item sentence-completion block: six two-blank
# fillers written here plus FILLER_H carried in the `vocab` slot, which the
# engine appends as the seventh. Set G's MULTI_G holds seven and its FILLER_G
# duplicates one of them, which prints eight completions against a paper that
# asks seven; that is the defect this set is written to avoid. Six plus one.
MULTI_H = [
    {"topic": "Sentence Completion",
     "prompt": "Although the proposal was ______ in principle, its ______ in practice was never "
               "established, and the committee declined to fund it.",
     "options": ["sound ... feasibility", "doubtful ... viability", "flawed ... soundness",
                 "attractive ... impossibility"],
     "answer": 0,
     "explanation": (
         "The structure is a concession followed by a reservation: something is accepted in "
         "principle and untested in practice, which is 'sound ... feasibility'. The second makes "
         "the principle doubtful, which contradicts 'Although'. The third pairs a flaw with a "
         "strength and loses the concessive shape. The fourth ends on 'impossibility', which is a "
         "finding rather than something left unestablished."),
     "shortcut": "'Although' plus a refusal of funding means the first blank must be favourable and "
                 "the second must be the reason it was declined.",
     "trap": "The third option's words are both evaluative and read as a balanced judgement, but "
             "the second word reverses the first."},

    {"topic": "Sentence Completion",
     "prompt": "The lecture was ______ in its scholarship and ______ in its delivery: the audience "
               "left persuaded and exhausted in equal measure.",
     "options": ["impeccable ... relentless", "sloppy ... brisk", "narrow ... brief",
                 "original ... breezy"],
     "answer": 0,
     "explanation": (
         "The colon says the audience was persuaded and exhausted, so the scholarship must be "
         "strong and the delivery punishing -- 'impeccable ... relentless'. The second pairs weak "
         "scholarship with a good delivery. The third would not persuade anyone of much. The fourth "
         "pairs originality with lightness, which cannot exhaust an audience."),
     "shortcut": "'Persuaded' fixes the first blank and 'exhausted' the second. Both words in the "
                 "pair must be implied by the clause after the colon.",
     "trap": "The second option's words are plausible individually, and 'brisk' would not exhaust "
             "anyone."},

    {"topic": "Sentence Completion",
     "prompt": "The scheme was ______ by design and ______ in effect: the rules were written so "
               "that almost no one could qualify, and almost no one did.",
     "options": ["generous ... generous", "exclusive ... exclusive", "generous ... exclusive",
                 "exclusive ... generous"],
     "answer": 1,
     "explanation": (
         "The colon gives the test twice over: the rules excluded nearly everyone and nearly "
         "everyone was excluded, so both blanks take the same word -- 'exclusive ... exclusive'. "
         "The third option is the flattering reading that the rest of the sentence refuses. The "
         "first is its opposite. The fourth reverses the pair and describes a scheme that failed "
         "to do what it was designed to do."),
     "shortcut": "When the colon restates the sentence, check whether the two blanks should agree. "
                 "Here 'by design' and 'in effect' point the same way.",
     "trap": "'Generous by design, exclusive in effect' is the shape most sentences of this form "
             "take, so the parallel pair reads wrong on a first pass."},

    {"topic": "Sentence Completion",
     "prompt": "The minister's answers were ______ but not ______: they gave away nothing that "
               "could be quoted against her and left the committee none the wiser.",
     "options": ["evasive ... informative", "candid ... evasive", "brief ... evasive",
                 "informative ... evasive"],
     "answer": 0,
     "explanation": (
         "'Not' sets up a contrast, and the colon says nothing useful was conceded, so the first "
         "word describes deflection and the second describes what it was not -- 'evasive ... "
         "informative'. The second and fourth put the informative word first and make the sentence "
         "self-contradictory. The third loses the contrast entirely."),
     "shortcut": "The 'but not' makes the two blanks opposites, and the colon tells you which way "
                 "round. Nothing was given away, so the first word is the negative one.",
     "trap": "The second option begins with the word a committee would hope for, and the sentence "
             "describes the opposite."},

    {"topic": "Sentence Completion",
     "prompt": "The historian's argument is ______ rather than ______: she does not claim that the "
               "treaty caused the war, only that it made the war easier to begin.",
     "options": ["modest ... sweeping", "sweeping ... modest", "ambiguous ... precise",
                 "speculative ... evidential"],
     "answer": 0,
     "explanation": (
         "'Rather than' sets the two blanks against each other, and the clause after the colon "
         "states a limited claim as against a large one -- 'modest ... sweeping'. The second "
         "reverses it, which would make her claim the grand one she explicitly disowns. The third "
         "and fourth name different contrasts from the one the sentence makes."),
     "shortcut": "The colon's 'not ... only' construction gives the two positions. The first is the "
                 "one she holds, and it is the smaller.",
     "trap": "Historians are usually criticised for over-reaching, so the sweeping word looks like "
             "the accusation the sentence is making."},

    {"topic": "Sentence Completion",
     "prompt": "The vaccine's protection was ______ but ______: it prevented severe illness "
               "almost completely and transmission hardly at all.",
     "options": ["narrow ... deep", "broad ... shallow", "comprehensive ... enduring",
                 "partial ... lasting"],
     "answer": 0,
     "explanation": (
         "The colon gives the two halves: near-complete protection against one outcome and almost "
         "none against another, which is a protection narrow in the range of what it covers even "
         "while being deep where it applies -- 'narrow ... deep'. The second reverses both. The "
         "third claims breadth and durability, neither of which is mentioned. The fourth pairs "
         "partiality with duration, which the sentence does not discuss."),
     "shortcut": "The colon names two outcomes. One is covered almost completely and the other "
                 "hardly at all, so the first blank is about range and the second about depth.",
     "trap": "'Broad ... shallow' uses the natural pairing of breadth and depth and inverts which "
             "half of the sentence is which."},
]
# Every reading question carries its passage. Set F shipped without this loop and
# its twelve reading questions printed as bare questions with nothing above them,
# which no gate caught until a rebuilt page was read by hand.
for _q in RC_H1:
    _q["passage"] = PASSAGE_H1
for _q in RC_H2:
    _q["passage"] = PASSAGE_H2

RC_H = RC_H1 + RC_H2
