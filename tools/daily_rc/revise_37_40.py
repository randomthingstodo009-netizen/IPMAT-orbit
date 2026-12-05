# -*- coding: utf-8 -*-
"""Option-set revision for Daily RC passages rc37-rc40.

Same repair as the earlier revise_* modules: the key was authored as a full
clause carrying the argument and the distractors as fragments, so the key was
almost always the longest option. Only the option sets and explanations change
here. Passages, questions, question types, answer positions and the correct
answer's meaning are untouched.

Applied by tools/daily_rc/assemble.py, keyed by (passage id, question index).
"""

REVISIONS = {

# ---------------------------------------------------------------- rc37
('rc37', 0): dict(
    options=[
        "interviews should not be used as a source of evidence in journalism",
        "multiple sourcing is a ritual that reporters perform without thinking",
        "an interview carries no test of its truth, so the sources must show",
        "journalists are usually dishonest about the sources they rely upon",
    ],
    answer=2,
    why=("The final paragraph sets out the discipline and its rationale: record what was expected as "
         "well as what was said, so that a reader can see the source structure. The passage says "
         "multiple sourcing is 'more than a ritual' when done properly, and dishonesty is explicitly "
         "not the charge."),
),
('rc37', 1): dict(
    options=[
        "they were standing in different places when the event happened",
        "one of them has a markedly better memory for detail than the other",
        "one is telling the truth and the other is deliberately lying",
        "one's memory defends his conduct, the other's view is thin",
    ],
    answer=3,
    why=("The paragraph assigns each a specific distortion: the participant reconstructs a defensible "
         "version of their own conduct without conscious intent, and the observer works from a "
         "narrow and partial vantage. The passage notes explicitly that neither is lying."),
),
('rc37', 2): dict(
    options=[
        "it was not recorded anywhere in the reporter's notebook at the time",
        "it was obtained quickly, before the reporter could check it",
        "the source who provided it turns out to be unreliable on other things",
        "the method guaranteed the answer it got, so it tests nothing",
    ],
    answer=3,
    why=("The point follows the description of a reporter choosing a source to confirm rather than to "
         "challenge the story. A test that could not have failed is not an independent check, "
         "whatever the reliability of the individual source."),
),
('rc37', 3): dict(
    options=[
        "disclose that the whole account rests on a single interested source",
        "publish it, because the witness was present and saw what happened",
        "obtain a second source who agrees with the first witness's account",
        "remove all of the quotations and report the dispute only in the abstract",
    ],
    answer=0,
    why=("The passage's proposed discipline is to make the source structure visible so that the account "
         "can be audited. The third option is exactly the empty ritual the passage criticises when the "
         "second source is chosen to confirm rather than to challenge."),
),
('rc37', 4): dict(
    options=[
        "detached to the point of having no view about the practice at all",
        "wholly approving of how interviews are conducted and edited",
        "critical of a method's claims, not of the people who use them",
        "accusatory, charging reporters with dishonesty in their sources",
    ],
    answer=2,
    why=("The failures are attributed to time pressure and to an unstated method, and the author offers "
         "a remedy. There is no charge of dishonesty anywhere, and the passage does not endorse "
         "current practice."),
),

# ---------------------------------------------------------------- rc38
('rc38', 0): dict(
    options=[
        "fuel savings with capacity costs, which must be counted apart",
        "solar generation with wind generation, and the two are not alike",
        "the demand for electricity with the supply that is available",
        "the engineers who design systems with the politicians who fund them",
    ],
    answer=0,
    why=("The second paragraph states it: solar has replaced fuel, which is a real saving, and it has not "
         "replaced capacity, which is a real cost, and a system that counts only one of these will "
         "misprice the other."),
),
('rc38', 1): dict(
    options=[
        "it was a cost deliberately accepted, to buy reliability",
        "it was paid for by consumers through their electricity bills",
        "it was expensive and, in the end, an entirely unnecessary one",
        "it was a form of waste that a better system would remove",
    ],
    answer=0,
    why=("The passage says explicitly that the idle capacity 'was not waste' and names the two risks it "
         "insured against, unpredictability of demand and failure of equipment. The last option is the "
         "reading the author sets out to correct."),
),
('rc38', 2): dict(
    options=[
        "small grids cannot use renewables at all without building storage",
        "weather forecasting becomes unnecessary once the grids are large enough",
        "interconnection works as insurance, tying line politics to plant cost",
        "large countries do not need storage or interconnection at all",
    ],
    answer=2,
    why=("The passage draws the connection to 'the political geography of a transmission line' directly. "
         "The last option overstates the claim: more tolerance from a wider area is not unlimited "
         "tolerance, and the passage warns against exactly that confidence."),
),
('rc38', 3): dict(
    options=[
        "the grid will be too large to manage with the reserves it has",
        "the fuel cost of running the system will be far too high",
        "solar panels themselves are unreliable in cold conditions",
        "capacity in a still, cold week has not been quantified",
    ],
    answer=3,
    why=("The passage's example is a system that 'fails in a still, cold week', and its complaint is "
         "that nobody in the argument has estimated the quantities. Fuel is the one cost solar does "
         "remove, so the second option misidentifies the risk."),
),
('rc38', 4): dict(
    options=[
        "advocates on both sides, who reason from preference not quantity",
        "renewable technology itself, which cannot provide firm capacity",
        "engineers, who have failed to measure what the argument needs",
        "the public, who demand cheap electricity without understanding it",
    ],
    answer=0,
    why=("The passage names 'both directions' and says the claims are 'descriptions of what the speaker "
         "would like the answer to be'. The engineering is what is missing from the argument, not what "
         "is at fault, and the passage says the quantities were never estimated by anyone."),
),

# ---------------------------------------------------------------- rc39
('rc39', 0): dict(
    options=[
        "informal institutions are superior to formal ones in most settings",
        "the two solve different problems, and adding courts weakens elders",
        "courts are too slow and too distant to be of practical use in villages",
        "reputation is irrelevant to modern economies and to their markets",
    ],
    answer=1,
    why=("The final paragraph makes the caution the thesis: a court gives a party an alternative to the "
         "elder, and the alternative weakens what made the elder's settlement stick. The third "
         "paragraph says explicitly that the formal institution 'is not superior', so the first option "
         "reverses the passage's point."),
),
('rc39', 1): dict(
    options=[
        "repeated dealings give each party a reason to keep standing",
        "the parties cannot afford to take the dispute to a formal court",
        "the elders have police powers that the parties fear in practice",
        "the parties are afraid of the legal consequences of refusing",
    ],
    answer=0,
    why=("The passage names the mechanisms: both parties expect the other to abide by the settlement, and "
         "neither wishes to be the person who lost before the elders. It is an account of reputation "
         "under repeated interaction, not of cost or coercion."),
),
('rc39', 2): dict(
    options=[
        "enforces agreements between strangers who expect never to meet",
        "reduces the cost of settling a dispute by shortening the process",
        "is faster than the informal mechanisms it replaces in a village",
        "produces better judgements than the elders because it is impartial",
    ],
    answer=0,
    why=("The third paragraph states this precisely, and links it to markets that extend beyond a "
         "village. The comparison is about the type of problem the institution solves, not about its "
         "quality, its speed or its impartiality."),
),
('rc39', 3): dict(
    options=[
        "informal mechanisms will strengthen because elders will compete",
        "disputes will be resolved faster and at a lower cost to both parties",
        "nothing will change, since the elders already settle the cases",
        "some parties will use the court instead, weakening the elders",
    ],
    answer=3,
    why=("The passage predicts that the alternative changes the calculation and that the subtraction is "
         "'invisible in any evaluation that counts courts and cases'. An evaluator counting court "
         "filings would see an improvement while the older mechanism thinned."),
),
('rc39', 4): dict(
    options=[
        "a critique of a practice that knows the objection and ignores it",
        "approval of the way reform is currently planned and evaluated",
        "uncertainty about whether the argument holds in most settings",
        "resignation, on the view that nothing can be done about any of it",
    ],
    answer=0,
    why=("The clause acknowledges that the caution is familiar and notes it is rarely acted upon, which "
         "is a criticism of practice rather than an abandonment of the argument. The passage goes on "
         "to say the subtraction is invisible in evaluations."),
),

# ---------------------------------------------------------------- rc40
('rc40', 0): dict(
    options=[
        "changed what a performance is for, making listening curatorial",
        "improved access to music at no cost to the listener's experience",
        "reduced the quality of musical performance by encouraging editing",
        "made the score irrelevant, since the recording is now the work",
    ],
    answer=0,
    why=("The third paragraph names the change in the listener's activity and criticises the inherited "
         "vocabulary of fidelity for not describing it. The passage says the change is 'not a decline' "
         "and acknowledges a specific loss, so it neither claims zero cost nor blames editing for "
         "lower quality."),
),
('rc40', 1): dict(
    options=[
        "is dishonest, because the listener is hearing an edited artefact",
        "need not be continuous, so it may never have been played as one",
        "is always better than a live performance of the same work",
        "requires more rehearsal than an unedited live performance does",
    ],
    answer=1,
    why=("The passage says 'a performance need not be continuous' and, with the assembled tempo, that "
         "'the interpretation exists only in the editing'. The claim is about what the recorded object "
         "is, not about its quality or the honesty of the musicians."),
),
('rc40', 2): dict(
    options=[
        "the listener compares versions rather than meeting a single work",
        "recordings require curation by producers before they are released",
        "listeners now control the recordings and can edit them themselves",
        "live concerts are less frequent than they were in the nineteenth century",
    ],
    answer=0,
    why=("The passage lists the three things a modern listener can do — expect to hear the work again, "
         "compare the interpretation with others, and know the recording — and concludes that they are "
         "'evaluating a version among versions'. The second option transfers the word to producers, "
         "which the passage does not do."),
),
('rc40', 3): dict(
    options=[
"curatorial: higher standards of execution and a rarer first encounter.",
        "exactly what a nineteenth-century student would have done to learn a work",
        "harmful, because it prevents the student from developing any originality",
        "evidence that recordings have replaced teachers in musical education"
    ],
    answer=0,
    why=("The passage states both halves: the standards of execution available to a student listening to "
         "recordings are far above what a previous century's student could obtain, and the "
         "unrepeatable first encounter is now rare."),
),
('rc40', 4): dict(
    options=[
        "thinks the loss is trivial and should be dismissed as sentiment",
        "regrets the arrival of recording and would undo it if he could",
        "registers a real but modest loss without calling it a decline",
        "believes that there is no loss at all and nothing has changed",
    ],
    answer=2,
    why=("The qualifier hedges the size of the loss while the following clause names it precisely: "
         "hearing something for the first time with no memory of another version. That is neither "
         "dismissal nor regret, and the passage has already denied that the change is a decline."),
),

}
