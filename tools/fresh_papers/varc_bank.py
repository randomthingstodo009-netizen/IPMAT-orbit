"""
Verbal items for the three fresh mixed-difficulty Indore papers.

Unlike the QA generators these are authored text: a verbal item cannot be
computed. What *is* checked mechanically (see verify_fresh.py) is that every
item has four distinct options, exactly one defensible key, a full 4-tier
explanation, and a passage wherever a question refers to one.

`build(n)` stamps paper number `n` into the ids and returns the 30 items that
make up paper n's VARC section: two 6-question RC sets plus 18 standalone items.
"""

# --------------------------------------------------------------------------- #
# Reading comprehension passages and their sets
# --------------------------------------------------------------------------- #

PASSAGE_A = (
    "The case for the modern regulatory state rests on an asymmetry that its "
    "opponents rarely address: the costs of a market failure are usually "
    "concentrated and visible, while the costs of the regulation that prevents "
    "it are diffuse and invisible. When a bank collapses, the damage is "
    "immediate, identifiable and photogenic. When a rule quietly forbids a "
    "profitable transaction, no building burns; the loss is a counterfactual, "
    "and counterfactuals do not organise press conferences.\n\n"
    "This asymmetry has a predictable consequence. Regulators accumulate "
    "mandates in proportion to the publicity that attaches to the disasters "
    "they are meant to prevent, not in proportion to the harm those disasters "
    "actually cause. Aviation safety, which is spectacular when it fails, is "
    "supervised with a rigour that few industries would tolerate. Consumer "
    "credit, whose failures are individually ruinous but statistically quiet, "
    "is supervised with far less. The allocation is not irrational so much as "
    "attentional: it tracks what Parliaments can be seen to care about.\n\n"
    "Critics of regulation often treat this as proof of regulatory capture, "
    "and sometimes they are right. But the attentional account predicts "
    "something that capture theory does not. Because salience is a property of "
    "failures rather than of firms, we should expect over-regulation of visible "
    "hazards and under-regulation of invisible ones *within the same industry*, "
    "and we should expect the pattern to shift when a previously invisible "
    "hazard becomes notorious. Thalidomide did not change the pharmaceutical "
    "industry's lobbying power; it changed what could no longer be discussed as "
    "a technical matter.\n\n"
    "If that is right, then the familiar debate about the optimal *quantity* of "
    "regulation is somewhat beside the point. The interesting question is not "
    "how much regulation there is, but why the marginal rule so often protects "
    "against the failure that would be embarrassing rather than the failure "
    "that would be costly. Salience is a poor proxy for harm, and the gap "
    "between them is where the real inefficiency lives."
)

PASSAGE_B = (
    "For most of the twentieth century the history of science was written as a "
    "history of ideas, and ideas were treated as things that travelled well. A "
    "theory was discovered in one place and, if it was true, eventually found "
    "its way everywhere; the interesting questions concerned the theory, not "
    "the road. This assumption was convenient because it made intellectual "
    "history continuous with philosophy, and it was flattering because it "
    "implied that the community of scholars had always been, in principle, a "
    "single community.\n\n"
    "The trouble is that the evidence for diffusion is thinner than the "
    "assumption requires. When historians began to trace specific claims "
    "through specific archives, they kept finding the same pattern: a result "
    "announced in one centre, a second centre independently deriving something "
    "adjacent, and then a decade or more of mutual non-citation. What looked "
    "like a river of influence was often a set of islands unconnected by any "
    "navigable channel, with occasional messages that were misread when they "
    "arrived.\n\n"
    "One response is to insist that these were not genuine failures of "
    "communication because the ideas were, after all, eventually combined. But "
    "eventual combination is a weak criterion, and it is exactly the criterion "
    "that the assumption of easy travel smuggles in. If two traditions converge "
    "only after forty years, the delay is a fact about the intellectual economy "
    "worth explaining, not a rounding error to be set aside once the diagram "
    "joins up.\n\n"
    "The more interesting consequence is methodological. If knowledge travels "
    "badly and unevenly, then the explanatory work belongs to the means of "
    "travel: journals, translations, correspondence, the movements of people. "
    "These are usually catalogued as infrastructure, subordinate to the ideas "
    "they convey. On the island view they are the substance of the story, and "
    "the history of science becomes a chapter of the history of institutions "
    "rather than of philosophy."
)


RC_SETS = [
    (PASSAGE_A, [
        {
            "topic": "Reading Comprehension",
            "prompt": 'The "asymmetry" the author identifies in the first paragraph is that:',
            "options": [
                "the costs of market failure are concentrated and visible while the costs of regulation are diffuse and invisible",
                "regulators understand market failures better than the public does",
                "banks cause more damage than regulators are able to prevent",
                "the benefits of regulation are concentrated in a few industries",
            ],
            "answer": 0,
            "explanation": (
                "The paragraph states the asymmetry directly: the costs of market failure are "
                "concentrated and visible, while the costs of the regulation that prevents it "
                "are diffuse and invisible. Option B is about knowledge, not cost visibility; "
                "C reverses the author's sympathy toward regulators; D inverts the two sides "
                "of the sentence."
            ),
            "shortcut": 'Find the noun the metaphor is attached to: "photogenic" and "no building burns" both describe the visibility of costs.',
            "trap": "D is tempting because the word 'concentrated' appears in the passage, but it is attached to the *failure* side, not the regulation side.",
        },
        {
            "topic": "Reading Comprehension",
            "prompt": "According to the second paragraph, the allocation of regulatory mandates is best described as:",
            "options": [
                "rationally proportional to the harm each disaster causes",
                "responsive to publicity rather than to the magnitude of harm, and therefore attentional rather than irrational",
                "the result of deliberate collusion between regulators and industry",
                "almost perfectly efficient in industries where failures are spectacular",
            ],
            "answer": 1,
            "explanation": (
                "The author says mandates accumulate 'in proportion to the publicity that attaches "
                "to the disasters' rather than 'the harm those disasters actually cause', and calls "
                "the allocation 'not irrational so much as attentional'. A is what the author "
                "denies; C anticipates capture theory, which the author introduces only in the "
                "third paragraph and partly corrects; D overstates a contrast into an efficiency claim."
            ),
            "shortcut": 'The sentence closes with "not irrational so much as attentional" — the answer has to carry that exact qualification.',
            "trap": "D looks safe because heavy oversight of aviation is described favourably, but 'rigour' is not the same claim as 'efficiency'.",
        },
        {
            "topic": "Reading Comprehension",
            "prompt": "The author cites Thalidomide primarily to illustrate that:",
            "options": [
                "the pharmaceutical industry is unusually well organised politically",
                "a change in the salience of a hazard can alter regulation even when the balance of lobbying power does not change",
                "technical matters should be kept out of public discussion",
                "campaigns are an adequate substitute for evidence in setting regulatory policy",
            ],
            "answer": 1,
            "explanation": (
                "The passage says Thalidomide 'did not change the pharmaceutical industry's "
                "lobbying power; it changed what could no longer be discussed as a technical "
                "matter' — the author's own contrast between unchanged power and changed "
                "salience. A is contradicted by that contrast; C reverses the causal direction; "
                "D is raised nowhere."
            ),
            "shortcut": 'Read the semicolon. The author states the contrast explicitly: lobbying unchanged, discussion changed.',
            "trap": "A is attractive precisely because lobbying power is mentioned, but the sentence exists to make the point that it did *not* change.",
        },
        {
            "topic": "Reading Comprehension",
            "prompt": "Which of the following would give the strongest support to the author's attentional account?",
            "options": [
                "An agency that regulates aviation and consumer credit is staffed mainly by former aviation executives",
                "Within one industry, a hazard that becomes highly publicised grows more heavily regulated, while a statistically larger hazard attracting no coverage grows no more heavily regulated",
                "Industries with greater lobbying expenditure receive less regulation overall",
                "Regulated industries are more profitable than unregulated competitors in the same sector",
            ],
            "answer": 1,
            "explanation": (
                "The account predicts over-regulation of visibly salient hazards and "
                "under-regulation of invisible ones 'within the same industry', and predicts the "
                "pattern shifts when an invisible hazard becomes notorious. Option B tests "
                "exactly those two predictions while holding industry constant, which is the "
                "discriminating design the passage sets up. A and C test capture theory, which "
                "the author explicitly contrasts with his account; D is irrelevant to salience."
            ),
            "shortcut": "The passage tells you the difference it claims over capture theory — a within-industry split by salience. Pick the option that tests that split.",
            "trap": "A and C look like evidence *against* regulators, which readers may mistake for support for the author; but the author's claim is about salience, not about the composition of agencies.",
        },
        {
            "topic": "Reading Comprehension",
            "prompt": 'The phrase "counterfactuals do not organise press conferences" is used to:',
            "options": [
                "claim that forgone profits are politically unrepresented, in a vivid rather than literal way",
                "argue that journalists systematically misunderstand economics",
                "assert that regulatory losses never occur in practice",
                "suggest that press conferences are an unreliable source of statistics",
            ],
            "answer": 0,
            "explanation": (
                "The image supports the prior claim that the costs of regulation are 'diffuse and "
                "invisible': a counterfactual loss has no natural political constituency, so it is "
                "not voiced. The line is rhetorical, not a literal claim about the press. B and D "
                "make it a comment on journalism; C denies the existence of the losses the "
                "sentence is explaining."
            ),
            "shortcut": "Track what the metaphor is standing in for: the previous clause already states the literal point about invisibility.",
            "trap": "D is a literal reading of 'press conferences' and fails because the author is describing why a cost is not voiced, not how statistics are gathered.",
        },
        {
            "topic": "Reading Comprehension",
            "prompt": "The author's attitude toward the debate about the optimal quantity of regulation is best described as:",
            "options": [
                "committed advocacy for substantially less regulation",
                "committed advocacy for substantially more regulation",
                "a judgment that the debate is targeted at the wrong variable",
                "complete indifference to questions of regulatory design",
            ],
            "answer": 2,
            "explanation": (
                "The author calls the question of quantity 'somewhat beside the point' and "
                "redirects attention to 'why the marginal rule' protects the wrong failure — a "
                "critique of the variable being optimised, not a position on which level of "
                "regulation is correct. A and B are the positions the author is stepping around; "
                "D overstates critique into indifference, which the final two sentences refute."
            ),
            "shortcut": 'The phrase "beside the point" plus an immediate restatement — "not how much ... but why" — gives you the answer shape.',
            "trap": "Because the author says regulation is misallocated, readers infer a preference for less of it; the text offers no direction, only a change of variable.",
        },
    ]),
    (PASSAGE_B, [
        {
            "topic": "Reading Comprehension",
            "prompt": "The assumption the author attributes to twentieth-century historians of science is that:",
            "options": [
                "scientific theories are true only if they travel well",
                "the interesting questions concern how ideas travel rather than the ideas themselves",
                "a true idea will eventually become known everywhere, so the route matters less than the result",
                "philosophy and the history of science should be separate disciplines",
            ],
            "answer": 2,
            "explanation": (
                "The first paragraph describes ideas 'that travelled well', a theory that 'found "
                "its way everywhere' if true, and a history that concerned 'the theory, not the "
                "road'. Option C restates that combination. B inverts the author's own claim about "
                "what was interesting; A confuses a property of the assumption with the "
                "assumption itself; D reverses the closeness to philosophy the passage describes."
            ),
            "shortcut": 'The first paragraph names what was *not* interesting — "not the road". The assumption is therefore about the road being unimportant.',
            "trap": "B is a near-verbatim echo of the passage, but the passage says historians cared about the theory *rather than* the travel.",
        },
        {
            "topic": "Reading Comprehension",
            "prompt": 'The "islands unconnected by any navigable channel" image is used to describe:',
            "options": [
                "research centres that were geographically isolated and could not communicate",
                "traditions that were mutually unintelligible because they used different languages",
                "results reached independently whose connection is inferred after the fact rather than evidenced",
                "publications that were suppressed and later rediscovered",
            ],
            "answer": 2,
            "explanation": (
                "The image contrasts with a 'river of influence'. The islands are centres that "
                "arrived at adjacent results separately, with 'a decade or more of mutual "
                "non-citation' — connection is asserted by the historian, not demonstrated by "
                "the record. A and B supply concrete causes (isolation, language) that the "
                "passage does not give; D introduces suppression, which never appears."
            ),
            "shortcut": 'The sentence immediately before supplies the literal content: independent derivation, mutual non-citation, misread messages.',
            "trap": "A reads the metaphor too physically. The passage is about citation records, not about the physical remoteness of the centres.",
        },
        {
            "topic": "Reading Comprehension",
            "prompt": 'The author calls "eventual combination" a weak criterion because:',
            "options": [
                "it concedes the conclusion by treating convergence as evidence of travel that the records do not show",
                "combination of ideas is rarely possible across traditions",
                "it is impossible to establish when combination occurred",
                "most scientific ideas are never combined at all",
            ],
            "answer": 0,
            "explanation": (
                "The author says the criterion is 'exactly the criterion that the assumption of "
                "easy travel smuggles in' — using convergence to prove travel assumes what it "
                "should prove, and the decades of delay are then set aside rather than "
                "explained. B, C and D all make empirical claims the author does not make; the "
                "objection is to the logic of the criterion."
            ),
            "shortcut": 'The sentence with "smuggles in" is the diagnosis: the criterion presumes the phenomenon.',
            "trap": "C sounds like a methodological caveat the author might accept, but his objection is not that dating is hard — it is that delay is a datum, not noise.",
        },
        {
            "topic": "Reading Comprehension",
            "prompt": "According to the final paragraph, the main consequence of the island view is that:",
            "options": [
                "the history of science should be reclassified as a branch of philosophy",
                "journals, translations, correspondence and the movement of people become the explanatory substance of the field",
                "ideas cease to be relevant to the history of science",
                "institutional histories should replace the study of specific claims",
            ],
            "answer": 1,
            "explanation": (
                "The passage says that if knowledge travels badly, 'the explanatory work belongs "
                "to the means of travel' — journals, translations, correspondence, movements of "
                "people — and that these cease to be subordinate infrastructure. A reverses the "
                "reclassification; C and D overstate: the passage relocates explanatory weight, "
                "it does not discard ideas or specific claims."
            ),
            "shortcut": 'Look for the list of nouns in the last paragraph: those are the new explanatory substance.',
            "trap": "C is a common over-reading of 'substance of the story'; the author adds a chapter to institutional history, he does not delete the ideas.",
        },
        {
            "topic": "Reading Comprehension",
            "prompt": "Which of the following is an assumption the author relies on in the second paragraph?",
            "options": [
                "Absence of citation indicates absence of influence",
                "Historians can reliably distinguish an independently derived result from a copied one",
                "Archives are complete enough to establish the absence of any communication",
                "All scientific progress consists of the arrival of adjacent results",
            ],
            "answer": 0,
            "explanation": (
                "The argument that the islands were unconnected turns on 'mutual non-citation', "
                "which only supports the conclusion if citation is a reasonable proxy for "
                "influence. That is an assumption, and it is doing all the work. B is what the "
                "argument claims to establish rather than assume; C is far stronger than needed; "
                "D is a generalisation nothing in the passage requires."
            ),
            "shortcut": "Ask what has to be true for the citation record to count as evidence at all.",
            "trap": "B looks like a fair statement of what the author does, but it is the conclusion the archive evidence is being used to reach, not a premise.",
        },
        {
            "topic": "Reading Comprehension",
            "prompt": "The author's tone toward the older historiography is best characterised as:",
            "options": [
                "openly contemptuous",
                "measuredly critical, granting its appeal before disputing its evidence",
                "neutral, accepting its conclusions while questioning its methods",
                "reverent, treating its assumptions as productive",
            ],
            "answer": 1,
            "explanation": (
                "The author calls the old assumption 'convenient' and 'flattering' — acknowledging "
                "its attractions — before observing that 'the evidence for diffusion is thinner "
                "than the assumption requires'. That is measured critique. A and D misstate the "
                "register; C is wrong because the conclusions are precisely what is under attack."
            ),
            "shortcut": 'Two adjectives carry the whole tone: "convenient" and "flattering". Neither is neutral, neither is hostile.',
            "trap": "C looks temperate because the author concedes appeal, but conceding *why* a view was attractive is not accepting the view.",
        },
    ]),
]


# --------------------------------------------------------------------------- #
# Standalone verbal items
# --------------------------------------------------------------------------- #

STANDALONE = [
    {
        "topic": "Grammar",
        "prompt": "Identify the grammatically correct sentence.",
        "options": [
            "Neither the director nor the analysts was willing to comment on the revised projections.",
            "Neither the director nor the analysts were willing to comment on the revised projections.",
            "Neither the director nor the analysts is willing to comment on the revised projections.",
            "Neither the director nor the analysts has been willing to comment on the revised projections.",
        ],
        "answer": 1,
        "explanation": (
            "With 'neither ... nor', the verb agrees with the nearer subject. Here the nearer "
            "subject is the plural 'analysts', so the plural 'were' is required. A uses 'was' "
            "and C uses 'is', both agreeing with 'director'; D uses 'has been', which is "
            "singular."
        ),
        "shortcut": "Locate the subject closest to the verb and make the verb agree with it.",
        "trap": "Many writers agree with the first subject because it feels more prominent; the proximity rule, not prominence, governs.",
    },
    {
        "topic": "Grammar",
        "prompt": "Identify the sentence containing a misplaced modifier.",
        "options": [
            "Walking along the embankment, we saw the old lighthouse.",
            "Having completed the survey, the team submitted its report.",
            "Covered in dust after the excavation, the curator examined the manuscript.",
            "To verify the readings, the technician recalibrated the instrument.",
        ],
        "answer": 2,
        "explanation": (
            "In C the modifier 'covered in dust' sits next to 'the curator' and so describes the "
            "curator rather than the manuscript; the manuscript is what was covered in dust. "
            "A, B and D all attach their modifiers to the right subject."
        ),
        "shortcut": "Read the opening phrase, then ask who or what it describes; if the answer is not the noun that follows it, the modifier has slipped.",
        "trap": "A and B look riskier because they open with a participle, but each does describe the subject that follows.",
    },
    {
        "topic": "Grammar",
        "prompt": "Identify the grammatical error in the sentence: 'The committee has yet to decide whether it will adopt the new rules, and neither the chairperson nor the members has issued a statement.'",
        "options": [
            "'yet to decide' should be 'decided yet'",
            "'has issued' should be 'have issued' because the nearer subject of the 'nor' pair is plural",
            "'whether' should be 'if'",
            "The sentence contains no error",
        ],
        "answer": 1,
        "explanation": (
            "The 'neither ... nor' construction takes a verb agreeing with the nearer subject, "
            "which is 'members' — plural — so 'have issued' is required. A misreads a "
            "perfectly standard idiom; C is a matter of style, and 'whether' is the safer "
            "choice with a formal alternative, not an error."
        ),
        "shortcut": "Check the second pronoun pair first: 'neither ... nor' plus a plural nearer subject is the classic singular/plural fault.",
        "trap": "A is attractive because 'has yet to decide' sounds awkward, but it is standard usage; the fault lies later in the sentence.",
    },
    {
        "topic": "Grammar",
        "prompt": "Choose the version that is grammatically correct.",
        "options": [
            "The number of applicants have risen sharply, and a large amount of them lack relevant experience.",
            "The number of applicants has risen sharply, and a large number of them lack relevant experience.",
            "The number of applicants has risen sharply, and a large amount of them lack relevant experience.",
            "The numbers of applicants has risen sharply, and a large amount of them lacks relevant experience.",
        ],
        "answer": 1,
        "explanation": (
            "'The number' is the singular subject, so it takes 'has'; 'a large number of them' "
            "takes a plural verb, 'lack'. A fails on both counts ('have', and 'amount' for "
            "countables); C keeps 'amount'; D pairs a plural subject with a singular verb and "
            "misuses 'amount' twice."
        ),
        "shortcut": "'Number' counts, 'amount' measures. Any option that says 'amount of applicants' is out.",
        "trap": "'A large amount of' is extremely common in speech, which makes C feel correct; for countable nouns the form is 'a large number of'.",
    },
    {
        "topic": "Vocabulary",
        "prompt": "Choose the word most nearly OPPOSITE in meaning to 'desultory'.",
        "options": ["methodical", "rambling", "half-hearted", "sporadic"],
        "answer": 0,
        "explanation": (
            "'Desultory' means lacking a plan or purpose, skipping from one thing to another. "
            "The opposite is 'methodical' — following a settled order. 'Rambling', "
            "'half-hearted' and 'sporadic' all sit on the same side as 'desultory'."
        ),
        "shortcut": "Build the meaning from the Latin image of a rider leaping between horses: no fixed course. The antonym must be about orderly sequence.",
        "trap": "'Sporadic' is tempting because frequent and erratic feel similar in practice, but both words describe irregularity rather than order.",
    },
    {
        "topic": "Vocabulary",
        "prompt": "Choose the word most nearly SIMILAR in meaning to 'obdurate'.",
        "options": ["stubborn", "obedient", "transparent", "hesitant"],
        "answer": 0,
        "explanation": (
            "'Obdurate' means stubbornly refusing to change one's opinion — hardened against "
            "persuasion. 'Stubborn' is the direct synonym. 'Obedient' is its opposite, "
            "'transparent' refers to clarity, and 'hesitant' to uncertainty rather than "
            "fixedness."
        ),
        "shortcut": "The root -dur- (hard, as in 'durable') tells you the sense is hardened or unyielding.",
        "trap": "'Obedient' shares the opening letters ob-, which is a visual echo and not a semantic one.",
    },
    {
        "topic": "Vocabulary",
        "prompt": "Choose the word most nearly OPPOSITE in meaning to 'ephemeral'.",
        "options": ["enduring", "fleeting", "delicate", "artificial"],
        "answer": 0,
        "explanation": (
            "'Ephemeral' means lasting a very short time. Its opposite is 'enduring'. "
            "'Fleeting' is a synonym, not an antonym; 'delicate' concerns fragility, not "
            "duration; 'artificial' concerns origin."
        ),
        "shortcut": "Ephemera is the Greek word for a day — anything lasting one day. The antonym has to do with duration.",
        "trap": "'Delicate' often accompanies things that do not last, but fragility and brevity are different properties.",
    },
    {
        "topic": "Vocabulary",
        "prompt": "In the sentence 'The auditor's findings were anything but sanguine', the word 'sanguine' means:",
        "options": ["optimistic", "bloodthirsty", "thorough", "irrelevant"],
        "answer": 0,
        "explanation": (
            "'Sanguine' in modern usage means cheerfully optimistic, so 'anything but sanguine' "
            "means decidedly pessimistic. 'Bloodthirsty' reaches for the Latin root sanguis "
            "(blood) and lands on an obsolete sense. 'Thorough' and 'irrelevant' are unrelated "
            "in meaning."
        ),
        "shortcut": "The modern default for 'sanguine' is optimism; use the root only when the context is explicitly about the old humoral sense.",
        "trap": "The blood root invites 'bloodthirsty', which is etymologically visible but not the sense in any modern sentence.",
    },
    {
        "topic": "Idioms",
        "prompt": "Choose the correct idiom to complete the sentence: 'The two departments had been ______ for months, neither willing to concede the point.'",
        "options": [
            "at sixes and sevens",
            "at daggers drawn",
            "at a loose end",
            "at cross purposes",
        ],
        "answer": 1,
        "explanation": (
            "'At daggers drawn' means in a state of open hostility, which the clause 'neither "
            "willing to concede' confirms. 'At sixes and sevens' means in disorder; 'at a loose "
            "end' means idle; 'at cross purposes' means misunderstanding one another rather "
            "than being hostile."
        ),
        "shortcut": "Match the idiom to the emotion in the second clause: refusal to concede is hostility, not confusion.",
        "trap": "'At cross purposes' sounds adversarial but describes mutual misunderstanding, and there is no misunderstanding in the sentence.",
    },
    {
        "topic": "Idioms",
        "prompt": "Which sentence uses the idiom correctly?",
        "options": [
            "The minister decided to bite the bullet and postpone the announcement indefinitely.",
            "The minister decided to bite the bullet and defend a policy he privately disliked.",
            "The minister decided to bite the bullet and enjoy the celebrations.",
            "The minister decided to bite the bullet and hand over the funds without delay.",
        ],
        "answer": 1,
        "explanation": (
            "'To bite the bullet' means to endure something painful or unwelcome that cannot be "
            "avoided. Option B fits: defending a disliked policy is the unpleasant but "
            "necessary act. A describes avoidance, C a pleasure, D a straightforward action "
            "with nothing to endure."
        ),
        "shortcut": "The idiom carries forced endurance; the correct sentence must contain something dislikable being faced.",
        "trap": "D is superficially administrative and plausible, but handing over funds cheerfully is not what 'biting the bullet' denotes.",
    },
    {
        "topic": "Idioms",
        "prompt": "The phrase 'to gild the lily' is closest in meaning to:",
        "options": [
            "to embellish something already adequate and so spoil it",
            "to conceal a defect behind decoration",
            "to honour a person beyond their deserts",
            "to spend lavishly on a worthless object",
        ],
        "answer": 0,
        "explanation": (
            "The idiom warns against adding ornament to something already good, suggesting the "
            "addition is redundant and may detract. Option A captures both redundancy and "
            "damage. B implies a defect is being hidden, which the idiom does not; C and D "
            "concern honour and expenditure."
        ),
        "shortcut": "The original image — painting a flower that is already perfect — is the meaning: needless improvement.",
        "trap": "B feels close because the result is negative, but 'gilding' is about superfluous beauty, not concealment.",
    },
    {
        "topic": "Para Jumbles",
        "prompt": "Arrange the following four sentences into a coherent paragraph.\n\nP. Yet the measurement itself is usually taken for granted.\nQ. Modern economics rests on an enormous infrastructure of statistical collection.\nR. Without it, the aggregates that dominate policy discussion would simply not exist.\nS. Scholars have studied the concepts and the models far more than the machinery that supplies their inputs.",
        "options": ["QPRS", "QSRP", "QSPR", "QPSR"],
        "answer": 0,
        "explanation": (
            "Q opens with the general claim. P supplies the contrast ('Yet ... taken for "
            "granted'). R supports P by explaining what is at stake, and S extends R by naming "
            "who has overlooked it. Option QPRS runs that chain. QSRP breaks the P–R link, "
            "QSPR puts the consequence (R) after the scholars' neglect (S), and QPSR separates "
            "P from its supporting reason."
        ),
        "shortcut": "Anchor on the contrast word 'Yet' (P) — it must follow the statement it contradicts, so P comes second.",
        "trap": "S reads as a natural opening of a discussion of scholarship, but it depends on the neglect established in P.",
    },
    {
        "topic": "Para Jumbles",
        "prompt": "Arrange the following four sentences into a coherent paragraph.\n\nP. The correction came not from theory but from a single badly designed experiment.\nQ. By the 1970s the prevailing view was that the effect was real and well understood.\nR. Within a decade the original findings had collapsed entirely.\nS. Its results were so awkward that several laboratories repeated it within months.",
        "options": ["QPSR", "QSPR", "QRSP", "PQRS"],
        "answer": 0,
        "explanation": (
            "Q sets the state of opinion. P introduces the reversal and identifies its source. "
            "S explains why the experiment was decisive so quickly, and R gives the outcome. "
            "QPSR follows that causal chain. QSPR makes S depend on an unstated experiment; "
            "QRSP puts the collapse before its cause; PQRS opens mid-argument."
        ),
        "shortcut": "The pronoun 'Its' in S must refer to 'a single badly designed experiment' in P, so S follows P immediately.",
        "trap": "R reads like the natural sentence after Q because both describe the state of the field, but the collapse needs its cause first.",
    },
    {
        "topic": "Para Jumbles",
        "prompt": "Arrange the following four sentences into a coherent paragraph.\n\nP. Museums, by contrast, have long insisted on the opposite.\nQ. Scientific instruments are repaired, recalibrated and often rebuilt.\nR. The result is that a working object and its museum counterpart can differ considerably.\nS. What visitors see is generally the object as it was at the moment of acquisition.",
        "options": ["QPSR", "QSPR", "PQSR", "PSQR"],
        "answer": 0,
        "explanation": (
            "Q states how instruments behave in use. P introduces the contrast with museums, "
            "and S specifies what museums do, which is the thing contrasted. R draws the "
            "consequence. QPSR is the only order that keeps the contrastive pair P–S together. "
            "QSPR puts the museum's practice before the contrast is announced."
        ),
        "shortcut": "'By contrast' in P needs a preceding state — that is Q — and the sentence that follows P should say what museums actually insist on.",
        "trap": "QSPR looks smoother because S elaborates on museums directly, but then 'by contrast' has nothing yet to contrast with.",
    },
    {
        "topic": "Critical Reasoning",
        "prompt": "A hospital found that patients admitted on weekends had higher mortality than those admitted on weekdays. It concluded that weekend staffing was inadequate.\n\nWhich of the following, if true, most weakens the conclusion?",
        "options": [
            "Weekend admissions include a higher share of emergency cases, which are more severe on arrival than scheduled weekday admissions",
            "Weekend shifts are staffed by more junior doctors than weekday shifts",
            "Mortality rates at the hospital have fallen over the past decade",
            "The hospital has fewer beds available on weekends",
        ],
        "answer": 0,
        "explanation": (
            "The argument treats the timing of admission as the cause of the mortality gap. If "
            "weekend admissions are systematically sicker on arrival, severity explains the gap "
            "and staffing need not. Option B strengthens the conclusion by supporting the "
            "staffing complaint; C is a trend that says nothing about the weekend gap; D "
            "concerns capacity, not the severity mix."
        ),
        "shortcut": "Look for the alternative explanation of the same data — a confounder that differs between the two groups.",
        "trap": "B feels like a criticism of the hospital and therefore like a weakening, but it supplies exactly the mechanism the conclusion asserts.",
    },
    {
        "topic": "Critical Reasoning",
        "prompt": "A city introduced a congestion charge and traffic volumes fell by 18% in the first year. Officials concluded the charge caused the fall.\n\nWhich of the following is the most useful additional evidence for testing that claim?",
        "options": [
            "Traffic volumes in comparable cities without a charge over the same year",
            "The revenue collected from the charge over the same year",
            "The proportion of residents who supported the charge before it was introduced",
            "The number of parking spaces removed in the city centre that year",
        ],
        "answer": 0,
        "explanation": (
            "A before-and-after drop cannot establish causation without a counterfactual. "
            "Traffic volumes in comparable cities supply the control: if they also fell, the "
            "charge is not the explanation. B measures revenue rather than cause; C measures "
            "opinion; D identifies a confounding factor but only one, and without comparison "
            "it cannot separate its effect from the charge's."
        ),
        "shortcut": "The argument is a before-and-after claim, so the missing ingredient is a control group.",
        "trap": "D is genuinely relevant, but the question asks for the most useful test — a comparison group tests the whole claim at once.",
    },
    {
        "topic": "Critical Reasoning",
        "prompt": "Read the argument:\n\n'Every published study of the supplement has found a benefit. Therefore the supplement is effective.'\n\nThe argument is most vulnerable to the criticism that it:",
        "options": [
            "confuses the absence of published negative results with the absence of negative results",
            "assumes that all published studies used the same dosage",
            "concludes that the supplement is safe when only its effectiveness is at issue",
            "relies on studies that were not peer reviewed",
        ],
        "answer": 0,
        "explanation": (
            "The premise counts published findings only, and publication is not neutral: "
            "negative results are less likely to be submitted or accepted. The gap between "
            "'every published study' and 'every study' is the flaw. B raises a real "
            "methodological point but does not explain why the stated inference fails; C "
            "imports safety, which is not claimed; D is unsupported."
        ),
        "shortcut": "Compare the scope of the premise with the scope of the conclusion — 'published' drops out silently.",
        "trap": "B sounds rigorous, but differing dosages would not by themselves make a uniformly positive literature misleading in the way described.",
    },
    {
        "topic": "Critical Reasoning",
        "prompt": "A firm's productivity rose 12% in the year it adopted a new scheduling system, and management credited the system. A consultant notes that the firm also reduced headcount by 9% that year.\n\nThe consultant's observation is most relevant because it:",
        "options": [
            "introduces an alternative explanation for the measured productivity increase",
            "shows that the scheduling system was not actually adopted",
            "proves that the productivity figure was calculated incorrectly",
            "demonstrates that headcount reductions always raise productivity",
        ],
        "answer": 0,
        "explanation": (
            "Output per worker can rise because output rose or because the number of workers "
            "fell. A 9% headcount cut can produce much of a 12% per-worker gain with no "
            "improvement in how work is scheduled. Option A states that competing mechanism. "
            "B and C are unsupported; D converts one possible cause into a universal rule."
        ),
        "shortcut": "Productivity is a ratio. Ask whether the denominator moved.",
        "trap": "D overstates the point: the objection needs only that headcount *could* explain the figure, not that it always does.",
    },
    {
        "topic": "Grammar",
        "prompt": "Identify the sentence in which the apostrophe is used correctly.",
        "options": [
            "The committee's decision, which surprised no one, was announced after the members' ballots were counted.",
            "The committees' decision, which surprised no one, was announced after the member's ballots were counted.",
            "The committees decision, which surprised no one, was announced after the members ballots were counted.",
            "The committee's decision, which surprised no one, was announced after the members ballots' were counted.",
        ],
        "answer": 0,
        "explanation": (
            "One committee forms the singular possessive 'committee's'; several members "
            "form the plural possessive 'members'', with the apostrophe after the plural s. "
            "B reverses both, attaching the plural apostrophe to 'committees' and a "
            "singular one to 'members'. C omits both apostrophes, and D puts the "
            "apostrophe on the wrong word at the end."
        ),
        "shortcut": "Decide whether the noun is singular or plural before placing the apostrophe; plural nouns that already end in s take the apostrophe after the s.",
        "trap": "D looks plausible because an apostrophe does appear before 'were', but 'ballots'' is a possessive where a plain plural is required.",
    },
    {
        "topic": "Vocabulary",
        "prompt": "Choose the word that best completes the sentence: 'The report was praised for its ______ analysis, which left no assumption unexamined.'",
        "options": ["meticulous", "cursory", "tentative", "verbose"],
        "answer": 0,
        "explanation": (
            "The clause 'left no assumption unexamined' describes great care over detail, "
            "which 'meticulous' supplies. 'Cursory' means hasty and is close to the "
            "opposite; 'tentative' means provisional; 'verbose' means wordy, which "
            "concerns length rather than thoroughness."
        ),
        "shortcut": "Use the descriptive clause as the definition: 'no assumption unexamined' is care over detail.",
        "trap": "'Verbose' is tempting because a thorough report may be long, but the sentence praises care rather than length.",
    },
    {
        "topic": "Vocabulary",
        "prompt": "Choose the word most nearly OPPOSITE in meaning to 'profligate'.",
        "options": ["frugal", "reckless", "abundant", "generous"],
        "answer": 0,
        "explanation": (
            "'Profligate' describes reckless wastefulness, especially of money. Its antonym "
            "is 'frugal'. 'Reckless' is close to a synonym, 'abundant' describes quantity "
            "rather than spending, and 'generous' describes giving rather than waste."
        ),
        "shortcut": "The antonym of waste is thrift: 'frugal' is the standard pairing.",
        "trap": "'Generous' feels positive and is often contrasted with meanness, but meanness is not the opposite of profligacy.",
    },
    {
        "topic": "Idioms",
        "prompt": "The idiom 'to cut the Gordian knot' means to:",
        "options": [
            "resolve an intractable problem by disregarding its complexity",
            "untangle a problem patiently by examining each strand",
            "avoid a problem until circumstances resolve it",
            "share a burden equally between two parties",
        ],
        "answer": 0,
        "explanation": (
            "Alexander is said to have severed the knot rather than untie it, so the idiom "
            "means a decisive solution that bypasses the difficulty instead of resolving it "
            "step by step. Option B describes the opposite approach; C and D are unrelated."
        ),
        "shortcut": "The story is about cutting, not untying — decisive bypass, not patient analysis.",
        "trap": "B sounds like the wise alternative and is what one *should* do with a knot, which is exactly the opposite of what the idiom records.",
    },
    {
        "topic": "Para Jumbles",
        "prompt": "Arrange the following four sentences into a coherent paragraph.\n\nP. Most of them, however, were never designed to be read by anyone outside the laboratory.\nQ. The notebooks of major nineteenth-century chemists survive in considerable numbers.\nR. Reading them as literature therefore misdescribes what they are.\nS. Their abbreviations, crossings-out and private shorthands make them almost illegible to a stranger.",
        "options": ["QPSR", "QSPR", "PQSR", "QSRP"],
        "answer": 0,
        "explanation": (
            "Q introduces the survival of the notebooks. P adds the contrast about their "
            "intended audience, S explains why that matters in practice, and R draws the "
            "conclusion about reading them as literature. QPSR keeps that chain intact. "
            "QSPR separates P from the explanation it introduces; QSRP puts the conclusion "
            "before its ground; PQSR opens with a contrast that has nothing yet to contrast with."
        ),
        "shortcut": "'However' in P must follow a statement it qualifies, so P comes second; R's 'therefore' must come last.",
        "trap": "QSRP reads fluently because S elaborates on illegibility, but it strands the conclusion R before the reason for it.",
    },
    {
        "topic": "Critical Reasoning",
        "prompt": "A university reports that students who attended at least 80% of lectures scored higher on the final examination than those who attended less. It concludes that attendance improves performance.\n\nWhich of the following, if true, most seriously undermines the conclusion?",
        "options": [
            "Students who attend regularly tend to be those already most committed to the subject and most confident in their preparation",
            "Lecture attendance is recorded by a sign-in sheet that some students sign and then leave",
            "The final examination was marked anonymously",
            "Students in smaller courses attend more often than students in larger ones",
        ],
        "answer": 0,
        "explanation": (
            "The inference runs from correlation to cause. If the students who attend are "
            "already the more committed and better prepared group, attendance is a marker of "
            "prior motivation rather than its cause. Option B is a measurement problem that "
            "would inflate attendance, not reverse the inference; C makes marking fairer but "
            "says nothing about cause; D concerns course size and not the individual comparison."
        ),
        "shortcut": "Ask which option supplies a third factor that predicts both attendance and performance.",
        "trap": "B is genuinely a flaw and feels like the answer, but it only blurs the attendance measure and leaves the causal claim standing.",
    },
    {
        "topic": "Critical Reasoning",
        "prompt": "Read the argument:\n\n'The new drug must be safe: it has been prescribed to over a million patients and the manufacturer has received only a handful of complaints.'\n\nThe argument's main weakness is that it:",
        "options": [
            "treats the absence of complaints as evidence of the absence of harm, though harm is often unreported",
            "assumes that a million prescriptions were actually dispensed",
            "fails to compare the drug with any alternative treatment",
            "concludes that the drug is effective from premises about its safety",
        ],
        "answer": 0,
        "explanation": (
            "Complaints are a reporting channel, and adverse events are systematically "
            "under-reported, so a low complaint count is weak evidence of safety. Option A "
            "names that gap. B is a minor factual quibble; C is a legitimate consideration "
            "but not the stated flaw; D misdescribes the conclusion, which is about safety "
            "rather than effectiveness."
        ),
        "shortcut": "Follow the evidence chain: prescriptions to complaints to safety. The weak link is complaints.",
        "trap": "D is a real error in many arguments, but here the conclusion and the premise are both about safety, so the mismatch does not arise.",
    },
    {
        "topic": "Critical Reasoning",
        "prompt": "A study found that children who read for pleasure daily have larger vocabularies than those who do not. A commentator concludes that schools should mandate daily reading to raise vocabulary.\n\nWhich of the following is the strongest objection to the conclusion?",
        "options": [
            "Children who already have large vocabularies may find reading more rewarding and therefore read more",
            "Some children dislike reading",
            "Vocabulary is only one measure of language development",
            "Mandating an activity may reduce the pleasure associated with it",
        ],
        "answer": 0,
        "explanation": (
            "The conclusion moves from a correlation to a policy that treats reading as the "
            "cause. If vocabulary drives reading rather than the reverse, mandating reading "
            "would not deliver the gain. Option A supplies that reversed causal direction. "
            "B is about preference, C concerns measurement scope, and D is plausible but "
            "matters only if the reduced pleasure also erases the vocabulary benefit."
        ),
        "shortcut": "The policy depends on the causal arrow pointing from reading to vocabulary; look for the option that reverses it.",
        "trap": "D sounds sophisticated and is often true, but it does not deny that mandatory reading would raise vocabulary.",
    },
    {
        "topic": "Grammar",
        "prompt": "Identify the sentence that is grammatically correct.",
        "options": [
            "Scarcely had the results been published when the dispute began.",
            "Scarcely the results had been published when the dispute began.",
            "Scarcely had the results been published than the dispute began.",
            "Scarcely had the results published when the dispute began.",
        ],
        "answer": 0,
        "explanation": (
            "'Scarcely' in this inverted construction pairs with 'when', not 'than', and it "
            "requires subject-verb inversion: 'had the results been published'. Option A "
            "satisfies all three requirements. B drops the inversion, C pairs it with "
            "'than' (the partner of 'no sooner'), and D omits the auxiliary 'been', turning "
            "the passive into an active verb with the wrong sense."
        ),
        "shortcut": "Pair the openers correctly: 'scarcely ... when' and 'no sooner ... than'. Then check inversion.",
        "trap": "C is the most common error because 'than' feels natural after a comparative-sounding word; 'scarcely' is not a comparative.",
    },
    {
        "topic": "Grammar",
        "prompt": "Identify the sentence with a faulty parallel structure.",
        "options": [
            "The role requires patience, accuracy and the ability to work under pressure.",
            "The role requires patience, accuracy and working under pressure.",
            "The role requires patience, accuracy and discretion.",
            "The role requires the ability to work under pressure, to meet deadlines and to travel.",
        ],
        "answer": 0,
        "explanation": (
            "In A the first two items are abstract nouns ('patience', 'accuracy') while the "
            "third is a noun phrase with a verbal head ('the ability to work'). B makes all "
            "three items verbal or nominal in the same way, C uses three abstract nouns, and "
            "D uses three parallel infinitives. A is therefore the item whose series is not "
            "parallel in form."
        ),
        "shortcut": "List the three items on their own and compare their grammatical shape; the odd one out is the fault.",
        "trap": "B sounds clumsier than A and so looks like the error, but clumsiness is not the same as a broken parallel.",
    },
    {
        "topic": "Vocabulary",
        "prompt": "Choose the word most nearly SIMILAR in meaning to 'laconic'.",
        "options": ["terse", "lucid", "plaintive", "languid"],
        "answer": 0,
        "explanation": (
            "'Laconic' describes speech that is brief to the point of seeming curt, so "
            "'terse' is the closest synonym. 'Lucid' concerns clarity, 'plaintive' concerns "
            "sorrow, and 'languid' concerns sluggishness."
        ),
        "shortcut": "Laconia is Sparta, whose inhabitants were famous for one-line replies; the sense is brevity of speech.",
        "trap": "'Languid' shares the opening letters and a similar sound, but describes slowness rather than brevity.",
    },
    {
        "topic": "Idioms",
        "prompt": "The phrase 'to take counsel of one's fears' means to:",
        "options": [
            "let apprehension rather than judgement guide a decision",
            "seek advice from those more experienced",
            "conceal a fear from one's colleagues",
            "act cautiously after weighing the risks",
        ],
        "answer": 0,
        "explanation": (
            "To take counsel of something is to be guided by it, so taking counsel of one's "
            "fears means letting fear dictate the decision — a criticism, not a description "
            "of prudence. B reads 'counsel' as advice from others, C invents concealment, and "
            "D improves the phrase into a virtue the idiom does not grant."
        ),
        "shortcut": "'Take counsel of X' means X becomes your adviser. The idiom says fear is doing the advising.",
        "trap": "D is attractive because acting on fear can look like caution, but the idiom is a rebuke for abandoning judgement.",
    },
    {
        "topic": "Critical Reasoning",
        "prompt": "Read the argument:\n\n'Our competitors cut prices last quarter and their sales rose. We should cut prices too.'\n\nWhich of the following, if true, most weakens the argument?",
        "options": [
            "The competitor simultaneously launched a widely advertised product at the moment of the price cut",
            "Our own sales were flat over the same quarter",
            "The competitor's margins fell after the price cut",
            "Price is one of several factors that customers consider",
        ],
        "answer": 0,
        "explanation": (
            "The recommendation imports a causal claim from a single observation. If the "
            "competitor launched a well-advertised product at the same time, the sales rise "
            "may owe to the launch and not the price. Option A supplies that rival cause. "
            "B is consistent with needing a response; C concerns profitability after the "
            "fact; D is a general truth that leaves the inference untouched."
        ),
        "shortcut": "Two things changed at once in the competitor's quarter. Find the option that names the second change.",
        "trap": "D sounds like a sensible caveat but does not show that the price cut failed to work.",
    },
    {
        "topic": "Critical Reasoning",
        "prompt": "A government claims its literacy programme works because districts that adopted it saw reading scores rise by 6 points, against a national rise of 2 points.\n\nWhich of the following is the most important further question to ask before accepting the claim?",
        "options": [
            "Whether the adopting districts were already improving faster than the rest of the country before the programme began",
            "How much the programme cost per district",
            "Whether teachers in the adopting districts supported the programme",
            "Whether the 6-point rise was statistically significant within those districts",
        ],
        "answer": 0,
        "explanation": (
            "The design compares districts that chose to adopt with those that did not, which "
            "is not a controlled comparison unless the groups were on the same trajectory "
            "beforehand. If the adopters were already improving faster, the 4-point "
            "difference is selection rather than effect. B and C are relevant to feasibility "
            "and implementation, not to the inference; D matters but cannot rescue a design "
            "whose groups were already diverging."
        ),
        "shortcut": "Self-selected adopters need a pre-existing trend check; that is the assumption behind the comparison.",
        "trap": "D is a real statistical requirement and often the right answer in other arguments, but significance within a group does not address the comparison problem.",
    },
    {
        "topic": "Vocabulary",
        "prompt": "Choose the word most nearly OPPOSITE in meaning to 'assiduous'.",
        "options": ["negligent", "diligent", "persistent", "cautious"],
        "answer": 0,
        "explanation": (
            "'Assiduous' means showing great care and persistence in attending to a task, so "
            "its opposite is 'negligent'. 'Diligent' is a near synonym, 'persistent' names "
            "only the continuity rather than the care, and 'cautious' concerns risk rather "
            "than effort."
        ),
        "shortcut": "Assiduous and diligent are close enough to be interchangeable; an antonym question needs the other end of the scale.",
        "trap": "'Persistent' shares one component of the meaning and is often mistaken for the opposite simply because it sounds less positive.",
    },
]


def build(n):
    """Return the 30 VARC items for paper n."""
    items = []
    rc_index = 0
    for passage, qs in RC_SETS:
        for q in qs:
            rc_index += 1
            items.append({
                "id": f"f{n}-varc-{len(items) + 1:02d}",
                "section": "VARC",
                "qtype": "mcq",
                "topic": q["topic"],
                "difficulty": "exam-plus",
                "prompt": q["prompt"],
                "passage": passage,
                "options": list(q["options"]),
                "answer": q["answer"],
                "explanation": q["explanation"],
                "tags": [q["topic"]],
                "shortcut": q["shortcut"],
                "trap": q["trap"],
            })
    for q in STANDALONE:
        items.append({
            "id": f"f{n}-varc-{len(items) + 1:02d}",
            "section": "VARC",
            "qtype": "mcq",
            "topic": q["topic"],
            "difficulty": "exam-plus",
            "prompt": q["prompt"],
            "options": list(q["options"]),
            "answer": q["answer"],
            "explanation": q["explanation"],
            "tags": [q["topic"]],
            "shortcut": q["shortcut"],
            "trap": q["trap"],
        })
    return items


if __name__ == "__main__":
    items = build(1)
    print(f"{len(items)} VARC items "
          f"({sum(1 for i in items if i.get('passage'))} with a passage)")
    for i in items:
        print(f"  {i['id']:14} {i['topic'][:24]:24} {i['prompt'][:50]}")
