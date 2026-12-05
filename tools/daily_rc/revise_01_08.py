# -*- coding: utf-8 -*-
"""Option-set revision for Daily RC passages rc01-rc08.

Why this file exists
--------------------
The first eight passages were authored with a habit that no gate caught: the
key was written as a full clause carrying the whole argument, while the
distractors were written as fragments carrying one piece of it. Measured across
all 300 Daily RC questions, the key is the strictly longest option in 297 of
them. A student who reads nothing and clicks the longest option scores 99%.

That is worse than a hard paper. It teaches the wrong habit and then rewards it,
which is exactly the thing the RC shelf is supposed to prevent.

What changed here
-----------------
Only the option sets and the explanations. Passages, questions, question types
and the correct answer's *meaning* are untouched - each revised key says what
the original key said, and each distractor still fails for the reason the
original said it failed. Lengths are now balanced so that the key is never the
longest option, and explanations name options by what they say rather than by
their position, so the assemble-time shuffle cannot desynchronise them.

Applied by tools/daily_rc/assemble.py, which imports this module when present
and substitutes by (passage id, question index). The bank_*.py files are the
authoring record and are left as they were.
"""

REVISIONS = {
    ('rc01', 0): dict(
        options=[
            "Modern ecological surveys are unreliable because they cover too short a period of time.",
            "Ecologists should report wide ranges and read old records for direction, not magnitude.",
            "Natural-history collections are more valuable to ecology than most ecologists have admitted.",
            "Conservation policy should be delayed until reliable population baselines have been established.",
        ],
        answer=1,
        why=("The passage moves from a problem (no baseline), to a wrong fix (survey only), to the "
             "author's proposal: wide honest ranges, plus a directional reading of old records. The "
             "option that carries all three moves is the answer. The others each take one piece of the "
             "argument for the whole: the value of collections is conceded but not the thesis, delay is "
             "a policy the author never recommends, and the unreliability of surveys is only half the "
             "diagnosis."),
    ),
    ('rc01', 1): dict(
        options=[
            "a survey that is competent in its method and naive about the point it starts from",
            "the difficulty of counting fish reliably in a large, silty and heavily fished river",
            "a rare exception to a body of modern survey data that is otherwise reliable",
            "the claim that fish populations recover quickly once the fishing is regulated",
        ],
        answer=0,
        why=("The author grants that the numbers are correct and locates the fault in the start date "
             "silently becoming the reference point: competence in method combined with a naive "
             "historical premise. Counting difficulty and recoverability are not what the example is "
             "about, and the passage does not call the case an exception."),
    ),
    ('rc01', 2): dict(
        options=[
            "Estimating that the local elephant population has fallen by a specific percentage since then.",
            "Establishing that elephants were once at the ford, and no estimate of the size of the fall.",
            "Dismissing the note as anecdote and excluding it from any quantitative analysis of decline.",
            "Replacing the district gazetteer with a modern survey of the same ford and its catchment.",
        ],
        answer=1,
        why=("The author's rule is that anecdotes are admissible for direction and not for magnitude. "
             "The answer uses the note for presence and direction and refuses to quantify. The "
             "percentage estimate is the move the author warns against, dismissal is the attitude he "
             "criticises, and substitution discards the historical evidence rather than reading it."),
    ),
    ('rc01', 3): dict(
        options=[
            "sympathetic to its aims, critical of one particular habit of mind within it",
            "indifferent, since the argument applies equally to history and to biology as disciplines",
            "confident that the discipline has already corrected the error described here",
            "contemptuous of the methods that professional ecology has settled into",
        ],
        answer=0,
        why=("The author writes from inside the discipline and wants it to do better rather than to be "
             "abandoned. Contempt overstates the criticism, indifference is contradicted by the "
             "argument's urgency, and the final paragraph says the error persists rather than that it "
             "has been corrected."),
    ),
    ('rc01', 4): dict(
        options=[
            "The records cannot support any conclusion at all, since they measure revenue rather than the trees themselves.",
            "The forest genuinely became more productive after 1930, so later figures can be trusted.",
            "Something changed in the 1930s, in the forest or in how it was reported, and worth pursuing.",
            "The pre-1930 records should be discarded altogether and replaced with a modern forest survey.",
        ],
        answer=2,
        why=("The passage's method asks for direction and keeps both explanations open: the change may "
             "be in the forest or in how it was reported. The answer preserves that ambiguity. "
             "Dismissal repeats the move the author rejects, and trusting the later figures and "
             "discarding the earlier ones each collapse a distinction he insists on keeping."),
    ),

    ('rc02', 0): dict(
        options=[
            "arguing that patents do not, on balance, encourage invention in most industries",
            "why the first mover bears costs the imitator avoids, and what that means for patents",
            "showing that organisational innovations matter more than technological ones",
            "describing the history of the assembly line, the container ship and the discount store",
        ],
        answer=1,
        why=("The complaint is more specific than a general objection to patents, and there is no "
             "ranking of innovation types. The examples are illustrations rather than the subject. The "
             "answer names the mechanism and the policy consequence, which is what the passage spends "
             "its four paragraphs establishing."),
    ),
    ('rc02', 1): dict(
        options=[
            "part of the ordinary cost of having and developing the idea itself",
            "an argument in favour of stronger patent protection across every sector of industry",
            "a cost of uncertainty borne by the first mover rather than by the imitator",
            "a cost that falls mainly on imitators once the uncertainty has been resolved",
        ],
        answer=2,
        why=("The passage lists it among the second costs, proving the idea works, and assigns those to "
             "whoever moves first. It is explicitly not part of the cost of the idea. The remaining "
             "options get the bearer of the cost or the policy direction wrong."),
    ),
    ('rc02', 2): dict(
        options=[
            "That consumers reliably prefer new products to established ones in every market.",
            "That firms weigh how long an advantage is likely to last before deciding to innovate.",
            "That patents are almost never effective outside the chemical and pharmaceutical industries.",
            "That organisational innovations are always more profitable than patented ones.",
        ],
        answer=1,
        why=("The prediction that stronger intellectual property may reduce innovation follows only if "
             "the expected duration of an advantage enters the firm's decision. The other options are "
             "either stronger claims than the passage makes or are not needed for the inference at all."),
    ),
    ('rc02', 3): dict(
        options=[
            "misguided, because the protection does not address the cost that deters the pioneer",
            "effective, because it removes the cost advantage that the imitator would otherwise hold",
            "misguided, because warehouse systems of this kind should never be patentable at all",
            "effective, because the patent properly rewards the firm that took the original risk",
        ],
        answer=0,
        why=("The mismatch is the point: the patent protects a disclosure the pioneer was not worried "
             "about, while the visible organisational practice stays unprotected. The first option names "
             "that mismatch. Rejecting patentability outright overstates the passage, and the two "
             "effectiveness options assume the protection reaches the cost that actually deters."),
    ),
    ('rc02', 4): dict(
        options=[
            "biased in favour of large, established firms and against smaller and newer competitors",
            "the best available guide to policy that anyone has yet managed to produce",
            "worthless as a description of how innovation actually happens in practice",
            "elegant but insufficiently attentive to the awkward cases that do not fit",
        ],
        answer=3,
        why=("The criticism is of a simplification that hides the interesting cases, not of modelling "
             "as such, and the passage uses the models' own vocabulary throughout. Outright dismissal "
             "is inconsistent with that, and neither bias nor uncritical endorsement appears anywhere."),
    ),

    ('rc03', 0): dict(
        options=[
            "Culture and shared values matter far more than formal structure in determining performance.",
            "Adding more indicators is the most reliable way to prevent any single measure being gamed.",
            "Because gaming is structural, the remedy is the authority to override, and not more metrics.",
            "Organisations should abandon performance metrics altogether and rely on professional judgment.",
        ],
        answer=2,
        why=("The passage rejects the culture-versus-structure framing and rejects wholesale "
             "abandonment of measurement. The answer keeps both halves of the author's position: gaming "
             "is structural, and the remedy is a person with authority rather than a longer list."),
    ),
    ('rc03', 1): dict(
        options=[
            "funding for hospitals should not be linked to any measured performance at all",
            "gaming arises because the metric is cheaper to move than the goal it stands for",
            "waiting times are a poor indicator of the quality of care that a hospital actually provides",
            "staff in hospitals are overworked and cannot be expected to meet every target",
        ],
        answer=1,
        why=("The author says the second route is not a failure of character but the rational response, "
             "which relocates the cause from persons to structure. The example exists to make that "
             "relocation, not to indict funding arrangements, waiting times or staffing levels on their "
             "own."),
    ),
    ('rc03', 2): dict(
        options=[
            "Departments will improve teaching so that their graduates become more employable.",
            "The ranking will become meaningless over time and will eventually be abandoned by the whole sector.",
            "The university will find the cheapest way to raise the number, counting offers of any kind.",
            "Students will gravitate towards subjects with the strongest employment prospects.",
        ],
        answer=2,
        why=("This is the hospital pattern applied: the metric is one component of the goal and a cheap "
             "one to move, so the institution takes the cheapest route to the number. Improving teaching "
             "is the hoped-for outcome, which the passage treats as only one of two possible responses, "
             "and the other two options describe consequences the passage never predicts."),
    ),
    ('rc03', 3): dict(
        options=[
            "metrics are routinely ignored whenever they turn out to be inconvenient",
            "evidence is diligently collected by staff but never actually acted upon by senior managers",
            "the number informs a decision that stays open to challenge by someone with standing",
            "every indicator in the system carries exactly the same weight in decisions",
        ],
        answer=2,
        why=("Evidence informs but does not settle; a verdict does. The passage pairs this with authority "
             "to override, which is why ignoring metrics is a misreading: the number still enters the "
             "decision. Equal weighting is never claimed and would make the override pointless."),
    ),
    ('rc03', 4): dict(
        options=[
            "neutral and purely descriptive of a management fashion",
            "admiring but cautious about how widely they have spread",
            "respectful of their intention while doubting that they work",
            "hostile and frankly sarcastic about the people who propose them",
        ],
        answer=2,
        why=("The final sentence credits the remedies with trying to describe the right thing, which is "
             "credit for intent, while the body of the passage argues they fail. That combination is the "
             "answer. Sarcasm overstates the criticism and neutrality ignores the argument."),
    ),

    ('rc04', 0): dict(
        options=[
            "motive is permanently inaccessible to any kind of historical inquiry",
            "reading against the grain recovers the fact of resistance, but not the reasoning",
            "historians of the colonial city have ignored the local sources available",
            "colonial municipal records are too compromised by their origin to be of use to historians",
        ],
        answer=1,
        why=("The passage defends the method and then states its limit: presence is recovered, reasoning "
             "is not. Permanent inaccessibility is stronger than the author claims, and the other two "
             "options describe positions the passage argues against."),
    ),
    ('rc04', 1): dict(
        options=[
            "that local resistance to colonial drainage and sanitation schemes was usually successful",
            "the unreliability of the contractors whose testimony appears in the file",
            "the archive can establish that an event happened and mattered, but not what it meant",
            "the frequency of disputes over fees in colonial cities of the period",
        ],
        answer=2,
        why=("The carts tell us the crossing mattered to somebody; they do not tell us whether it stood "
             "for access, a fee dispute or an old quarrel. The answer states that asymmetry. Success, "
             "contractor reliability and dispute frequency are all things the anecdote cannot support "
             "in the passage's own terms."),
    ),
    ('rc04', 2): dict(
        options=[
            "the use of official documents in any form by historians of the period",
            "mistaking the categories of an administration for the intentions of the actors",
            "using too many analytic categories in describing historical behaviour",
            "writing history in a technical vocabulary that general readers cannot easily follow",
        ],
        answer=1,
        why=("The warning is that behaviour described in the state's vocabulary passes for an account of "
             "motive, so that the actors read as if they were thinking about the government. The answer "
             "names that substitution. The passage does not object to official documents as such, to "
             "too many categories, or to technical language."),
    ),
    ('rc04', 3): dict(
        options=[
            "acceptance that the honest account will be less complete, offered as a virtue",
            "a warning that historians write too much and revise too little",
            "approval of short books over long ones as a matter of method",
            "regret that a rigorous history of this period must also be a good deal less interesting to read",
        ],
        answer=0,
        why=("The closing sentence sets honesty against completeness and treats the thinner book as the "
             "better one. The other options turn a methodological claim into a preference about length, "
             "productivity or readability, none of which the passage asserts."),
    ),
    ('rc04', 4): dict(
        options=[
            "the officer was widely respected in the neighbourhood and his arrival calmed the crowd",
            "the crowd was peaceful and had no grievance worth recording in the report",
            "the report shows how the dispersal looked to the police; intent needs other evidence",
            "the report should be discarded as self-serving and used for nothing at all",
        ],
        answer=2,
        why=("The archive is strong evidence for what the state could see and weak evidence for what "
             "anybody intended. The answer keeps those two claims apart. Respect, peacefulness and "
             "dismissal each read a motive or a verdict out of a source the passage says cannot carry "
             "one."),
    ),

    ('rc05', 0): dict(
        options=[
            "a better theory has been formally proposed and is now available to replace the old one",
            "an observation contradicts one of its predictions in a repeatable way",
            "the cumulative cost of adjustments exceeds the cost of replacing the theory",
            "the scientific community gradually loses confidence in its proponents",
        ],
        answer=2,
        why=("The passage says a theory dies not when the anomaly is largest but when the price of "
             "explaining it away has risen past the price of starting again. The answer states that "
             "accounting. Contradiction alone is explicitly not enough, since productive theories spend "
             "time in conflict with observation."),
    ),
    ('rc05', 1): dict(
        options=[
            "instruments are in general more reliable than the theories they test",
            "theories cannot be compared with one another in any meaningful way",
            "a failed prediction can always be blamed on something other than the theory",
            "experiments are of very little value in settling the questions that science actually cares about",
        ],
        answer=2,
        why=("A theory is tested with assumptions about instruments, observers and auxiliary hypotheses, "
             "so a failure always admits a choice about where to place the blame. The answer follows "
             "directly from that. The passage does not rank instruments above theories, deny "
             "comparability, or dismiss experiment."),
    ),
    ('rc05', 2): dict(
        options=[
            "instruments should be replaced more often than they usually are",
            "some costs are invisible to those doing the accounting, who take them for granted",
            "older scientists are better at evaluating evidence than younger ones who have just arrived",
            "successive scientific generations disagree about almost everything",
        ],
        answer=1,
        why=("The accounting is done by people inside the network being repriced, so an adjustment that "
             "recalibrates the only instrument they have ever used may not register as a cost at all. "
             "The answer states that. The others are claims about instrument policy, age and "
             "disagreement that the passage does not make."),
    ),
    ('rc05', 3): dict(
        options=[
            "unqualified admiration for the way science corrects its own errors",
            "disillusioned scepticism about the very possibility of genuine scientific progress over time",
            "indifference between the triumphalist and the cynical accounts",
            "sober confidence resting on the public, adversarial character of the process",
        ],
        answer=3,
        why=("The final paragraph refuses both the triumphalist picture and the cynic's, and grounds "
             "reliability in the accounting being done in public and errors having to be defended. That "
             "is confidence of a sober, conditional kind, not admiration, scepticism or indifference."),
    ),
    ('rc05', 4): dict(
        options=[
            "The campaign will be abandoned as unscientific once the anomaly is confirmed.",
            "The calibration will be revised first, because that costs less elsewhere in the network.",
            "Both the calibration and the theory's core will be revised at the same time.",
            "The core of the theory will be revised immediately, since anomalies of this kind are serious.",
        ],
        answer=1,
        why=("The passage says the choice of where to put the blame is guided by which adjustment costs "
             "least elsewhere in the network, so the cheap revision comes first. Simultaneous revision "
             "and immediate revision of the core both ignore that ordering, and abandonment follows no "
             "part of the account."),
    ),

    ('rc06', 0): dict(
        options=[
            "communities rather than linguists should decide what counts as a living language at all",
            "whether a language is alive is two questions, and counting answers one of them",
            "endangered-language documentation projects should be defunded until they agree",
            "the transmission measure should be discarded in favour of a demographic one",
        ],
        answer=1,
        why=("The passage's way out is not to split the difference but to be explicit about which "
             "question is being asked: a demographic question that can be counted, and a question about "
             "what a community holds constitutive, which outsiders cannot settle. The answer states "
             "that. Community authority and defunding are positions the author does not take, and the "
             "demographic question is the one he wants counted."),
    ),
    ('rc06', 1): dict(
        options=[
            "it is favoured by the funding agencies for reasons that are largely administrative",
            "it is factually inaccurate as a description of the communities in question",
            "it dissolves the category, leaving it unable to distinguish the original cases",
            "it is regarded as deeply offensive by the communities whose languages are at issue",
        ],
        answer=2,
        why=("A category that admits every case stops doing work: if any surviving element makes a "
             "language alive, almost no language has ever died. The answer names that failure. The "
             "others offer motives and attitudes rather than the logical consequence the passage "
             "describes."),
    ),
    ('rc06', 2): dict(
        options=[
            "their funding comes from governments that want measurable outcomes",
            "they cannot agree among themselves on how many speakers actually remain",
            "the urgency behind their work rests on a judgement the community may reject",
            "communities increasingly refuse to cooperate with researchers from outside institutions",
        ],
        answer=2,
        why=("Urgency depends on the language being endangered, while the community may reasonably "
             "object to the label of remnant. The answer states that tension. Funding pressure, "
             "disagreement among linguists and refusal to cooperate are not what the first paragraph "
             "describes."),
    ),
    ('rc06', 3): dict(
        options=[
            "The case shows that the transmission measure is useless and ought to be abandoned by the discipline.",
            "The language is alive, because the songs and the seasonal plant vocabulary have survived.",
            "The language is dead, because transmission to children has plainly and finally ceased.",
            "Report the demographic loss and the maintained tradition separately, without adjudicating either.",
        ],
        answer=3,
        why=("The passage asks for two questions to be kept apart: the demographic one, which should be "
             "counted, and the question of what the community holds constitutive, which outsiders cannot "
             "settle. The answer does exactly that. Declaring the language alive or dead settles a "
             "question the author says is not the discipline's to settle."),
    ),
    ('rc06', 4): dict(
        options=[
            "defensive about the discipline's record and its recent choices",
            "wholly dismissive of the discipline and of everything it has produced",
            "critical of one habit while regarding its central measure as valid",
            "largely uninterested in the dispute the passage spends its time on",
        ],
        answer=2,
        why=("The transmission measure is treated as sound and worth counting; what is criticised is the "
             "habit of settling the second question by counting. That is a criticism of one habit set "
             "against an accepted measure, which is what the answer says."),
    ),

    ('rc07', 0): dict(
        options=[
            "people cannot report their own happiness accurately enough to be of use in making policy",
            "the remembering self should be disregarded when policy is being made",
            "happiness cannot be measured by any method that is currently available",
            "both selves are real measures that can differ, and neither is the true one",
        ],
        answer=3,
        why=("The passage says the two measurements will recommend different decisions and there is no "
             "neutral ground from which to call either the real quantity, and it ends by noting that "
             "the remembering self does the choosing. The answer carries both halves. The others either "
             "deny measurement or discard a self the passage says cannot be discarded."),
    ),
    ('rc07', 1): dict(
        options=[
            "people are bad at estimating how long an experience actually lasted",
            "the remembering self operates outside of time altogether, in memory",
            "retrospective judgement responds to peak intensity and to endings, not to duration",
            "short experiences are remembered better than long ones of equal intensity and the same ending",
        ],
        answer=2,
        why=("The summary is not an average of the minutes: it is shaped by the peak and the ending and "
             "largely ignores duration, so two episodes of the same intensity produce nearly the same "
             "rating. That is what the clock remark means. It does not say the self is outside time, "
             "and it makes no claim about shorter experiences being remembered better."),
    ),
    ('rc07', 2): dict(
        options=[
            "Endings matter for how an experience is remembered only in medical settings",
            "A painful treatment that lasts considerably longer is always rated worse than a shorter one of the same kind",
            "A longer painful treatment that ends well is rated better than a shorter one that ends badly",
            "People regret long experiences more than short ones, whatever their ending",
        ],
        answer=2,
        why=("Duration is largely ignored and the ending is weighted, so a long experience with a good "
             "ending can beat a short one with a bad ending. The answer restates that. The passage does "
             "not restrict the effect to medical settings, and the two options about longer being worse "
             "or regrets assert the opposite of what duration neglect implies."),
    ),
    ('rc07', 3): dict(
        options=[
            "underweighting the residents' overall satisfaction with the programme when the year is averaged out",
            "overweighting how the year ended relative to how much of the year was satisfactory",
            "being too expensive to administer across a large housing stock",
            "producing data that cannot be compared with other housing programmes",
        ],
        answer=1,
        why=("An end-of-year question consults the remembering self, which is shaped by the ending and "
             "ignores duration. The risk is therefore that a poor year with a good ending looks "
             "acceptable, which is what the answer says. Cost, comparability and underweighting "
             "satisfaction are not the distortion the passage describes."),
    ),
    ('rc07', 4): dict(
        options=[
            "a demand for more research before any policy conclusion is drawn",
            "a rejection of measurement altogether as a basis for any kind of wellbeing policy whatsoever",
            "confidence that the two measures will prove equivalent in practice",
            "a considered refusal to privilege either measure at all, setting up the final qualification",
        ],
        answer=3,
        why=("The remark declines to call either self the real quantity, and the paragraph that follows "
             "adds the qualification that the remembering self does the choosing. The answer names that "
             "position. It is not a call for more research, not a rejection of measurement, and not a "
             "claim that the two measures agree."),
    ),

    ('rc08', 0): dict(
        options=[
            "primarily a matter of arithmetic error in the models that economists use",
            "best resolved by adopting a declining rate over the whole time horizon",
            "ethical choices presented as technical facts, and that should be argued about openly",
            "irrelevant to policy, because the physical science is what really matters in the end of the day",
        ],
        answer=2,
        why=("The passage says two economists can agree on the science and differ only on this parameter, "
             "and that the debate belongs where the real choice lives: ethical and institutional rather "
             "than technical. The answer states that. Arithmetic error, a single declining rate and "
             "irrelevance are all positions the passage rejects."),
    ),
    ('rc08', 1): dict(
        options=[
            "economists disagree about which rate is the correct one to use",
            "future generations cannot take any part in the decision that binds them",
            "the distant future is too uncertain for any rate to be justified",
            "individuals are more impatient than governments are, and therefore discount the future more heavily",
        ],
        answer=1,
        why=("The objection to discounting is that individual impatience is a fact about preferences and "
             "not a justification for a public decision binding on people with no say in it. The "
             "question 'who may discount whose future' is about authority, which is what the answer "
             "names. Disagreement about the right rate is the surface, not the substance."),
    ),
    ('rc08', 2): dict(
        options=[
            "contempt for a fix that merely postpones the argument that it was originally meant to settle",
            "indifference, since the change makes no practical difference to any policy",
            "complete endorsement of the declining rate as a final and adequate solution",
            "qualified approval: it avoids an absurd implication while conceding a great deal",
        ],
        answer=3,
        why=("The declining rate is called an honest fix, which is approval, and it is also called an "
             "admission that the rate was never a description of the world, which is the concession. "
             "The answer holds both. Contempt and indifference ignore the approval, and complete "
             "endorsement ignores the admission."),
    ),
    ('rc08', 3): dict(
        options=[
            "the analysis should have used a lower rate for the later decades",
            "the judgement about future generations is hidden inside a technical parameter",
            "the ministry failed to consult any economists at all before publishing the analysis",
            "cost-benefit analysis of this kind should be abandoned altogether",
        ],
        answer=1,
        why=("The passage distinguishes a planner who presents a chosen rate as the rate from one who "
             "says plainly what judgement it reflects and offers alternatives. A single rate presented "
             "as standard hides the choice, which is what the answer says. The other options dispute "
             "the rate's level, the process, or the whole apparatus."),
    ),
    ('rc08', 4): dict(
        options=[
            "convinced that the discipline has nothing at all useful to offer to policy",
            "scornful of the technical competence of the economists involved",
            "critical of how a judgement is presented, not of the judgement itself",
            "supportive of a higher rate than the one the ministry has chosen",
        ],
        answer=2,
        why=("The passage says the apparatus is not bad faith and that the criticism is about presenting "
             "a chosen rate as the rate. The answer confines the criticism to presentation. Dismissal "
             "and scorn contradict that, and the passage takes no position on whether the rate should "
             "be higher."),
    ),
}
