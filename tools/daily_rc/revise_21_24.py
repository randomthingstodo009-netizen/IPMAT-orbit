# -*- coding: utf-8 -*-
"""Option-set revision for Daily RC passages rc21-rc24.

Same repair as revise_01_08.py, revise_09_16.py, revise_13_16.py and
revise_17_20.py: the key was authored as a full clause carrying the argument
and the distractors as fragments carrying one piece of it, so the key was
almost always the longest option. Only the option sets and explanations change
here. Passages, questions, question types, answer positions and the correct
answer's meaning are untouched.

Applied by tools/daily_rc/assemble.py, keyed by (passage id, question index).
"""

REVISIONS = {

# ---------------------------------------------------------------- rc21
('rc21', 0): dict(
    options=[
        "a failure of pipeline maintenance and of leakage control in the city",
        "a question of consumer pricing and of managing demand across the city",
        "an unavoidable consequence of the pace of urban growth in most cities",
        "a shared pool that others outside the city are also drawing on",
    ],
    answer=3,
    why=("The first paragraph establishes the shared aquifer and the last concludes that an "
         "institution confined to one side of an administrative line cannot solve a problem "
         "defined by that line. Leakage and tariffs appear as examples of measures that miss the "
         "decisive quantity, not as the diagnosis."),
),
('rc21', 1): dict(
    options=[
        "the city should not be trying to supply water to its residents at all",
        "each is sound in a ledger that omits the abstraction outside it",
        "they cost far more than a water department can afford to spend",
        "farmers hold legally prior rights over the shared aquifer",
    ],
    answer=1,
    why=("The passage says each decision is 'defensible in its own ledger' while none addresses the "
         "decisive quantity. The fault lies in the boundary of the accounting, not in the spending "
         "itself or in any conflict of legal priority between the users."),
),
('rc21', 2): dict(
    options=[
        "nothing at all is being taken out of the shared aquifer",
        "users cooperate voluntarily, because the resource is shared",
        "whoever can afford to dig deeper sets the rate, unrecorded",
        "the state quietly takes control of every well in the district",
    ],
    answer=2,
    why=("The sentence contrasts an absence of rules with a de facto allocation by capacity, and the "
         "invisibility of the result is the essential part: the users who can afford to dig deeper "
         "will do so, and no authority records the total."),
),
('rc21', 3): dict(
    options=[
        "The total abstraction is well managed, since each side meters its own wells.",
        "Metering by each district will make the underlying problem worse.",
        "The aquifer will be recharged automatically once both districts meter.",
        "Each side's figures look sustainable while the total keeps falling",
    ],
    answer=3,
    why=("The passage's diagnosis is that local ledgers can each be defensible while the quantity "
         "that governs the aquifer is unobserved. Measurement split by boundary does not address "
         "the problem, and the author does not claim metering makes it worse."),
),
('rc21', 4): dict(
    options=[
        "superstitious, treating a redrawn boundary as a kind of magic",
        "certain that boundary reform solves the problem completely",
        "measured: suggestive evidence, and a point about fit",
        "hostile to the districts and to the water authority alike",
    ],
    answer=2,
    why=("The author explicitly denies that boundaries are magic and reframes the encouraging cases "
         "as an observation about institutional fit. The evidence is offered as suggestive, so "
         "certainty overstates it and hostility misreads the tone."),
),

# ---------------------------------------------------------------- rc22
('rc22', 0): dict(
    options=[
        "unreliability needs a detectable seam, and the device is not the better one",
        "critics should stop discussing narrators and the devices that they use in fiction",
        "unreliable narrators are the highest form of fictional technique available",
        "narrators who lie outright are more effective than those who misremember",
    ],
    answer=0,
    why=("The second paragraph states the condition — the reader must be given enough to detect the "
         "unreliability — and the fourth criticises the assumption that the device is automatically "
         "sophisticated. The last option reverses the passage's stated preference for the "
         "misremembering narrator over the liar."),
),
('rc22', 1): dict(
    options=[
        "account contradicts itself at every point in the narrative",
        "story is told in the third person by an outside voice",
        "account contains deliberate lies that the reader can catch",
        "the seam is missing, so the reader is simply misled",
    ],
    answer=3,
    why=("The passage defines the difference as whether the reader has 'enough to detect the "
         "unreliability'. A narrator who leaves no seam is not unreliable but merely wrong: there "
         "is no invitation to interpret, only a misdirection of the reader's trust in the text."),
),
('rc22', 2): dict(
    options=[
        "a pattern of omission is stronger evidence than one contradiction",
        "narrators should be more explicit about the things that they omit",
        "editors should remove inconsistencies before a novel is published",
        "unreliable narrators are usually careless rather than deliberately artful",
    ],
    answer=0,
    why=("The following sentences describe a certain kind of thing that is never mentioned, with the "
         "silence doing the work a stated falsehood could not. That is a recurring habit rather "
         "than a single fault, and the passage treats it as craft, not carelessness."),
),
('rc22', 3): dict(
    options=[
        "The narrator is reliable because he reports the meetings accurately.",
        "This is an example of an authorial error of carelessness.",
        "The consistent omission is exactly the seam the passage describes.",
        "The omission is irrelevant unless it is confirmed elsewhere.",
    ],
    answer=2,
    why=("This maps onto the passage's account of unreliability carried by habit and silence rather "
         "than by stated falsehood. The repeated absence is the seam the reader is meant to notice, "
         "so accuracy about the meetings does not settle anything."),
),
('rc22', 4): dict(
    options=[
        "convinced that it is overvalued to the point of being worthless",
        "indifferent to the device and to the arguments made for it",
        "appreciative of the effect, sceptical of its reputation",
        "contemptuous of the novelists who rely on the device",
    ],
    answer=2,
    why=("The first paragraph calls the device's pleasure real and specific, while the fourth "
         "criticises only the inference from technique to achievement. That is admiration of the "
         "effect alongside resistance to the reputation, not indifference or contempt."),
),

# ---------------------------------------------------------------- rc23
('rc23', 0): dict(
    options=[
        "unpaid carers should be paid wages by the state for their work",
        "a convention with consequences, and a dispute about who pays",
        "the original accounts were designed to answer a wartime question",
        "national accounts are inaccurate and should be rebuilt from scratch",
    ],
    answer=1,
    why=("The last paragraph names the real nature of the dispute: the argument about the statistics "
         "is also an argument about who will pay, conducted in the language of methodology. The "
         "wartime origin is evidence for the first claim rather than the thesis, and the passage "
         "does not advocate wages for carers."),
),
('rc23', 1): dict(
    options=[
        "budgets matter more than the households whose care is moved",
        "unpaid care is displaced onto someone's time, not removed",
        "households would rather provide care themselves than buy it",
        "hospitals discharge patients earlier than they safely should",
    ],
    answer=1,
    why=("The preceding sentence states it: the care 'does not vanish, it moves to a kitchen and a "
         "bedroom'. The saving in the budget comes from that displacement onto time that was "
         "already committed, not from the care's disappearance."),
),
('rc23', 2): dict(
    options=[
        "Because the methods are sound, but counting creates a duty to fund.",
        "Because statisticians are not qualified to measure unpaid work reliably.",
        "Because unpaid work cannot in principle be counted at all by any method.",
        "Because other countries would object to adopting a new convention.",
    ],
    answer=0,
    why=("The paragraph says the proposals are 'worth taking seriously' and locates the resistance in "
         "the fiscal consequence of visibility: a government that counted unpaid care would be "
         "under pressure to fund some of it. The objection is about consequence, not capability."),
),
('rc23', 3): dict(
    options=[
        "the accounts become invalid until they are rebuilt on new categories",
        "nothing changes, since the work was already being done unpaid",
        "measured output falls, since the state now pays for the care",
        "measured output rises though the care itself is unchanged",
    ],
    answer=3,
    why=("The passage's opening point is that crossing the market boundary changes whether work "
         "appears in the accounts, not whether it happens. The activity has entered the counted "
         "sector, so output rises while the amount of care stays the same."),
),
('rc23', 4): dict(
    options=[
        "dismissive of the competence of the people who built them",
        "reverent, treating the original categories as beyond criticism",
        "accusatory, charging them with a deliberate exclusion of care",
        "explanatory: the categories outlived the question they fit",
    ],
    answer=3,
    why=("The second paragraph says the categories were designed to answer a wartime question and "
         "have outlived it by three quarters of a century. That is a claim about fit over time, not "
         "about motive, competence or reverence."),
),

# ---------------------------------------------------------------- rc24
('rc24', 0): dict(
    options=[
        "the claim that future people have no claims on us at all in principle",
        "total wellbeing compared across futures that contain different people",
        "the harm done to identifiable future individuals by each decision",
        "the narrowing of the range of options open to whoever comes later",
    ],
    answer=3,
    why=("The final paragraph states this and presents it as weaker than a harm claim but defensible "
         "without solving the problem of identity. Aggregation and identifiable harm are the two "
         "approaches the passage examines and finds problematic."),
),
('rc24', 1): dict(
    options=[
        "we cannot predict future technology or its effects on the climate",
        "future people cannot express preferences or press any claim",
        "environmental harm is difficult to measure in any reliable way",
        "a decision also decides who exists, so there is no baseline",
    ],
    answer=3,
    why=("The passage explains that under the alternative policy the same people would not exist, so "
         "a person-by-person comparison has no counterfactual in which they are better off. The "
         "difficulty is one of identity, not of prediction or measurement."),
),
('rc24', 2): dict(
    options=[
        "wellbeing cannot be compared across futures with different people",
        "future people matter less than present ones do in the arithmetic",
        "aggregation can prefer a vast population of barely adequate lives",
        "non-identity makes any aggregation of wellbeing impossible in practice",
    ],
    answer=2,
    why=("The passage spells this out: a future containing many people with lives barely worth "
         "living can score better than a smaller future of flourishing lives, if there are enough "
         "of the former. That is the aggregationist's uncomfortable corollary, not a refutation of "
         "aggregation."),
),
('rc24', 3): dict(
    options=[
        "specific future individuals will be harmed by the clearance.",
        "the forest has economic value that outweighs the clearance.",
        "it forecloses options, whoever the later people are",
        "future people do not exist yet and so cannot be wronged at all",
    ],
    answer=2,
    why=("The first option is the route the non-identity problem blocks. The passage's own substitute "
         "is a complaint about the narrowing of the range of lives later people can lead, made "
         "independently of any particular person who is narrowed."),
),
('rc24', 4): dict(
    options=[
        "even-handed, giving each its difficulty, then a modest alternative",
        "dismissive of both of the standard positions that it describes in turn",
        "partisan, favouring aggregation over the harm-based approach throughout",
        "unwilling to reach any conclusion about either of the positions",
    ],
    answer=0,
    why=("Each position is given its power and then its problem, and the author does conclude, with a "
         "deliberately modest claim about narrowing. That is even-handedness followed by a "
         "conclusion, not partisanship or refusal to decide."),
),

}
