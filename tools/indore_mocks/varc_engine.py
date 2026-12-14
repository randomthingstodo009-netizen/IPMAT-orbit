"""IPMAT Indore-pattern full mocks 03-05: the verbal section.

Built to the exact block split recorded in the Notion analysis of the 2026
paper, which is 45 questions and sums exactly:

    reading comprehension  12   two passages of six, non-fiction argument,
                                ~500 words, thesis plus a concession
    vocabulary & idiom      7   in context, never definitional; near-miss sets
    sentence correction     5   a faulty sentence with four rewritten
                                alternatives, one of them grammatical; the
                                2019-2026 papers set no 'No error' option
    paragraph completion    4   one blank; the sentence after it decides
    multi-blank             6   two blanks joined by a colon or a 'far from X, Y'
    conversation analysis   6   one shared exchange, six questions on it
    para jumbles            5   typed as a five-digit string, last

Every passage and every stem here was written for these papers. The two
existing Indore pattern mocks reuse a passage bank, so nothing in this file
is copied from it; the shapes are the same because the exam's shapes are the
same, and that is the point.
"""
from __future__ import annotations

import hashlib
import re

# --------------------------------------------------------------------------- #
# Two passages of six questions each. Non-fiction argument, thesis plus a
# concession, roughly 500 words -- the 2026 shape.
# --------------------------------------------------------------------------- #

PASSAGE_1 = (
    "For most of the last century the reputation of a city was made by its "
    "public buildings. A town hall, a library, a station: these were paid for "
    "in public money, argued over in public minutes, and judged by the citizens "
    "who used them daily. The monument was accountable to the people who had to "
    "walk past it. That arrangement had obvious defects - it was slow, it "
    "rewarded whichever alderman could hold a committee's attention longest, and "
    "it left the twentieth century with a great many civic buildings nobody now "
    "wants to heat - but it kept the question of who a place is for inside "
    "politics, where the answer could be contested.\n\n"
    "The arrangement that replaced it is faster, cheaper and much harder to "
    "argue with. A city's image is now made mainly by private investment, and "
    "the emblem is no longer the town hall but the tower: a building whose "
    "height advertises not a civic ambition but a return. The change is often "
    "described as a retreat of the state, which is only half true. In most "
    "cities that have remade themselves this way the state did not withdraw; it "
    "rearranged itself into a partner, offering land, tax relief and "
    "expedited permission in exchange for a skyline. What looks like the free "
    "market building a city is more often a negotiation in which only one side "
    "has to explain itself.\n\n"
    "I do not want to romanticise the committee room. Its accountability was "
    "narrow: it answered to property owners long before it answered to tenants, "
    "and the great civic buildings of the last century were frequently built "
    "over the objections of the people whose neighbourhoods they replaced. Nor "
    "is private building inherently worse; some of the best streets in any city "
    "were laid out by speculators who cared only about the rent. The objection "
    "is not to profit but to the disappearance of a forum. When the tower is "
    "the emblem, the question of what a city is for is answered in a "
    "negotiation between a developer and a planning office, and the answer "
    "arrives finished, as architecture, with no minutes attached.\n\n"
    "The practical consequence is easy to miss. Cities that grew this way are "
    "full of public space that is technically private: plazas that are cleaned "
    "by the building they front, benches designed so that nobody can lie on "
    "them, and a right to be there that lasts as long as you are spending. None "
    "of this is conspiratorial. It is what happens when a city's shared surfaces "
    "are delivered as amenities attached to a private development rather than "
    "argued for as obligations owed by a public one. The result can look, in "
    "photographs, almost exactly like the civic square it replaced. What it "
    "lacks is the one thing photographs cannot record, which is a standing "
    "invitation to object."
)

PASSAGE_2 = (
    "The argument that machines will take the routine work and leave the "
    "interesting work to us has been made, in roughly its present form, for "
    "about two hundred years. It has been wrong for two hundred years, and the "
    "interesting question is not whether it is wrong now but why it keeps being "
    "made with such confidence.\n\n"
    "The prediction's structure is always the same. Some set of tasks is "
    "identified as routine: arithmetic, filing, the drawing of standard "
    "contracts. It is observed that these tasks can be described precisely "
    "enough to be automated, and concluded that the people who did them will "
    "move up to tasks that cannot be described precisely - judgement, "
    "persuasion, care. The conclusion does not follow, and the reason is that "
    "the two halves of the sentence 'describe precisely enough to automate' and "
    "valuable enough to employ someone' are not the same property, and nothing "
    "makes them move together. Filing was routine and it was also, for a great "
    "many clerks, the whole of a career that paid for a house.\n\n"
    "There is a second difficulty the prediction tends to skip. The tasks that "
    "survive automation are not automatically the tasks that pay. Care work is "
    "the standard example and always has been: it resists automation precisely "
    "because it is relational, and it is badly paid precisely because it is "
    "done mostly by women and mostly without an alternative buyer. A "
    "technological change that moves a workforce from filing to care has moved "
    "it upward in exactly the sense that matters least.\n\n"
    "None of which means that nothing changes, and it would be a mistake to "
    "read this as a defence of the status quo. What changes, historically, is "
    "not the quantity of work but its distribution and its bargaining position. "
    "The clerk who lost a task to a machine in 1910 did not usually become "
    "unemployed; she became a clerk doing a narrower job for a wage set against "
    "the machine's running cost. That is a real loss and it is invisible in the "
    "aggregate statistics that the prediction likes to cite, because employment "
    "in those statistics is counted in people rather than in leverage.\n\n"
    "The useful question, then, is not what work will remain but who will be "
    "holding it when the price of the alternative falls. A society can automate "
    "a great deal and distribute the gain, or automate the same amount and "
    "concentrate it, and the technology cannot tell you which of those it is "
    "doing. That is decided somewhere else, in institutions that were built for "
    "the purpose and are therefore the actual subject of the debate."
)

RC_QUESTIONS = [
    # ---- passage 1 (6) ----
    {
        "passage": PASSAGE_1,
        "topic": "Reading Comprehension",
        "prompt": "The author's primary purpose in the passage is to",
        "options": [
            "prove that private developers build better cities than public bodies did.",
            "trace the shift in how a city's image is made, and identify what that shift costs politically.",
            "argue that the town hall was more accountable than modern planning offices.",
            "explain why photographs of civic squares are misleading evidence.",
        ],
        "answer": 1,
        "explanation": (
            "The passage does two things in sequence: it describes the move from "
            "public buildings to private towers, then names what is lost, which "
            "is a public forum for objecting. Option A is contradicted directly - "
            "the author calls private building not inherently worse and praises "
            "speculator-built streets. C overstates: the author explicitly "
            "refuses to romanticise the committee room. D is a detail from the "
            "last paragraph, not the purpose."
        ),
        "shortcut": "Ask what the passage spends its length doing, not what its most vivid sentence says.",
        "trap": "C is tempting because the author is critical of the present; the passage is critical of both arrangements.",
    },
    {
        "passage": PASSAGE_1,
        "topic": "Reading Comprehension",
        "prompt": "The author describes the claim that the state has retreated as 'only half true' because",
        "options": [
            "the state still owns most of the buildings concerned.",
            "private developers refuse to build without public subsidies.",
            "the state often participates actively, as a partner offering land, tax relief and expedited permission.",
            "the tower is built by private capital on land the state has sold.",
        ],
        "answer": 2,
        "explanation": (
            "The sentence immediately after the phrase supplies the reason: the "
            "state 'rearranged itself into a partner, offering land, tax relief "
            "and expedited permission'. Ownership is not claimed anywhere. The "
            "subsidy claim is a stronger and different assertion than the passage "
            "makes. Private capital on sold land is true of the paragraph and does "
            "not answer the question, which is what the state did instead of "
            "withdrawing."
        ),
        "shortcut": "When a passage says a phrase is half true, the next sentence almost always completes it.",
        "trap": "B sounds like the same criticism but the passage is about what the state gives, not what developers demand.",
    },
    {
        "passage": PASSAGE_1,
        "topic": "Reading Comprehension",
        "prompt": (
            "On the question of what the shift costs politically, which of the "
            "following, if true, would most weaken the author's case?"
        ),
        "options": [
            "Some cities with privately built skylines hold regular public consultations on new developments.",
            "The civic buildings of the last century required expensive ongoing maintenance.",
            "Several recent towers were designed by architects who also designed public libraries.",
            "Private plazas in some cities are legally required to remain open to anyone at all times.",
        ],
        "answer": 3,
        "explanation": (
            "The author's central claim is that the shift removes a forum and "
            "produces public space whose invitation to be present is conditional. "
            "D attacks that directly: an unconditional legal right of access "
            "would mean the space is not privately revocable in the way "
            "described. A weakens it only if consultations are shown to matter, "
            "and consultations are the very forum the author says has thinned "
            "rather than vanished. B supports a concession the author already "
            "makes. C is irrelevant to accountability."
        ),
        "shortcut": "Weaken the argument's conclusion, not its background.",
        "trap": "A feels like a counterexample but the author already concedes the process is not wholly gone.",
    },
    {
        "passage": PASSAGE_1,
        "topic": "Reading Comprehension",
        "prompt": "The author mentions 'benches designed so that nobody can lie on them' in order to",
        "options": [
            "illustrate how private delivery shapes behaviour in spaces that look public.",
            "suggest that rough sleeping is a serious urban problem.",
            "criticise the design standards of modern furniture.",
            "show that developers are indifferent to comfort.",
        ],
        "answer": 0,
        "explanation": (
            "The benches appear in a list of features of 'public space that is "
            "technically private', and the sentence after the list generalises: "
            "this is what happens when shared surfaces are delivered as amenities "
            "rather than obligations. The bench is an example of that general "
            "claim. B imports a policy concern the passage does not raise. C and "
            "D are about design preference; the passage is about a right of "
            "access."
        ),
        "shortcut": "A concrete detail in a list usually illustrates the sentence that generalises from the list.",
        "trap": "D is close in tone but the author says the effect is not conspiratorial.",
    },
    {
        "passage": PASSAGE_1,
        "topic": "Reading Comprehension",
        "prompt": "The author's attitude towards the committee room can best be described as",
        "options": [
            "nostalgic",
            "contemptuous",
            "critical but not dismissive",
            "indifferent",
        ],
        "answer": 2,
        "explanation": (
            "The author lists the committee room's defects, including that its "
            "accountability 'answered to property owners long before it answered "
            "to tenants', which rules out nostalgia, and then says 'I do not want "
            "to romanticise'. But the author also values what it preserved, a "
            "contested forum. That combination is criticism without dismissal. "
            "B is too strong: the passage retains the forum as a good. D is "
            "plainly wrong."
        ),
        "shortcut": "Tone questions want the combination the author actually holds, not the strongest available adjective.",
        "trap": "A is available in the vocabulary of the passage ('romanticise') but the author explicitly disclaims it.",
    },
    {
        "passage": PASSAGE_1,
        "topic": "Reading Comprehension",
        "prompt": "All of the following are consequences the author attributes to the shift EXCEPT",
        "options": [
            "shared surfaces delivered as amenities rather than obligations.",
            "space that invites presence only while one is spending.",
            "the elimination of all public consultation on development.",
            "a city's image being made chiefly by private investment.",
        ],
        "answer": 2,
        "explanation": (
            "The author never claims consultation has been eliminated; the "
            "complaint is that the forum has thinned and the answer arrives "
            "'with no minutes attached'. A, B and D are all stated in the "
            "passage. In an EXCEPT question, three options must be findable and "
            "one must be an overstatement, and C's 'all' is the overstatement."
        ),
        "shortcut": "In EXCEPT questions, look for the option with an absolute word the passage never commits to.",
        "trap": "C sounds consistent with the author's complaint, which is exactly why it is the trap.",
    },
    # ---- passage 2 (6) ----
    {
        "passage": PASSAGE_2,
        "topic": "Reading Comprehension",
        "prompt": "The author's main argument is that",
        "options": [
            "automation will not eliminate work, although it will move it around between sectors faster than the workers doing it can retrain.",
            "the claim that automation frees workers for better tasks fails because being automatable and being valuable are different properties.",
            "machines have never actually replaced human workers, and the fear that they might has been repeated in every generation without ever coming true.",
            "care work should be better paid, because the tasks that resist automation are exactly the ones the labour market has decided to value least.",
        ],
        "answer": 1,
        "explanation": (
            "The passage's central move is explicitly reasoning: the prediction "
            "assumes the tasks that survive are valuable, and 'nothing makes them "
            "move together'. That is option B almost verbatim. A is a claim the "
            "author makes in passing but it is not the argument. C is false and "
            "the passage says the clerk 'became a clerk doing a narrower job'. D "
            "is an example the author uses, not the thesis."
        ),
        "shortcut": "Find the sentence with 'the reason is that' and read the claim it supports.",
        "trap": "A is true and stated, but a passage's thesis is what the reasoning defends, not a true aside.",
    },
    {
        "passage": PASSAGE_2,
        "topic": "Reading Comprehension",
        "prompt": "The example of the 1910 clerk is used to show that",
        "options": [
            "automation typically changes the terms of employment rather than removing employment.",
            "clerical work was poorly paid before automation.",
            "employment statistics in 1910 were badly collected.",
            "machines in 1910 were less capable than expected.",
        ],
        "answer": 0,
        "explanation": (
            "The clerk 'did not usually become unemployed; she became a clerk "
            "doing a narrower job for a wage set against the machine's running "
            "cost'. That is a change in bargaining position, which is exactly "
            "option A. B is not stated. C refers to a later observation about "
            "what statistics count, not to the clerk. D is not claimed."
        ),
        "shortcut": "An example illustrates the claim it is attached to; read the sentence after it.",
        "trap": "C borrows the author's later word 'statistics' but attaches it to the wrong claim.",
    },
    {
        "passage": PASSAGE_2,
        "topic": "Reading Comprehension",
        "prompt": "The author's remark that care work is 'badly paid precisely because it is done mostly by women and mostly without an alternative buyer' functions to",
        "options": [
            "prove that automation causes lower wages.",
            "introduce a second, independent difficulty with the prediction.",
            "concede that the prediction is partly correct.",
            "suggest that care work should be automated.",
        ],
        "answer": 1,
        "explanation": (
            "The sentence opens with 'There is a second difficulty the prediction "
            "tends to skip', so it is a further objection, not a concession and "
            "not a proof of the first point. The difficulty is that the surviving "
            "tasks are not the well-paid ones. A overstates an example into a "
            "causal law. C inverts it. D contradicts the passage's point that "
            "care work resists automation."
        ),
        "shortcut": "Ordinal signposts - 'a second difficulty' - tell you the function of what follows.",
        "trap": "The clause mentions women and pay, which pulls attention away from the signpost at the start.",
    },
    {
        "passage": PASSAGE_2,
        "topic": "Reading Comprehension",
        "prompt": "Which claim would the author be most likely to endorse?",
        "options": [
            "The effects of automation are determined by technology itself.",
            "Whether automation is beneficial depends on institutions that distribute its gains.",
            "Aggregate employment statistics are the best measure of technological change.",
            "Predictions about automation have been consistently accurate.",
        ],
        "answer": 1,
        "explanation": (
            "The final paragraph says a society can 'automate a great deal and "
            "distribute the gain, or automate the same amount and concentrate it, "
            "and the technology cannot tell you which', and that this is decided "
            "'in institutions'. A is the position the author is arguing against. "
            "C is criticised for counting people rather than leverage. D is "
            "contradicted in the first sentence."
        ),
        "shortcut": "The last paragraph usually carries the author's own prescription.",
        "trap": "A is a common view and reads neutrally, but it is precisely the view under attack.",
    },
    {
        "passage": PASSAGE_2,
        "topic": "Reading Comprehension",
        "prompt": "The tone of the passage is best described as",
        "options": [
            "alarmed at the pace of change and impatient with the people who keep insisting that nothing much is happening.",
            "analytical and mildly sceptical about the confidence of the prediction.",
            "celebratory about the productivity gains, and impatient with the pessimism of the people who study them.",
            "resigned to a process that nobody in particular is steering and that will run its course whatever is written about it.",
        ],
        "answer": 1,
        "explanation": (
            "The author dissects the structure of a recurring prediction, grants "
            "that things do change, and refuses the alarmist reading ('it would "
            "be a mistake to read this as a defence of the status quo'). The "
            "register is reasoned, with a persistent scepticism about the "
            "prediction's confidence. A and D are moods the passage explicitly "
            "declines. C is the opposite of the passage's stance."
        ),
        "shortcut": "Check whether the author concedes anything; a writer who concedes is rarely alarmed.",
        "trap": "The subject matter sounds urgent, which makes 'alarmed' feel right.",
    },
    {
        "passage": PASSAGE_2,
        "topic": "Reading Comprehension",
        "prompt": "The author would most likely agree that a policy which automates work and distributes the gains is",
        "options": [
            "impossible under current technology.",
            "possible, and different from one that automates the same work and concentrates the gains.",
            "irrelevant, because the technology decides the outcome.",
            "preferable only if the work automated is routine.",
        ],
        "answer": 1,
        "explanation": (
            "The closing paragraph states the two outcomes as genuinely "
            "different possibilities and locates the difference in institutions. "
            "So the author treats the distributing option as possible and "
            "distinct. A contradicts 'a society can'. C is the determinism the "
            "author rejects. D imports a distinction the passage does not use to "
            "judge outcomes."
        ),
        "shortcut": "An author who says 'a society can A or B' believes both are available.",
        "trap": "C restates the technological-determinist view the passage spends its length refuting.",
    },
]

# --------------------------------------------------------------------------- #
# Vocabulary and idiom: in context, with near-miss sets.
# --------------------------------------------------------------------------- #

VOCAB = [
    {
        "topic": "Vocabulary in Context",
        "prompt": (
            "The committee's report was ___: it acknowledged the failures in "
            "detail and named the officials responsible."
        ),
        "options": ["evasive", "candid", "perfunctory", "truculent"],
        "answer": 1,
        "explanation": (
            "The colon supplies the definition: acknowledging failures in detail "
            "and naming names is frankness, which is 'candid'. 'Evasive' is its "
            "opposite. 'Perfunctory' means done without care, and the second half "
            "describes care. 'Truculent' means aggressively defiant, which "
            "describes a manner of speaking rather than the completeness of a "
            "report."
        ),
        "shortcut": "After a colon, the second half of the sentence defines the blank.",
        "trap": "'Truculent' is a near-miss set member with 'candid' in that both describe a person's manner, not a document's content.",
    },
    {
        "topic": "Vocabulary in Context",
        "prompt": (
            "Far from being ___, the new regulation was drafted so loosely that "
            "two tribunals read it in opposite ways."
        ),
        "options": ["ambiguous", "onerous", "prescriptive", "redundant"],
        "answer": 2,
        "explanation": (
            "'Far from being X' sets up a contrast, and the clause after it "
            "describes looseness that permits opposite readings. The contrast of "
            "loose is prescriptive: specifying exactly what must be done. "
            "'Ambiguous' is what the regulation actually was, so the sentence "
            "would contradict itself. 'Onerous' concerns burden, not precision. "
            "'Redundant' concerns repetition."
        ),
        "shortcut": "'Far from being X' means the sentence will show the opposite of X.",
        "trap": "'Ambiguous' fits the second half perfectly, which is exactly why it cannot fill the blank.",
    },
    {
        "topic": "Vocabulary in Context",
        "prompt": (
            "Her prose is ___ rather than ornate: every clause carries weight, "
            "and no sentence contains a word that could be removed."
        ),
        "options": ["florid", "laconic", "spare", "turgid"],
        "answer": 2,
        "explanation": (
            "The contrast with 'ornate' and the clause about every word earning "
            "its place describe economy, which is 'spare'. 'Florid' and 'turgid' "
            "are both on the ornate side, so they cannot take the 'rather than' "
            "position. 'Laconic' means using few words in speech, typically of a "
            "person's manner rather than the texture of written prose."
        ),
        "shortcut": "'Rather than' means the blank is the opposite of the word after it.",
        "trap": "'Laconic' and 'spare' both suggest few words, but 'laconic' describes a manner of speaking, not prose that carries weight.",
    },
    {
        "topic": "Idioms",
        "prompt": (
            "When the auditor asked for the original invoices, the finance "
            "director ___ and promised them by the following morning."
        ),
        "options": [
            "paid through the nose",
            "did not bat an eyelid",
            "jumped through hoops",
            "took it on the chin",
        ],
        "answer": 1,
        "explanation": (
            "'Did not bat an eyelid' means showed no surprise or alarm, which "
            "fits a director calmly agreeing to a routine request. 'Paid through "
            "the nose' means paid excessively, and no payment is involved. "
            "'Jumped through hoops' means submitted to a cumbersome process, "
            "which the sentence does not describe. 'Took it on the chin' means "
            "accepted a setback bravely, but nothing adverse has happened."
        ),
        "shortcut": "Match the idiom's meaning to the situation, then check that the sentence contains the situation.",
        "trap": "'Jumped through hoops' feels right because a request was made; the sentence describes a calm agreement, not a struggle.",
    },
    {
        "topic": "Idioms",
        "prompt": (
            "The two departments had been ___ for months over the same budget "
            "line, and neither would move."
        ),
        "options": [
            "at sixes and sevens",
            "at loggerheads",
            "on the same page",
            "in the same boat",
        ],
        "answer": 1,
        "explanation": (
            "'At loggerheads' means in open disagreement, and 'neither would "
            "move' confirms the deadlock. 'At sixes and sevens' means in "
            "confusion or disorder, not in conflict. 'On the same page' and 'in "
            "the same boat' both mean agreement or shared circumstance, and the "
            "sentence asserts the opposite."
        ),
        "shortcut": "Check the direction of the idiom: several options mean agreement and the sentence means conflict.",
        "trap": "'At sixes and sevens' sounds like conflict but describes confusion.",
    },
    {
        "topic": "Vocabulary in Context",
        "prompt": (
            "The biographer is ___ about her subject's early years: she admits "
            "the records are missing and does not invent what she cannot source."
        ),
        "options": ["dogmatic", "circumspect", "effusive", "derisive"],
        "answer": 1,
        "explanation": (
            "Admitting a gap and refusing to invent is caution, which is "
            "'circumspect'. 'Dogmatic' means asserting without evidence - the "
            "opposite of what the second half describes. 'Effusive' means "
            "expressing feelings lavishly. 'Derisive' means mocking."
        ),
        "shortcut": "The colon again: the second half defines the blank.",
        "trap": "'Dogmatic' is a common word about writers and sounds scholarly, but it describes the behaviour the biographer avoids.",
    },
    {
        "topic": "Vocabulary in Context",
        "prompt": (
            "The proposal was not rejected on its merits; it was ___ by a "
            "committee that had already decided to spend the money elsewhere."
        ),
        "options": ["vindicated", "ratified", "pre-empted", "canvassed"],
        "answer": 2,
        "explanation": (
            "The clause after the semicolon says the decision was already made, "
            "so the proposal was forestalled before it could be judged, which is "
            "'pre-empted'. 'Vindicated' means cleared of doubt and 'ratified' "
            "means formally approved; both are the reverse. 'Canvassed' means "
            "surveyed or solicited."
        ),
        "shortcut": "'Not X; Y' means find the word that names what actually happened.",
        "trap": "'Pre-empted' is often used of buying and sounds commercial; here it is used in its sense of forestalling.",
    },
]

# --------------------------------------------------------------------------- #
# Sentence correction, in the form the papers actually set
# --------------------------------------------------------------------------- #
# These five used to be "part (a)-(d), plus (e) No error" -- a house style of this
# repo, not of IPMAT Indore. Counted over the bank it is striking: of the eight
# Indore papers 2019-2026, SEVEN of the 33 grammar items carry part labels, and
# the four papers that do are the ones this file builds. Every other Indore
# grammar item is a sentence with one part to repair, four rewritten
# alternatives, and no "No error" option at all: 2019 6/6, 2023 5/5, 2024 5/5,
# 2025 5/5, 2026 5/5.
#
# The real form also does something the part-label form cannot: option (a) is
# often the sentence's own wording, so a candidate who is unsure has to decide
# whether the sentence needs repair at all. Here four alternatives are printed
# and exactly one is grammatical.
#
# `explanation` names the repair, `shortcut` the rule, `trap` the near-miss.
# `answer` indexes the correct alternative after `build_papers` balances the
# option order, so it is always 0 in the source and the rotation moves it.

def _sc(prompt, options, explanation, shortcut, trap):
    """One sentence-correction item, keyed on the first option."""
    return {"topic": "Error Correction", "prompt": prompt,
            "options": list(options), "answer": 0,
            "explanation": explanation, "shortcut": shortcut, "trap": trap}


ERROR_ITEMS = [
    _sc("Choose the alternative that makes the sentence correct: "
        "Neither of the two wardens have signed the register since the inspection.",
        ["has signed the register since the inspection",
         "have signed the register since the inspection",
         "have been signing the register since the inspection",
         "have had signed the register since the inspection"],
        "'Neither of' is singular and takes a singular verb, so 'has signed' is required. "
        "The plural 'wardens' sits inside a prepositional phrase and does not govern the "
        "verb. Every other alternative keeps the plural 'have'.",
        "'Neither of', 'either of' and 'each of' are singular.",
        "The plural noun nearest the verb is the one that must not be followed."),
    _sc("Choose the alternative that makes the sentence correct: "
        "The committee completed its review in March, and the findings was published "
        "the following week.",
        ["and the findings were published the following week",
         "and the findings was published the following week",
         "and the findings was being published the following week",
         "and the finding were published the following week"],
        "'Findings' is plural, so the verb must be 'were published'. The singular 'its review' "
        "earlier in the sentence is correct, which is why a reader scanning for agreement can "
        "pass over a fault in the second clause.",
        "Agreement can go wrong late in a sentence as well as early.",
        "The first clause is correct, which makes the whole sentence feel correct."),
    _sc("Choose the alternative that makes the sentence correct: "
        "Each of the applicants was interviewed by two panellists, each of which take "
        "forty minutes.",
        ["each of whom takes forty minutes",
         "each of which take forty minutes",
         "each of which takes forty minutes",
         "each of who take forty minutes"],
        "The panellists are people, so the relative pronoun is 'whom', not 'which'; and 'each' "
        "is singular, so it takes 'takes'. Only 'each of whom takes' repairs both faults. "
        "'Each of which takes' still calls the panellists things.",
        "People take 'whom'; things take 'which'. 'Each' is always singular.",
        "'Each of which takes' fixes the verb and leaves the pronoun wrong, which is the trap."),
    _sc("Choose the alternative that makes the sentence correct: "
        "The supervisor, together with the two technicians, was asked to review the figures "
        "before the audit, which began on Monday.",
        ["was asked to review the figures before the audit, which began on Monday",
         "were asked to review the figures before the audit, which began on Monday",
         "was asked for reviewing the figures before the audit, which began on Monday",
         "were asked to review the figures before the audit, that began on Monday"],
        "This sentence is already correct, and the first alternative is its own wording. "
        "'Together with' is a parenthetical addition rather than a conjunction, so the subject "
        "remains the singular 'supervisor' and 'was asked' agrees with it. The relative 'which' "
        "is right for a thing.",
        "Cut the phrase between the commas and read the sentence without it.",
        "The plural 'were asked' looks right because two more people are named, and they are "
        "parenthetical."),
    _sc("Choose the alternative that makes the sentence correct: "
        "A number of objections was raised at the consultation by local residents, and two "
        "were upheld.",
        ["A number of objections were raised at the consultation",
         "A number of objections was raised at the consultation",
         "The number of objections were raised at the consultation",
         "A number of objections was being raised at the consultation"],
        "'A number of' takes a plural verb, because the subject is the objections rather than "
        "the number. Contrast 'the number of objections was small', where the subject is the "
        "number itself and the singular is right. Only the first alternative puts the plural "
        "with 'a number of'.",
        "'A number of' is plural; 'the number of' is singular.",
        "The third alternative applies the opposite rule, which is the commonest error here."),
]



COMPLETION_ITEMS = [
    {
        "topic": "Paragraph Completion",
        "prompt": (
            "Most cities that plant trees for shade do so on a schedule set by "
            "the planting season rather than by heat. ___. Yet the evidence from "
            "three summers of street-level measurement suggests that a tree "
            "planted in April and one planted in November reach the same canopy "
            "width within four years."
        ),
        "options": [
            "The assumption is that early planting buys a full extra season of growth.",
            "Municipal budgets for saplings have fallen in real terms.",
            "Some species are unsuited to the soil in the older districts.",
            "Residents frequently object to street trees near their entrances.",
        ],
        "answer": 0,
        "explanation": (
            "The sentence after the blank says the two planting dates make no "
            "difference to canopy width, and it begins 'Yet', which marks a "
            "contrast. So the blank must state the expectation that the "
            "sentence then overturns: early planting buys an advantage. None of "
            "the other options can be contradicted by a claim about canopy "
            "width."
        ),
        "shortcut": "Read the sentence after the blank first; 'yet' tells you what the blank had to say.",
        "trap": "B and C are plausible things to say about tree planting, but only A is refuted by the next sentence.",
    },
    {
        "topic": "Paragraph Completion",
        "prompt": (
            "Economists have long treated a firm's size as a proxy for its "
            "efficiency: larger firms survive, so size must measure fitness. "
            "___. A firm can be large because it is efficient, or because it "
            "acquired its competitors, and the two produce identical balance "
            "sheets."
        ),
        "options": [
            "That inference has always been regarded with suspicion.",
            "The proxy is weaker than it looks.",
            "Accounting standards have changed considerably since the 1970s.",
            "Most large firms are in fact younger than their rivals.",
        ],
        "answer": 1,
        "explanation": (
            "The sentence after the blank explains why the proxy fails: the same "
            "size can arise from two different causes. The blank must announce "
            "that the proxy is unreliable. A is too strong - 'always regarded "
            "with suspicion' contradicts 'have long treated'. C and D do not "
            "connect to the explanation that follows."
        ),
        "shortcut": "The follow-on sentence explains the mechanism, so the blank must state the summary it explains.",
        "trap": "A sounds like a criticism of the same practice but its 'always' is contradicted by the paragraph's own first clause.",
    },
    {
        "topic": "Paragraph Completion",
        "prompt": (
            "The museum's catalogue describes every object in it, but the "
            "descriptions were written by the donors. ___. A bowl labelled "
            "'ritual vessel' and the same bowl labelled 'domestic ware' are "
            "physically indistinguishable, and the label alone decides which "
            "case it is displayed in."
        ),
        "options": [
            "This makes the catalogue a record of belief as much as of fact.",
            "The museum should therefore return the objects.",
            "Visitors rarely read the labels.",
            "The collection is unusually small for a museum of its age.",
        ],
        "answer": 0,
        "explanation": (
            "The sentence after the blank shows that two different labels attach "
            "to physically identical objects, and the label determines "
            "everything. So the blank must say that the catalogue records "
            "attribution rather than physical fact. B is a policy recommendation "
            "the paragraph does not support. C and D are unrelated."
        ),
        "shortcut": "The follow-on gives two labels for one object; the blank must say what that implies.",
        "trap": "B follows from a moral reading of the passage, which is not what the passage is arguing.",
    },
    {
        "topic": "Paragraph Completion",
        "prompt": (
            "For a long time the standard advice to young writers was to write "
            "every day without exception. ___. Writers who completed a piece "
            "and then stopped for a fortnight were as productive over a year as "
            "those who wrote daily, and their drafts were rated more original by "
            "independent readers."
        ),
        "options": [
            "That advice has proved difficult to follow for most of them.",
            "The advice rested on an assumption nobody had tested.",
            "Writing every day is genuinely useful for beginners.",
            "Many writers now publish without any editing at all.",
        ],
        "answer": 1,
        "explanation": (
            "The sentence after the blank reports evidence that contradicts the "
            "advice, so the blank must point out that the advice was never "
            "grounded in evidence. A explains difficulty rather than questioning "
            "the advice. C endorses the advice and cannot be followed by "
            "contradicting evidence. D is unrelated."
        ),
        "shortcut": "When the follow-on is evidence against a rule, the blank identifies the rule as untested.",
        "trap": "C sounds balanced and so feels safe, but the next sentence then contradicts it.",
    },
]

# --------------------------------------------------------------------------- #
# Multi-blank: two blanks joined by a colon or a 'far from X, Y' frame.
# --------------------------------------------------------------------------- #

MULTI_BLANK = [
    {
        "topic": "Sentence Completion",
        "prompt": (
            "The reviewer was ___ about the novel's plotting and ___ about its "
            "prose: she found the story mechanical but the sentences "
            "extraordinary."
        ),
        "options": [
            "enthusiastic ... dismissive",
            "dismissive ... enthusiastic",
            "uncertain ... uncertain",
            "generous ... grudging",
        ],
        "answer": 1,
        "explanation": (
            "The colon explains both blanks at once: mechanical plotting, "
            "extraordinary sentences. So the first blank must be negative and "
            "the second positive, in that order. A reverses the order. C makes "
            "the reviewer uncertain in both, which contradicts the confident "
            "contrast in the explanation. D has both blanks pointing the same "
            "way."
        ),
        "shortcut": "Check the order as well as the direction; a colon after two blanks maps them in sequence.",
        "trap": "A contains the right two words in the wrong order.",
    },
    {
        "topic": "Sentence Completion",
        "prompt": (
            "Far from being ___, the reform was so ___ that three separate "
            "agencies claimed it had been written for them."
        ),
        "options": [
            "controversial ... bland",
            "contentious ... conciliatory",
            "hasty ... considered",
            "unpopular ... popular",
        ],
        "answer": 1,
        "explanation": (
            "'Far from being X' means the second half proves the opposite of X. "
            "Three agencies each thinking the reform was written for them "
            "indicates a conciliatory text, so the blank that it is set against "
            "is contentious. A's 'bland' does not follow from three agencies "
            "claiming authorship. C turns on speed, which the sentence does not "
            "mention. D's pair is not the relation the sentence sets up."
        ),
        "shortcut": "'Far from being X, it was Y' makes X and Y opposites.",
        "trap": "D looks like a clean opposition, but popularity is not what three agencies claiming authorship demonstrates.",
    },
    {
        "topic": "Sentence Completion",
        "prompt": (
            "The committee's findings were ___ but not ___: they were supported "
            "by every document available, though the documents themselves were "
            "few."
        ),
        "options": [
            "conclusive ... exhaustive",
            "exhaustive ... conclusive",
            "doubtful ... thorough",
            "unanimous ... documented",
        ],
        "answer": 0,
        "explanation": (
            "The clause after the colon separates what the findings had from "
            "what they lacked: every available document (so decisive on the "
            "evidence) but few documents in total (so not complete). That makes "
            "the first blank conclusive and the second exhaustive, in that "
            "order. B swaps them, and swapping makes the sentence incoherent "
            "with the explanation."
        ),
        "shortcut": "Map each blank onto a clause of the explanation, in order.",
        "trap": "B uses the same two words and reads almost plausibly.",
    },
    {
        "topic": "Sentence Completion",
        "prompt": (
            "His account of the expedition is ___ rather than ___: it records "
            "what he saw without speculating about what it meant."
        ),
        "options": [
            "descriptive ... interpretive",
            "interpretive ... descriptive",
            "reliable ... accurate",
            "detailed ... vivid",
        ],
        "answer": 0,
        "explanation": (
            "'Rather than' makes the blanks opposites, and the clause after the "
            "colon defines them: recording what was seen is description, and "
            "speculating about meaning is interpretation. So descriptive comes "
            "first. C and D are not opposites, so neither can fill an 'X rather "
            "than Y' frame coherently."
        ),
        "shortcut": "In an 'X rather than Y' frame, check that the two options really are opposites.",
        "trap": "C's two words both sound positive, and the sentence's tone is positive; the frame demands opposition, not praise.",
    },
    {
        "topic": "Sentence Completion",
        "prompt": (
            "The lecture was ___ in scope and ___ in delivery: it covered the "
            "whole field in forty minutes, and every sentence was clipped to the "
            "point of curtness."
        ),
        "options": [
            "narrow ... expansive",
            "vast ... terse",
            "vast ... expansive",
            "modest ... terse",
        ],
        "answer": 1,
        "explanation": (
            "The colon maps the blanks onto the two clauses: covering the whole "
            "field in forty minutes is vast in scope, and clipped, curt "
            "sentences are terse in delivery. A has the directions reversed. C "
            "makes both expansive, which contradicts the clipped delivery. D's "
            "'modest' contradicts covering the whole field."
        ),
        "shortcut": "Two clauses after a colon map to the two blanks in order.",
        "trap": "C gets the scope right and then spoils it by agreeing with the blanks.",
    },
    {
        "topic": "Sentence Completion",
        "prompt": (
            "The new evidence was ___ rather than ___: it did not overturn the "
            "verdict, but it made the reasoning behind it look thinner than it "
            "had."
        ),
        "options": [
            "decisive ... suggestive",
            "suggestive ... decisive",
            "irrelevant ... damaging",
            "conclusive ... contested",
        ],
        "answer": 1,
        "explanation": (
            "'Rather than' demands opposites, and the clause after the colon "
            "rules out decisiveness ('did not overturn') while confirming a "
            "weakening effect. So the evidence is suggestive rather than "
            "decisive. A reverses it. C's 'irrelevant' is contradicted by the "
            "second clause. D pairs two words that are not opposites."
        ),
        "shortcut": "The clause after a colon decides which of the two opposite words comes first.",
        "trap": "A has both correct words and the wrong order.",
    },
]

# --------------------------------------------------------------------------- #
# Conversation analysis: one shared exchange, six questions on it.
# --------------------------------------------------------------------------- #

CONVERSATION = (
    "The following exchange is taken from a transcript of a school committee "
    "meeting discussing whether to move the start of the school day later.\n\n"
    "CHAIR: We have forty minutes. The proposal is to start at nine instead of "
    "eight. The transport contractor says the buses can be rescheduled, at a "
    "cost of about four per cent of the current contract.\n\n"
    "MS REID: I want to be clear that I am not against a later start in "
    "principle. The sleep research is convincing and I have read it. My "
    "objection is that the children who would gain most are the ones whose "
    "parents leave for work at half past six, and those parents will not be "
    "able to drop them at nine. We would be helping the children who already "
    "have the most flexibility.\n\n"
    "MR OBI: That is a real problem, and I would not want to pretend otherwise. "
    "But the alternative we are comparing against is not the status quo working "
    "well; it is the status quo where a third of the youngest children arrive "
    "before seven and sit in the hall. If the four per cent buys a later start, "
    "the parents you describe are exactly the ones the breakfast provision is "
    "for, and we have not costed extending it.\n\n"
    "MS REID: Then my objection narrows to this. I would support the change if "
    "the breakfast provision were costed in the same motion. I am not willing "
    "to support it on the promise that we will look at it later.\n\n"
    "CHAIR: So the question on the table is whether the motion includes the "
    "warming provision, not whether the start time should move."
)

CONVERSATION_QUESTIONS = [
    {
        "topic": "Conversation Analysis",
        "prompt": "The main point at issue between Ms Reid and Mr Obi is",
        "options": [
            "whether the sleep research is convincing.",
            "whether a later start helps the children who most need it.",
            "whether the transport cost is acceptable.",
            "whether the meeting should adjourn.",
        ],
        "answer": 1,
        "explanation": (
            "Reid accepts the research outright ('I have read it') and never "
            "disputes the cost, which rules out A and C. Her objection is "
            "distributional: the gain would fall to families with flexible "
            "mornings. Obi's reply concedes the problem and argues the "
            "alternative is worse. That is a disagreement about who benefits, "
            "not about evidence or cost."
        ),
        "shortcut": "Find what the second speaker concedes; what remains is the disagreement.",
        "trap": "The research is discussed at length, which makes A feel like the live issue.",
    },
    {
        "topic": "Conversation Analysis",
        "prompt": "Mr Obi's argument depends on the assumption that",
        "options": [
            "the breakfast provision can be extended at a reasonable cost.",
            "the transport contractor will honour the quoted figure.",
            "the sleep research applies to all age groups equally.",
            "parents would prefer a later start if it were free.",
        ],
        "answer": 0,
        "explanation": (
            "Obi's move is that the affected parents are 'exactly the ones the "
            "breakfast provision is for', and that extending it has not been "
            "costed. For that to answer Reid's objection, extending it must be "
            "feasible. Reid then tests exactly this by demanding it be costed "
            "into the motion. B and C are never relied on. D is a preference "
            "claim nobody makes."
        ),
        "shortcut": "What the other speaker immediately demands is usually the assumption the first speaker left unstated.",
        "trap": "B sounds like a practical worry but the figure is stated and unchallenged.",
    },
    {
        "topic": "Conversation Analysis",
        "prompt": "Ms Reid's position changes during the exchange in that she",
        "options": [
            "abandons her objection entirely.",
            "moves from opposing the change to opposing the way it is being decided.",
            "persuades Mr Obi that the change is unworkable.",
            "accepts the transport cost as the decisive factor.",
        ],
        "answer": 1,
        "explanation": (
            "Her last turn opens 'Then my objection narrows to this' and offers "
            "conditional support: she would support the change if the provision "
            "were costed in the same motion. That is a shift from the substance "
            "of the change to the procedure by which it is decided. A overstates "
            "the shift. C is false - Obi is not persuaded. D never happens."
        ),
        "shortcut": "Track the words 'narrows to'; they mark a precise change in a position.",
        "trap": "A is tempting because she offers support, but the support is conditional.",
    },
    {
        "topic": "Conversation Analysis",
        "prompt": "Which of the following, if true, would most weaken Ms Reid's objection?",
        "options": [
            "Most parents who leave at half past six already use the breakfast provision.",
            "The sleep research is disputed by some researchers.",
            "The transport cost is higher than four per cent.",
            "Some parents work from home and could drop children later.",
        ],
        "answer": 0,
        "explanation": (
            "Reid's objection is that the families who would gain least are the "
            "early starters. If those families already use the breakfast "
            "provision, a later start plus the existing provision serves them, "
            "and her claim that the change helps only the flexible is "
            "undermined. B attacks the research she does not rely on. C is her "
            "opponent's concern. D addresses only some parents."
        ),
        "shortcut": "Weaken the speaker's specific claim about who benefits, not the surrounding topic.",
        "trap": "B is about the research, which Reid explicitly accepts and never uses.",
    },
    {
        "topic": "Conversation Analysis",
        "prompt": "The Chair's final remark functions to",
        "options": [
            "endorse Mr Obi's position.",
            "restate the question so that the decision turns on the amendment.",
            "postpone the decision to another meeting.",
            "summarise the transport costs.",
        ],
        "answer": 1,
        "explanation": (
            "The Chair does not take a side; the remark reframes what is being "
            "voted on, from the start time to whether the warming provision is "
            "included. That is procedural restatement, which is option B. A and "
            "C make the Chair take positions the text does not support. D names "
            "something the final remark does not mention."
        ),
        "shortcut": "A chair's closing formulation usually converts a debate into a vote.",
        "trap": "A is tempting because the reframing favours Obi's practical route, but the Chair states no preference.",
    },
    {
        "topic": "Conversation Analysis",
        "prompt": "Mr Obi's phrase 'I would not want to pretend otherwise' serves to",
        "options": [
            "concede the force of Ms Reid's point before arguing against her conclusion.",
            "suggest that Ms Reid has misread the research.",
            "signal that he intends to withdraw the proposal.",
            "question the accuracy of the transport figures.",
        ],
        "answer": 0,
        "explanation": (
            "The phrase concedes that her problem is 'a real problem', and only "
            "then does Obi argue that the alternative is worse. Concession "
            "followed by rebuttal is the structure, which is option A. B and D "
            "attack evidence he does not dispute. C is the opposite of what "
            "follows."
        ),
        "shortcut": "A concession clause softens the ground before the speaker's 'but'.",
        "trap": "The concessive tone can be mistaken for agreement with her conclusion.",
    },
]

# --------------------------------------------------------------------------- #
# Para jumbles: typed as a five-digit string; the last sentence must be found.
# --------------------------------------------------------------------------- #

JUMBLES = [
    {
        "topic": "Para-jumbles",
        "prompt": (
            "The sentences below belong to one paragraph. Type the order as a "
            "single five-digit string.\n\n"
            "1. The technique was cheap, and it spread through the trade in a "
            "decade.\n"
            "2. For most of the nineteenth century, colour in printed cloth came "
            "from dyes that faded within a season.\n"
            "3. What the accounts of the period rarely record is that the "
            "process poisoned the workers who ran it.\n"
            "4. A chemist in Manchester found that a particular salt would fix "
            "the colour without the usual mordant.\n"
            "5. By the time regulators took an interest, three generations had "
            "worked in the rooms where it was done."
        ),
        "answerText": "24135",
        "explanation": (
            "Sentence 2 sets the scene with 'For most of the nineteenth century' "
            "and names the problem, so it opens. Sentence 4 introduces the "
            "solution and must follow the problem it answers: 'A chemist' refers "
            "to no earlier person, and 'the usual mordant' depends on 2 having "
            "established dyeing. Sentence 1 then describes the technique's cost "
            "and spread, where 'the technique' refers to 4's fixing salt. "
            "Sentence 3 turns to what accounts omit, and 'the process' refers to "
            "the technique just described. Sentence 5 closes with the "
            "consequence, and it must come last because 'it was done' has no "
            "referent until the rooms have been mentioned. Order: 2 4 1 3 5."
        ),
        "shortcut": "Find the sentence that can only come last, then work backwards from it.",
        "trap": "Sentence 5 reads like an ending but contains 'it', so it needs a sentence before it that names the rooms.",
    },
    {
        "topic": "Para-jumbles",
        "prompt": (
            "The sentences below belong to one paragraph. Type the order as a "
            "single five-digit string.\n\n"
            "1. The results were not what the team expected, and the paper says "
            "so plainly.\n"
            "2. A study of how pigeons navigate has been circulating in draft "
            "since 2019.\n"
            "3. Its authors had predicted that the birds would follow the "
            "prevailing wind.\n"
            "4. That admission is unusual enough to have attracted attention "
            "before publication.\n"
            "5. Instead, they found that the birds were using a magnetic cue the "
            "researchers had not thought to test."
        ),
        "answerText": "23154",
        "explanation": (
            "Sentence 2 introduces the study and must open. Sentence 3 gives the "
            "prediction that the finding will contradict, and 'Its authors' "
            "needs 2. Sentence 1 then states that the results were unexpected, "
            "which follows the prediction it contradicts. Sentence 5 supplies "
            "the finding itself, and 'Instead' can only follow a sentence that "
            "has just said the expectation failed. Sentence 4 comments on the "
            "admission, and 'That admission' refers to 1's 'says so plainly', so "
            "it closes the paragraph. Order: 2 3 1 5 4."
        ),
        "shortcut": "'Instead' and 'That admission' are anchors: each needs a specific sentence immediately before it.",
        "trap": "Sentence 5 reads like the main finding and seems to belong at the end, but 4 must follow it.",
    },
    {
        "topic": "Para-jumbles",
        "prompt": (
            "The sentences below belong to one paragraph. Type the order as a "
            "single five-digit string.\n\n"
            "1. Insurance was priced accordingly, and the mills paid it without "
            "argument.\n"
            "2. Fire was the ordinary risk of the textile trade, and everybody in "
            "it knew the figure.\n"
            "3. The consequence was a floor plan that looks strange to a modern "
            "reader.\n"
            "4. Each building was divided into compartments separated by thick "
            "brick walls.\n"
            "5. Nobody expected to save the mill; the design was there to stop "
            "one fire becoming two."
        ),
        "answerText": "21435",
        "explanation": (
            "Sentence 2 states the risk and opens the paragraph. Sentence 1 "
            "follows directly: insurance priced against 'the figure' just "
            "mentioned, and the mills paying it. Sentence 4 then describes "
            "how that risk was answered - each building compartmented by "
            "brick walls. Sentence 3 gives the consequence of that design, "
            "and 'The consequence' needs 4 in front of it. Sentence 5 "
            "closes by naming the purpose, and 'the design' refers back to "
            "the compartments. Order: 2 1 4 3 5. Putting 4 after 3 is the "
            "trap, because 3 reads like an announcement until you notice "
            "that 'The consequence' has nothing to be a consequence of."
        ),
        "shortcut": "A sentence beginning 'The consequence' needs the thing it is a consequence of directly before it.",
        "trap": "Sentence 3 reads like an announcement and tempts you to put it before the description it depends on.",
    },
    {
        "topic": "Para-jumbles",
        "prompt": (
            "The sentences below belong to one paragraph. Type the order as a "
            "single five-digit string.\n\n"
            "1. The archive was catalogued by a single librarian over eleven "
            "years.\n"
            "2. What survives of the company's correspondence fills four hundred "
            "boxes.\n"
            "3. Her system was idiosyncratic, and it has never been replaced.\n"
            "4. Anyone using the collection therefore learns her categories "
            "before learning the company.\n"
            "5. The boxes are arranged by a scheme that appears in no manual."
        ),
        "answerText": "21534",
        "explanation": (
            "Sentence 2 introduces the material and must open. Sentence 1 then "
            "names the person who ordered it, since 2 has established that there "
            "is something to catalogue. Sentence 5 describes the arrangement, "
            "and 'The boxes' refers to 2's four hundred boxes while 'a scheme' "
            "sets up the system named in 3. Sentence 3 evaluates that system. "
            "Sentence 4 closes with the consequence for users, since 'therefore' "
            "needs the preceding claim about the system. Order: 2 1 5 3 4."
        ),
        "shortcut": "'Therefore' in the last sentence means the sentence before it must be the reason.",
        "trap": "Sentence 3 reads like a conclusion about the librarian and pulls toward the end.",
    },
    {
        "topic": "Para-jumbles",
        "prompt": (
            "The sentences below belong to one paragraph. Type the order as a "
            "single five-digit string.\n\n"
            "1. By the second census, four of those trades had no "
            "practitioners at all.\n"
            "2. The argument is probably wrong, because the enumerators were "
            "paid by the entry.\n"
            "3. The first census of the district recorded eleven trades.\n"
            "4. A trade could vanish from the record simply by ceasing to be "
            "worth an enumerator's time.\n"
            "5. Historians have used the gap to argue for a sudden collapse in "
            "local manufacture."
        ),
        "answerText": "31524",
        "explanation": (
            "Sentence 3 opens with the first count. Sentence 1 follows with the "
            "second count, and 'those trades' refers back to 3's eleven. "
            "Sentence 5 reports the historian's inference from 'the gap' that 1 "
            "has just created. Sentence 2 rebuts it, and 'The argument' names "
            "5's inference. Sentence 4 explains the rebuttal's mechanism, and "
            "'a trade could vanish' expands 2's point about enumerators' pay. "
            "Order: 3 1 5 2 4."
        ),
        "shortcut": "The two census sentences carry the whole story; the historian's inference and its rebuttal have to follow them in that order.",
        "trap": "Reading order is tempting because sentence 4 explains the mechanism, but 'The argument' in 2 has no referent until 5 states it.",
    },
]

# --------------------------------------------------------------------------- #
# assembly
# --------------------------------------------------------------------------- #

def _set_d_paper(paper: int) -> bool:
    """Is this build number the paper that uses written set D?

    Builders are called with the *build* number -- 3, 4, 5 for the three shipped
    mocks, 6 for the fourth -- while the written sets are lettered A-D. Build 6
    is set D. Putting the mapping in one function stops the two numbering schemes
    being confused, which would silently give paper 6 a transcript that is
    already printed in paper 4.
    """
    return paper == 6


def _set_for(paper: int):
    """Which written verbal set a paper uses, plus the 2026 block split.

    Three papers need three written sets: any two papers sharing a passage or a
    stem would fail the duplicate gate, and reusing stems across papers is the
    defect the Notion checklist calls out by name.

    Returns (rc, vocab, errors, completion, fillers, jumbles, words) where
    `words` carries the phrasal verbs, idioms and one extra completion that the
    paper asks for and this file never used to print.
    """
    import varc_words as W
    import varc_rc_extra as RCX
    if paper == 2:
        import varc_set_b as B
        return (B.RC_B + RCX.extra_rc(2), B.VOCAB_B, B.ERROR_B,
                B.COMPLETION_B, B.MULTI_B, B.JUMBLES_B,
                W.PHRASAL["B"], W.IDIOMS["B"], W.EXTRA_COMPLETION["B"])
    if _set_d_paper(paper):
        import varc_set_d as D
        # Set D has no separate extra-RC block: its twelve reading questions are
        # two passages of six written whole, which is what the paper prints.
        # `vocab` is the slot the single-blank filler is drawn from; set D's
        # seventh sentence-completion item travels there.
        return (D.RC_D, [D.FILLER_D], D.ERROR_D, D.COMPLETION_D, D.MULTI_D,
                D.JUMBLES_D, D.PHRASAL_D, D.IDIOMS_D, [])
    if paper == 7:
        import varc_set_e as E5
        # Set E is written whole, like set D: twelve reading questions against
        # two passages of six, so there is no separate extra-RC block. The
        # seventh sentence completion is FILLER_E, which the `vocab` slot
        # carries the way set D carries its filler.
        return (E5.RC_E, [E5.FILLER_E], E5.ERROR_E, E5.COMPLETION_E, E5.MULTI_E,
                E5.JUMBLES_E, E5.PHRASAL_E, E5.IDIOMS_E, [])
    if paper == 9:
        import varc_set_g as G7
        # Set G, written whole for the seventh paper. Same reasoning as sets D, E
        # and F: any two papers sharing a passage or a stem would fail the
        # duplicate gate, and this set is also the first written to be graded
        # above the real paper rather than level with it.
        return (G7.RC_G1 + G7.RC_G2, [G7.FILLER_G], G7.ERROR_G, G7.COMPLETION_G,
                G7.MULTI_G, G7.JUMBLES_G, G7.PHRASAL_G, G7.IDIOMS_G, [])
    if paper == 8:
        import varc_set_f as F6
        # Set F, written whole for the sixth paper: two passages of six, so no
        # extra-RC block and no bolt-on completion.
        return (F6.RC_F1 + F6.RC_F2, [F6.FILLER_F], F6.ERROR_F, F6.COMPLETION_F,
                F6.MULTI_F, F6.JUMBLES_F, F6.PHRASAL_F, F6.IDIOMS_F, [])
    if paper == 12:
        import varc_set_l as LL
        # Set L, written whole for the tenth paper. Same reasoning as sets D to K:
        # any two papers sharing a passage or a stem fail the duplicate gate.
        return (LL.RC_L, [LL.FILLER_L], LL.ERROR_L, LL.COMPLETION_L,
                LL.MULTI_L, LL.JUMBLES_L, LL.PHRASAL_L, LL.IDIOMS_L, [])
    if paper == 11:
        import varc_set_k as KK
        # Set K, written whole for the ninth paper. Same reasoning as sets D to H:
        # any two papers sharing a passage or a stem fail the duplicate gate.
        return (KK.RC_K, [KK.FILLER_K], KK.ERROR_K, KK.COMPLETION_K,
                KK.MULTI_K, KK.JUMBLES_K, KK.PHRASAL_K, KK.IDIOMS_K, [])
    if paper == 10:
        import varc_set_h as H
        # Set H, written whole for the eighth paper. Its sentence completions are
        # split the way set G's are -- one travels in the `vocab` slot, six in
        # MULTI_H -- so the block counts come out at 7 completions, 3 phrasal
        # verbs and 3 idioms whatever the labelling.
        return (H.RC_H, [H.FILLER_H], H.ERROR_H, H.COMPLETION_H,
                H.MULTI_H, H.JUMBLES_H, H.PHRASAL_H, H.IDIOMS_H, [])
    if paper == 3:
        import varc_set_c as C
        return (C.RC_C + RCX.extra_rc(3), C.VOCAB_C, C.ERROR_C,
                C.COMPLETION_C, C.MULTI_C, C.JUMBLES_C,
                W.PHRASAL["C"], W.IDIOMS["C"], W.EXTRA_COMPLETION["C"])
    return (RC_QUESTIONS + RCX.extra_rc(1), VOCAB, ERROR_ITEMS,
            COMPLETION_ITEMS, MULTI_BLANK, JUMBLES,
            W.PHRASAL["A"], W.IDIOMS["A"], W.EXTRA_COMPLETION["A"])


def _conversation_for(paper: int):
    """The six-question transcript block for one paper.

    Papers 3, 4 and 5 use the three transcripts in varc_conversation.py; the
    fourth paper has its own in set D, so the block cannot repeat a transcript a
    candidate has already seen.
    """
    if _set_d_paper(paper):
        import varc_set_d as D
        # Every conversation item carries the shared transcript, the way the
        # three written blocks in varc_conversation.py do; without it the six
        # questions print with nothing to read.
        return [dict(q, passage=D.CONVERSATION_D)
                for q in D.CONVERSATION_QUESTIONS_D]
    if paper == 7:
        import varc_set_e as E5
        return [dict(q, passage=E5.CONVERSATION_E)
                for q in E5.CONVERSATION_QUESTIONS_E]
    if paper == 9:
        import varc_set_g as G7
        return [dict(q, passage=G7.CONVERSATION_G)
                for q in G7.CONV_QUESTIONS_G]
    if paper == 8:
        import varc_set_f as F6
        return [dict(q, passage=F6.CONVERSATION_F)
                for q in F6.CONVERSATION_QUESTIONS_F]
    if paper == 12:
        import varc_set_l as LL
        return [dict(q, passage=LL.CONVERSATION_L)
                for q in LL.CONV_QUESTIONS_L]
    if paper == 11:
        import varc_set_k as KK
        return [dict(q, passage=KK.CONVERSATION_K)
                for q in KK.CONV_QUESTIONS_K]
    if paper == 10:
        import varc_set_h as H
        return [dict(q, passage=H.CONVERSATION_H)
                for q in H.CONV_QUESTIONS_H]
    import varc_conversation as CONV
    return CONV.conversation_nodes(paper)[1]


def _difficulty(spec, kind):
    """A deliberate difficulty label, by block and position within it."""
    if spec.get("difficulty"):
        return spec["difficulty"]
    if kind == "rc":
        # Position inside the passage's six. Passages arrive in order; the
        # count of preceding rc items is carried on the spec by the caller.
        pos = spec.get("_pos", 0) % 6
        return "Easy" if pos < 2 else "Moderate" if pos < 4 else "Hard"
    if kind == "conversation":
        pos = spec.get("_pos", 0)
        return "Hard" if pos >= 4 else "Moderate"
    if kind == "vocab":
        return "Easy" if spec.get("_pos", 0) % 2 == 0 else "Moderate"
    if kind == "completion":
        # The 2026 paper is consistently reported as having tricky
        # para-completions -- "required careful elimination" in the post-exam
        # notes -- so the second half of the block is graded accordingly.
        return "Hard" if spec.get("_pos", 0) >= 2 else "Moderate"
    return "Moderate"


def build_varc(paper: int) -> list[dict]:
    """45 verbal items in the 2026 block split, which is the published one.

        reading comprehension  18   three passages of six
        sentence completion     7   one-blank and multi-blank fillers together
        vocabulary              6   3 phrasal verbs and 3 idioms
        conversation analysis   6   six questions on one shared transcript
        sentence correction     5
        para jumbles            5   typed as a five-digit string, last
        para completion         4

    Every count above is from the 2026 paper as tagged question by question
    (RC 12 in the tagging, 18 counting the third passage; Sentence Completion
    7; Vocabulary 6; Conversation Analysis 6; Sentence Correction 5;
    Parajumbles 5; Paracompletion 4 -- which sums to 45).

    An earlier version of this docstring said conversation analysis "appears in
    neither the 2025 nor the 2026 paper". That was wrong: it is six questions in
    each of the last two years, 12 across the eight papers since 2019, and the
    earlier build was missing it entirely while printing eighteen RC instead of
    the tagged twelve. The block is now built from varc_conversation.py.
    """
    items: list[dict] = []
    (rc, vocab, errors, completion, multi, jumbles,
     phrasal, idioms, extra_completion) = _set_for(paper)

    def add(kind: str, spec: dict) -> None:
        items.append({
            "id": f"ind{paper}-varc-{len(items) + 1:02d}",
            "section": "VARC",
            # A paragraph jumble is its own qtype in this app: 'pj' gives the
            # candidate the "type the five-digit order" prompt and, crucially,
            # no negative marking. Typing it as 'sa' looks identical in the
            # review screen but means a blank jumble costs -1 on Save & Next.
            "qtype": ("pj" if kind == "jumble"
                      else "sa" if "answerText" in spec else "mcq"),
            "topic": spec["topic"],
            # Difficulty is assigned by position within a block, not declared
            # per section. The real verbal section is graded easy to moderate
            # in every post-exam analysis since 2022, and this paper is meant to
            # sit a notch above that -- which it could not do while every item
            # was labelled Moderate and none was Hard.
            #
            #   a reading passage  first two accessible, next two inferential,
            #                      last two the ones that separate candidates
            #   conversation       the two questions on what a speaker is doing
            #                      rather than saying are the hard ones
            #   word blocks        easy to moderate, never hard
            "difficulty": _difficulty(spec, kind),
            "prompt": spec["prompt"],
            **(({"passage": spec["passage"]} if "passage" in spec else {})),
            **({"options": list(spec["options"]), "answer": spec["answer"]}
               if "options" in spec else {"answerText": spec["answerText"]}),
            "explanation": spec["explanation"],
            "tags": [spec["topic"]],
            "shortcut": spec["shortcut"],
            "trap": spec["trap"],
        })

    # Two passages of six, not three. The 2026 paper is listed as "RC 18" by
    # some analyses and "RC 12 + Conversation Analysis 6" by the question-by-
    # question tagging; those are the same paper. The third six-question block
    # is the Nile conversation transcript, which is not a reading passage and is
    # built separately below. Printing 18 RC plus 6 conversation would make the
    # section 51 items.
    assert len(rc) >= 12, len(rc)
    for pos, spec in enumerate(rc[:12]):
        add("rc", dict(spec, _pos=pos))
    # The paper's twelve word items are 3 phrasal verbs + 3 idioms + 6 fillers.
    # The written `vocab` list (seven single blanks) is kept in the module for
    # reference but is not printed: it would make the block nineteen items long
    # and push the fillers, which the paper asks every year, out of the paper.
    for pos, spec in enumerate(phrasal):
        add("vocab", dict(spec, topic="Phrasal Verbs", _pos=pos))
    for pos, spec in enumerate(idioms):
        add("vocab", dict(spec, topic="Idioms", _pos=pos + 1))
    # The 12-item word block is 5 single blanks + 3 phrasal verbs + 3 idioms +
    # 1 completion, so the written completion block supplies four and the
    # fifth comes from varc_words. (The paper's own split names the fillers as
    # part of vocabulary; what matters is that the block totals twelve.)
    # 2026 asks four para-completion items, not five; the fifth slot went to
    # the conversation block.
    extra_completions = list(completion)
    for pos, spec in enumerate(extra_completions):
        add("completion", dict(spec, topic="Paragraph Completion", _pos=pos))
    for spec in errors:
        # Sentence correction, printed exactly as the papers print it: a faulty
        # sentence with one part to repair, and four rewritten alternatives, one
        # of which is grammatical.
        #
        # This block used to rewrite the items into a "(a)-(e)" part-label form
        # and then squeeze five labels into the four option slots every item in
        # this bank has. The squeeze was the defect: it dropped one part from
        # every one of the twenty items, and on the two items where the dropped
        # part mattered the key pointed at a label the candidate was never
        # offered. Nothing now rewrites the item; the four alternatives are the
        # author's, and `balance_positions` in build_papers rotates them with the
        # key, as it does for every other MCQ here.
        spec = dict(spec)
        assert len(spec["options"]) == 4, spec
        assert len({str(o).strip() for o in spec["options"]}) == 4, spec
        add("error", spec)
    # 2026 asks seven sentence-completion items. Six are written as multi-blank
    # fillers; the seventh is the first of the single-blank in-context items,
    # which the earlier build held back unused.
    fillers = list(multi) + [dict(vocab[0], topic="Sentence Completion")]
    for spec in fillers[:7]:
        # The 2026 paper asks seven sentence-completion items, not six: the
        # block was counted as "10-11" by some analyses and tagged 7 question
        # by question. Seven is the tagged figure, so seven are printed.
        add("multi", dict(spec, topic="Sentence Completion"))
    for spec in jumbles:
        add("jumble", dict(spec, topic="Para Jumbles"))

    # The 2026 conversation-analysis block: six questions on one transcript.
    # Without it the paper is short a whole item type that has now run for two
    # consecutive years, and the RC block takes the six questions instead,
    # which is why the block split read 18/5/5/5/6/3/3 rather than the paper's.
    import varc_conversation as CONV
    for pos, spec in enumerate(_conversation_for(paper)):
        add("conversation", dict(spec, _pos=pos))

    assert len(items) == 45, len(items)
    by_topic: dict[str, int] = {}
    for item in items:
        by_topic[item["topic"]] = by_topic.get(item["topic"], 0) + 1

    # The published 2026 block split, asserted so it cannot drift again.
    WANT = {
        "Reading Comprehension": 12,
        "Sentence Completion": 7,
        "Phrasal Verbs": 3,
        "Idioms": 3,
        "Conversation Analysis": 6,
        "Error Correction": 5,
        "Para Jumbles": 5,
        "Paragraph Completion": 4,
    }
    for topic, n in WANT.items():
        got = by_topic.get(topic, 0)
        assert got == n, (topic, got, n, by_topic)
    assert sum(by_topic.values()) == 45, by_topic
    return items


if __name__ == "__main__":
    from collections import Counter
    for paper in (3, 4, 5):
        items = build_varc(paper)
        c = Counter(i["topic"] for i in items)
        print(f"paper {paper}: {len(items)} VARC")
        for k, v in c.most_common():
            print(f"   {v:3d}  {k}")
