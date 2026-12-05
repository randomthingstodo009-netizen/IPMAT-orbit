# -*- coding: utf-8 -*-
"""Option-set revision for Daily RC passages rc53-rc60.

The passages in this range were the last to be assembled and were never
written to the same option patterns as the repaired ranges. They carried the
mirror image of the tell that the length gate was built to stop: the key was
authored as a bare clause and the distractors as sentences carrying a
qualifier, a hedge or an example, so the key was the shortest option in
almost every question. A candidate who read nothing and clicked the unique
shortest option therefore beat guessing by a wide margin.

Every option set below is rewritten so that all four options are complete,
plain-English sentences of comparable length, and so that the key is neither
the longest nor the purely shortest option. The correct answer's meaning is
unchanged in every case; only the wording of the distractors, and where
necessary the key, is rewritten. Question stems, question types, answer
positions and the passages themselves are untouched.

Applied by tools/daily_rc/assemble.py, keyed by (passage id, question index).
"""

REVISIONS = {

# ---------------------------------------------------------------- rc53
('rc53', 0): dict(
    options=[
        "placebo-controlled trials are unethical and ought to be abandoned",
        "sponsors should be required to fund the public health systems around them",
        "the framework is silent about what participants are owed afterwards",
        "participants who bear a burden in a trial should be paid for it"
    ],
    answer=2,
    why=(
        "The passage says the framework rests on consent and scientific value and that 'neither is a"
        "payment', so what is owed afterwards is 'one that the framework does not really address'. It"
        "never calls placebo trials unethical and never proposes that sponsors fund health systems."
    ),
),
('rc53', 1): dict(
    options=[
        "a duty given to a body with no budget becomes nobody's duty in practice",
        "institutions are indifferent to what happens to trial participants afterwards",
        "the law forbids any payment to participants once the trial has ended",
        "researchers refuse to pay for anything that happens after the trial"
    ],
    answer=0,
    why=(
        "The sentence immediately before the quoted one makes the point: allocating the obligation to"
        "nobody in particular means 'a duty that belongs to an institution with no budget for it is a"
        "duty that will not be discharged'. The mechanism is the absence of resources, not ill will."
    ),
),
('rc53', 2): dict(
    options=[
        "it transfers the duty to governments and to their own budgets",
        "it turns a bare acknowledgement into a commitment with money attached",
        "it is cheaper than promises that the sponsor may not be able to keep",
        "it avoids the difficult problem of obtaining consent from participants"
    ],
    answer=1,
    why=(
        "The passage's contrast is between a promise and a fund: the fund 'has the merit of pricing"
        "the obligation rather than merely acknowledging it'. Pricing means attaching an amount of"
        "money to it, which is what turns an acknowledgement into a commitment."
    ),
),
('rc53', 3): dict(
    options=[
        "the promise may become an acknowledgement with no resources behind it",
        "participants did not properly consent to the arrangement in the first place",
        "the trial should never have used a placebo control group at all",
        "the promise made to them is too generous ever to be kept in practice"
    ],
    answer=0,
    why=(
        "The passage's first proposal is honest but depends on 'the sponsor's willingness to make a"
        "promise it may not be able to keep, since the sponsor does not control a public health"
        "system'. 'Where possible' is exactly such a promise, so the weakness is that it may never be"
        "funded."
    ),
),
('rc53', 4): dict(
    options=[
        "the narrow legal technicalities of how these duties are set down",
        "how a substantive ethical choice gets settled with no argument",
        "the cost of running large clinical trials in practice",
        "the conduct of sponsors towards the people in the trial"
    ],
    answer=1,
    why=(
        "The final sentence says the choice between a fairness and a contract basis 'is not"
        "technical, and the fact that it is usually made by default rather than by argument is the"
        "most interesting thing about it'. What interests the author is a substantive choice made"
        "without argument."
    ),
),

# ---------------------------------------------------------------- rc54
('rc54', 0): dict(
    options=[
        "continuous in-place revision makes the web a poor archive",
        "web archives are essentially useless for any serious history",
        "newspapers should not correct their errors at all",
        "the internet preserves far too little material to be a record"
    ],
    answer=0,
    why=(
        "The passage's distinction is between an archive that keeps material in a fixed form and a"
        "web that revises in place, so 'the earlier version is gone'. It says preservation is 'more"
        "than nothing', which rules out the useless option, and it defends silent correction as"
        "producing a better article."
    ),
),
('rc54', 1): dict(
    options=[
        "the current text improves while the evidence of what was published is lost",
        "editors are careless about keeping any record of what has changed",
        "the correction may itself be wrong and make the article worse",
        "readers prefer the version they first read and distrust the correction they notice"
    ],
    answer=0,
    why=(
        "The sentence contrasts the two halves explicitly: the correction is invisible to anyone who"
        "read the earlier version, and the earlier version is gone. The article is better and the"
        "record is worse, so the mechanism is the improvement alongside the loss of evidence."
    ),
),
('rc54', 2): dict(
    options=[
        "critics do not use the internet to publish their objections",
        "what survives is the most recent version, which its authors preferred",
        "archives are selective, and they keep only what is convenient",
        "writers are self-serving and prefer the account that flatters them best"
    ],
    answer=1,
    why=(
        "The passage says the record is biased 'towards the most recent account of what happened,"
        "which is also the account least likely to be critical of the people who wrote it'. The bias"
        "comes from which version survives, not from the character of writers in general."
    ),
),
('rc54', 3): dict(
    options=[
        "the inquiry can rely on the ministry's current page as the record",
        "the inquiry cannot say what the guidance said then, unless a copy survives",
        "the inquiry will have better guidance to read than the earlier version gave",
        "no consequence follows, since the changes are all improvements"
    ],
    answer=1,
    why=(
        "The passage's own example is a government updating a guidance page, which 'destroyed the"
        "evidence of what it said when a decision was taken'. Applied to an inquiry, the difficulty"
        "is establishing the earlier text unless someone archived it."
    ),
),
('rc54', 4): dict(
    options=[
        "a legal argument about the ownership of the public record",
        "an accidental transfer of the record to whoever kept copies",
        "support for private archives rather than public ones in principle",
        "criticism of the technology companies that run the web"
    ],
    answer=1,
    why=(
        "The passage has just described preservation as expensive and selective, favouring the"
        "prominent and the legally required, and concluded that historical study shifts towards"
        "institutions that kept their own copies. 'Privatised by accident' names that unplanned"
        "transfer."
    ),
),

# ---------------------------------------------------------------- rc55
('rc55', 0): dict(
    options=[
        "climate models are too unreliable to support any public argument",
        "tuning a model to fit observations invalidates its predictions",
        "models should be judged by what they are accurate for, not by whether they are right",
        "models should not be used for forecasting at all, and should be confined to understanding"
    ],
    answer=2,
    why=(
        "The passage's own question is 'not whether it is accurate but what it is accurate for', and"
        "it distinguishes forecast models from understanding models without ranking them. It defends"
        "tuning as legitimate and says the public argument misuses the limits rather than that the"
        "models fail."
    ),
),
('rc55', 1): dict(
    options=[
        "mechanisms are unknowable in any scientific sense",
        "models are deliberately obscure about their own internal structure",
        "forecasting is easier than understanding, so accuracy comes cheaply to a model",
        "accuracy does not show that the structure matches the processes at work"
    ],
    answer=3,
    why=(
        "The passage separates being 'judged by how well its predictions hold' from being judged by"
        "'whether its structure represents the mechanisms that are actually doing the work'. A good"
        "forecaster may be good for reasons unrelated to the mechanism, so fit is not evidence of"
        "structure."
    ),
),
('rc55', 2): dict(
    options=[
        "tuning a parameter to fit data is a dishonest practice",
        "the parameters of a climate model are essentially arbitrary",
        "the data that set a parameter cannot also be used to test it",
        "the observations used to tune a model are themselves unreliable"
    ],
    answer=2,
    why=(
        "The passage gives the reason in one clause: the change encodes an assumption that cannot be"
        "tested 'because the data that would test it were used to set it'. That is a point about the"
        "reuse of evidence, not about dishonesty, arbitrariness or data quality."
    ),
),
('rc55', 3): dict(
    options=[
        "what the model would predict if its central assumption were false",
        "whether the model has been through peer review by other scientists",
        "how the parameters of the model were tuned to observations",
        "how many grid cells the model uses and how small they are"
    ],
    answer=0,
    why=(
        "The passage rewrites the journalist's question as 'what would this model get wrong if its"
        "central structural assumption were false, and how would we know', and says that question can"
        "be answered by people who know the internals. Peer review and grid size are not what it asks"
        "for."
    ),
),
('rc55', 4): dict(
    options=[
        "a technical aside about how model parameters are tuned and evaluated",
        "a defence of climate models against their many vocal critics",
        "a criticism of how the limits of a model are handled in debate",
        "an accusation that modellers conceal their own assumptions"
    ],
    answer=2,
    why=(
        "The phrase says the known limitations are treated 'as though it were a confession', which is"
        "the passage's complaint about the form the public argument takes. It is a criticism of how"
        "limits are used in debate, not of the modellers and not a defence of them."
    ),
),

# ---------------------------------------------------------------- rc56
('rc56', 0): dict(
    options=[
        "each statistic answers a different question, so a claim must say which",
        "mobility matters far more than any single measure of inequality",
        "the top-one-per-cent share has become the most informative measure available",
        "inequality is too complex a thing to be measured at all"
    ],
    answer=0,
    why=(
        "The opening sentence says each statistic 'answers a different question while being reported"
        "as though it answered the same one', and the closing calls for a discipline in reporting."
        "The passage rejects the idea that measurement is impossible and does not rank the"
        "statistics."
    ),
),
('rc56', 1): dict(
    options=[
        "the public does not understand what these measures mean",
        "inequality fell in both countries over the same period",
        "official statistics can be manipulated by the government of the day for its own ends",
        "each may have moved a different statistic, and each measures a different part"
    ],
    answer=3,
    why=(
        "The passage lists the instruments: a transfer moves the decile ratio and not the top share,"
        "a tax on high incomes does the reverse, and a change in middle wages moves the Gini. Both"
        "claims can be true 'of the statistic they chose', so the point is about which statistic"
        "moved."
    ),
),
('rc56', 2): dict(
    options=[
        "what matters is lifetime resources and the mobility between positions",
        "different countries use different currencies, price indices and household surveys",
        "annual data are inaccurate in most developing countries",
        "inequality changes too fast for a single year to represent it"
    ],
    answer=0,
    why=(
        "The passage contrasts income in a year with 'resources available over a lifetime' and with"
        "mobility, and says a country with high annual inequality and high mobility is a different"
        "place from one with none. The problem is that the annual figure measures the wrong object."
    ),
),
('rc56', 3): dict(
    options=[
        "the source of the data and the agency that published it",
        "the size of the increase and whether it is statistically significant",
        "the government in office at the time the figures were released",
        "which statistic was used and what that statistic cannot see"
    ],
    answer=3,
    why=(
        "The passage's rule is that 'a claim about inequality should say which statistic produced it"
        "and what that statistic is blind to'. The headline gives 'a number without either', which is"
        "what the essential missing information must supply."
    ),
),
('rc56', 4): dict(
    options=[
        "a precise charge that an unqualified number outruns the measurement",
        "a technical quibble about how the underlying statistics were calculated",
        "an accusation that the headline writer was dishonest",
        "a defence of headlines as a necessary simplification"
    ],
    answer=0,
    why=(
        "The preceding sentence says a number without its limits is 'not a simplification' but 'a"
        "different claim'. The final sentence sharpens that into a charge: the number asserts more"
        "than the measurement supports. It is not a quibble about calculation and not an accusation"
        "of lying."
    ),
),

# ---------------------------------------------------------------- rc57
('rc57', 0): dict(
    options=[
        "juxtaposition of objects from different cultures produces no real insight",
        "the educational and property arguments are the same argument",
        "national collections are superior in every respect",
        "universal museums should return the objects they hold to their origins"
    ],
    answer=1,
    why=(
        "The passage says the educational argument and the property argument 'turn out to be the same"
        "argument, which is why the debate is so often immovable', and closes by recommending a"
        "narrower, specific case. It does not deny that juxtaposition can produce insight."
    ),
),
('rc57', 1): dict(
    options=[
        "one of the two claims is simply false as a matter of fact",
        "one is about acquisition, the other about a good produced by scale",
        "they are being made about two entirely different museums",
        "they come from different academic disciplines and so cannot meet each other"
    ],
    answer=1,
    why=(
        "The two claims are that collections were assembled under unequal conditions and that scale"
        "produces a specific good. Each is true on its own ground and neither answers the other,"
        "which is what 'do not engage each other' means."
    ),
),
('rc57', 2): dict(
    options=[
        "borrowing institutions cannot educate a public as thoroughly as owning ones can",
        "education requires ownership, and so a museum must own the objects it displays",
        "the good claimed for it is permanence, and only ownership confers that",
        "property in cultural objects ought to be abolished"
    ],
    answer=2,
    why=(
        "The passage identifies what a borrowing institution lacks: 'permanence and the ability to"
        "plan a display decades ahead, which is a genuine advantage and is also a description of the"
        "advantage that ownership confers'. That identity is what makes the two arguments one"
        "argument."
    ),
),
('rc57', 3): dict(
    options=[
        "an admission that should end the debate about restitution",
        "the same as claiming to be a universal institution in practice",
        "a defensible and specific case of the kind the passage recommends",
        "an inadequate response, since it does not return the objects themselves"
    ],
    answer=2,
    why=(
        "The passage describes exactly this position as 'a defensible case' that is 'smaller than the"
        "claim to be a universal institution, and it is one that a critic can engage with'. The"
        "statement is therefore the narrower case the author recommends."
    ),
),
('rc57', 4): dict(
    options=[
        "critical of the grand case but open to a narrower, honest one",
        "hostile to universal museums and to what they stand for",
        "wholly approving of the universal museum and its stated purpose",
        "indifferent to the question, since the museum is a minor institution"
    ],
    answer=0,
    why=(
        "The passage attacks the grand defence as 'usually made badly' and as an argument for a kind"
        "of institution rather than for the ones that exist, yet it calls the narrower case"
        "defensible. That is criticism of the justification combined with room for a smaller claim."
    ),
),

# ---------------------------------------------------------------- rc58
('rc58', 0): dict(
    options=[
        "a change in what workers themselves prefer to do with the time they have",
        "falling wages and the resulting pressure on household budgets",
        "the menu of contracts available, which rarely offers the trade required",
        "the rising cost of the technology that substitutes for labour"
    ],
    answer=2,
    why=(
        "The passage says preference 'has to be expressed through an institution', that the"
        "institution determining hours is the employment contract, and that the constraint is 'not"
        "the technology and not the wage but the menu of contracts available'."
    ),
),
('rc58', 1): dict(
    options=[
        "no contract allows a worker to trade income for a day of time",
        "employers are being unreasonable about the hours they demand",
        "wages are too low for a worker to afford a day without pay",
        "workers do not actually want the trade when it is offered to them"
    ],
    answer=0,
    why=(
        "The passage's explanation is that 'the contract does not offer it', so the fifth day cannot"
        "be purchased at the marginal rate. The obstacle is the menu of contracts rather than the"
        "employer's temper or the level of wages."
    ),
),
('rc58', 2): dict(
    options=[
        "the productivity of professionals who have high autonomy",
        "the efficiency of national labour markets in aggregate",
        "demand for shorter hours that the standard menu conceals",
        "the popularity of part-time work among women with children"
    ],
    answer=2,
    why=(
        "Take-up where the trade is offered is 'evidence about the demand that the menu usually"
        "conceals'. The passage uses it to show that workers want the trade when it exists, not to"
        "measure productivity or the efficiency of a labour market."
    ),
),
('rc58', 3): dict(
    options=[
        "a statutory four-day week for all employees in the economy",
        "a right to request reduced hours with a duty to consider it",
        "a subsidy to firms that offer part-time contracts to workers",
        "no action at all, since preferences will determine the outcome"
    ],
    answer=1,
    why=(
        "The passage's policy implication is 'about making the trade available', naming 'a right to"
        "request reduced hours with a duty on the employer to consider it'. It rejects mandating a"
        "shorter week because that would impose one point on a distribution of preferences."
    ),
),
('rc58', 4): dict(
    options=[
        "a demand for more research into the economics of working time and contracts",
        "an attack on workers who refuse to work longer hours",
        "a pointed distinction between an empirical question and a settled one",
        "a technical aside about how labour statistics are compiled"
    ],
    answer=2,
    why=(
        "The two questions are 'whether people then choose shorter hours', which observation settles,"
        "and 'whether they can choose at all', which is a question about the contract with an answer"
        "available now. The contrast is between an open empirical question and a settled one."
    ),
),

# ---------------------------------------------------------------- rc59
('rc59', 0): dict(
    options=[
        "the changes a treaty produces in the balance of domestic actors",
        "the short-term interest of the states that sign it",
        "enforcement by an international body that has real police powers",
        "reputation alone, in the absence of any other mechanism"
    ],
    answer=0,
    why=(
        "The passage rejects interest and reputation as answers for the agreements that matter, and"
        "offers a third mechanism: the agreement 'changes the balance of forces within it, and the"
        "balance does the work'. It also notes there is no police force behind such agreements."
    ),
),
('rc59', 1): dict(
    options=[
        "treaties are really domestic instruments dressed in international language",
        "finance ministries are usually opposed to international commitments",
        "a commitment can be a resource in a domestic bureaucratic argument",
        "ministries compete with one another for power and for budget"
    ],
    answer=2,
    why=(
        "The passage's example is that 'a ministry that can point to an international commitment"
        "gains leverage against a finance ministry'. The treaty supplies an argument inside the"
        "state, which is what makes it a domestic resource rather than merely a domestic instrument."
    ),
),
('rc59', 2): dict(
    options=[
        "it has no enforcement mechanism and no court behind it",
        "it is written in language too unclear to be applied",
        "no actor inside the state has an interest in its fulfilment",
        "secretariats are powerless and cannot compel any state to act on it"
    ],
    answer=2,
    why=(
        "The passage's general claim is that compliance runs through domestic actors, so 'a"
        "commitment with no domestic constituency is a promise to a secretariat'. The absence of a"
        "constituency is the absence of anyone with a reason to enforce it."
    ),
),
('rc59', 3): dict(
    options=[
        "neither, since treaties are ultimately unenforceable instruments",
        "both, since in practice they amount to the same thing",
        "the general statement, since it leaves the state more room for flexibility",
        "the reporting obligation, since it creates a domestic actor with a stake"
    ],
    answer=3,
    why=(
        "The passage says a commitment that creates a constituency, such as 'a reporting obligation"
        "that a ministry owns', is 'a different instrument entirely' and its strength lies in the"
        "politics of the signatory. That is the design lesson the negotiation example is meant to"
        "illustrate."
    ),
),
('rc59', 4): dict(
    options=[
        "a cynical view of diplomatic ceremonies and the people who attend them",
        "a narrow technical observation about how treaties get drafted",
        "a dry revaluation of what matters in a treaty, not the ceremony",
        "a demand that signing ceremonies should be cancelled altogether"
    ],
    answer=2,
    why=(
        "The phrase comes after a description of unglamorous work on domestic machinery, and it says"
        "that work is 'the part that determines whether the ceremony was worth holding'. That"
        "revalues what matters away from the visible event without attacking diplomacy."
    ),
),

# ---------------------------------------------------------------- rc60
('rc60', 0): dict(
    options=[
        "vocabulary is far less important than the curriculum assumes",
        "reading quickly is harmful and should not be taught to students at all",
        "comprehension is the work of holding a claim with its qualification",
        "comprehension tests should be abolished or radically redesigned"
    ],
    answer=2,
    why=(
        "The passage says holding two positions at once 'is work, and it is the work that"
        "comprehension consists of', and that a rate is a property of a process while understanding"
        "is a property of an outcome. It defends reading quickly as indispensable for triage."
    ),
),
('rc60', 1): dict(
    options=[
        "topics are hard to find in a long and difficult text",
        "topics are signposted, while qualification is carried in the syntax",
        "readers are careless when they are asked to read quickly",
        "conclusions are usually wrong in difficult academic prose of this kind"
    ],
    answer=1,
    why=(
        "The passage gives the reason directly: speed favours the first because 'topic and conclusion"
        "are signposted while qualification is carried in the syntax'. The difficulty is structural"
        "rather than a matter of carelessness or of finding the topic."
    ),
),
('rc60', 2): dict(
    options=[
        "the sentence was too long to be held in working memory",
        "the vocabulary was unfamiliar to the reader of the passage as written",
        "the concession is really the main point of the sentence",
        "the meaning is in the relation of the claim to its qualification"
    ],
    answer=3,
    why=(
        "The passage says a reader who extracts the main claim and drops the concession 'has read the"
        "sentence and not understood it', because understanding required holding both positions. The"
        "meaning lies in the relation, which extraction destroys."
    ),
),
('rc60', 3): dict(
    options=[
        "rewards the reader who held the qualification in mind while reading",
        "is easier to mark, which is why it is used in schools far less often",
        "measures reading speed rather than any comprehension",
        "is unfair to fast readers who have understood the whole passage"
    ],
    answer=0,
    why=(
        "The passage contrasts the two tests: asking for the main idea rewards the extractor, while"
        "asking whether the author would accept a restatement 'rewards the reader who held the"
        "concession, because the restatement is designed to fail if the qualification has been lost'."
    ),
),
('rc60', 4): dict(
    options=[
        "a complaint about readers who skip the difficult passages",
        "a defence of slow reading as a virtue worth cultivating",
        "a corrective to the inference that fast comprehension implies less work",
        "a technical remark about how reading speed is measured and reported in tests"
    ],
    answer=2,
    why=(
        "The sentence follows the claim that a quick reader 'has usually done less work', and it"
        "blocks the inference that doing less work means the material was easier. It corrects a step"
        "in the argument rather than complaining about readers or praising slowness."
    ),
),
}
