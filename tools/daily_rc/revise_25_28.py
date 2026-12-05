# -*- coding: utf-8 -*-
"""Option-set revision for Daily RC passages rc25-rc28.

Same repair as the earlier revise_* modules: the key was authored as a full
clause carrying the argument and the distractors as fragments, so the key was
almost always the longest option. Only the option sets and explanations change
here. Passages, questions, question types, answer positions and the correct
answer's meaning are untouched.

Applied by tools/daily_rc/assemble.py, keyed by (passage id, question index).
"""

REVISIONS = {

# ---------------------------------------------------------------- rc25
('rc25', 0): dict(
    options=[
        "harsher penalties for the scientists who are caught misreporting",
        "abandoning the credit system and paying researchers by the hour",
        "changing the rate of return on early publication, not the people",
        "publishing results more quickly so that priority is settled sooner",
    ],
    answer=2,
    why=("The third paragraph says the mechanism is 'not a disposition but a rate of return', and the "
         "fourth describes pre-registration as an accounting rather than a moral reform. Training "
         "and penalties are what the passage says do not touch the mechanism."),
),
('rc25', 1): dict(
    options=[
        "both offences are equally serious and deserve equal penalties in every case",
        "a range of wrongdoing points to an incentive, not to personal character",
        "fabrication of a figure is in fact extremely rare across the whole field",
        "premature publication is not really a problem for the field as a whole",
    ],
    answer=1,
    why=("The observation serves the argument that a theory of individual misconduct cannot explain a "
         "pattern spanning very different behaviours responding to the same pressure. The point is "
         "explanatory, not a judgement that the two offences carry equal gravity."),
),
('rc25', 2): dict(
    options=[
        "it removes disputes about authorship from the process entirely",
        "it slows publication down, so nobody can be first any longer",
        "it credits a question asked before the answer is known",
        "it prevents negative results from being published at all",
    ],
    answer=2,
    why=("The passage says credit is given 'partly for the quality of the question asked before the "
         "answer was known'. The dilution comes from adding a second, differently timed object of "
         "credit, which is why being first no longer captures the whole reward."),
),
('rc25', 3): dict(
    options=[
        "credit and funding go to design and pre-registration, judged early",
        "extend peer review by two weeks so that errors are caught before print",
        "publish a public list of retracted papers so that reputations suffer",
        "require every author to sign a declaration that their work is honest",
    ],
    answer=0,
    why=("This changes the rate of return in the way pre-registration does. The other three are the "
         "individual-targeted or procedural reforms the passage examines and finds insufficient, "
         "because none of them alters what early and thin publication pays."),
),
('rc25', 4): dict(
    options=[
        "indifference to integrity and to the ethics of research practice",
        "approval of a change that works by incentive, not exhortation",
        "regret that morality cannot be taught to working scientists",
        "cynicism about ethics and about those who teach it to students",
    ],
    answer=1,
    why=("The sentence is the passage's approving conclusion: pre-registration is 'the only kind that "
         "has moved the numbers'. The contrast drawn is about mechanism, not about whether ethics "
         "matters to the people doing the work."),
),

# ---------------------------------------------------------------- rc26
('rc26', 0): dict(
    options=[
        "should abandon average-cost appraisal in favour of marginal-cost pricing",
        "favours visible capital over the operating costs that sustain it",
        "is well served by universal service funds and needs no other change",
        "should stop connecting sparse areas that cannot pay for themselves",
    ],
    answer=1,
    why=("The fourth paragraph names the bias towards the visible and the fifth states the remedy: "
         "budget the operating side alongside the capital side. The author supports both the fund "
         "and the connection of sparse areas, so neither is the thesis."),
),
('rc26', 1): dict(
    options=[
        "sparse-area customers end up paying considerably more than they should",
        "the network grows faster because the price is set at a single average",
        "every customer pays exactly what their own connection cost to build",
        "dense-area users subsidise exactly the connections still outstanding",
    ],
    answer=3,
    why=("The passage says dense customers overpay and sparse customers underpay, and that the "
         "difference 'subsidises exactly the connection that is least likely to be built'. The "
         "first option reverses the direction of the subsidy."),
),
('rc26', 2): dict(
    options=[
        "corruption in the procurement of rural network equipment",
        "the impossibility of serving rural areas at any sustainable cost",
        "a fund that paid for capital and not for maintenance",
        "poor construction quality and the absence of any inspection",
    ],
    answer=2,
    why=("The passage gives the cause explicitly: the fund pays for capital but rarely for "
         "maintenance, technician salaries or bill collection. The fault is in which side of the "
         "ledger the money went to, not in the workmanship of the connection."),
),
('rc26', 3): dict(
    options=[
        "the number of patients who attended on the day the clinics opened",
        "how many are staffed and working five years later, and at what cost",
        "the average distance between one clinic and the next across the state",
        "the construction cost per clinic, compared with that in other states",
    ],
    answer=1,
    why=("The passage's test of a network is 'the fraction of its length that is working in the tenth "
         "year'. The last option is a capital figure of exactly the kind the passage says is "
         "over-measured while upkeep goes uncounted."),
),
('rc26', 4): dict(
    options=[
        "a neutral technical term drawn from the economics of budgeting",
        "an insult to politicians, who are blamed for the whole bias",
        "a wry statement of the political economy behind the bias",
        "a proposal to reduce the budgets available for maintenance",
    ],
    answer=2,
    why=("The phrase explains the bias in terms of what is visible and can be announced, which is a "
         "claim about incentives rather than about the character of politicians. The tone is wry "
         "rather than accusatory."),
),

# ---------------------------------------------------------------- rc27
('rc27', 0): dict(
    options=[
        "line-ups should be abolished in favour of other forms of evidence",
        "confidence is constructed, and cost explains the slow adoption",
        "eyewitnesses are usually dishonest about what they claim to recall",
        "juries cannot evaluate testimony and should not be asked to try",
    ],
    answer=1,
    why=("The second paragraph establishes what confidence is; the fourth explains why the remedies "
         "took so long, locating the obstacle in who bears the cost rather than in scientific doubt. "
         "The passage recommends specific procedural changes, so abolition goes further than the "
         "text, and it nowhere alleges dishonesty."),
),
('rc27', 1): dict(
    options=[
        "memory decays at a uniform rate as time passes after the event",
        "witnesses lie about what they saw when they are put under pressure",
        "later information raises certainty without raising accuracy",
        "identification procedures should be repeated so confidence is tested",
    ],
    answer=2,
    why=("The paragraph ends with the exact formulation: 'The memory does not improve. The witness's "
         "opinion of their memory does.' The last option is the opposite of the passage's "
         "recommendation, which is to record confidence before any feedback reaches the witness."),
),
('rc27', 2): dict(
    options=[
        "it prevents witnesses from conferring with one another during the procedure",
        "it reduces the number of suspects that have to be considered by the witness",
        "it is faster, so a witness sees fewer faces before memory fades further",
        "a witness shown a row picks the closest face even when it is not there",
    ],
    answer=3,
    why=("The passage says sequential presentation prevents a witness from 'simply pick[ing] the "
         "closest match to a face that is not there'. The other options are not offered as the "
         "rationale for the procedure."),
),
('rc27', 3): dict(
    options=[
        "later confidence will overstate the identification's reliability",
        "the witness's memory of the face becomes more accurate as a result",
        "the identification becomes inadmissible as evidence in the trial",
        "nothing changes, since the identification had already been made",
    ],
    answer=0,
    why=("This is exactly the feedback the passage describes as raising confidence without changing "
         "what the witness actually saw, and it is why the confidence statement must be recorded "
         "before any feedback can reach them."),
),
('rc27', 4): dict(
    options=[
        "a criticism of prosecutors for using confident witnesses in court",
        "despair about whether research can settle anything of importance",
        "a distinction between a finding and a dispute about who pays",
        "the view that the scientific evidence on identification is uncertain",
    ],
    answer=2,
    why=("The sentence follows 'the evidence was not really in dispute', so it locates the obstacle "
         "outside science: the disagreement is about who bears the cost of acting on the finding. "
         "It is a claim about the nature of the obstacle."),
),

# ---------------------------------------------------------------- rc28
('rc28', 0): dict(
    options=[
        "that randomised trials are too expensive to run at any useful scale at all",
        "that the method is too narrow to be worth using in development at all",
        "not the method but the inference drawn from a result with no mechanism",
        "that policymakers pay no attention to the results of the trials",
    ],
    answer=2,
    why=("The passage explicitly defends the method against the narrowness charge, saying 'the "
         "criticism is often unfair', and states that the difficulty 'is not a flaw in "
         "randomisation; it is a flaw in how results are read'. The limitation is in the inference, "
         "which bounds how far a result can travel."),
),
('rc28', 1): dict(
    options=[
        "development programmes of this kind cannot be evaluated at all",
        "payments to mothers never work outside a small district",
        "one trial cannot say which feature of the setting did the work",
        "the original study was badly designed and should be disregarded",
    ],
    answer=2,
    why=("The passage says 'The trial delivers a number. It does not deliver a theory of why the "
         "number appeared.' The difficulty is identifying the active ingredient among the listed "
         "candidates, not the quality of the original study."),
),
('rc28', 2): dict(
    options=[
        "they would let the finding discriminate between rival explanations",
        "they would avoid randomisation and so be cheaper and quicker to run",
        "they would include far more villages and so be better funded",
        "they would remove the need for a theory of why the programme worked",
    ],
    answer=0,
    why=("The passage proposes exactly this variation in order to 'distinguish between competing "
         "explanations', which is what gives a result a mechanism and makes it transferable. The "
         "design still relies on randomisation; it varies what is randomised."),
),
('rc28', 3): dict(
    options=[
        "whether the programme is popular with the voters in that state",
        "whether the original estimate was statistically significant or not",
        "which feature of the original state produced the effect",
        "how much the national replication is expected to cost",
    ],
    answer=2,
    why=("The passage's concern is that a result without a mechanism is 'a fact about one place', so "
         "transferability depends on identifying what did the work and whether other states share "
         "it. Significance was the trial's own business."),
),
('rc28', 4): dict(
    options=[
        "wholly celebratory, treating the method as entirely beyond criticism",
        "bitter about policymakers and their indifference to the evidence",
        "double-edged: smaller than policymakers want, larger than admitted",
        "dismissive of what evaluation can tell anyone about anything",
    ],
    answer=2,
    why=("The sentence weighs both sides in a single clause: smaller than policymakers want and "
         "larger than they usually acknowledge. It corrects both the inflated expectation and the "
         "undervaluation without attacking either group."),
),

}
