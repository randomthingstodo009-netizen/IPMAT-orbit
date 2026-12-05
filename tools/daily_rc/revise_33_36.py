# -*- coding: utf-8 -*-
"""Option-set revision for Daily RC passages rc33-rc36.

Same repair as the earlier revise_* modules: the key was authored as a full
clause carrying the argument and the distractors as fragments, so the key was
almost always the longest option. Only the option sets and explanations change
here. Passages, questions, question types, answer positions and the correct
answer's meaning are untouched.

Applied by tools/daily_rc/assemble.py, keyed by (passage id, question index).
"""

REVISIONS = {

# ---------------------------------------------------------------- rc33
('rc33', 0): dict(
    options=[
        "the failure of foreign aid to reach the households that need it",
        "the irrationality of migrant workers as savers and investors",
        "the absence of usable financial instruments, leaving housing",
        "a cultural preference for property that migration reinforces",
    ],
    answer=2,
    why=("The third paragraph states that what 'looks like a cultural preference for property is often a "
         "preference for the only thing that cannot be taken away', and lists the instruments that "
         "are missing: documentation, recognised collateral, insurance. The pattern is a response to "
         "what is unavailable, not a disposition."),
),
('rc33', 1): dict(
    options=[
        "it cannot be sold and therefore locks the household's capital in place",
        "migrants rarely return to the village where the house was built",
        "it is usually built badly and needs constant and costly repair",
        "it employs builders during construction, then generates nothing",
    ],
    answer=3,
    why=("The passage says a house 'employs builders and then stops'. The objection is to the absence of "
         "any continuing return once construction ends, not to the quality of the building or to "
         "whether the family returns to live in it."),
),
('rc33', 2): dict(
    options=[
        "they are levied by governments rather than by the transfer firms",
        "they rise over time as the volume of remittances increases",
        "they are paid by the recipient rather than by the sender abroad",
        "they take a larger share from smaller sums and poorer senders",
    ],
    answer=3,
    why=("Regressivity is the property of taking a proportionally larger share from those with less. "
         "The passage treats the fee as a tax on a flow that poor households depend on, so the "
         "burden falls harder on the smaller remittances and the poorer senders."),
),
('rc33', 3): dict(
    options=[
        "remittances may move from staged house-building into investment",
        "no change, since households prefer houses to any other asset",
        "housing construction will increase, since land is now mortgageable",
        "remittances will fall as formal credit becomes available instead",
    ],
    answer=0,
    why=("The passage's claim is that behaviour follows the availability of instruments: 'A remittance "
         "that can become an investment will become one.' The second option is the cultural-preference "
         "reading the passage explicitly rejects."),
),
('rc33', 4): dict(
    options=[
        "a compact statement of the mechanism, on parallel structure",
        "an expression of uncertainty about what remittances will do",
        "a lament for the houses that will never become businesses",
        "a criticism of migrants for spending on walls instead of tools",
    ],
    answer=0,
    why=("The parallel 'can become ... will become' states a behavioural rule derived from the argument: "
         "outcomes follow instruments. It names no blame and expresses no doubt about the direction of "
         "the effect."),
),

# ---------------------------------------------------------------- rc34
('rc34', 0): dict(
    options=[
        "cannot be justified at all, since restoration destroys authenticity",
        "rests on a coherent theory of what makes an old building valuable",
        "works through norms that make each decision arguable in practice",
        "should prefer faithful replicas to the surviving original fabric",
    ],
    answer=2,
    why=("The third and fourth paragraphs state this: the norms are claims about process rather than "
         "substance, accepted by people who disagree about value, and they make a decision "
         "criticisable without anyone settling what the building is worth."),
),
('rc34', 1): dict(
    options=[
        "conservation practice is inconsistent and applies no rule at all",
        "architects and conservators disagree about the reading of history",
        "stone buildings are more authentic than timber-framed ones are",
        "two strong intuitions cannot both come from one single principle",
    ],
    answer=3,
    why=("The passage says 'The two intuitions are strong and they cannot both be derived from a single "
         "principle'. The point is about the limits of principle, not about materials, inconsistency "
         "or a dispute between professions."),
),
('rc34', 2): dict(
    options=[
        "keeps the intervention inspectable, so it can be judged",
        "makes the new work look older than it actually is on site",
        "satisfies the planning authorities that approve the works",
        "saves money on materials by using cheaper modern substitutes",
    ],
    answer=0,
    why=("Legibility is listed among the norms that let a proposal 'be criticised on grounds that "
         "everyone in the room accepts'. Its function is to keep the new work visible to judgement "
         "rather than to disguise it."),
),
('rc34', 3): dict(
    options=[
"It does not preserve the design of the original façade at all.",
        "It uses modern materials rather than the stone of the original.",
        "It is not reversible, and it disguises the new work as old.",
        "It costs far more than the building is worth in any case."
    ],
    answer=2,
    why=("The two applicable norms are reversibility and legibility, and the proposal fails both. Cost "
         "is not among the norms, and the passage does not object to modern materials as such."),
),
('rc34', 4): dict(
    options=[
        "hostile to conservators and to the norms they have developed",
        "uncertain and hedged throughout, offering no assessment at all",
        "dismissive of theory as a guide to practice in any field",
        "admiring of a practical achievement theory could not deliver",
    ],
    answer=3,
    why=("The norms are called 'a different and more achievable achievement', which is praise framed as a "
         "contrast with theory rather than a rejection of it. The passage does not attack "
         "conservators or hedge its assessment."),
),

# ---------------------------------------------------------------- rc35
('rc35', 0): dict(
    options=[
        "should be replaced by the traditional hedging that farmers already do",
        "answer a question about totals while farmers need the season's shape",
        "are considerably more useful to farmers than most of them realise",
        "are inaccurate in their own terms and should not be issued at all",
    ],
    answer=1,
    why=("The first and second paragraphs make the total-versus-distribution distinction the core of the "
         "argument, and the fourth concludes that investment in resolution is what matters. The "
         "passage calls the forecasts 'accurate in its own terms', so it does not call them "
         "inaccurate."),
),
('rc35', 1): dict(
    options=[
        "farmers cannot plan at all when the season's total rainfall is uncertain",
        "an aggregate figure hides the difference that decides the outcome",
        "floods damage a standing crop far more than a long drought would",
        "rainfall totals are too unreliably measured across the districts",
    ],
    answer=1,
    why=("The example's function is stated outright: 'The first floods and then fails; the second grows "
         "a crop.' The variable that matters is the distribution of the rain, not the reliability of "
         "the measurement or the comparative damage of floods."),
),
('rc35', 2): dict(
    options=[
        "probabilistic statements are in practice always wrong about a season",
        "meteorologists refuse to explain their models to the people using them",
        "the deficiency is resolution, not the confidence of the aggregate",
        "farmers do not understand probability and so cannot use a forecast",
    ],
    answer=2,
    why=("The passage says explicitly that 'the missing information is not about the confidence of the "
         "estimate but about its resolution'. The last option is the assumption the passage quietly "
         "corrects when it describes farmers hedging competently."),
),
('rc35', 3): dict(
    options=[
        "neither, since hedging is sufficient and no forecast adds to it",
        "both equally, since each improves the information available",
        "the dry-spell system, since resolution changes a decision",
        "the outlook, since it is easier to publish and to announce",
    ],
    answer=2,
    why=("The passage values information 'in proportion to the decisions it changes', and it says "
         "investment in resolution is 'less visible than the publication of an annual outlook and "
         "considerably more valuable'. Ease of publication is the reason the outlook is favoured, not "
         "the reason it is better."),
),
('rc35', 4): dict(
    options=[
        "a dry note on why valuable but unshowy investment is neglected",
        "an expression of hope that the neglect will be corrected in future",
        "an attack on meteorologists for preferring publicity to usefulness",
        "a call for the forecasting service to be privatised and sold",
    ],
    answer=0,
    why=("The clause follows the observation that resolution is 'harder to announce'. It diagnoses an "
         "incentive in public provision, in a dry register, without proposing privatisation or blaming "
         "scientists for the choice."),
),

# ---------------------------------------------------------------- rc36
('rc36', 0): dict(
    options=[
        "children prefer paper and resist the use of new devices in class",
        "non-fitting tools need exam changes no school can make alone",
        "teachers resist change and defend the methods they were trained in",
        "the technologies were badly designed for use in a classroom setting",
    ],
    answer=1,
    why=("The second and third paragraphs describe the mechanism as institutional fit: a tool that does "
         "not fit requires the lesson to change, then the examination, then a decision above the "
         "school. The passage explicitly says the absorption is 'not conservatism' and that 'Nothing "
         "has failed'."),
),
('rc36', 1): dict(
    options=[
        "a failure of the technology to deliver what it promised in class",
        "a lack of training for the teachers who are expected to use it",
        "the institution deciding the tool's purpose by fitting it in",
        "the superiority of paper as a medium for reading and annotation",
    ],
    answer=2,
    why=("The sentence follows 'The institution has decided what the tool is for'. The example is of "
         "absorption into existing practice, which the passage treats neither as failure nor as a "
         "matter of training."),
),
('rc36', 2): dict(
    options=[
        "the constraint on ambitious use sits above the level of a school",
        "technology cannot in fact change how teaching is done in classrooms",
        "schools lack the ambition to attempt anything beyond the syllabus",
        "public examinations should be abolished before any tool is adopted",
    ],
    answer=0,
    why=("The chain's purpose is to show why a required change is not locally available: each step is a "
         "level of decision and the last one is beyond the school. The passage is not arguing against "
         "technology, and it makes no claim about schools' ambition."),
),
('rc36', 3): dict(
    options=[
        "the tool transforms instruction and individualises the whole lesson",
        "the tool is immediately rejected by teachers as unworkable in class",
        "examinations change to match the tool's individualising capacity",
        "it is used in the whole-class structure, and its capacity idles",
    ],
    answer=3,
    why=("Individual pacing is exactly the case the passage identifies as requiring a change in the "
         "teacher's job and in assessment. Without those changes the tool is fitted to existing "
         "practice, which is what the tablet and computer examples show."),
),
('rc36', 4): dict(
    options=[
        "a sober note that the real signal is hard to see and rarely measured",
        "an attack on teachers for not changing what they do in lessons",
        "a rejection of evaluation as a way of knowing whether change happened",
        "a celebratory note about how much evidence is now being gathered",
    ],
    answer=0,
    why=("The sentence says the change is 'one nobody photographs and few evaluations measure', which is "
         "a statement about observability and measurement. It does not dismiss evaluation itself, and "
         "it blames nobody."),
),

}
