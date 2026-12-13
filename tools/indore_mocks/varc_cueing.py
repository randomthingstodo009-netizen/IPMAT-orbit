"""Replacement verbal stems and distractors for the six Indore full mocks.

Why this file exists
--------------------
The six full-length mocks were audited against the three most recent IIM Indore
papers (2024, 2025, 2026) on the one measure that separates them from the real
thing: **cueing**, the ratio of the key's length to the mean length of the other
three options. A candidate who cannot answer the item can still pick the longest
option, and the real papers give that candidate almost nothing (mean ratio
1.04-1.05) while the mocks gave them a great deal (1.18-1.43). Eight-two items
were above the 1.35 bar and 244 of their distractors were materially shorter
than the key -- the key *was* the longest option, and it was the longest option
by a distance.

The rule for the repair, which the audit was explicit about:

  * **Never touch the key.** Shortening the key is the one repair that always
    lowers the ratio and always damages the item, because the key's length is
    the length of the correct statement. Every replacement below is a
    *distractor*: the key text is copied through unchanged, and the build
    asserts that it is.
  * **Every distractor must be a near miss of the same kind as the key** -- a
    full clause, in the passage's own vocabulary, that is wrong for a reason a
    careful reader can name. Padding a distractor with words that carry no claim
    would satisfy the bar and fail the exam, which is the "random tough
    question" failure the audit forbids.
  * **The real papers repeat vocabulary inside the option list.** In the 2026
    paper the four options of one reading item all use the passage's word for
    the thing being asked about ("communicated", "communication"). That is what
    makes a distractor a near miss rather than a different subject, and it is
    what these rewrites reproduce.

Each entry is keyed by the item's original prompt. The prompt is the one field
`balance_positions` and the bank's id contract leave alone, so a repair cannot
land on the wrong item after a rebuild renumbers ids, and a repair whose prompt
no longer exists fails loudly instead of silently doing nothing.

Fields
  options      the three replacement distractors, in the order the distractors
               appear in the authored source (key removed). The build inserts
               them around the key and re-derives the key index.
  explanation  optional: rewritten to refer to the new distractors.
               `{A}`-style placeholders are not used; the text names the option
               content, because the build rotates the list afterwards.
  trap         optional, same reason.

Run `python3 tools/indore_mocks/varc_cueing.py` to print the audit of the table
itself: every item it repairs, the ratio before and after, and the option text.
"""

from __future__ import annotations

CUES: dict[str, dict] = {
    # ==================================================================== #
    # Mock 05 -- indore-exam-05.  City-as-image passage (PASSAGE_1) and the
    # automation passage (PASSAGE_2) in varc_engine.py.
    # ==================================================================== #
    "The author describes the claim that the state has retreated as 'only half true' because": {
        "paper": 1,
        "options": [
            "the tower is built by private capital, but only on land the state has "
            "already sold and rezoned for it.",
            "the state still owns the civic buildings that the private towers were "
            "built to replace, and still heats them.",
            "private developers will not build a tower unless the state underwrites "
            "the return with a subsidy.",
        ],
        "explanation": (
            "The sentence immediately after the phrase supplies the reason: the state "
            "'rearranged itself into a partner, offering land, tax relief and "
            "expedited permission'. Each distractor names something the passage "
            "either does not claim or expressly denies. Private capital on sold land "
            "is true of the paragraph and does not answer the question, which is what "
            "the state did instead of withdrawing. Municipal ownership is never "
            "asserted, and the passage says nothing about subsidies to developers -- "
            "what the state gives is land and permission."
        ),
        "trap": "The tower built by private capital is true of the paragraph, so it feels like the answer; it does not explain why the retreat is only half true.",
    },
    "The author mentions 'benches designed so that nobody can lie on them' in order to": {
        "paper": 1,
        "options": [
            "criticise the design standards of modern street furniture.",
            "show that developers are indifferent to the comfort of visitors.",
            "suggest that rough sleeping is a serious problem in these cities.",
        ],
        "explanation": (
            "The benches appear in a list of features of 'public space that is "
            "technically private', and the sentence after the list generalises: this "
            "is what happens when shared surfaces are delivered as amenities rather "
            "than obligations. The bench is an example of that general claim. The "
            "options about design standards and about developers' indifference to "
            "comfort are about taste and attitude; the passage is about a right of "
            "access. The option about rough sleeping imports a policy concern the "
            "passage does not raise."
        ),
        "trap": "The bench invites a comment on design taste, which is not what the list of privately delivered amenities is doing.",
    },
    "The author's attitude towards the committee room can best be described as": {
        "paper": 1,
        "options": [
            "indifferent to what it achieved",
            "nostalgic for what it kept",
            "contemptuous of its defects",
        ],
        "explanation": (
            "The author lists the committee room's defects, including that its "
            "accountability 'answered to property owners long before it answered to "
            "tenants', which rules out nostalgia, and then says 'I do not want to "
            "romanticise'. But the author also values what it preserved, a contested "
            "forum. That combination is criticism without dismissal. Contempt is too "
            "strong, because the passage keeps the forum as a good, and indifference "
            "is plainly wrong, because the author's argument depends on what the "
            "committee room made possible."
        ),
        "trap": "The passage's criticism of the committee room is vivid, which pushes toward contempt, but the author keeps the forum as a good.",
    },
    "The example of the 1910 clerk is used to show that": {
        "paper": 1,
        "options": [
            "employment statistics in 1910 were badly collected and reported.",
            "machines in 1910 were less capable than the prediction assumed.",
            "clerical work was poorly paid before automation reached it.",
        ],
        "explanation": (
            "The clerk 'did not usually become unemployed; she became a clerk doing a "
            "narrower job for a wage set against the machine's running cost'. That is "
            "a change in bargaining position rather than a loss of the job. The "
            "option about the wages of clerical work is not stated, and the passage "
            "does not turn on whether clerical work paid well before automation. The "
            "option about statistics refers to a later observation about what "
            "statistics count, not to the clerk, and the option about the machines' "
            "capability is not claimed anywhere."
        ),
        "trap": "The option about the statistics borrows the author's later word and attaches it to the clerk, who is not the subject of it.",
    },
    "The author's remark that care work is 'badly paid precisely because it is done mostly by women and mostly without an alternative buyer' functions to": {
        "paper": 1,
        "options": [
            "suggest that care work should be automated wherever possible.",
            "prove that automation lowers wages wherever it is introduced.",
            "concede that the prediction is partly correct about care work.",
        ],
        "explanation": (
            "The sentence opens with 'There is a second difficulty the prediction "
            "tends to skip', so it is a further objection, not a concession and not a "
            "proof of the first point. The difficulty is that the surviving tasks are "
            "not the well-paid ones. Turning one example into a causal law overstates "
            "it; the concession inverts the function of the sentence; and recommending "
            "automation of care work contradicts the passage's point that care work "
            "resists automation because it is relational."
        ),
        "trap": "The clause mentions women and pay, which pulls attention away from the signpost at the start of the sentence.",
    },
    "The author would most likely agree that a policy which automates work and distributes the gains is": {
        "paper": 1,
        "options": [
            "preferable only if the work automated is routine and unskilled.",
            "impossible under current technology, whatever institutions intend.",
            "irrelevant, because the technology decides the outcome by itself.",
        ],
        "explanation": (
            "The closing paragraph states the two outcomes as genuinely different "
            "possibilities and locates the difference in institutions. So the author "
            "treats the distributing option as possible and distinct. 'Impossible "
            "under current technology' contradicts 'a society can'. The determinist "
            "option is the view the passage spends its length refuting, and the "
            "routine-work condition imports a distinction the passage does not use to "
            "judge outcomes."
        ),
        "trap": "The determinist answer is the view the passage spends its whole length refuting, and it is the first thing that reads as decisive.",
    },
    "The museum's catalogue describes every object in it, but the descriptions were written by the donors. ___. A bowl labelled 'ritual vessel' and the same bowl labelled 'domestic ware' are physically indistinguishable, and the label alone decides which case it is displayed in.": {
        "paper": 1,
        "options": [
            "The museum should therefore return the objects to the families that described them.",
            "Visitors rarely read the labels, so the wording matters less than the display does.",
            "The collection is unusually small for a museum of its age and has been for decades.",
        ],
        "explanation": (
            "The sentence after the blank shows that two different labels attach to "
            "physically identical objects, and the label determines everything. So "
            "the blank must say that the catalogue records attribution rather than "
            "physical fact. The recommendation to return the objects is a policy the "
            "paragraph does not support; visitor behaviour and the size of the "
            "collection are unrelated to the contrast the next sentence draws."
        ),
        "trap": "The recommendation to return the objects follows from a moral reading of the paragraph rather than from the contrast the next sentence draws.",
    },
    "'It is not an argument for buying them in the week our roof is off.' The rhetorical function of this sentence is to": {
        "paper": 1,
        "options": [
            "withdraw the Director's earlier objection about where to store it.",
            "reject the Archivist's claim that the collection is at any risk.",
            "suggest that the roof repairs should be postponed until the spring.",
        ],
        "explanation": (
            "The sentence separates two things the Archivist had run together: the "
            "letters matter, which the Director accepts, and that settles when to buy "
            "them, which the Director denies. Granting a premise and then refusing the "
            "inference is a concession, not a rejection. The Director never proposes "
            "postponing the roof, and the storage objection is what the sentence "
            "restates rather than abandons."
        ),
        "trap": "Reading any disagreement as a full rejection of the other speaker makes the concession invisible.",
    },
    "The sentence 'You are assuming the dealer waits' is best described as": {
        "paper": 1,
        "options": [
            "a concession to the Director's position on the timing.",
            "a restatement of the Director's own point about the roof.",
            "a proposal to withdraw from the acquisition entirely today.",
        ],
        "explanation": (
            "'You are assuming' names a premise the other speaker has not defended, "
            "and the second half supplies the Archivist's alternative: a six-week hold "
            "against a written undertaking. It is not a concession, because nothing is "
            "granted; it is not a restatement, because it attacks the premise rather "
            "than accepting it; and it is not a withdrawal, since the Archivist argues "
            "for the purchase throughout."
        ),
        "trap": "Mistaking a challenge to an assumption for agreement about it.",
    },
    "Which best captures the difference between the two speakers' final positions?": {
        "paper": 1,
        "options": [
            "Both want to delay, but for different reasons entirely, and each says so.",
            "The Archivist wants the collection and the Director does not want it at all.",
            "They disagree on the collection's value and agree on the storage problem.",
        ],
        "explanation": (
            "The Director offers to sign the hold 'today', which only makes sense if "
            "the Director wants the letters too. The remaining disagreement is the "
            "order of operations: commit now, or secure storage first. The option "
            "about wanting and not wanting overstates the split; the option about "
            "value reverses who grants what; and the option about both wanting delay "
            "has the Archivist arguing for delay, which is the opposite of the "
            "transcript."
        ),
        "trap": "Collapsing a disagreement about sequencing into a disagreement about goals.",
    },

    # ==================================================================== #
    # Mock 06 -- indore-exam-06.  Public libraries and expert prediction
    # (varc_set_b.py).
    # ==================================================================== #
    "The author's attitude towards the founders is best described as": {
        "paper": 2,
        "options": [
            "unqualified admiration",
            "settled indifference",
            "open contempt",
        ],
        "explanation": (
            "The author credits the founders with buying a good they could not "
            "consume, which is respect, while also noting that they vetted the "
            "catalogues and spoke of improving others, which qualifies it. Contempt "
            "and reverence each ignore one half. Indifference is wrong: the author's "
            "argument depends on taking their motives seriously, and then on showing "
            "that the institution outlived those motives."
        ),
        "trap": "The passage's criticism of the founders is vivid, which pushes toward contempt, but the author also credits them with the purchase.",
    },
    "All of the following are reasons the author gives for the libraries' early support EXCEPT": {
        "paper": 2,
        "options": [
            "a town that would attract clerks, which the founders paid for.",
            "keeping young men out of the public house, which the founders named.",
            "a sober and informed workforce, which the merchants wanted.",
        ],
        "explanation": (
            "The first paragraph lists the practical reasons: a sober workforce, a "
            "town that would attract clerks, and keeping young men out of the public "
            "house. The exception is the belief that reading improved the founders "
            "themselves, which is the opposite of the passage's point: the author says "
            "the founders did not read much themselves, and that this is the oddity "
            "the whole account has to explain."
        ),
        "trap": "The exception is worded as a plausible Victorian motive, which makes it feel like one of the listed reasons.",
    },
    "The author's main point is that the studies of expert prediction": {
        "paper": 2,
        "options": [
            "are methodologically fraudulent, in that the scoring rule was chosen to fail.",
            "show that expertise has no value in any field that has tested it.",
            "have been replicated too few times for anyone to rely on them.",
        ],
        "explanation": (
            "The passage repeatedly narrows the claim: the studies show 'something "
            "narrower and more useful' and 'a particular way of asking experts for "
            "answers produces answers worth very little'. Fraud is a stronger charge "
            "than the author makes; the scoring rule is criticised as a design flaw, "
            "not as dishonesty. The claim that expertise is worthless is the inference "
            "the author says is wrong, and replication is never mentioned."
        ),
        "trap": "The claim that expertise is worthless is what the studies are popularly taken to show, and the passage says that reading is the mistake.",
    },
    "The example of the doctor is used to show that": {
        "paper": 2,
        "options": [
            "medical tests are more reliable than clinical judgement is in practice.",
            "long-range predictions are impossible in medicine, as the tests show.",
            "doctors are better forecasters than other experts in their own field.",
        ],
        "explanation": (
            "The doctor 'is good because she knows which test to order and what the "
            "result would rule out', and the point is that removing the test discards "
            "most of what her expertise consists of. That is expertise choosing what "
            "evidence to gather rather than guessing outcomes. The option about "
            "doctors as forecasters and the option about long-range prediction are "
            "both not claimed, and the option about tests against judgement inverts "
            "the example, which is about the test being part of the expertise rather "
            "than a rival to it."
        ),
        "trap": "The options about forecaster quality sound like a fair reading of the example, and they miss that the test is part of the expertise rather than a rival to it.",
    },
    "The phrase 'suspicion is a disposition, not a finding' implies that": {
        "paper": 2,
        "options": [
            "all suspicion of experts is irrational, since the studies stand unrefuted.",
            "the studies have been properly refuted and can now be disregarded.",
            "experts should be trusted more than they are at present in public.",
        ],
        "explanation": (
            "The author separates a general attitude of distrust from the specific, "
            "limited result the studies actually establish. Calling all suspicion "
            "irrational is too strong, because the author shares some of it; the "
            "studies are not refuted, because the passage says the effect is large and "
            "real; and greater trust is not the author's recommendation anywhere."
        ),
        "trap": "Greater trust is the natural opposite of distrust, but the author never argues for it; the point is about what the studies establish.",
    },
    "Which of the following best captures the author's conclusion?": {
        "paper": 2,
        "options": [
            "Expertise should be measured by outcomes alone, whatever the format costs.",
            "The studies are wrong and should be disregarded by the field.",
            "Forecasting is impossible beyond the shortest of horizons.",
        ],
        "explanation": (
            "The author accepts that the studies show something real and useful, and "
            "insists only that it is narrower than the popular reading. The option "
            "about disregarding the studies contradicts 'the effect is large'. "
            "Forecasting being impossible is a stronger claim than the passage makes, "
            "and measuring expertise by outcomes alone is the practice the passage is "
            "criticising, not recommending."
        ),
        "trap": "The passage criticises how the studies are received, which makes an answer about the studies' scope feel like a concession to their critics.",
    },
    "For two years the two charities had competed for the same donors. This year, short of funds, they decided to ___ a joint appeal.": {
        "paper": 2,
        "options": [
            "get along with",
            "get level with",
            "get through with",
        ],
        "explanation": (
            "'Get together with' means to join forces with, which is what two "
            "charities do when they pool an appeal. 'Get round to' is to finally do a "
            "postponed task, which takes a task rather than a partner; 'get up to' is "
            "to do something mischievous; 'get by on' is to manage with limited "
            "resources, which describes the shortage rather than the response to it."
        ),
        "trap": "'Get round to' is common and looks plausible next to 'decided to', but it takes a task, not a partner.",
    },
    "The witness's account was ___ : it changed in three small ways between the two hearings.": {
        "paper": 2,
        "options": [
            "circumstantial",
            "unimpeachable",
            "incontrovertible",
        ],
        "explanation": (
            "The colon supplies the definition: an account that changes is "
            "provisional, held subject to revision. 'Capacious' means roomy and "
            "applies to space or to a mind, not to an account that keeps changing. "
            "'Vehement' describes force of expression, which the sentence does not "
            "question. 'Germane' means relevant, and relevance is not what the colon "
            "is explaining."
        ),
        "trap": "All four are formal-sounding adjectives of the same register; only one names mutability.",
    },
    "What does the Ecologist offer that changes the shape of the disagreement?": {
        "paper": 2,
        "options": [
            "A promise that the sediment will be dredged before any removal.",
            "A reduction in the scope of the project to a single structure.",
            "An agreement to postpone the removal until the autumn rains end.",
        ],
        "explanation": (
            "The offer is explicit: 'If the weir comes out and the abstraction "
            "licences are varied in the same order, the three properties are "
            "covered'. Dredging, a smaller scheme and an autumn timetable are all "
            "absent from the transcript; the move is to answer the Officer's "
            "objection on its own terms rather than to reduce the project."
        ),
        "trap": "Assuming a compromise must reduce the project rather than protect the objectors from it.",
    },
    "The Flood Officer's closing condition reveals that the real obstacle is": {
        "paper": 2,
        "options": [
            "the cost of varying the licences before the removal begins.",
            "the council's legal inability to vary the licences at all.",
            "a disagreement about whether the fish run can be restored.",
        ],
        "explanation": (
            "'I have watched this council promise compensation before' names the "
            "obstacle: past conduct, not present fact. The ecology is settled, because "
            "the Officer opens by accepting the fish; cost is never mentioned by "
            "either speaker; and legal authority is implied to exist, since the "
            "Officer asks for the variation in writing."
        ),
        "trap": "Reading a demand for procedure as a dispute about substance.",
    },
    "The author's claim about early coastal maps is that they": {
        "paper": 3,
        "options": [
            "were produced without instruments at all, by eye and by pacing.",
            "were drawn by people who had never seen the sea at first hand.",
            "are more accurate than they are usually thought to be by historians.",
        ],
        "explanation": (
            "The passage's own formulation is that what survives 'is not a "
            "picture of the coast but a record of the route somebody took "
            "along it'. The option about people who had never seen the sea "
            "distorts 'could not see it from above', which is about the "
            "absence of an aerial view rather than about ignorance of the "
            "coast. The options about instruments and about accuracy are "
            "both not claimed: the author says the errors are informative, "
            "not that the maps are accurate or that no instruments were "
            "used."
        ),
        "trap": "The option about people who had never seen the sea is a natural misreading of the opening clause, which is about viewpoint rather than ignorance.",
    },
    "According to the passage, the discrepancy between path distance and map distance": {
        "paper": 3,
        "options": [
            "was eliminated by the theodolite, which measured across the page.",
            "is caused by faulty instruments rather than by the coast itself.",
            "is constant along a coastline, whatever its headlands do.",
        ],
        "explanation": (
            "The passage says the two quantities differ 'wherever the coast "
            "bends' and 'the discrepancy grows with every headland', so it "
            "increases wherever the coast deviates from a straight line. "
            "Being caused by faulty instruments is explicitly rejected "
            "later, where the author says the history is not a history of "
            "instruments. Being constant contradicts 'grows with every "
            "headland'. The theodolite is never mentioned, and the passage "
            "says the discrepancy grows rather than being eliminated."
        ),
        "trap": "The infinite-precision answer sounds like the cautious reading of a technical claim and is the opposite of what the passage says happens.",
    },
    "The harbour chart and the parish map are offered as examples of": {
        "paper": 3,
        "options": [
            "the declining standards of map-making in the early modern period.",
            "the influence of the church on the cartography of the period.",
            "maps that are inaccurate in different ways and to different degrees.",
        ],
        "explanation": (
            "The passage says of the two that 'Neither is wrong. They "
            "answer different questions, and the answers are not "
            "interchangeable'. The option about maps that are inaccurate "
            "concedes an error the author denies. The options about "
            "declining standards and about the church import concerns the "
            "passage does not raise; the church appears only as the source "
            "of tithes, which is the reason the parish map omits depths, "
            "not a claim about its influence."
        ),
        "trap": "The passage does discuss omissions, which makes an answer about declining standards tempting; the author treats omissions as choices rather than faults.",
    },
    "The final paragraph's advice can best be summarised as": {
        "paper": 3,
        "options": [
            "old maps should not be compared with modern ones at all, ever.",
            "satellite imagery has made the old harbour charts entirely obsolete.",
            "harbour charts are the most reliable of all the early maps we have.",
        ],
        "explanation": (
            "The paragraph says an old map can be compared with a modern "
            "one only after you know what each was for, and that the chart "
            "becomes legible beside another harbour chart 'because now the "
            "questions match'. So comparisons are meaningful only between "
            "maps answering the same question. Forbidding the comparison is "
            "stronger than the passage, which makes it conditional rather "
            "than impossible. Nothing is said about satellite imagery "
            "making charts obsolete, and nothing ranks harbour charts "
            "against other early maps."
        ),
        "trap": "Forbidding the comparison is the tempting over-reading of a sentence that restricts it rather than forbidding it.",
    },
    "A near-neighbour term is objectionable because it": {
        "paper": 3,
        "options": [
            "is difficult to pronounce for a reader trained in the target system.",
            "cannot be found in any dictionary of the target language.",
            "is always longer than the original word it is replacing.",
        ],
        "explanation": (
            "The passage says a near-neighbour term 'imports the target "
            "system's assumptions along with its vocabulary, which is a "
            "quiet way of rewriting the source'. The option about "
            "dictionaries is plausible because unusual terms are hard to "
            "look up, but the passage's reason is conceptual rather than "
            "lexical. Difficulty of pronunciation is not mentioned at all, "
            "and the claim that such terms are always longer belongs to the "
            "descriptive gloss, not to the near-neighbour term."
        ),
        "trap": "The dictionary answer is plausible because unusual terms are hard to look up, and the passage's reason is conceptual rather than lexical.",
    },
    "According to the passage, a descriptive gloss is unsuitable for a contract because": {
        "paper": 3,
        "options": [
            "the source language has no equivalent institution to name.",
            "it is less accurate than a calque would have been here.",
            "courts refuse to read a gloss into the terms of a contract.",
        ],
        "explanation": (
            "The gloss 'is accurate and unusable in a contract, because a "
            "contract cannot run to a paragraph every time it names the "
            "thing'. Being less accurate than a calque inverts the passage, "
            "which calls the gloss accurate. The refusal of courts is not "
            "claimed; the passage says a court needs an operable term, "
            "which is a different point. The absence of an equivalent "
            "institution is the underlying problem for every one of the "
            "three strategies, so it cannot be the reason this one fails in "
            "a contract."
        ),
        "trap": "The answer about the equivalent institution is true of the situation as a whole, which makes it feel like the reason the gloss fails in a contract.",
    },
    "The phrase 'a quiet way of rewriting the source' suggests that the translator who uses a near-neighbour term": {
        "paper": 3,
        "options": [
            "deliberately misrepresents the source institution and knows it.",
            "has misunderstood the source institution it is translating from.",
            "is aware of the alteration and flags it for the reader to see.",
        ],
        "explanation": (
            "Quiet is doing the work: the substitution looks like ordinary "
            "translation, so the rewriting of the source's assumptions is "
            "not flagged. The option about awareness says the opposite of "
            "quiet. Deliberate misrepresentation overstates, since the "
            "translator may be choosing usability rather than deceiving "
            "anybody. Misunderstanding the source institution is a "
            "possibility the passage never asserts, and the passage's "
            "objection is that the rewriting is concealed rather than that "
            "it is ignorant."
        ),
        "trap": "The option about deliberate misrepresentation follows from 'rewriting', and the passage's objection is that the rewriting is concealed rather than intended.",
    },
    "Reading aloud to a child is recommended so often that the recommendation has stopped being examined. ___. The studies that do exist find an effect, but it is smaller than the advice implies, and it disappears when the parents are the kind who would have read to the child anyway.": {
        "paper": 3,
        "options": [
            "Most parents do not read to their children at all in the early years.",
            "Children prefer screens to books once they can choose for themselves.",
            "It remains the best use of a parent's time that anyone has measured.",
        ],
        "explanation": (
            "The follow-on reports a small effect that vanishes once a "
            "confounding factor is removed, which shows the evidence is "
            "weak relative to the confidence of the advice. Remaining the "
            "best use of a parent's time contradicts that follow-on. The "
            "options about what most parents do and about screens are not "
            "supported by anything in the paragraph, which is about the "
            "evidence rather than about the practice."
        ),
        "trap": "The option about what parents do at all echoes the familiar advice and so feels continuous with the first sentence, which the third sentence refutes.",
    },
    "Peer review is often defended as a filter, which it is not. A filter removes bad work; review removes some bad work and some good work, in proportions nobody has measured. ___. Treating it as a guarantee rather than a check is what turns a useful institution into a misleading one.": {
        "paper": 3,
        "options": [
            "It should therefore be abolished as soon as a replacement is agreed.",
            "Editors sometimes override the reviewers on matters of scope.",
            "Most reviewers are unpaid for work the institution depends on.",
        ],
        "explanation": (
            "The blank follows a sentence establishing that review removes "
            "good work as well as bad, indiscriminately, so a tax on "
            "everyone who submits extends the metaphor accurately. "
            "Abolition overstates the conclusion, since the last sentence "
            "still calls the institution useful. Editorial override "
            "concerns practice rather than the filter comparison, and "
            "reviewers' pay is unconnected to the argument even where it is "
            "true."
        ),
        "trap": "Abolition follows from criticism and tempts, but the final sentence still calls the institution useful.",
    },
    "The two accounts were ___ rather than ___: each described the same events from a position the other could not occupy.": {
        "paper": 3,
        "options": [
            "irreconcilable ... identical",
            "partisan ... dispassionate",
            "perfunctory ... exhaustive",
        ],
        "explanation": (
            "The colon explains that each account occupied a position the "
            "other could not, which is what makes accounts complementary "
            "rather than contradictory. The reversed pair uses the same two "
            "words the wrong way round and reads almost as naturally. "
            "Hostile against neutral is a pair of opposites that the colon "
            "does not describe, and detailed against vague is neither a "
            "clear opposition nor supported by anything in the sentence."
        ),
        "trap": "The reversed pair uses the same two words and reads almost as naturally as the right order.",
    },
    "The Reviewer's objection to publishing the reply in the same issue is that": {
        "paper": 3,
        "options": [
            "the replication study is too weak to support publication.",
            "the original authors were not given enough time to write a reply.",
            "the reply would repeat material already in the original paper, twice.",
        ],
        "explanation": (
            "'Readers will take the exchange as a draw when the numbers say "
            "it is not one' is the objection: juxtaposition implies parity. "
            "Repetition, the quality of the replication and the time the "
            "authors had are all unmentioned; the Reviewer's worry is about "
            "how the pairing will be read rather than about what either "
            "paper contains."
        ),
        "trap": "Assuming an objection to placement is an objection to content.",
    },
    "'Most will read the abstract of the reply and stop' is used to": {
        "paper": 3,
        "options": [
            "concede that the reply is worth publishing after all.",
            "claim that abstracts are generally unreliable as a guide.",
            "propose that the reply should have no abstract of its own.",
        ],
        "explanation": (
            "It attacks the premise of the Editor's record, which is that "
            "readers read in order. The proposal to drop the abstract is "
            "the Editor's, made in the very next turn, so attributing it to "
            "the Reviewer credits the second speaker with the first "
            "speaker's compromise. No concession about publishing the reply "
            "is made here, and abstract reliability in general is not the "
            "Reviewer's claim."
        ),
        "trap": "Crediting the second speaker with the first speaker's compromise.",
    },
    "The Editor's offer of 'a word limit and no abstract of its own' is best described as": {
        "paper": 3,
        "options": [
            "a change of subject away from the objection the Reviewer raised.",
            "a withdrawal of the right of reply that the authors had earned.",
            "an acceptance of the Reviewer's position in full, without reserve.",
        ],
        "explanation": (
            "The reply still appears, still in the same issue, but as an "
            "appendix without an abstract: form is conceded and substance "
            "kept. It is not a withdrawal, because the reply survives; not "
            "full acceptance, because the Reviewer wanted it in another "
            "issue altogether; and not a change of subject, because it "
            "answers the abstract objection directly."
        ),
        "trap": "Treating a partial concession as total agreement.",
    },
    "The Reviewer's final position is that": {
        "paper": 3,
        "options": [
            "the replication study should be withdrawn until it is stronger.",
            "the appendix format is unacceptable in principle, not just here.",
            "the reply should never be published in any form at all.",
        ],
        "explanation": (
            "An appendix changes my objection but does not remove it' "
            "concedes the force of the compromise and then restates the "
            "residual preference, which is a later issue where the reply "
            "cannot be read as part of the finding. Publication is not "
            "refused, the replication is not questioned, and the appendix "
            "is not called unacceptable in principle."
        ),
        "trap": "Hearing a retained preference as a rejected compromise.",
    },
    "The author's main complaint about engineering curricula is that they": {
        "paper": 6,
        "options": [
            "ignoring the mathematics of load and duty that design rests on.",
            "employing too few practising fitters as teachers of the subject.",
            "teaching design badly, with too little studio time per student.",
        ],
        "explanation": (
            "The passage's own statement is that curricula are 'organised "
            "around design, and design is judged by what a thing does when "
            "it is new', while 'almost nothing is organised around what "
            "happens to a thing after it is installed'. Teaching design "
            "badly misreads the complaint as a quality of teaching rather "
            "than a subject; ignoring load and duty is the reverse, since "
            "load and duty are named as what designers do assume; and "
            "employing fitters as teachers is never proposed, because "
            "fitters are cited as a source of evidence rather than as "
            "instructors."
        ),
        "trap": "The option about teaching design badly feels like the safe reading of a complaint about a curriculum; the author is not saying design is taught poorly.",
    },
    "The claim that maintenance 'reliably produces knowledge' rests on the point that": {
        "paper": 6,
        "options": [
            "machines fail more often than the designers expected them to fail.",
            "records of maintenance are more reliable than the design specs are.",
            "fitters are better educated than the designers who brief them.",
        ],
        "explanation": (
            "The passage sets assumptions against observation: 'A designer "
            "works from assumptions about load, duty and environment. A "
            "fitter works from what the machine actually did last Tuesday.' "
            "The knowledge comes from that observation. Fitters being "
            "better educated is a comparison of people the passage never "
            "makes; the frequency of failure is not claimed, and the "
            "argument would hold even if failures were rare; and the "
            "reliability of records is contradicted, since the records are "
            "exactly what is discarded."
        ),
        "trap": "The option about failure rates follows from the word 'fault', and the argument would hold even if failures were rare.",
    },
    "The four plants with the same pump fault are mentioned to show that": {
        "paper": 6,
        "options": [
            "faults spread between sites that were built to the same design.",
            "manufacturing quality has declined across the whole industry.",
            "plants should share a single maintenance contractor for the fleet.",
        ],
        "explanation": (
            "The passage says 'nobody finds out, because the four records "
            "are in four handwriting styles in four drawers'. The evidence "
            "exists four times over and is never combined. The options "
            "about manufacturing quality and about contagion misunderstand "
            "the point entirely, because the passage is about records "
            "rather than about manufacturing or spread. A single contractor "
            "is a solution the author does not offer, and the author's "
            "diagnosis is that nobody is paid to collect rather than that "
            "the collectors should be fewer."
        ),
        "trap": "A single contractor is the practical-sounding fix, and the author's point is that nobody is paid to collect rather than that collectors should be fewer.",
    },
    "According to the passage, the usual defence of standardisation is inadequate because it": {
        "paper": 6,
        "options": [
            "applies only to railways and not to other industries at all.",
            "confuses efficiency with profitability in a way that matters.",
            "exaggerates the cost of incompatibility between the two parties.",
        ],
        "explanation": (
            "The passage says a standard 'does nothing for the party who "
            "would have been better served by a different arrangement and "
            "now cannot afford to change', and that the benefit is "
            "'unevenly distributed'. Exaggerating the cost of "
            "incompatibility reverses the point, since the passage accepts "
            "that compatibility savings are real. The railway limitation "
            "narrows an argument the passage makes generally, and the "
            "confusion of efficiency with profitability introduces profit, "
            "which the passage never discusses."
        ),
        "trap": "The railway answer sounds like scepticism about standards, and the author concedes that the compatibility benefit is real.",
    },
    "The author's position on whether standards should exist is that": {
        "paper": 6,
        "options": [
            "they should be reviewed by an international body every five years.",
            "their costs always exceed their benefits once everything is counted.",
            "they should be abolished in favour of case-by-case agreement.",
        ],
        "explanation": (
            "The passage is explicit: 'None of which argues against "
            "standards', and 'The argument is about honesty, not about "
            "whether to have conventions.' Abolition in favour of "
            "case-by-case agreement is the position the author considers "
            "and rejects in the same paragraph, noting that it is more "
            "expensive for everyone and impossible for the smallest party. "
            "International review proposes an institution never mentioned, "
            "and costs always exceeding benefits contradicts the concession "
            "that the benefit is real."
        ),
        "trap": "After two paragraphs of criticism an institutional review feels like the conclusion; the third paragraph turns the criticism back on the reader.",
    },
    "The recommendation about minutes is best described as": {
        "paper": 6,
        "options": [
            "a criticism of the people who set the first railway gauge in Britain.",
            "a proposal to publish all standards freely, without a licence fee.",
            "a demand that standards be reopened and renegotiated every year.",
        ],
        "explanation": (
            "The author calls the recommendation 'unglamorous: record who "
            "argued for what, and on what estimate of cost', and ends by "
            "saying the minutes are 'the only place where a settled "
            "convention still remembers that it was once a decision'. Free "
            "publication and annual reopening are larger demands than "
            "anything proposed. Criticism of the gauge-setters is a "
            "criticism the author pointedly does not make, because the "
            "gauge example is structural rather than personal."
        ),
        "trap": "Free publication sounds proportionate to the force of the argument, and the passage asks only that the decision be recorded.",
    },
    "Which statement would the author of the passage most likely reject?": {
        "paper": 6,
        "options": [
            "Conventions are cheaper than negotiating separately every time.",
            "A standard can be reopened if the costs shift in the other direction.",
            "Compatibility savings from a standard are real and worth counting.",
        ],
        "explanation": (
            "The passage insists that a standard's advantage 'has very "
            "little to do with which width is better and a great deal to do "
            "with which width arrived first', so usefulness cannot be read "
            "back into merit. That is the statement the author rejects, and "
            "it is the subject of the question. Compatibility savings being "
            "real is conceded; conventions being cheaper than negotiating "
            "separately is the author's own comparison; and reopening a "
            "standard when costs shift is the outcome the author wants a "
            "bargain to make possible."
        ),
        "trap": "The option about conventions being cheaper sounds like a concession the passage might regret, and the author states it plainly and keeps it.",
    },
    "For years the two departments worked ___ , duplicating the same survey without either knowing of the other.": {
        "paper": 6,
        "options": [
            "at loggerheads",
            "at sixes and sevens",
            "at the eleventh hour",
        ],
        "explanation": (
            "'At cross purposes' means working towards different ends while "
            "believing they are the same, which is exactly duplicating a "
            "survey in ignorance of each other. 'Hand in glove' and 'in "
            "tandem' both mean close cooperation, and the second describes "
            "two departments working in parallel, which is the arrangement "
            "without the misunderstanding. 'To no avail' means without "
            "success, which is a claim about the outcome rather than about "
            "mutual ignorance."
        ),
        "trap": "Working in tandem describes two departments in parallel, which is the arrangement without the mutual ignorance.",
    },
    "Every organisation says it wants to learn from its mistakes, and almost none can name one. ___. The failures are noticed by the people with the least authority to describe them, and the description that reaches the top has been through four people who each had a reason to soften it.": {
        "paper": 6,
        "options": [
            "Failure is easier to describe than success is to describe.",
            "Learning requires a budget that most organisations will not commit.",
            "Most mistakes are too small to be worth recording in any system.",
        ],
        "explanation": (
            "The follow-on describes the path a failure takes upward and "
            "the softening at each step, which is an account of a route "
            "rather than of unwillingness or budget. A budget is introduced "
            "by the option and never mentioned in the paragraph. That most "
            "mistakes are too small contradicts the follow-on, which is "
            "about reporting rather than size. That failure is easier to "
            "describe than success is a general claim the next sentence "
            "does not develop."
        ),
        "trap": "The option about failure being easier to describe is the usual answer to a complaint about organisations, and the paragraph is making a narrower point.",
    },
    "The case for publishing negative results has been made for thirty years and the practice has not changed. ___. A journal that printed them would be admitting, in public and permanently, that its pages are a selected sample of what was attempted.": {
        "paper": 6,
        "options": [
            "Funding bodies have refused to support the practice in any form.",
            "Negative results are often more interesting than the positive ones.",
            "Researchers prefer to publish successes and leave failures unread.",
        ],
        "explanation": (
            "The colon explains what publishing negative results would "
            "force a journal to admit about its own pages, which is a "
            "structural objection rather than a matter of effort. "
            "Researchers preferring successes restates the outcome instead "
            "of explaining it, which is exactly what a completion must not "
            "do. Funders are introduced by the option and absent from the "
            "paragraph, and the interest of negative results is a claim the "
            "follow-on does not address."
        ),
        "trap": "The option about researchers preferring success is true as a description and explains nothing, which is exactly what a completion must not be.",
    },
    "The analyst's principal objection is that": {
        "paper": 6,
        "options": [
            "the regulator should be told about the cost of the storage.",
            "the storage cost is unjustified for a log nobody reads.",
            "the instrument is calibrated wrongly and its readings are off.",
        ],
        "explanation": (
            "The Analyst states it plainly: 'My objection is not to the "
            "cost. It is that we describe the log as evidence when it has "
            "never been read.' The storage cost being unjustified is "
            "exactly what the Analyst disclaims, and the opening complaint "
            "about three hundred thousand rows reads like an objection "
            "without being one. Calibration is never mentioned, and telling "
            "the regulator about the cost concerns what should be asked "
            "rather than the objection itself."
        ),
        "trap": "The opening complaint about the volume of rows reads like the objection, and the analyst explicitly disclaims it.",
    },
    "The engineer's remark that 'storage costs less than regret' is best understood as": {
        "paper": 6,
        "options": [
            "an admission that the log is never read by anybody at all.",
            "an argument that the regulator is wrong about what it requires.",
            "a cost calculation that settles the question on the numbers alone.",
        ],
        "explanation": (
            "The Engineer is trading a known cost against an unknown future "
            "loss, which is an argument about risk, and the Manager later "
            "says as much. A cost calculation mistakes a figure of speech "
            "for a computation, and no numbers are given. Admitting the log "
            "is never read is the Analyst's point rather than the "
            "Engineer's. That the regulator is wrong is not claimed, "
            "because the Engineer only doubts that asking will help."
        ),
        "trap": "The answer about reading the log takes the word 'costs' literally and misses that the sentence is a figure of speech about risk.",
    },
    "The manager's contribution about the regulator serves mainly to": {
        "paper": 6,
        "options": [
            "support the analyst's objection about how the log is described.",
            "end the discussion of the measurement before anybody concedes.",
            "question whether the log is required by the regulator at all.",
        ],
        "explanation": (
            "The Manager says 'The regulator asks for a log' and adds that "
            "this is why nobody reads it, which is an external reason for "
            "the log's existence that has nothing to do with its "
            "usefulness. Supporting the Analyst is wrong, because the fact "
            "does not answer the point about calling the log evidence. "
            "Ending the discussion overstates, since the Manager later "
            "reframes the dispute rather than closing it, and whether the "
            "log is required at all is never raised."
        ),
        "trap": "The option about ending the discussion looks right because the sentence is a flat statement of fact, and the manager keeps talking afterwards.",
    },
    "The manager's closing remark implies that the analyst and the engineer": {
        "paper": 6,
        "options": [
            "have both been wrong about the cost of the storage all along.",
            "have misunderstood the regulator's requirement for a log.",
            "should settle the question by taking a vote in the meeting.",
        ],
        "explanation": (
            "The Manager says 'You two are not disagreeing about the "
            "measurement at all' and names what they are actually "
            "disagreeing about, which is appetite for risk. "
            "Misunderstanding the requirement is not the Manager's claim; "
            "the Manager treats the requirement as given. A vote proposes a "
            "procedure nobody mentions, and both being wrong about the cost "
            "is wrong, because the cost was never in dispute and the "
            "Analyst said so explicitly earlier."
        ),
        "trap": "The answer about cost matches the analyst's disclaimer, which is why it sounds supported by the transcript.",
    },
    "Which change would make the analyst's objection disappear while leaving the log in place?": {
        "paper": 6,
        "options": [
            "Moving the log to cheaper storage that nobody has to look at.",
            "Having the engineer read the log through once every week.",
            "Reducing the logging interval from ten seconds to the hour.",
        ],
        "explanation": (
            "The objection is that the log is called evidence though "
            "nothing has been drawn from it. A single decision resting on a "
            "logged reading makes the word accurate and leaves the log in "
            "place. Reducing the interval reduces cost, and cost is not the "
            "objection; cheaper storage repeats the change the Analyst "
            "disclaims; and a weekly reader would produce the reading that "
            "answers the objection only if a decision followed, which on "
            "its own is the same unused log with a reader."
        ),
        "trap": "A weekly reader feels like the obvious remedy, and it does not meet the condition the analyst set.",
    },
    "The phrase 'assumptions about value dressed as definitions' suggests that the definition of writing": {
        "paper": 7,
        "options": [
            "has been abandoned by most scholars working on the Andes.",
            "was invented before khipu were found and catalogued at all.",
            "is technically imprecise about what a notation has to do.",
        ],
        "explanation": (
            "Dressed as marks a disguise: something evaluative is being "
            "presented as something neutral. The passage spells out the "
            "judgement two sentences earlier, that what a system can "
            "express matters more than what it can administer. Technical "
            "imprecision is not the complaint, and the word definition "
            "points at precision without being about it. The passage says "
            "the assumption has done work rather than that scholars have "
            "dropped it, and the order of the discovery is never discussed."
        ),
        "trap": "The word 'definition' points at precision, which is not what the sentence is about.",
    },
    "The author's attitude to the claim that khipu are not really writing is best described as": {
        "paper": 7,
        "options": [
            "convinced by the argument that the claim establishes.",
            "undecided between the two framings the passage offers.",
            "dismissive of the evidence the claim rests on entirely.",
        ],
        "explanation": (
            "The author does not dispute that khipu differ from alphabets; "
            "the closing paragraph says so explicitly. What is rejected is "
            "the framing: 'is it really writing' has only a decision. That "
            "is scepticism about whether the question is well formed rather "
            "than a verdict on the evidence or an open mind. The grant that "
            "khipu are not alphabets reads like agreement with the claim "
            "but is the concession that makes the argument possible, and "
            "the passage is far from dismissive of what khipu recorded."
        ),
        "trap": "The concession that khipu are not alphabets reads like agreement with the claim, which is what makes the attitude easy to misread.",
    },
    "The example of the Andean state is introduced in order to": {
        "paper": 7,
        "options": [
            "date the invention of the khipu to a particular century.",
            "prove that writing is unnecessary for a complex government.",
            "compare two systems of notation in detail, point by point.",
        ],
        "explanation": (
            "The passage says the case 'has done most to complicate the "
            "story', which is a claim about its role in an argument already "
            "found wanting rather than a proof of necessity either way. The "
            "word prove feels decisive and the example is the strongest "
            "evidence offered, but the passage draws a narrower conclusion. "
            "The comparison is explicitly not detailed, and no date is "
            "offered anywhere."
        ),
        "trap": "The word 'prove' feels decisive, and the example is the strongest evidence offered without proving necessity either way.",
    },
    "The passage's central claim is that": {
        "paper": 7,
        "options": [
            "the public misunderstands the economics of road pricing badly.",
            "rebates make congestion charges unnecessary in the long run.",
            "congestion charges are economically unsound in most cities.",
        ],
        "explanation": (
            "The first paragraph sets it out: objections 'are claims about "
            "fairness that the economics has no way to answer'. The opening "
            "sets up an efficiency case, so an answer about economic "
            "soundness feels central, but soundness is conceded throughout "
            "rather than denied. Public misunderstanding is named as the "
            "standard explanation and then rejected as too kind, and "
            "rebates are said to matter rather than to make the charge "
            "unnecessary."
        ),
        "trap": "The opening sentence sets up an efficiency case, so an answer about economic soundness feels central.",
    },
    "'Regressive in a specific sense' is explained in the passage as a charge that": {
        "paper": 7,
        "options": [
            "is collected only from the drivers wealthy enough to pay it.",
            "raises more revenue than the road it prices costs to maintain.",
            "rises with the distance travelled and the time of the journey.",
        ],
        "explanation": (
            "The passage defines it immediately and in those words: it "
            "falls on 'a fixed quantity of a necessity, so it takes a "
            "larger share of a small budget than of a large one'. The word "
            "specific suggests a technical sense and invites a technical "
            "guess, which is what the distance and revenue options are. "
            "Nothing about distance, about the identity of the payers, or "
            "about revenue against cost is offered anywhere in the passage."
        ),
        "trap": "The word 'specific' suggests a technical sense, which invites a technical guess about distance or revenue.",
    },
    "The author says the standard explanation is 'too kind to the economists' because it": {
        "paper": 7,
        "options": [
            "credits them with more public support than they actually have.",
            "assumes that the economists pay the charge out of their own pocket.",
            "underestimates the revenue that a charge of this kind would raise.",
        ],
        "explanation": (
            "Calling the objection ignorance lets the economist keep the "
            "argument and blame the audience. The passage's alternative is "
            "that objectors understand and disagree about fairness, which "
            "is a disagreement in values. Kindness suggests generosity of "
            "spirit and points at public support rather than at who is "
            "being let off, but public support, who pays the charge and "
            "revenue levels play no part in the phrase."
        ),
        "trap": "Kindness suggests generosity of spirit, which points at public support rather than at who is being let off.",
    },
    "The final paragraph adds to the argument by": {
        "paper": 7,
        "options": [
            "conceding that economists are right about efficiency, which the earlier paragraphs had left open.",
            "comparing two cities that introduced charges, so that the fate of each can be set beside the other.",
            "quantifying the revenue a charge would raise, and therefore the size of the rebate that could be returned.",
        ],
        "explanation": (
            "The paragraph moves from fairness to consequences: pressed in "
            "isolation, the efficiency argument is 'a reason the policy "
            "fails'. The concession about efficiency is real but belongs to "
            "the second paragraph rather than this one. No figures and no "
            "cities appear, and nothing is quantified, because the "
            "paragraph's claim is about the political survival of a policy "
            "rather than about its arithmetic."
        ),
        "trap": "The concession about efficiency is real and belongs to the second paragraph, not this one.",
    },
    "The tone of the passage towards transport economists is best described as": {
        "paper": 7,
        "options": [
            "wholly admiring of the efficiency case they make.",
            "contemptuous of the distributional blind spot they share.",
            "hostile and dismissive towards the rebates they propose.",
        ],
        "explanation": (
            "The passage grants that 'the improvement is real' and that the "
            "economists' efficiency case is correct, while criticising the "
            "way they argue it and their distributional blind spot. That is "
            "criticism inside agreement rather than contempt or hostility, "
            "and it is not admiration either. Phrases like 'too kind' and "
            "'tend to underrate' sound hostile, and one hostile word is "
            "enough to pull an answer away from the concession the passage "
            "keeps making."
        ),
        "trap": "Phrases like 'too kind' and 'tend to underrate' sound hostile, and one hostile word is enough to pull an answer.",
    },
    "The consultants delivered a fifty-page report that recommended exactly what the staff had proposed in the first week. It was, as one manager put it, ___.": {
        "paper": 7,
        "options": [
            "the same old thing in a new package",
            "a wolf in sheep's clothing",
            "a silk purse from a sow's ear",
        ],
        "explanation": (
            "Old wine in new bottles describes something familiar presented "
            "as though it were new, which is exactly a restatement of what "
            "the staff already said inside a long document. A storm in a "
            "teacup fits the sense of fuss, but the complaint here is about "
            "novelty rather than about size. A shot in the dark is a guess, "
            "and a red herring is a distraction from the real question, "
            "neither of which describes a familiar recommendation dressed "
            "up as a finding."
        ),
        "trap": "A storm in a teacup fits the sense of fuss, and the complaint here is about novelty rather than size.",
    },
    "A bridge is inspected every two years, and the inspections are thorough. The difficulty is what an inspection can see. A crack that has begun inside a bearing is invisible until it reaches the surface, and by then it has been growing for longer than the interval between visits. ___": {
        "paper": 7,
        "options": [
            "Inspections should therefore be made annual on every structure.",
            "Bearings are the least reliable part of any bridge in service.",
            "The bridge is therefore unsafe and should be closed to traffic.",
        ],
        "explanation": (
            "The paragraph's point is a limit on what looking can reveal "
            "rather than a verdict on the bridge or a figure for how often "
            "to look. Annual inspections do not fix invisibility, because "
            "the crack is invisible until it surfaces whatever the "
            "interval. Closing the bridge is far stronger than the "
            "evidence, and the third option sounds like the practical "
            "response the paragraph is building towards without being "
            "supported by it. Nothing is said about bearings against other "
            "parts of a bridge."
        ),
        "trap": "The option about closing the bridge sounds like the practical response the paragraph is building towards.",
    },
    "The museum's labels were rewritten to remove every word a visitor might not know. Visitors read them more quickly, and surveys showed higher satisfaction. What the surveys could not show was whether anything had been understood, because the questions had been rewritten too. ___": {
        "paper": 7,
        "options": [
            "Visitors prefer simpler labels and say so on the survey form.",
            "Surveys are an unreliable instrument in museums of any size.",
            "Plain language is therefore a mistake and should be abandoned.",
        ],
        "explanation": (
            "The paragraph sets measured satisfaction against unmeasured "
            "understanding and leaves the contrast standing. The gap it "
            "names is between the improvement that was measured and the "
            "improvement that was wanted. Visitor preference is already "
            "granted by the surveys, so stating it adds nothing. Blaming "
            "surveys generally overreaches from one design fault, and "
            "condemning plain language is a generalisation the passage "
            "offers for one case only."
        ),
        "trap": "The option about surveys is a tempting generalisation from one design fault, and the passage offers it for one case only.",
    },
    "For twenty years the agency published its error rate and for twenty years it fell. Then it changed what counted as an error, and the rate fell faster than the work improved. Nobody had done anything wrong; the measure had simply been made ___.": {
        "paper": 7,
        "options": [
            "more precise about which failures were counted at all.",
            "published for the first time, so it could be compared.",
            "made available to the press, so it could be reported.",
        ],
        "explanation": (
            "The paragraph's evidence is that the rate fell faster than the "
            "work improved, which means the measured thing had come loose "
            "from the thing it was supposed to measure. The blank has to "
            "say the measure became easier to satisfy without the "
            "underlying work changing. Greater precision sounds like a "
            "technical improvement, but it would not explain the "
            "divergence; publication is not at issue, because the rate had "
            "been published for twenty years."
        ),
        "trap": "Greater precision sounds like a technical improvement, and precision is often the stated aim of a metric change.",
    },
    "Two departments were asked to forecast demand for the same service. One used a model with forty inputs, the other a rule of thumb and last year's figures. Over three years the simpler forecast was closer every time. The reason is not that models are useless but that ___": {
        "paper": 7,
        "options": [
            "the first department had a standing interest in a high forecast.",
            "the second department employed analysts with more experience.",
            "demand for the service cannot be predicted from any inputs at all.",
        ],
        "explanation": (
            "The closing clause has to supply the mechanism behind the "
            "result, and the facts given supply one: many inputs, few "
            "observations. A forecast is judged on a handful of cases, and "
            "a model with forty inputs has forty chances to be wrong. "
            "Incentive, analyst quality and unpredictability are all "
            "introduced by the option and supported by nothing in the "
            "paragraph, which is careful to say that models are not "
            "useless."
        ),
        "trap": "The option about the department's interest offers a vivid story about incentives that the paragraph never supports.",
    },
    "The librarian's principal objection to the move is that it would": {
        "paper": 7,
        "options": [
            "damage the volumes in transit, since the van is not climate-controlled.",
            "require the catalogue to be rewritten from the shelf-list upward.",
            "cost more than the curator admits, once the insurance is counted.",
        ],
        "explanation": (
            "The librarian says the move 'removes the stock from the "
            "building' and follows with the reader who must book a van. So "
            "the objection is that the collection leaves the place where "
            "its readers can reach it. Cost is the curator's subject rather "
            "than the librarian's objection, transit damage is never "
            "mentioned, and the catalogue is cited as evidence of use "
            "rather than as a burden."
        ),
        "trap": "The transit-damage answer is a plausible worry about moving a collection, and the librarian's objection is about access rather than condition.",
    },
    "The curator's mention of 'sixteen readers a year' is intended to": {
        "paper": 7,
        "options": [
            "show that the collection is used heavily enough to justify its cost.",
            "prove that the librarian has miscounted the consultations outright.",
            "propose a new reading room sited closer to where the readers are.",
        ],
        "explanation": (
            "The figure is offered as a ratio: insuring a collection "
            "against water damage at the cost of the use it is meant to "
            "have. That is an argument about trading one good against "
            "another rather than a claim that use is high, and sixteen a "
            "year is not offered as a large number. No miscount is alleged, "
            "and no reading room is proposed by anyone."
        ),
        "trap": "The answer that the collection is used heavily reads the figure backwards; sixteen a year is offered as a small number.",
    },
    "The librarian's reply about the catalogue entries is best understood as": {
        "paper": 7,
        "options": [
            "rejecting the figure as fabricated by the curator's office.",
            "agreeing that sixteen is a small number and conceding the point.",
            "changing the subject to the standards the catalogue is written to.",
        ],
        "explanation": (
            "You are counting visits and calling it use is a challenge to "
            "the measure rather than to the arithmetic, and the catalogue "
            "point supplies a value that a visit count cannot see. The "
            "librarian agrees the number is small but disputes what it "
            "shows, which is not the same as agreeing with the curator's "
            "conclusion. Nothing is called fabricated, and the catalogue "
            "entries are introduced as evidence of use rather than as a new "
            "subject."
        ),
        "trap": "The librarian does concede that the number is small, which makes conceding the point look like the whole reply.",
    },
    "The director's intervention is designed to": {
        "paper": 7,
        "options": [
            "question whether the basement floods often enough to matter.",
            "settle the dispute in the curator's favour, on the evidence.",
            "postpone the decision to the next meeting of the committee.",
        ],
        "explanation": (
            "The director says both are arguing about the wrong variable "
            "and names the real question as whether the committee will pay "
            "for a safe basement. That is a reframing, and it favours "
            "neither side. No postponement is proposed, the flooding is "
            "treated as established rather than questioned, and a reframing "
            "is not a verdict in either speaker's favour."
        ),
        "trap": "The option about settling in the curator's favour mistakes a reframing for a verdict.",
    },
    "By 'a risk we have measured and a loss we have not', the curator means that": {
        "paper": 7,
        "options": [
            "the library has never measured its own flood risk at all.",
            "the librarian's figures cannot be verified against any record.",
            "the facility at Wexford has been inspected for water damage.",
        ],
        "explanation": (
            "The contrast is between two kinds of harm: one that has been "
            "observed twice in twelve years with a known loss, and the loss "
            "of use, which nobody has priced. So flood damage is a known "
            "quantity while the cost of lost use is speculative. Wexford's "
            "inspection is not at issue, the librarian's figures are not "
            "disputed as figures, and the passage does not say the risk was "
            "never measured."
        ),
        "trap": "The measured risk can be read as a denial that any loss would occur, which is the opposite of the contrast being drawn.",
    },
    "The librarian's closing remark indicates that": {
        "paper": 7,
        "options": [
            "the committee has reached a decision on the proposal at last.",
            "the curator has withdrawn the proposal to move the collection.",
            "the librarian now supports moving the collection to Wexford.",
        ],
        "explanation": (
            "What the librarian agrees with is the curator's point that the "
            "choice is between a measured risk and an unpriced loss, not "
            "with the move itself. Nothing is decided and nothing is "
            "withdrawn, because the exchange ends before any vote. Agreeing "
            "with a framing of the uncertainty is not the same as "
            "supporting the proposal the framing was offered to defend."
        ),
        "trap": "The word 'agree' suggests a change of side, and the librarian agrees only about how the choice should be described.",
    },
    "The author's central argument is that": {
        "paper": 8,
        "options": [
            "supply chains cannot be measured at all, so disclosure should stop.",
            "measurement is too expensive to justify the reporting it requires.",
            "emissions always fall once they are audited by a third party.",
        ],
        "explanation": (
            "The third paragraph says the first years produce genuine "
            "reductions and that the plateau is 'a failure of design', so "
            "the passage is not arguing that measurement is worthless. It "
            "does claim that early falls occur, which rules out the option "
            "about emissions always falling, since the passage says they "
            "stop falling. That supply chains cannot be measured overstates "
            "the last paragraph, which asks whether a number is audited or "
            "merely asserted rather than denying that the chain can be "
            "described."
        ),
        "trap": "The passage spends a paragraph on the early reductions, which makes a claim that disclosure works feel like the central argument.",
    },
    "The word 'dull' in the final paragraph is used to": {
        "paper": 8,
        "options": [
            "criticise the quality of the reforms that have been proposed.",
            "dismiss the scope questions as unimportant in the argument.",
            "suggest that the reforms would be easy to pass in a parliament.",
        ],
        "explanation": (
            "The sentence is 'the reforms worth arguing about are therefore "
            "dull ones about scope', followed by an explanation of why "
            "scope decides the answer. Dull concedes that the questions "
            "lack drama while insisting that they carry the argument, so it "
            "is neither a criticism of the reforms nor a dismissal of them, "
            "and ease of passing is never raised. Reading dull as "
            "disapproval reverses the sentence it appears in."
        ),
        "trap": "Reading 'dull' as disapproval reverses the sentence it appears in.",
    },
    "The passage is primarily concerned with": {
        "paper": 8,
        "options": [
            "the technical requirements that open repositories have to meet.",
            "the cost of journal subscriptions to the libraries that buy them.",
            "the history of scholarly publishing since the eighteenth century.",
        ],
        "explanation": (
            "The first paragraph sets the problem exactly: the fairness "
            "argument is sound and has persuaded institutions but not "
            "publishers, and the reason is that it addresses the wrong "
            "constraint. The rest of the passage unpacks that. There is no "
            "history, no repository engineering and no pricing discussion, "
            "though the second paragraph's description of what a publisher "
            "sells reads like history and invites a descriptive answer."
        ),
        "trap": "The description of what a publisher sells reads like history, which invites a descriptive answer.",
    },
    "The reference to physics and history is intended to show that": {
        "paper": 8,
        "options": [
            "preprint servers are technically superior to the journals they shadow.",
            "science research is more valuable than historical research is.",
            "historians are less interested in being read by a wide audience.",
        ],
        "explanation": (
            "The pairing illustrates that the same argument leaves one "
            "discipline settled and another untouched, because what each "
            "buys from the publisher differs, so the access problem yields "
            "to different remedies in different fields. Nothing in the "
            "passage ranks the disciplines' value, claims historians care "
            "less about readers, or compares the software of repositories. "
            "The contrast between the two fields invites a value judgement "
            "the passage never makes."
        ),
        "trap": "The contrast between the two fields invites a value judgement the passage never makes.",
    },
    "It can be inferred that the author considers a deposit mandate": {
        "paper": 8,
        "options": [
            "harmful, because it weakens the peer review that certifies work.",
            "irrelevant to what a library can cancel from its subscription list.",
            "sufficient to settle the question of access for every discipline.",
        ],
        "explanation": (
            "The last paragraph says a mandate 'changes what a library can "
            "cancel', which makes it useful, and then that 'it does not "
            "change what a hiring committee reads', which is the harder "
            "problem. So it is useful but insufficient, because it does not "
            "alter prestige. Peer review is never said to be weakened, "
            "irrelevance contradicts the sentence that grants the mandate "
            "an effect, and sufficiency contradicts the paragraph that "
            "calls prestige the harder problem."
        ),
        "trap": "'Least time on' reads as dismissal, which makes the harmful and irrelevant answers feel supported.",
    },
    "The committee was asked to ______ the proposal line by line before any money was released.": {
        "paper": 8,
        "options": [
            "go along with",
            "go under",
            "go back on",
        ],
        "explanation": (
            "Go through means to examine in detail, which is what a "
            "committee does to a proposal line by line. Go off means to "
            "explode or to leave, go under means to fail or to sink, and go "
            "along means to cooperate, which shares the sense of proceeding "
            "without being the sense needed. None of the three describes an "
            "examination of a document before funds are released."
        ),
        "trap": "'Go along' shares the sense of proceeding, which is not the sense needed for examining a document.",
    },
    "Most organisations treat a mistake as a failure of the person who made it, and therefore respond with training or with blame. ______. What such organisations miss is that the same error keeps recurring in different hands, which is evidence about the process rather than about the people.": {
        "paper": 8,
        "options": [
            "Training is expensive, and few organisations can afford it at scale, which is why blame survives as the cheaper remedy.",
            "Blame is nevertheless necessary if standards are to be maintained, and a process nobody is blamed for cannot be corrected.",
            "People who make mistakes usually know that they have done so, which is why training rarely tells them anything new.",
        ],
        "explanation": (
            "The next sentence says the error recurs 'in different hands' "
            "and that this is evidence about the process. The missing "
            "sentence must therefore connect person-level responses to an "
            "unchanged process. The familiar argument for blame sounds like "
            "a fair qualification but does not connect to the following "
            "sentence, and neither the cost of training nor what people "
            "already know leads into the point that the process is "
            "untouched."
        ),
        "trap": "The option defending blame is a familiar argument that sounds like a fair qualification, and it does not connect to the following sentence.",
    },
    "For two centuries the novel was the form in which a society explained itself to itself, and the novelist could assume that a serious reader would give a long book a long stretch of attention. That assumption no longer holds. ______. The form has not lost its power; it has lost its conditions.": {
        "paper": 8,
        "options": [
            "The great novels of the past were serialised in magazines first.",
            "Novels are now written more quickly than they were in the 1800s.",
            "Readers today prefer non-fiction, which sells more copies than novels.",
        ],
        "explanation": (
            "The closing sentence distinguishes the form's power from the "
            "conditions in which it is exercised, so the gap must name a "
            "change in circumstances while leaving the appetite for "
            "narrative intact. Serial publication and writing speed do not "
            "support the statement that follows, and a preference for "
            "non-fiction contradicts it, because a preference for "
            "non-fiction is a claim that the appetite has changed."
        ),
        "trap": "The non-fiction option sounds like evidence of changed reading habits and contradicts the statement that the form has not lost its power.",
    },
    "The Planner calls the flyover a 'queue management device' in order to": {
        "paper": 8,
        "options": [
            "argue that queues cannot be managed by any device at all.",
            "explain what the flyover cost and who is paying for it.",
            "praise the engineering that built the structure on time.",
        ],
        "explanation": (
            "He follows the phrase by saying it is 'not a transport "
            "project', which is a redefinition, and goes on to describe "
            "what it manages. Queue management sounds like technical "
            "approval, which points at praise, but he is not praising it; "
            "he does not claim that queues are unmanageable; and he never "
            "mentions cost. The phrase moves the project away from "
            "transport policy rather than towards it."
        ),
        "trap": "'Queue management' sounds like technical approval, which points at praise.",
    },
    "The Planner says the road 'did not fail'. What does he mean?": {
        "paper": 8,
        "options": [
            "the project was never completed as designed in the first place",
            "the congestion was caused by bad driving rather than by capacity",
            "the engineers mismeasured the traffic that the road carries",
        ],
        "explanation": (
            "He says the road 'succeeded at the thing it was built to do, "
            "which was to increase the number of trips', and that it only "
            "looks like failure against a goal nobody set. So the project "
            "achieved its actual goal. He is not claiming incompleteness, "
            "blaming drivers or alleging measurement error, though the "
            "Host's framing of failure is left in place for a paragraph, "
            "which makes an engineering-error answer feel available."
        ),
        "trap": "The Host's framing of failure is left in place for a paragraph, which makes an answer about engineering error feel available.",
    },
    "The phrase 'competent at the wrong level' is used to criticise": {
        "paper": 8,
        "options": [
            "the speed at which the municipal office makes its decisions.",
            "the engineers' technical skill, which is real but misapplied.",
            "the Host's understanding of the problem the Planner describes.",
        ],
        "explanation": (
            "The Planner has just said that 'should this junction exist' "
            "has 'no owner in the municipal office' and that 'nobody is "
            "paid to ask it'. The criticism is of the missing role rather "
            "than of anyone's competence, and he explicitly says the "
            "question has a technical answer and a budget line. The Host is "
            "not being criticised, speed is never discussed, and the "
            "engineers' skill is what the phrase calls competent rather "
            "than what it criticises."
        ),
        "trap": "'Competent' in a criticism invites a reading that the engineers are the target.",
    },
    "The Planner describes the road's benefits as 'a thousand small changes rather than one ribbon-cutting'. He means that projects of the kind he prefers": {
        "paper": 8,
        "options": [
            "require fewer public consultations than a road scheme does.",
            "are cheaper per mile than the roads they are meant to replace.",
            "produce visible publicity of the kind a mayor can campaign on.",
        ],
        "explanation": (
            "The clause explains why the better projects are 'harder to "
            "buy': their benefits arrive dispersed, without a single "
            "ceremony to point at. So they deliver benefits that are hard "
            "to attribute and therefore hard to fund. He does not claim "
            "they are cheaper, because the sentence is about difficulty of "
            "funding rather than about cost, and visibility is exactly what "
            "he says they lack."
        ),
        "trap": "The contrast with the ribbon-cutting reads as a complaint about publicity, and the point is about attribution and funding.",
    },
    "How does the Planner respond to the suggestion that cities should stop building roads?": {
        "paper": 8,
        "options": [
            "He denies that the suggestion was made by anybody present.",
            "He argues that roads should be built more cheaply than they are.",
            "He agrees, but says it is politically impossible to legislate.",
        ],
        "explanation": (
            "His reply is 'that is a slogan, not a policy', followed by the "
            "reason: a city that stops building and builds nothing else "
            "'has just frozen its transport'. So he names it as a slogan "
            "and explains what it would fail to achieve. He neither agrees "
            "nor denies that the suggestion was made, and the cost of a "
            "road is not his subject anywhere in the exchange."
        ),
        "trap": "The agreement in the second half of the reply can be mistaken for assent to the slogan.",
    },
    "The Host's contributions in the transcript mainly": {
        "paper": 8,
        "options": [
            "supply data that corrects the Planner at each turn.",
            "agree with everything the Planner says about roads.",
            "change the subject repeatedly through the exchange.",
        ],
        "explanation": (
            "Each Host turn voices the strongest counter-position -- "
            "'people do seem to get to work faster', 'the engineers are not "
            "wrong', 'stop building roads' -- and each is then answered. So "
            "the Host states the opposing case so that it can be answered. "
            "He supplies no data of his own beyond 'anecdotally', does not "
            "simply agree, and stays on the same subject throughout."
        ),
        "trap": "'Anecdotally' looks like evidence, which makes the data-supplying answer attractive.",
    },
    "The tone of the passage is best described as": {
        "paper": 1,
        "options": [
            "analytical and mildly sceptical about the confidence of the claim.",
            "warmly admiring of the argument the author sets out to defend.",
            "impatient with the readers who have misread the argument.",
        ],
        "explanation": (
            "The passage argues a case and repeatedly qualifies it, "
            "conceding what is real in the position it criticises, which is "
            "analysis rather than admiration or impatience. Admiration "
            "would not concede the section on what the studies actually "
            "measure, and impatience with readers is never expressed: the "
            "author says the inference from one result to the other is a "
            "step almost everybody takes, which is a diagnosis rather than "
            "a complaint. "
        ),
        "trap": "The passage's confidence about the studies reads as scorn for the people who misread them, and the author never takes that tone.",
    },
    "Economists have long treated a firm's size as a proxy for its efficiency: larger firms survive, so size must measure fitness. ___. A firm can be large because it is efficient, or because it acquired its competitors, and the two produce identical balance sheets.": {
        "paper": 1,
        "options": [
            "The proxies measure different things.",
            "The proxy is weaker than the quantity it stands for.",
            "The proxy is stronger than its authors assumed.",
        ],
        "explanation": (
            "The paragraph's claim is that size is a poor stand-in for "
            "efficiency, so the proxy is weaker than the quantity it stands "
            "for. Nothing says it is stronger than its authors assumed, and "
            "the paragraph does not set two proxies against each other; it "
            "sets the proxy against the thing it is supposed to measure. "
        ),
        "trap": "The word efficiency invites an answer about measurement error, and the paragraph is about what the measure leaves out.",
    },
    "Which statement would the author most likely reject?": {
        "paper": 7,
        "options": [
            "Rebates are irrelevant to the fairness of a charge of this kind.",
            "Rebates are the only part of the package that can be defended.",
            "Rebates make the charge acceptable to the drivers who pay it.",
        ],
        "explanation": (
            "The passage says that whether a charge is fair depends on the "
            "whole package, of which the rebate is a part, so treating the "
            "rebate as irrelevant is the statement the author rejects. The "
            "other two are close to the author's own position: a rebate is "
            "the part of the package that answers the objection, and a "
            "scheme introduced with one survives where a scheme without one "
            "does not. "
        ),
        "trap": "The passage spends a paragraph saying the charge alone is unfair, which makes an answer dismissing the rebate feel like the author's view.",
    },
}
