"""Exam Mock 07 — the verbal half, written whole for the fifth paper.

The four shipped mocks draw their verbal section from written sets A, B, C and
D. A fifth paper cannot reuse any of them: the clone gate holds the verbal
section to zero shared stems, and reusing a passage would put the same reading
in front of a candidate twice. So this file carries a complete set E.

Layout, from the 2026 paper's block split (the same split `varc_engine`
assembles and asserts):

    reading comprehension   12   two passages of six
    phrasal verbs            3
    idioms                   3
    paragraph completion     4
    error correction         5
    sentence completion      7   six multi-blank plus one single blank
    paragraph jumbles        5   typed as a five-digit order
    conversation analysis    6   six questions on one transcript

RC_E takes the place of the engine's "two passages plus a third block" and is
used whole, the way set D is: twelve questions written against two passages, six
each, with no bolt-on extra. The one item that the engine takes from the
single-blank shelf is FILLER_E, so it is written here rather than left to
default.

Every jumble's key moves at least four of its five sentences, because
`exam_standard.pre_solved` refuses a scramble that leaves two or more in place.
"""
from __future__ import annotations


# --------------------------------------------------------------------------- #
# reading comprehension — two passages of six
# --------------------------------------------------------------------------- #

PASSAGE_E1 = (
    "For most of the twentieth century the standard account of the spread of "
    "writing treated it as a technology that travelled on its own merits: a "
    "society acquired it because it was useful, much as it might acquire the "
    "wheel. That account has not survived contact with the record. Writing "
    "appeared in Mesopotamia for keeping accounts, not for literature, and it "
    "was used for roughly a thousand years before anyone thought to record a "
    "sentence that was not a transaction. When it did travel, it travelled with "
    "the people who already kept accounts.\n\n"
    "The case that has done most to complicate the story is the one from the "
    "Andean highlands, where a complex state administered a large population "
    "with no writing at all. The knot-records known as khipu encoded "
    "quantities, and possibly more than quantities, on cords, and they "
    "supported the tribute accounting of an empire of millions. The usual "
    "reply, that khipu are not really writing, is worth examining, because it "
    "turns out to depend less on what khipu are than on what the person "
    "defining writing has already decided writing must do.\n\n"
    "Two assumptions do the work here. The first is that writing is defined by "
    "its capacity for prose: if a system cannot record an argument, it is not "
    "writing. The second is that the important question about a record system "
    "is what it can express rather than what it can administer. Both are "
    "assumptions about value dressed as definitions. A tax office is not a "
    "failed literary form. It is a functioning institution, and the notation "
    "that serves it is doing precisely what notation is for.\n\n"
    "None of this argues that khipu and alphabets are the same kind of thing. "
    "The point is narrower and more useful: the category was never neutral. "
    "Scholars who wanted to explain why some societies 'reached' writing and "
    "others did not needed a definition that would sort the cases for them, "
    "and they built one. Once the definition is set aside, the interesting "
    "questions become empirical rather than evaluative. What did a given "
    "notation make easy to keep track of? What did it make hard? Who could "
    "read it, and what did their ability to read it give them? Those questions "
    "have answers. 'Is it really writing' has only a decision."
)

RC_E1 = [
    {"topic": "Reading Comprehension",
     "prompt": "The author's main purpose is to",
     "options": ["describe how khipu records were produced.",
                 "argue that a familiar definition of writing smuggles in an evaluation.",
                 "establish that Andean society had no administration.",
                 "show that alphabetic writing spread more slowly than was thought."],
     "answer": 1,
     "explanation": ("The passage spends its middle on the definition of writing and its closing "
                     "paragraph on the assumption 'dressed as definitions', which is an evaluative "
                     "claim presented as a neutral one. Production of khipu is never described. "
                     "Administration is said to have been extensive, not absent. The speed of "
                     "alphabetic spread is not discussed at all."),
     "shortcut": "The last paragraph usually names the purpose; here it rejects 'is it really writing' as a decision rather than a finding.",
     "trap": "The khipu discussion is long and vivid, which makes a descriptive answer feel right."},
    {"topic": "Reading Comprehension",
     "prompt": "According to the passage, writing in Mesopotamia was first used for",
     "options": ["religious ritual.", "accounting.", "historical record.", "poetry."],
     "answer": 1,
     "explanation": ("The passage says it 'appeared in Mesopotamia for keeping accounts, not for "
                     "literature'. Ritual, history and poetry are all things the passage says came "
                     "later or not at all within the first thousand years."),
     "shortcut": "The first paragraph states the use directly; do not infer beyond it.",
     "trap": "The mention of literature later in the same sentence invites the opposite answer."},
    {"topic": "Reading Comprehension",
     "prompt": "The phrase 'assumptions about value dressed as definitions' suggests that the definition of writing",
     "options": ["is technically imprecise.",
                 "embeds a judgement about which uses of notation matter.",
                 "has been abandoned by most scholars.",
                 "was invented before khipu were discovered."],
     "answer": 1,
     "explanation": ("'Dressed as' marks a disguise: something evaluative is being presented as "
                     "something neutral. The passage spells out the judgement two sentences "
                     "earlier, that expression matters more than administration. Technical "
                     "imprecision is not the complaint. The passage says the assumption has done "
                     "work, not that scholars have dropped it."),
     "shortcut": "'Dressed as' always signals a mismatch between appearance and content.",
     "trap": "The word 'definition' points at precision, which is not what the sentence is about."},
    {"topic": "Reading Comprehension",
     "prompt": "The author's attitude to the claim that khipu are not really writing is best described as",
     "options": ["dismissive of the evidence for it.",
                 "sceptical of the question rather than the answer.",
                 "convinced by it.",
                 "undecided."],
     "answer": 1,
     "explanation": ("The author does not dispute that khipu differ from alphabets; the closing "
                     "paragraph says so explicitly. What is rejected is the framing: 'is it really "
                     "writing has only a decision'. That is scepticism about whether the question is "
                     "well formed, not a verdict on the evidence or an open mind."),
     "shortcut": "Look for the sentence that concedes something while rejecting the framing.",
     "trap": "'None of this argues that khipu and alphabets are the same kind of thing' reads like agreement with the claim."},
    {"topic": "Reading Comprehension",
     "prompt": "Which claim about notation would the author most likely accept?",
     "options": ["A notation's importance can be assessed by what it makes easy to track.",
                 "A society without prose has no record system worth studying.",
                 "Khipu should be classified as alphabetic writing.",
                 "The value of writing lies in its capacity for argument."],
     "answer": 0,
     "explanation": ("The final paragraph proposes exactly this: ask what a notation made easy to "
                     "keep track of and what it made hard. The second and fourth options restate the "
                     "assumption the passage is attacking. The third is denied outright by the "
                     "concession that the two are not the same kind of thing."),
     "shortcut": "An 'accept' question usually asks you to pick the passage's own recommendation.",
     "trap": "Option D sounds humane and literary, which suits the passage's tone but not its argument."},
    {"topic": "Reading Comprehension",
     "prompt": "The example of the Andean state is introduced in order to",
     "options": ["prove that writing is unnecessary for complex government.",
                 "show that a single counter-example complicates an account already under strain.",
                 "compare two systems of notation in detail.",
                 "date the invention of the khipu."],
     "answer": 1,
     "explanation": ("The passage says the case 'has done most to complicate the story', which is a "
                     "claim about its role in an argument already found wanting, not a proof of "
                     "necessity either way. The comparison is explicitly not detailed, and no date "
                     "is offered."),
     "shortcut": "'In order to' asks for a role in the argument, not a fact about the example.",
     "trap": "The word 'prove' feels decisive, and the example is indeed the strongest evidence offered."},
]

PASSAGE_E2 = (
    "The argument for charging drivers for road use has an unusual property: it "
    "is almost universally endorsed by transport economists and almost "
    "universally resented by the people who would pay it. The standard "
    "explanation is that the public has not understood the case. That "
    "explanation is too kind to the economists. Most objections are not "
    "misunderstandings of the economics; they are claims about fairness that "
    "the economics has no way to answer.\n\n"
    "Consider what a congestion charge does. It prices a road that was "
    "previously unpriced. Efficiency improves, because a scarce resource now "
    "goes to those who value it most, and the improvement is real. But the "
    "distribution of that gain is not neutral, and the charge is regressive in "
    "a specific sense: it falls on a fixed quantity of a necessity, so it takes "
    "a larger share of a small budget than of a large one. A scheme can be "
    "efficient and regressive at once. When it is, the economist's case answers "
    "a question the objector was not asking.\n\n"
    "The reply usually offered is that the revenue can be recycled, returned as "
    "a rebate or spent on the transport the charge is meant to ration. This is "
    "true, and it is also a separate policy. Whether a charge is fair depends on "
    "the whole package, and the package is a political choice that the efficiency "
    "argument does not settle. Presenting the charge alone as obviously correct, "
    "and the objection as ignorance, has the effect of removing that choice from "
    "the room.\n\n"
    "There is a further cost, which the economists tend to underrate. A charge "
    "that is efficient but is experienced as unfair does not survive contact "
    "with a ballot. Schemes withdrawn after protest are not hypothetical; they "
    "are the ordinary fate of the ones introduced without a rebate attached. "
    "The efficiency argument, made in isolation and pressed hard, is therefore "
    "not merely impolitic. It is a reason the policy fails."
)

RC_E2 = [
    {"topic": "Reading Comprehension",
     "prompt": "The passage's central claim is that",
     "options": ["congestion charges are economically unsound.",
                 "objections to road pricing are mostly claims about fairness that economics cannot settle.",
                 "the public misunderstands the economics of road pricing.",
                 "rebates make congestion charges unnecessary."],
     "answer": 1,
     "explanation": ("The first paragraph sets it out: objections 'are claims about fairness that the "
                     "economics has no way to answer'. Economic soundness is conceded throughout, not "
                     "denied. Public misunderstanding is named as the standard explanation and then "
                     "rejected as 'too kind'. Rebates are said to matter, not to make the charge "
                     "unnecessary."),
     "shortcut": "The sentence after 'That explanation is too kind' carries the thesis.",
     "trap": "The opening sentence sets up an efficiency case, so an answer about economic soundness feels central."},
    {"topic": "Reading Comprehension",
     "prompt": "'Regressive in a specific sense' is explained in the passage as a charge that",
     "options": ["rises with the distance travelled.",
                 "falls on a fixed quantity of a necessity, so it takes a larger share of a small budget.",
                 "is collected only from wealthy drivers.",
                 "raises more revenue than the road costs."],
     "answer": 1,
     "explanation": ("The passage defines it immediately and in those words: it falls on 'a fixed "
                     "quantity of a necessity, so it takes a larger share of a small budget than of a "
                     "large one'. Nothing about distance, the identity of payers, or revenue against "
                     "cost is offered."),
     "shortcut": "When a passage defines its own term in the same sentence, the definition is the answer.",
     "trap": "The word 'specific' suggests a technical sense, which invites a technical guess."},
    {"topic": "Reading Comprehension",
     "prompt": "The author says the standard explanation is 'too kind to the economists' because it",
     "options": ["credits them with more public support than they have.",
                 "treats a disagreement about values as a failure of understanding.",
                 "assumes economists pay the charge themselves.",
                 "underestimates the revenue a charge raises."],
     "answer": 1,
     "explanation": ("Calling the objection ignorance lets the economist keep the argument and blame "
                     "the audience. The passage's alternative is that objectors understand and "
                     "disagree about fairness, which is a disagreement in values. Public support, who "
                     "pays, and revenue levels play no part in the phrase."),
     "shortcut": "'Too kind' means the explanation gives the economists an undeserved exit.",
     "trap": "Kindness suggests generosity of spirit, which points at public support rather than at who is being let off."},
    {"topic": "Reading Comprehension",
     "prompt": "Which statement would the author most likely reject?",
     "options": ["Whether a road charge is fair depends on more than the charge itself.",
                 "An efficient policy that is experienced as unfair may still endure.",
                 "Rebates are irrelevant to the fairness of a charge.",
                 "The revenue from a charge can be returned to drivers."],
     "answer": 2,
     "explanation": ("The third paragraph makes fairness depend on 'the whole package', and a rebate "
                     "is part of that package, so calling rebates irrelevant contradicts the passage "
                     "directly. The first option restates the passage; the fourth is granted; the "
                     "second is the opposite of the passage's claim that such schemes are usually "
                     "withdrawn."),
     "shortcut": "A 'reject' question: look for the option that contradicts an explicit sentence.",
     "trap": "Option B is the passage's own claim reversed, which is easy to misread as agreement."},
    {"topic": "Reading Comprehension",
     "prompt": "The final paragraph adds to the argument by",
     "options": ["quantifying the revenue a charge would raise.",
                 "showing that the political failure of the policy is itself a cost of arguing it badly.",
                 "conceding that economists are right about efficiency.",
                 "comparing two cities that introduced charges."],
     "answer": 1,
     "explanation": ("The paragraph moves from fairness to consequences: pressed in isolation, the "
                     "efficiency argument is 'a reason the policy fails'. No figures, no cities and no "
                     "new concession appear; efficiency was conceded earlier."),
     "shortcut": "Ask what the paragraph adds, not what the passage already established.",
     "trap": "The concession about efficiency is real but belongs to the second paragraph, not this one."},
    {"topic": "Reading Comprehension",
     "prompt": "The tone of the passage towards transport economists is best described as",
     "options": ["contemptuous.", "hostile and dismissive.", "critical but conceding their central claim.",
                 "wholly admiring."],
     "answer": 2,
     "explanation": ("The passage grants that 'the improvement is real' and that the economists' "
                     "efficiency case is correct, while criticising the way they argue it and the "
                     "distributional blind spot. That is criticism inside agreement, not contempt or "
                     "hostility, and not admiration."),
     "shortcut": "Look for both a concession and a criticism and pick the option that carries both.",
     "trap": "Phrases like 'too kind' and 'tend to underrate' sound hostile, and one hostile word is enough to pull an answer."},
]


# --------------------------------------------------------------------------- #
# conversation analysis — one transcript, six questions
# --------------------------------------------------------------------------- #

CONVERSATION_E = (
    "The following exchange is from a library committee deciding whether to move "
    "its rare holdings off site.\n\n"
    "CURATOR: The basement floods. Not often, but it has flooded twice in twelve "
    "years, and the second time we lost eleven volumes. Moving the rare stock to "
    "the facility at Wexford removes that risk entirely.\n\n"
    "LIBRARIAN: It also removes the stock from the building. Our readers are not "
    "collectors; they are people who ask to see a thing because it is here. A "
    "researcher who has to book a van is a researcher who does not come.\n\n"
    "CURATOR: Sixteen readers a year consult the rare stock. Sixteen. We are "
    "insuring a collection against water damage at the cost of the use it is "
    "meant to have.\n\n"
    "LIBRARIAN: You are counting visits and calling it use. Three of those "
    "sixteen were consultations that produced the catalogue entries half the "
    "department now relies on. The number is small because the collection is "
    "small, not because it is idle.\n\n"
    "DIRECTOR: Both of you are arguing about the wrong variable. The question "
    "is not whether the basement is safe. It is whether we are prepared to pay "
    "for a safe basement, and the answer to that has been no for four budgets "
    "running.\n\n"
    "CURATOR: Then we should stop pretending the choice is between two kinds of "
    "safety. It is between a risk we have measured and a loss we have not.\n\n"
    "LIBRARIAN: That is the first thing said today that I agree with."
)

CONVERSATION_QUESTIONS_E = [
    {"topic": "Conversation Analysis",
     "prompt": "The librarian's principal objection to the move is that it would",
     "options": ["cost more than the curator admits.",
                 "remove the collection from the place where its readers can reach it.",
                 "damage the volumes in transit.",
                 "require the catalogue to be rewritten."],
     "answer": 1,
     "explanation": ("The librarian says the move 'removes the stock from the building' and follows "
                     "with the reader who must book a van. Cost is the curator's subject, not the "
                     "librarian's objection. Transit damage is never mentioned, and the catalogue is "
                     "cited as evidence of use, not as a burden."),
     "shortcut": "The first librarian turn states the objection before offering any evidence.",
     "trap": "The sixteen-reader argument makes the exchange sound like a dispute about numbers."},
    {"topic": "Conversation Analysis",
     "prompt": "The curator's mention of 'sixteen readers a year' is intended to",
     "options": ["set the collection's use against the cost of protecting it.",
                 "show that the collection is used heavily.",
                 "prove that the librarian has miscounted.",
                 "propose a new reading room."],
     "answer": 0,
     "explanation": ("The figure is offered as a ratio: 'insuring a collection against water damage "
                     "at the cost of the use it is meant to have'. It is an argument about trading one "
                     "good for another, not a claim that use is high, and no miscount is alleged. A "
                     "reading room is not proposed by anyone."),
     "shortcut": "Follow the sentence after the number; the number is there to be weighed against something.",
     "trap": "A small number looks like evidence of neglect, which is how the librarian reads it."},
    {"topic": "Conversation Analysis",
     "prompt": "The librarian's reply about the catalogue entries is best understood as",
     "options": ["rejecting the figure as fabricated.",
                 "arguing that counting visits understates the collection's value.",
                 "agreeing that sixteen is a small number.",
                 "changing the subject to cataloguing standards."],
     "answer": 1,
     "explanation": ("'You are counting visits and calling it use' is a challenge to the measure, not "
                     "to the arithmetic, and the catalogue point supplies value that a visit count "
                     "cannot see. The librarian agrees the number is small but disputes what it "
                     "shows, which is not the same as agreeing with the curator's conclusion."),
     "shortcut": "When a speaker says 'you are counting X and calling it Y', they are disputing the metric.",
     "trap": "'The number is small because the collection is small' reads like agreement with sixteen."},
    {"topic": "Conversation Analysis",
     "prompt": "The director's intervention is designed to",
     "options": ["settle the dispute in the curator's favour.",
                 "reframe the disagreement as a question about willingness to pay.",
                 "postpone the decision to the next meeting.",
                 "question whether the basement floods."],
     "answer": 1,
     "explanation": ("The director says both are arguing about the wrong variable and names the real "
                     "question as whether the committee will pay for a safe basement. That is a "
                     "reframing, and it favours neither side. No postponement is proposed, and the "
                     "flooding is treated as established."),
     "shortcut": "'You are arguing about the wrong variable' is a reframing signal.",
     "trap": "The four budgets line sounds like a decision against the move, which points at the wrong option."},
    {"topic": "Conversation Analysis",
     "prompt": "By 'a risk we have measured and a loss we have not', the curator means that",
     "options": ["the facility at Wexford has been inspected.",
                 "flood damage is a known quantity while the cost of lost use is speculative.",
                 "the library has never measured its flood risk.",
                 "the librarian's figures cannot be verified."],
     "answer": 1,
     "explanation": ("The contrast is between two kinds of harm: one that has been observed twice in "
                     "twelve years with a known loss, and one -- the loss of use -- that nobody has "
                     "priced. Wexford's inspection is not at issue; the librarian's figures are not "
                     "disputed as figures."),
     "shortcut": "A contrast of 'measured' and 'not' is a contrast of evidence, not of safety.",
     "trap": "'A loss we have not' can be read as a denial that any loss would occur."},
    {"topic": "Conversation Analysis",
     "prompt": "The librarian's closing remark indicates that",
     "options": ["the librarian now supports moving the collection.",
                 "the librarian agrees with the curator's framing of uncertainty.",
                 "the committee has reached a decision.",
                 "the curator has withdrawn the proposal."],
     "answer": 1,
     "explanation": ("What the librarian agrees with is the curator's point that the choice is between "
                     "a measured risk and an unpriced loss, not with the move itself. Nothing is "
                     "decided, and nothing is withdrawn; the exchange ends before any vote."),
     "shortcut": "Agreeing with a sentence is not agreeing with a proposal.",
     "trap": "The word 'agree' suggests a change of side, and the curator's proposal is the obvious side."},
]


# --------------------------------------------------------------------------- #
# phrasal verbs — 3
# --------------------------------------------------------------------------- #

PHRASAL_E = [
    {"topic": "Phrasal Verbs",
     "prompt": "The committee had been told the accounts were sound, but the auditor ___ at the "
               "last moment and refused to sign them.",
     "options": ["backed out", "backed up", "backed down", "backed onto"],
     "answer": 0,
     "explanation": ("'Back out' means to withdraw from an undertaking already accepted, which is what "
                     "the auditor does. 'Back up' means to support, or to make a copy. 'Back down' "
                     "means to withdraw a claim under pressure, which does not fit a refusal to "
                     "sign. 'Back onto' describes a vehicle reversing."),
     "shortcut": "'At the last moment' signals withdrawal from something already agreed.",
     "trap": "'Back down' also means retreating, but it describes abandoning a position under pressure rather than declining to sign."},
    {"topic": "Phrasal Verbs",
     "prompt": "The two accounts of the accident differ in every particular, and it will take more "
               "than one interview to ___ which of them is closer to what happened.",
     "options": ["get across", "get at", "get by", "get over"],
     "answer": 1,
     "explanation": ("'Get at' means to reach or discover something that is not immediately "
                     "available, which is the work of establishing what happened. 'Get across' "
                     "means to communicate something successfully. 'Get by' means to manage with "
                     "limited means. 'Get over' means to recover from."),
     "shortcut": "If the object is a truth that has to be reached, the verb is 'get at'.",
     "trap": "'Get across' is common in report-writing and sounds official."},
    {"topic": "Phrasal Verbs",
     "prompt": "The department had promised the new system for two years, and when the deadline "
               "passed without it, the explanation the director gave did not ___ with the one the "
               "engineers had given.",
     "options": ["tally up", "square up", "line up", "ring in"],
     "answer": 2,
     "explanation": ("'Line up with' means to be consistent with, which is what a comparison of two "
                     "accounts tests. 'Tally up' means to add up a set of figures. 'Square up' means "
                     "to settle a debt or to prepare for a fight. 'Ring in' means to telephone or "
                     "to announce."),
     "shortcut": "Two accounts that should agree either 'line up' or fail to.",
     "trap": "'Square up with' looks close, but it settles a debt rather than comparing stories."},
]


# --------------------------------------------------------------------------- #
# idioms — 3
# --------------------------------------------------------------------------- #

IDIOMS_E = [
    {"topic": "Idioms",
     "prompt": "The consultants delivered a fifty-page report that recommended exactly what the "
               "staff had proposed in the first week. It was, as one manager put it, ___.",
     "options": ["a red herring", "old wine in new bottles", "a storm in a teacup",
                 "a shot in the dark"],
     "answer": 1,
     "explanation": ("'Old wine in new bottles' describes something familiar presented as though it "
                     "were new, which is exactly a restatement of what staff already said inside a "
                     "long document. 'A red herring' is a distraction from the real question. 'A "
                     "storm in a teacup' is disproportionate fuss about something trivial. 'A shot "
                     "in the dark' is a guess."),
     "shortcut": "The contrast between the length of the report and the age of its content is the whole joke.",
     "trap": "'A storm in a teacup' fits the sense of fuss, but the complaint here is about novelty, not size."},
    {"topic": "Idioms",
     "prompt": "The team had no budget, no authority and a fortnight to act, so they did what they "
               "could and decided to ___ until the new year, when the restructuring would be settled.",
     "options": ["mark time", "call time", "keep time", "beat time"],
     "answer": 0,
     "explanation": ("'Mark time' means to wait in position without making progress, which is what "
                     "doing what one can while waiting for a decision amounts to. 'Call time' means "
                     "to end something. 'Keep time' means to maintain rhythm. 'Beat time' means to "
                     "indicate rhythm physically."),
     "shortcut": "'Until' plus a pending decision points at waiting rather than ending.",
     "trap": "'Call time' sounds decisive and suits a deadline, but it closes the matter instead of waiting."},
    {"topic": "Idioms",
     "prompt": "For three meetings the officer had promised a decision, then produced a reason each "
               "time for why it could not be taken. By the fourth, the chair said the pattern was "
               "clear enough and asked him to ___.",
     "options": ["put his cards on the table", "lay down the law", "draw the short straw",
                 "take the bull by the horns"],
     "answer": 0,
     "explanation": ("'Put your cards on the table' means to state your real position openly, which is "
                     "what the chair is asking for after three evasions. 'Lay down the law' means to "
                     "issue instructions with authority, which is what the chair does rather than "
                     "requests. 'Draw the short straw' means to be chosen for something unpleasant. "
                     "'Take the bull by the horns' means to confront a difficulty directly, which the "
                     "officer is being asked to stop avoiding."),
     "shortcut": "Three evasions followed by a request means the request is for candour.",
     "trap": "'Take the bull by the horns' also involves facing something, but it names the action rather than the disclosure."},
]


# --------------------------------------------------------------------------- #
# paragraph completion — 4
# --------------------------------------------------------------------------- #

COMPLETION_E = [
    {"topic": "Paragraph Completion",
     "prompt": "A bridge is inspected every two years, and the inspections are thorough. The "
               "difficulty is what an inspection can see. A crack that has begun inside a bearing "
               "is invisible until it reaches the surface, and by then it has been growing for "
               "longer than the interval between visits. ___",
     "options": ["The bridge is therefore unsafe and should be closed.",
                 "An inspection schedule measures how often we look, not how much we can know.",
                 "Inspections should therefore be made annual.",
                 "Bearings are the least reliable part of any bridge."],
     "answer": 1,
     "explanation": ("The paragraph's point is a limit on what looking can reveal, not a verdict on "
                     "the bridge or a figure for how often to look. The second option draws the "
                     "conclusion the contrast supports, keeping visibility distinct from frequency. "
                     "Closing the bridge is far stronger than the evidence. Annual inspections do "
                     "not fix invisibility. Nothing is said about bearings against other parts."),
     "shortcut": "The last sentence should draw the paragraph's own distinction, which is looking often against seeing deep.",
     "trap": "The third option sounds like the practical response the passage is building towards."},
    {"topic": "Paragraph Completion",
     "prompt": "The museum's labels were rewritten to remove every word a visitor might not know. "
               "Visitors read them more quickly, and surveys showed higher satisfaction. What the "
               "surveys could not show was whether anything had been understood, because the "
               "questions had been rewritten too. ___",
     "options": ["Plain language is therefore a mistake.",
                 "The improvement that was measured and the improvement that was wanted are not the same thing.",
                 "Visitors prefer simpler labels.",
                 "Surveys are an unreliable instrument in museums."],
     "answer": 1,
     "explanation": ("The paragraph sets measured satisfaction against unmeasured understanding and "
                     "leaves the contrast standing. The second option names that gap without "
                     "condemning plain language, which the passage does not do. Visitor preference "
                     "is already granted. Blaming surveys generally overreaches from one design fault."),
     "shortcut": "When a paragraph sets A against not-B, the closing sentence should name the difference.",
     "trap": "The fourth option is a tempting generalisation, and it is the explanation the passage offers for one case only."},
    {"topic": "Paragraph Completion",
     "prompt": "For twenty years the agency published its error rate and for twenty years it fell. "
               "Then it changed what counted as an error, and the rate fell faster than the work "
               "improved. Nobody had done anything wrong; the measure had simply been made ___.",
     "options": ["more precise.", "easier to satisfy without the underlying work changing.",
                 "public for the first time.", "available to the press."],
     "answer": 1,
     "explanation": ("The paragraph's evidence is that the rate fell faster than the work improved, "
                     "which means the measured thing had come loose from the thing it was supposed "
                     "to measure. The second option states exactly that. Greater precision would "
                     "not explain the divergence. Publication is not at issue, since the rate had "
                     "been published for twenty years."),
     "shortcut": "'The rate fell faster than the work improved' is the sentence that tells you what the blank must mean.",
     "trap": "'More precise' sounds like a technical improvement, and precision is often the stated aim of a metric change."},
    {"topic": "Paragraph Completion",
     "prompt": "Two departments were asked to forecast demand for the same service. One used a "
               "model with forty inputs, the other a rule of thumb and last year's figures. Over "
               "three years the simpler forecast was closer every time. The reason is not that "
               "models are useless but that ___",
     "options": ["the second department employed better analysts.",
                 "a forecast is judged on a handful of cases, and a model with forty inputs has forty chances to be wrong.",
                 "demand for the service is unpredictable.",
                 "the first department had an interest in a high forecast."],
     "answer": 1,
     "explanation": ("The closing clause has to supply the mechanism behind the result, and the "
                     "second option supplies one that follows from the facts given: many inputs, few "
                     "observations. Analyst quality, unpredictability and motive are all introduced "
                     "by the option and supported by nothing in the paragraph."),
     "shortcut": "The 'not X but Y' frame tells you the blank must give the real cause, so look for a mechanism, not a motive.",
     "trap": "Option D offers a story about incentives, which is vivid and entirely unsupported."},
]


# --------------------------------------------------------------------------- #
# error correction — 5
# --------------------------------------------------------------------------- #

ERROR_E = [
    {"topic": "Error Correction",
     "prompt": "The number of applications received this year have risen sharply, chiefly because "
               "the deadline was moved forward and the fee was reduced.",
     "options": ["The number of applications received this year have risen sharply",
                 "The number of applications received this year has risen sharply",
                 "The number of applications received this year have rose sharply",
                 "The numbers of applications received this year has risen sharply"],
     "answer": 1,
     "explanation": ("'The number of' is a singular subject taking a singular verb, so 'has risen' is "
                     "required. The plural noun 'applications' sits nearest the verb and pulls it "
                     "toward the plural, which is how the error survives proofreading. The third "
                     "option compounds a subject-verb error with a tense error, and the fourth "
                     "changes the subject to 'numbers', which the sentence does not support — "
                     "there is one number."),
     "shortcut": "'The number of' is singular; 'a number of' is plural.",
     "trap": "The plural noun immediately before the verb is the strongest local cue, and it is the wrong one."},
    {"topic": "Error Correction",
     "prompt": "Neither the chair nor the two external members was willing to say on the record "
               "that the proposal had been rejected.",
     "options": ["Neither the chair nor the two external members was willing to say",
                 "Neither the chair nor the two external members were willing to say",
                 "Neither the chair or the two external members was willing to say",
                 "Neither the chair nor the two external members was willing for saying"],
     "answer": 1,
     "explanation": ("In a 'neither ... nor' construction the verb agrees with the nearer subject, "
                     "which here is 'the two external members' and is plural, so it must be 'were "
                     "willing'. The third option breaks the correlative pair, which has to be "
                     "'neither ... nor'. The fourth replaces the infinitive 'to say' with a "
                     "construction English does not use here."),
     "shortcut": "With 'neither ... nor', look at the subject after 'nor'.",
     "trap": "'Neither' reads as singular and is often enough to justify the singular verb — but not when 'nor' is followed by a plural."},
    {"topic": "Error Correction",
     "prompt": "Having examined the samples for six weeks, the contamination was traced by the "
               "laboratory to a single supplier in the north.",
     "options": ["the contamination was traced by the laboratory to a single supplier",
                 "the laboratory traced the contamination to a single supplier",
                 "the contamination has been traced by the laboratory to a single supplier",
                 "the laboratory was tracing the contamination to a single supplier"],
     "answer": 1,
     "explanation": ("The opening participial phrase 'having examined the samples' has to modify the "
                     "subject of the main clause. As printed, that subject is 'the contamination', "
                     "which did not examine anything. The second option makes the laboratory the "
                     "subject, which is what did the examining. The third keeps the same dangling "
                     "participle, and the fourth changes the tense without fixing the attachment."),
     "shortcut": "Ask who performed the opening action; that party must be the subject of the main clause.",
     "trap": "The passive construction reads formal and scientific, which makes it feel more careful than it is."},
    {"topic": "Error Correction",
     "prompt": "The report is more complete than the one issued in March, but it is also "
               "considerably longer, and few of the people it is written for will read it "
               "carefully.",
     "options": ["more complete than the one issued in March",
                 "more complete than the one issued in March was",
                 "most complete than the one issued in March",
                 "more complete as the one issued in March"],
     "answer": 0,
     "explanation": ("The printed clause is already correct. 'More complete' is the comparative and "
                     "takes 'than'; the standard of comparison is supplied by 'the one issued in "
                     "March', and no verb is needed to complete it. The second option adds a "
                     "redundant 'was', the third uses a superlative with 'than', and the fourth "
                     "pairs 'more' with 'as'. When the printed version is right, the option that "
                     "repeats it is the key — this item tests whether you will manufacture an error "
                     "under pressure."),
     "shortcut": "Not every fault is where the options change most; check whether the sentence has one at all.",
     "trap": "Four options agree on a change and the unchanged one looks like the careless choice."},
    {"topic": "Error Correction",
     "prompt": "The committee has decided to postpone the decision until such time that the "
               "consultation is completed and the responses have been analysed.",
     "options": ["until such time that the consultation is completed",
                 "until such time as the consultation is completed",
                 "until such time when the consultation is completed",
                 "until such a time that the consultation completes"],
     "answer": 1,
     "explanation": ("The fixed phrase is 'until such time as'. 'Such time that' is a common blend of "
                     "'such time as' and 'so that'. 'Such time when' uses a relative adverb the "
                     "phrase does not take, and the fourth option changes both the connective and "
                     "the passive, which the sentence's parallel with 'have been analysed' requires."),
     "shortcut": "Learn the fixed frame 'such time as'; the alternatives are all blends of it with something else.",
     "trap": "'Such ... that' is a real construction in other contexts, which makes it feel available here."},
]


# --------------------------------------------------------------------------- #
# sentence completion — 6 multi-blank plus 1 single blank
# --------------------------------------------------------------------------- #

FILLER_E = {
    "topic": "Sentence Completion",
    "prompt": "The scheme was ___ rather than generous: it gave every family the same small "
              "payment, whatever it needed.",
    "options": ["uniform", "lavish", "sparing", "selective"],
    "answer": 0,
    "explanation": ("The colon explains the blank: the same payment to everyone, whatever the need, "
                    "is a description of uniformity, not of generosity. 'Lavish' is excluded by "
                    "'small'. 'Sparing' describes the size of the payment, which 'small' already "
                    "covers, and does not contrast with 'generous'. 'Selective' is the opposite of "
                    "the stated treatment of every family alike."),
    "shortcut": "The words after the colon define the missing word; read them and name the property.",
    "trap": "'Sparing' fits the smallness of the payment and so nearly satisfies the sentence."}

MULTI_E = [
    {"topic": "Sentence Completion",
     "prompt": "The biography is ___ about its subject's faults and ___ about her achievements: it "
               "devotes three chapters to a single error and dismisses a decade of work in a "
               "paragraph.",
     "options": ["exhaustive ... perfunctory", "perfunctory ... exhaustive",
                 "silent ... detailed", "candid ... generous"],
     "answer": 0,
     "explanation": ("The colon fixes the order: three chapters on one error is exhaustive treatment "
                     "of the faults, and a paragraph for a decade is perfunctory treatment of the "
                     "achievements. The second option reverses the pair. The third contradicts the "
                     "length given for the faults. The fourth has the right tone for the first blank "
                     "but 'generous' is the opposite of what the second half describes."),
     "shortcut": "A colon after two blanks maps its two clauses onto them in order.",
     "trap": "'Candid' is true of the first blank's tone, so half the sentence validates option D."},
    {"topic": "Sentence Completion",
     "prompt": "The village's objection to the by-pass was not ___ but ___: nobody disputed that "
               "the traffic would fall, and everybody doubted that the shops would survive the "
               "four years of construction.",
     "options": ["economic ... sentimental", "sentimental ... economic",
                 "technical ... procedural", "mild ... stubborn"],
     "answer": 0,
     "explanation": ("The two things named after the colon are a traffic fact, which is economic, and "
                     "a doubt about shops lasting four years, which is also about livelihood rather "
                     "than sentiment — so the contrast is between a narrow economic case the "
                     "villagers accept and a broader economic fear they hold. The second option "
                     "reverses it. Procedural concerns are not mentioned. The fourth describes "
                     "intensity rather than grounds, and nothing supports it."),
     "shortcut": "Read the colon clauses first, then decide what the two blanks must contrast.",
     "trap": "Traffic and shops can both be read as economic, so the item punishes a hurried reading of 'not X but Y' as a simple antithesis."},
    {"topic": "Sentence Completion",
     "prompt": "The paper's argument is ___ if its central premise holds, but that premise is "
               "exactly what the ___ evidence in the field has begun to unsettle.",
     "options": ["sound ... newest", "flawed ... oldest", "sound ... oldest", "unusual ... newest"],
     "answer": 0,
     "explanation": ("The conditional 'if its central premise holds' sets up a concession, so the "
                     "first blank must be approving, which rules out 'flawed'. The second blank "
                     "needs evidence capable of unsettling a premise, and recent evidence is what "
                     "the word 'begun' implies, so 'newest' fits and 'oldest' does not. 'Unusual' "
                     "does not follow from a conditional at all."),
     "shortcut": "'If X holds' in a concessive clause makes the main clause approving.",
     "trap": "Option C pairs a correct first blank with a second blank that makes 'begun' incoherent."},
    {"topic": "Sentence Completion",
     "prompt": "Her criticism was ___ to the point of ___ : she named the flaw, quoted the passage "
               "that contained it, and stopped.",
     "options": ["terse ... abruptness", "diffuse ... generosity", "gentle ... evasion",
                 "elaborate ... tedium"],
     "answer": 0,
     "explanation": ("The colon lists what she did — named, quoted, stopped — which is brevity, so "
                     "the first blank must mean brief and the second must name a fault of that same "
                     "brevity. 'Terse ... abruptness' does both. 'Diffuse', 'gentle' and "
                     "'elaborate' contradict the stopping, and 'evasion' contradicts the naming of "
                     "the flaw."),
     "shortcut": "The colon's list is the evidence; match both blanks to it.",
     "trap": "'To the point of' usually precedes a fault, and 'abruptness' is the fault that brevity produces."},
    {"topic": "Sentence Completion",
     "prompt": "The ministry's response was ___ when it should have been ___ : a two-line "
               "statement appeared within the hour, and the technical annex that settled the "
               "question took eleven months.",
     "options": ["prompt ... thorough", "thorough ... prompt", "cautious ... hasty",
                 "prompt ... cautious"],
     "answer": 0,
     "explanation": ("The colon gives the two times: within the hour, and eleven months. Speed came "
                     "first where it was not what mattered, and the substance came late, so the "
                     "blanks are 'prompt' and 'thorough'. The second option reverses them. "
                     "'Cautious ... hasty' does not fit a two-line statement within the hour. "
                     "'Prompt ... cautious' pairs the right first blank with a quality that neither "
                     "time describes."),
     "shortcut": "The colon's two durations map onto the two blanks in order.",
     "trap": "Option D has the correct first blank and a plausible second, which is how a half-right pair survives."},
    {"topic": "Sentence Completion",
     "prompt": "The archive is ___ precisely because it is ___ : every rejected application, every "
               "duplicate and every correction has been kept, and nothing has been tidied away.",
     "options": ["valuable ... unsorted", "useless ... unsorted", "valuable ... selective",
                 "fragile ... unsorted"],
     "answer": 0,
     "explanation": ("'Precisely because' sets up a cause, and the colon describes total retention "
                     "with nothing tidied away, which is an unsorted archive. That unruliness is "
                     "what makes it valuable here, so the first blank must be positive. 'Useless' "
                     "contradicts 'precisely because'. 'Selective' contradicts the retention of "
                     "every duplicate. 'Fragile' is not supported by anything in the list."),
     "shortcut": "'Precisely because' promises that the second blank causes the first.",
     "trap": "An unsorted archive sounds like a criticism, so a negative first blank feels natural."},
]


# --------------------------------------------------------------------------- #
# paragraph jumbles — 5, each key moving at least four sentences
# --------------------------------------------------------------------------- #

JUMBLES_E = [
    {"topic": "Para-jumbles",
     "prompt": ("The sentences below belong to one paragraph. Type the order as a single "
                "five-digit string.\n\n"
                "1. The second is that a queue is a failure of the system that produced it.\n"
                "2. Two assumptions about waiting are so common that they are rarely stated.\n"
                "3. A queue, on this view, is evidence that capacity was misjudged.\n"
                "4. Neither assumption survives a visit to an airport in August.\n"
                "5. The first is that waiting is wasted time, with nothing to show for it."),
     "answerText": "25134",
     "explanation": ("Sentence 2 announces two assumptions and must open. Sentence 5 gives the first, "
                     "and 1 gives the second, so 5 precedes 1. Sentence 3 elaborates the second "
                     "assumption and must follow 1. Sentence 4 delivers the verdict on both, and "
                     "'neither' requires both to have been stated. Reading order: 2 5 1 3 4."),
     "shortcut": "'Two assumptions' at the start means the next two sentences are numbered items in order.",
     "trap": "Sentence 5 reads like an opening claim, but it says 'the first', which needs 2 in front of it."},
    {"topic": "Para-jumbles",
     "prompt": ("The sentences below belong to one paragraph. Type the order as a single "
                "five-digit string.\n\n"
                "1. What the study could not show is whether the improvement came from the "
                "training or from the attention.\n"
                "2. A trial of the programme reported a clear gain over the comparison group.\n"
                "3. The distinction matters, because one of those findings would generalise and "
                "the other would not.\n"
                "4. Every participant attended six sessions, and so did the comparison group.\n"
                "5. That ambiguity is now the interesting part of the result."),
     "answerText": "24153",
     "explanation": ("Sentence 2 introduces the trial and its finding and opens. Sentence 4 supplies "
                     "the detail that creates the ambiguity, and 1 states the ambiguity itself. "
                     "Sentence 5 marks it as the interesting part, and 3 explains why it matters, "
                     "'one of those findings' referring back to the pair in 1. Reading order: "
                     "2 4 1 5 3."),
     "shortcut": "'That ambiguity' in 5 must follow the sentence that names the ambiguity.",
     "trap": "Sentence 1 mentions what the study could not show, which reads like a conclusion but is a step in the argument."},
    {"topic": "Para-jumbles",
     "prompt": ("The sentences below belong to one paragraph. Type the order as a single "
                "five-digit string.\n\n"
                "1. The jam was cleared by a supervisor who propped the guide rail with a "
                "wooden wedge.\n"
                "2. The repair held, and within five years it had been copied in eleven other "
                "plants.\n"
                "3. A packaging line jammed one night in a way no manual covered.\n"
                "4. Fifteen years later the rail still has a wedge under it, and the fault that "
                "caused the jam is still there.\n"
                "5. What travelled was the wedge, and not the question of why the rail had come "
                "loose."),
     "answerText": "31254",
     "explanation": ("Sentence 3 sets the scene with the jam and opens, because every other "
                     "sentence refers to it. Sentence 1 gives the improvised repair, and 2 records "
                     "that it held and spread. Sentence 5 draws the point about what exactly "
                     "spread, and 4 gives the consequence fifteen years on, which needs both the "
                     "spread in 2 and the distinction in 5. Reading order: 3 1 2 5 4."),
     "shortcut": "'The repair' in 2 needs a repair to have happened; 'the wedge' in 5 needs the wedge described.",
     "trap": "Sentence 4 delivers the payoff, so it reads as the closer — and it is, but only once 5 has made its point."},
    {"topic": "Para-jumbles",
     "prompt": ("The sentences below belong to one paragraph. Type the order as a single "
                "five-digit string.\n\n"
                "1. Auditors are trained to look for these, and find them where they expect them.\n"
                "2. Controls are designed for the failures that have already been imagined.\n"
                "3. The result is a system that is well protected against last decade's accident.\n"
                "4. What goes unexamined is the failure nobody pictured.\n"
                "5. That is not a criticism of auditors, who are asked to test rather than to "
                "imagine."),
     "answerText": "21435",
     "explanation": ("Sentence 2 states the general observation and opens. Sentence 1 narrows it to "
                     "auditors, and 4 names what is left over, 'these' in 1 and 'what goes "
                     "unexamined' in 4 both depending on the established pattern. Sentence 3 states "
                     "the result, and 5 adds the qualification that stops the paragraph becoming a "
                     "criticism. Reading order: 2 1 4 3 5."),
     "shortcut": "'That is not a criticism' can only appear after the criticism it disowns.",
     "trap": "Sentence 3 sounds like a conclusion, but 'the result' needs the omission in 4 first."},
    {"topic": "Para-jumbles",
     "prompt": ("The sentences below belong to one paragraph. Type the order as a single "
                "five-digit string.\n\n"
                "1. The librarian's objection was that a catalogue is a description, and that a "
                "description is not the thing.\n"
                "2. A proposal to photograph every object in the collection was rejected on the "
                "grounds that a photograph is not an object.\n"
                "3. He was right, and the question is what the photographs would have been for.\n"
                "4. As a substitute for the objects, they would have failed; as a finding aid, "
                "they would have succeeded.\n"
                "5. The rejection treated the proposal as though it had been offered as a "
                "substitute."),
     "answerText": "21534",
     "explanation": ("Sentence 2 states the proposal and the grounds for rejecting it, and opens. "
                     "Sentence 1 reports the librarian's argument in full, which requires the "
                     "rejection in 2. Sentence 5 identifies what that argument assumed, and 3 "
                     "concedes the point before asking the better question, which 4 answers by "
                     "separating two uses. Reading order: 2 1 5 3 4."),
     "shortcut": "Find the sentence that splits one use into two; it answers the question raised immediately before it.",
     "trap": "Sentence 3's concession reads like an ending, but the question it raises still needs answering."},
]


# Every reading question carries its passage. Without this the twelve print as
# bare questions with nothing above them -- the fault `indore_meta_gate` cannot
# see, because it only asks whether a *caselet* has a shared passage, and the
# one thing that caught it was the verbal note being generated from the items
# and reporting "12 reading questions in 1 passages of 12".
for _q in RC_E1:
    _q["passage"] = PASSAGE_E1
for _q in RC_E2:
    _q["passage"] = PASSAGE_E2

RC_E = RC_E1 + RC_E2
