# -*- coding: utf-8 -*-
"""Option-set revision for Daily RC passages rc41-rc44.

Same repair as the earlier revise_* modules: the key was authored as a full
clause carrying the argument and the distractors as fragments, so the key was
almost always the longest option. Only the option sets and explanations change
here. Passages, questions, question types, answer positions and the correct
answer's meaning are untouched.

Applied by tools/daily_rc/assemble.py, keyed by (passage id, question index).
"""

REVISIONS = {

# ---------------------------------------------------------------- rc41
('rc41', 0): dict(
    options=[
        "yield measures are simply wrong and should be replaced by loss measures",
        "production is the only stage worth measuring and worth funding properly",
        "losses after harvest go uncounted and unowned, so they lose out",
        "farmers are chiefly responsible for the post-harvest losses in a chain",
    ],
    answer=2,
    why=("The final paragraph states the conclusion and explicitly declines to say yields do not "
         "matter: the case for storage cannot be made in the language of yield and will lose every "
         "budget argument to a measure that can be reported. The passage attributes the neglect to "
         "ownership and measurement, not to farmers' conduct."),
),
('rc41', 1): dict(
    options=[
        "one loses at harvest and storage, the other at retail and home",
        "cold chains themselves are the main cause of household food waste",
        "percentages are always misleading when they cross national borders",
        "some crops are worth more than others and so are counted differently",
    ],
    answer=0,
    why=("The second paragraph contrasts post-harvest losses where cold chains are thin with "
         "downstream discard where they are reliable. The location of the loss within the chain is "
         "what determines which intervention would help, so the same percentage describes two "
         "different problems."),
),
('rc41', 2): dict(
    options=[
        "wholesalers are dishonest about the produce that spoils in transit",
        "storage is expensive, so nobody is willing to pay for it in advance",
        "nobody in the chain cares whether food is wasted or reaches a plate",
        "measurement follows responsibility, so losses between vanish",
    ],
    answer=3,
    why=("The preceding sentence describes a loss that 'falls between' the farmer, transporter, "
         "wholesaler and retailer, each of whom can plausibly call it somebody else's. The claim "
         "links accountability to record-keeping, not to dishonesty or indifference."),
),
('rc41', 3): dict(
    options=[
        "measures the gap between grown and eaten, with a named owner",
        "criticises the staff of the government warehouses for the spoilage",
        "builds more warehouses without first measuring the losses involved",
        "raises yields further, so that the total available outweighs the loss",
    ],
    answer=0,
    why=("The passage's prescription is a statistic for the gap between what is grown and what is "
         "eaten, 'with an owner', so that storage investment can compete in a budget argument. The "
         "last option is the measure that already wins and hides the problem."),
),
('rc41', 4): dict(
    options=[
        "a pointed observation about how unmeasured facts stay unconnected",
        "a prediction that the district will face a famine within the decade",
        "an expression of outrage at the conduct of the storage agencies",
        "a criticism of cities for consuming what the countryside grows",
    ],
    answer=0,
    why=("The sentence describes two facts that coexist without being linked by any statistic: the "
         "most efficient farm and the emptiest plate. It is analytic in tone, not indignant, "
         "predictive or directed at urban consumers."),
),

# ---------------------------------------------------------------- rc42
('rc42', 0): dict(
    options=[
        "the most confident speakers should be silenced in committee",
        "written estimates should replace discussion in a committee entirely",
        "like-minded groups drift to extremes, and design is the remedy",
        "committees are less reliable than asking any single individual",
    ],
    answer=2,
    why=("The final paragraph generalises the claim and names design as the work: a group of able "
         "people with a shared inclination produces an answer no member would have given alone. The "
         "passage does not say individuals are better, and it treats written estimates as one "
         "countermeasure rather than a replacement for discussion."),
),
('rc42', 1): dict(
    options=[
        "the question put to the group is usually ambiguous or badly framed",
        "members are unwilling to disagree with one another in the room",
        "the most confident speaker dominates and anchors the discussion",
        "arguments for the shared inclination are easier to generate",
    ],
    answer=3,
    why=("The passage attributes the shift to the availability of arguments and to members updating on "
         "them, explicitly denying stupidity. The third option is a related but different mechanism, "
         "which the passage addresses separately through the anchoring countermeasure."),
),
('rc42', 2): dict(
    options=[
        "correlated errors cancel out when they are aggregated across members",
        "diversity of background guarantees that the group answer is correct",
        "aggregation needs independent errors, and decorrelation restores that",
        "procedures are more reliable than people and should always be preferred",
    ],
    answer=2,
    why=("The aggregation argument assumes independent judgments. The passage's phrase 'which for an "
         "aggregation device is the same thing' links decorrelation to the device working as "
         "intended. The first option states the opposite of how correlated errors behave."),
),
('rc42', 3): dict(
    options=[
        "ratings recorded before discussion, plus an outsider with a vote",
        "let the most senior panellist lead the discussion and shape it",
        "discuss until the panel reaches a consensus on every candidate",
        "hire more experienced panellists who have rated candidates before",
    ],
    answer=0,
    why=("Both are procedural countermeasures the passage names: written estimates collected before "
         "discussion so the group cannot anchor, and an added member with a different disposition "
         "who also has a vote. Neither makes the group wiser; both reduce correlation."),
),
('rc42', 4): dict(
    options=[
        "procedures matter more than people in every institutional context",
        "committees cannot be improved and should be replaced by individuals",
        "the remedies are disappointing in appearance but necessary in fact",
        "effective design is dull and structural, hence neglected",
    ],
    answer=3,
    why=("The pairing explains why the effective remedy loses out: it offers no opportunity to improve "
         "persons, so it is unglamorous and easy to skip. That is an observation about "
         "attractiveness, not regret or a universal claim about procedures."),
),

# ---------------------------------------------------------------- rc43
('rc43', 0): dict(
    options=[
        "digital services should be provided free to users by the state",
        "consent is unnecessary and should be removed from digital regulation",
        "consent regimes favour whoever can obtain it, so cap collection",
        "users should read the terms and conditions before they agree to them",
    ],
    answer=2,
    why=("The third paragraph names the structural bias towards the moment of agreement, and the "
         "fourth the alternative: a rule about the collection rather than the permission. The passage "
         "concedes that consent provides 'not nothing', so removing it overstates the case, and it "
         "does not blame users for not reading."),
),
('rc43', 1): dict(
    options=[
        "the user may decline in theory but cannot afford to in fact",
        "the interface hides the refusal button somewhere in a submenu",
        "refusing to consent is illegal under the current data regime",
        "the terms and conditions never mention that refusal is possible",
    ],
    answer=0,
    why=("The preceding clause gives the reason: a service that is the only way to reach a group of "
         "friends or complete a mandatory transaction. What is missing is a real alternative, not a "
         "control on the screen or a legal prohibition."),
),
('rc43', 2): dict(
    options=[
        "users cannot tell the two firms apart when they use either service",
        "both firms in fact behave in exactly the same way towards users",
        "both obtain consent, and nothing in the regime rewards restraint",
        "the law requires firms to collect as much data as they can obtain",
    ],
    answer=2,
    why=("The regime's only test is the agreement, which both firms can satisfy equally well. The "
         "point is the absence of any instrument that distinguishes restraint from collection, not "
         "identical conduct or the limits of user perception."),
),
('rc43', 3): dict(
    options=[
        "the two measures are equivalent because both limit what is collected",
        "neither measure would change anything about what a firm collects",
        "the clearer consent screen, since users would then understand the terms",
        "the purpose-based cap, since it constrains collection, not permission",
    ],
    answer=3,
    why=("The passage's alternative is precisely 'a rule about the collection rather than the "
         "permission', and it argues that a clearer screen leaves the structural bias intact because "
         "the firm still only needs to obtain consent."),
),
('rc43', 4): dict(
    options=[
        "doubting the alternative and preferring consent after all the concessions",
        "refusing to judge between the two regimes and leaving it to the reader",
        "conceding its unattractiveness but still preferring it on effectiveness",
        "convinced that elegance is the most important property a rule can have",
    ],
    answer=2,
    why=("The concessions are followed immediately by 'It also has the advantage of applying to the "
         "cases that consent cannot reach'. The rhetoric gives ground on presentation and holds firm "
         "on substance, which is a preference, not a doubt."),
),

# ---------------------------------------------------------------- rc44
('rc44', 0): dict(
    options=[
        "certification is the complete answer to the training gap in every occupation",
        "workers should pay for all of their own training through lower wages",
        "the gap sits in uncertified work, which a levy bypasses rather than solves",
        "firms should stop training workers and should hire only those already trained",
    ],
    answer=2,
    why=("The third and fourth paragraphs carry the argument: the occupations that would benefit most "
         "are those where the skill is hardest to certify, which is exactly where neither party has "
         "an incentive to pay, and the industry levy 'does not solve' the problem but bypasses it."),
),
('rc44', 1): dict(
    options=[
        "certification costs money, and firms avoid paying for it wherever they can",
        "its worker cannot prove the skill elsewhere, so has less bargaining power",
        "the occupation is more valuable than a certified occupation of the same grade",
        "it pays lower wages than certified employers and keeps the difference",
    ],
    answer=1,
    why=("The passage explains that the next employer 'has to take the skill on trust' and will not pay "
         "until it has been demonstrated. The capture comes from the worker's weak outside option, not "
         "from a lower wage paid by the training firm."),
),
('rc44', 2): dict(
    options=[
        "asymmetry that protects the firm deters the worker from investing",
        "workers leave for other firms anyway once the training is complete",
        "training is simply too expensive for a firm in a low-margin occupation",
        "firms are short-sighted and discount any return that arrives later on",
    ],
    answer=0,
    why=("The passage states the puzzle and its resolution in a single sentence: the worker's weak "
         "outside position reduces her willingness to invest her own time, which reduces the return "
         "that the firm would otherwise capture."),
),
('rc44', 3): dict(
    options=[
        "a sector levy funding places across employers, whoever hires",
        "a requirement that care workers pay for their own training up front",
        "a national written test that certifies care workers' main skills",
        "a subsidy paid to each individual firm that agrees to train staff",
    ],
    answer=0,
    why=("The passage's successful cases are industry-level levies that internalise the externality "
         "across the pool of employers. The third option is the certification route the passage warns "
         "may shift training towards what can be tested and away from the job."),
),
('rc44', 4): dict(
    options=[
        "indifferent to certification and saying nothing about whether it works",
        "hostile, treating certification as a device employers use to exclude",
        "qualified: useful where a skill can be tested, risky where it cannot",
        "wholly supportive, treating certification as the answer in every trade",
    ],
    answer=2,
    why=("The passage says certification 'helps where the skill can be described in a test' and warns "
         "that elsewhere it becomes a poor proxy that employers screen on. That is a conditional "
         "endorsement, not hostility, indifference or unconditional support."),
),

}
