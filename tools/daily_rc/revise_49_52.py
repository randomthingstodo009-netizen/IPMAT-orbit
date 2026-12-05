# -*- coding: utf-8 -*-
"""Option-set revision for Daily RC passages rc49-rc52.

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

# ---------------------------------------------------------------- rc49
('rc49', 0): dict(
    options=[
        "failures of will or of independence among the directors",
        "dishonest executives withholding the facts from their own board of directors",
        "boards that meet far too often to examine the papers they are sent",
        "information problems: the board sees only what management selects for it"
    ],
    answer=3,
    why=(
        "The passage opens by naming the will explanation and then displaces it: most failing boards"
        "had the will and lacked the information, and the shortage is structural. The countermeasures"
        "it praises all create channels outside management's control, so the answer is the"
        "information reading. Dishonesty is explicitly excluded as 'a filer's problem, not a liar's'."
    ),
),
('rc49', 1): dict(
    options=[
        "problems are rare enough that they seldom reach an agenda at all",
        "management never reports a problem that it has already noticed",
        "agendas are drafted carelessly and drop the items that matter most",
        "the board cannot tell a quiet item from a problem never reported"
    ],
    answer=3,
    why=(
        "The sentence says the absence of a topic and the absence of a problem look identical from"
        "the board's seat, and that the board has no instrument for separating them. The point is"
        "about what the board can know, not about how often problems occur or how agendas are"
        "drafted."
    ),
),
('rc49', 2): dict(
    options=[
        "they slow the board down and make decisions harder to reach",
        "they cost money to run and the company resents the expense of them",
        "staff dislike being interviewed by visiting board members",
        "they imply that the account the executive gives is not sufficient"
    ],
    answer=3,
    why=(
        "The passage gives the reason directly: each channel is resented 'because each implies that"
        "the executive's account is not sufficient', and is therefore defended as a check rather than"
        "an accusation. Cost, delay and staff feeling are not offered as the explanation."
    ),
),
('rc49', 3): dict(
    options=[
        "site visits are by far the most effective reform available",
        "consolidated accounts are systematically misleading documents",
        "boards need a great deal more data before they can act on it",
        "what a channel adds is someone new to answer, not a new fact"
    ],
    answer=3,
    why=(
        "The passage's example is that the loss was already in the consolidated accounts; what the"
        "visit added was a room where the answer had to come from someone with no interest in the"
        "framing. The closing sentence generalises it: the reform changes who answers, not what is"
        "written down."
    ),
),
('rc49', 4): dict(
    options=[
        "a defence of executives against the charge of concealment",
        "an accusation that executives deceive their own boards of directors",
        "a narrow legal distinction that carries no analytical weight",
        "a move from character to structure as the site of the problem"
    ],
    answer=3,
    why=(
        "The phrase is a refusal to explain failure by dishonesty. The passage replaces the liar with"
        "the filer: the executive reports in good faith what they judge material, and the fault lies"
        "in a structure that gives the board nothing else to go on. That is relocation, not defence."
    ),
),

# ---------------------------------------------------------------- rc50
('rc50', 0): dict(
    options=[
        "machines cannot understand language in any meaningful sense at all",
        "conversation is a poor way of evaluating almost anything at all",
        "human fluency is reliable evidence that a person knows the subject",
        "fluency is what is to be explained, not evidence of understanding"
    ],
    answer=3,
    why=(
        "The passage says plainly that fluency 'is not evidence about understanding at all' but 'the"
        "thing to be explained', and that tests built on plausibility measure fluency rather than"
        "knowledge. It never claims that machines cannot understand, and it treats human fluency as"
        "weak evidence."
    ),
),
('rc50', 1): dict(
    options=[
        "fluency varies greatly between people and between occasions",
        "people routinely exaggerate how much they happen to know about a subject",
        "people are often simply wrong about what they claim to know",
        "the two models in a person are entangled, so fluency shows the first"
    ],
    answer=3,
    why=(
        "The passage attributes the weakness to entanglement: because the two models are mixed"
        "together, fluent output is strong evidence of the linguistic part and only weak evidence of"
        "the rest. The other options are claims about people's accuracy rather than about the"
        "structure of fluency."
    ),
),
('rc50', 2): dict(
    options=[
        "plausibility is a subjective judgement that varies with every reader",
        "questions put to a system are usually ambiguous in their wording",
        "knowledge is not the kind of thing that can be measured at all",
        "the test assumes the very correlation that is at issue in a machine"
    ],
    answer=3,
    why=(
        "The passage calls the transfer a mismatch between the test's assumption and the object"
        "tested: the test was designed for a respondent whose fluency and knowledge are correlated."
        "Applied where that may not hold, it measures only the fluency. The flaw is the assumption,"
        "not subjectivity."
    ),
),
('rc50', 3): dict(
    options=[
        "accept the explanation, since it is coherent and confidently delivered",
        "ask more questions on the same topic and see whether they cohere",
        "reject it, since a machine cannot understand what it is saying at all",
        "restate it differently, and probe a case where fluency is no help"
    ],
    answer=3,
    why=(
        "The passage's prescriptions are consistency across restatements and behaviour where fluent"
        "phrasing is unhelpful, and it says plainly that none of these is established by one"
        "impressive answer or by more conversation. It does not warrant rejecting the system"
        "outright."
    ),
),
('rc50', 4): dict(
    options=[
        "an attack on the competence of the people who evaluate these systems",
        "a defence of conversation as a serious method of evaluation",
        "a firm prediction about how language models will be developed",
        "a wry note on how the mismatched instrument absorbs the blame"
    ],
    answer=3,
    why=(
        "The sentence calls the mistake a familiar one with a long history that 'usually ends with"
        "the instrument being blamed'. The tone is dry and retrospective rather than accusatory, and"
        "the passage has just said the temptation to evaluate by conversation is not a failure of"
        "rigour."
    ),
),

# ---------------------------------------------------------------- rc51
('rc51', 0): dict(
    options=[
        "is a spiritual recognition and nothing more than that",
        "solves the problem of diffuse harms completely and at a single stroke",
        "should be abandoned as an unworkable device that creates more problems than it solves",
        "is a procedural device that improves decisions without settling whose view prevails"
    ],
    answer=3,
    why=(
        "The passage grants that the innovation is a cultural recognition and then insists it is"
        "'also a procedural device with a specific function'. Its closing distinction is the key: the"
        "river has been given a lawyer, not a voice, so the gain in decision quality is real but"
        "narrower than the language of rights implies. Nothing in the passage recommends abandoning"
        "the device."
    ),
),
('rc51', 1): dict(
    options=[
        "statutes are drafted badly and leave the guardian's standing unclear in practice",
        "guardians may be unqualified, or even hostile to what the river needs in a given case",
        "rivers cannot be represented by anyone in a court of law, so the question is empty",
        "the guardian's judgment decides what counts as harm, and reasonable views can differ"
    ],
    answer=3,
    why=(
        "The passage says a guardian's view of the river's interests 'is a judgment, and judgments"
        "differ', and illustrates it with the dam that alters flow but prevents flooding: whether"
        "that is harm depends on which conception of the river's interest is being used. The problem"
        "is the substance of the judgment, not the drafting or the qualifications."
    ),
),
('rc51', 2): dict(
    options=[
        "rivers are difficult and expensive to monitor over long periods",
        "polluters are hard to find and harder still to prove against",
        "courts are slow and reluctant to hear environmental cases",
        "a right needs a defendant, and the largest harms have none"
    ],
    answer=3,
    why=(
        "This is the passage's own formulation: rights 'are held against someone', and the largest"
        "threats are the accumulated effect of thousands of small lawful withdrawals, none of which"
        "is a wrong a court can identify. The absence of a defendant, it says, is not a gap a right"
        "can fill."
    ),
),
('rc51', 3): dict(
    options=[
        "The river's interests will be weighed arithmetically against the flood benefit",
        "The case will be dismissed for lack of standing to bring it",
        "The dam will be prohibited automatically by the terms of the order",
        "The outcome will turn on which conception the guardian advances for the river"
    ],
    answer=3,
    why=(
        "The passage poses this exact example and answers it by saying the answer 'depends on whether"
        "the river's interest is conceived as its ecological integrity, its historical course, or its"
        "service to the people living beside it'. Personality creates a party who must answer that,"
        "it does not answer it, so the result is a judgment rather than a deduction."
    ),
),
('rc51', 4): dict(
    options=[
        "uncertain about what the law governing rivers actually requires",
        "contemptuous of lawyers and of the whole legal profession",
        "enthusiastic about the reform and about everything it has achieved",
        "deflationary without being dismissive of what the reform achieved"
    ],
    answer=3,
    why=(
        "The clause lowers the claim without withdrawing it: the reform is 'a genuine improvement'"
        "and 'a narrower achievement than the language of rights suggests'. Deflationary because it"
        "separates the lawyer from the voice, but not dismissive, since the gain in the burden of"
        "proof is real."
    ),
),

# ---------------------------------------------------------------- rc52
('rc52', 0): dict(
    options=[
        "workers prefer the amenities that only a large city can offer them",
        "tacit knowledge can only be exchanged in person, face to face",
        "a thick market lets a worker change employer without moving house or school",
        "communications technology has conspicuously failed to make location irrelevant"
    ],
    answer=2,
    why=(
        "The passage states the mechanism in one sentence: density gives a worker the option 'to"
        "change employer without changing home, school or commute'. It treats tacit knowledge as the"
        "standard but weakly testable account, and treats the failure of communications technology as"
        "the puzzle rather than the explanation."
    ),
),
('rc52', 1): dict(
    options=[
        "reject it outright as unobservable and therefore as an empty explanation",
        "prove that knowledge cannot be studied by any empirical method at all",
        "praise the standard account and endorse it as the better explanation",
        "establish that the labour-market explanation is the more observable one"
    ],
    answer=3,
    why=(
        "The sentence is a set-up: the account is 'plausible' but 'difficult to test', and the"
        "passage immediately offers a rival 'that requires less of an unobservable'. The comparison"
        "is what matters, and it is not a rejection of the standard account, which is left standing"
        "as plausible."
    ),
),
('rc52', 2): dict(
    options=[
        "wages in a one-employer town are held down by the lack of alternatives",
        "the single firm will eventually leave and take the jobs with it",
        "the option needs alternatives, and one employer supplies none of them",
        "workers in such a town lack the skills that the firm actually needs"
    ],
    answer=2,
    why=(
        "The passage says a relocating firm 'does not bring the option with it, because the option"
        "depends on the presence of alternatives', and that one employer produces 'a dependent"
        "workforce, which is the opposite of what the thick market provides'. The mechanism is the"
        "absence of alternatives."
    ),
),
('rc52', 3): dict(
    options=[
        "support the existing several employers, since the option they jointly create is the draw",
        "subsidise one large employer to move into the region with a public package of support",
        "advertise the region's amenities widely to attract workers from elsewhere",
        "build fast transport links to the nearest large city and let people commute into it daily"
    ],
    answer=0,
    why=(
        "The passage's policy conclusion is 'to improve the option in places that already have"
        "several employers', because the option depends on the presence of alternatives that a"
        "cluster cannot be summoned to supply. Subsidising a single employer is the case it"
        "explicitly says produces a dependent workforce."
    ),
),
('rc52', 4): dict(
    options=[
        "confusion about which of the two explanations the author prefers",
        "hostility towards the economists who offer the cluster explanation",
        "agreement with the cluster explanation and full endorsement of its policy",
        "a limited concession: the cluster answer is true but not actionable"
    ],
    answer=3,
    why=(
        "The phrase concedes the point and then shrinks it: 'correct as far as it goes, which is not"
        "very far, because a cluster cannot be summoned'. That is a concession about truth combined"
        "with a denial that it supplies a policy, which is what the final paragraph goes on to say."
    ),
),
}
