# -*- coding: utf-8 -*-
"""Paragraph-jumble authoring record, sets 6-10.

Same contract as sets_01_05: sentences in CORRECT order plus a scramble
permutation p. p is assigned by rebalance.py, so it is a placeholder here and
the key is never typed by hand.

Themes are deliberately disjoint from sets 1-5 and from the shipped RC banks:
cities, medicine, law, ecology, schooling.
"""

SETS = {}

SETS[6] = dict(
    title="Cities and space",
    subtitle="Rent, commuting, zoning, and who a street is for",
    items=[
        dict(
            correct=[
                "A city is usually described as a place where people live close together, and its "
                "characteristic product is the price of that closeness.",
                "Rent is therefore not a tax on housing; it is a tax on access, and it rises with "
                "everything that makes the access worth having.",
                "This is why a new railway line can make the people it was built for worse off, "
                "since it improves the access and the landlord collects the improvement.",
                "The infrastructure and the displacement are the same event, which is what the "
                "objection to new transit keeps discovering.",
            ],
            p=[0, 2, 1, 3],
            why="{0} states the product; 'therefore' in {1} renames rent as a tax on access, which "
                "the closing clauses of {2} and {3} both rely on. 'This is why a new railway line' "
                "in {2} needs {1}'s claim that rent rises with access, and {3} generalises it.",
        ),
        dict(
            correct=[
                "Zoning is written as a rule about buildings, and it operates as a rule about "
                "people.",
                "A height limit does not merely cap a roof; it caps the number of households who can "
                "live within walking distance of a station.",
                "The people excluded are never named in the ordinance, which is what makes the "
                "exclusion durable.",
                "Reform that argues about architecture therefore loses the argument it thinks it is "
                "having.",
            ],
            p=[0, 2, 3, 1],
            why="'A height limit does not merely cap a roof' in {1} converts the opening claim about "
                "buildings into a claim about people. 'The people excluded' in {2} requires {1}'s "
                "households, and 'therefore' in {3} closes on the wrong argument.",
        ),
        dict(
            correct=[
                "A commute is usually modelled as a cost to be minimised, and it is also a price "
                "people pay for something they want.",
                "The household that moves further out is not confused about the arithmetic; it is "
                "buying space with time, at a rate it has chosen.",
                "This is why schemes that shorten journeys sometimes increase them, as the saving is "
                "spent on distance rather than on leisure.",
                "Travel time is therefore a budget, and budgets get spent.",
            ],
            p=[1, 0, 2, 3],
            why="'The household that moves further out' in {1} instances the price in {0}. 'This is "
                "why schemes that shorten journeys' in {2} needs the spending behaviour of {1}, and "
                "'therefore' in {3} names the budget only after it has been shown being spent.",
        ),
        dict(
            correct=[
                "Public space is defended as a good that everyone owns, and ownership without "
                "maintenance is a description of neglect.",
                "A square that nobody is paid to clean is not equally available to everyone; it is "
                "available to whoever can tolerate it.",
                "The equality is therefore formal, and the maintenance budget is what makes it real "
                "or not.",
                "This is why the argument about benches and toilets is an argument about who the "
                "city is for.",
            ],
            p=[1, 2, 3, 0],
            why="'A square that nobody is paid to clean' in {1} tests the ownership claim in {0}. "
                "'The equality is therefore formal' in {2} draws the conclusion, and 'This is why' "
                "in {3} needs {2}'s distinction between formal and real.",
        ),
        dict(
            correct=[
                "A neighbourhood is usually said to change when new people arrive, and the arrivals "
                "are rarely the cause.",
                "What changes is the price of being there, and a price change moves people out as "
                "surely as a demolition does.",
                "This is why a district can lose its poorer residents while gaining no new buildings "
                "at all.",
                "The mechanism is money rather than people, and arguments that blame the newcomers "
                "are arguments about the wrong noun.",
            ],
            p=[2, 0, 1, 3],
            why="'What changes is the price' in {1} corrects the arrival story in {0}. 'This is why "
                "a district can lose its poorer residents' in {2} needs {1}'s claim that price "
                "moves people out, and {3} names the wrong noun last.",
        ),
        dict(
            correct=[
                "A road is designed for a speed, and the speed is a decision that the design then "
                "enforces on everyone who uses it.",
                "Drivers do not choose to go fast on a wide straight road; they read the road and "
                "comply with it.",
                "This is why a signpost lowers speeds less than a narrower lane does, and why "
                "engineers reach for paint before they reach for law.",
                "Blame is therefore the least useful variable in a collision, and the geometry is "
                "the most useful one.",
            ],
            p=[2, 0, 3, 1],
            why="'Drivers do not choose to go fast' in {1} instances the enforcement in {0}. 'This is "
                "why a signpost lowers speeds less' in {2} needs {1}'s point that drivers read the "
                "road, and 'therefore' in {3} closes on geometry.",
        ),
        dict(
            correct=[
                "Housing is treated as an asset by everyone who owns one and as a cost by everyone "
                "who does not, and the same object cannot be both without conflict.",
                "Policy that pleases the first group raises the price the second group pays, which is "
                "not a failure of the policy but its content.",
                "This is why the debate repeats: each side is describing a real effect and calling "
                "it the whole effect.",
                "The disagreement is therefore about which group a government is willing to "
                "disappoint.",
            ],
            p=[2, 1, 0, 3],
            why="'Policy that pleases the first group' in {1} takes up the two groups named in {0}. "
                "'This is why the debate repeats' in {2} needs {1}'s claim that the two effects are "
                "one mechanism, and 'therefore' in {3} closes on the choice.",
        ),
        dict(
            correct=[
                "A slum is usually defined by what it lacks, and it is better defined by what it has "
                "organised without help.",
                "Water, security and credit in such a place are supplied by arrangements that no "
                "municipality wrote and no survey records.",
                "This is why clearance destroys more than it replaces: the buildings are the visible "
                "part of a system whose valuable part is invisible.",
                "Rehousing on the same site therefore reproduces the buildings and loses the "
                "arrangements.",
            ],
            p=[2, 3, 0, 1],
            why="'Water, security and credit' in {1} instances what has been organised without help "
                "in {0}. 'This is why clearance destroys more than it replaces' in {2} needs {1}'s "
                "invisible system, and 'therefore' in {3} closes on the loss.",
        ),
        dict(
            correct=[
                "A map is a decision about what to leave out, and the leaving out is what makes it "
                "usable.",
                "A street map that showed every tree and doorway would be accurate and worthless, "
                "because the reader could not find the street.",
                "This is why the same city needs several maps, and why none of them is wrong.",
                "The argument about which map is correct is therefore an argument about which journey "
                "is being made.",
            ],
            p=[2, 1, 3, 0],
            why="'A street map that showed every tree' in {1} tests the leaving-out claim in {0}. "
                "'This is why the same city needs several maps' in {2} needs {1}'s demonstration "
                "that accuracy can be useless, and 'therefore' in {3} closes on the journey.",
        ),
        dict(
            correct=[
                "A city's budget is usually read as a statement of priorities, and it is more "
                "accurately a statement of obligations already entered into.",
                "Pensions, debt service and contracts consume the revenue before any priority is "
                "chosen, which leaves the discretionary part small and politically loud.",
                "This is why the argument in a council chamber is so often about a fraction of the "
                "total, and why it is conducted as though it were the whole.",
                "The budget that matters is therefore the one written years earlier, by people who "
                "have left office.",
            ],
            p=[2, 3, 1, 0],
            why="'Pensions, debt service and contracts' in {1} instances the obligations of {0}. "
                "'This is why the argument in a council chamber' in {2} needs {1}'s small "
                "discretionary part, and 'therefore' in {3} closes on the earlier budget.",
        ),
    ],
)

SETS[7] = dict(
    title="Medicine and evidence",
    subtitle="Screening, trials, and what a diagnosis settles",
    items=[
        dict(
            correct=[
                "A screening test is offered to people who feel well, which changes what a positive "
                "result means.",
                "In a population where the condition is rare, most positives are false, however good "
                "the test is.",
                "This is why the same test that is useful in a clinic is harmful in a campaign: the "
                "clinic was already selecting for people likely to have it.",
                "The arithmetic of prevalence therefore decides the value of the test, and prevalence "
                "is not a property of the test.",
            ],
            p=[0, 2, 1, 3],
            why="'In a population where the condition is rare' in {1} follows from screening the "
                "well in {0}. 'This is why the same test' in {2} needs {1}'s false positives, and "
                "'therefore' in {3} separates the test from the prevalence it is being judged on.",
        ),
        dict(
            correct=[
                "A placebo effect is usually described as the power of belief, and it is better "
                "described as the power of the ritual surrounding the belief.",
                "The injection, the white coat and the careful questioning do work that the pill does "
                "not, and the work is real.",
                "This is why a trial that compares a drug with nothing measures the ritual as well as "
                "the drug.",
                "The control arm is therefore not an absence of treatment; it is a different "
                "treatment, given without the ingredient under test.",
            ],
            p=[0, 2, 3, 1],
            why="'The injection, the white coat' in {1} instances the ritual of {0}. 'This is why a "
                "trial that compares a drug with nothing' in {2} needs {1}'s claim that the ritual "
                "is real, and 'therefore' in {3} renames the control arm.",
        ),
        dict(
            correct=[
                "An antibiotic is a shared resource in a way that a painkiller is not, because every "
                "course taken by one patient changes the bacteria available to the next.",
                "The individual prescription is therefore rational and the aggregate is ruinous, "
                "which is the structure of every commons.",
                "This is why stewardship is urged on doctors who have no reason to restrain "
                "themselves for a single patient.",
                "The appeal is made to the wrong party, and it works anyway, because doctors are also "
                "patients.",
            ],
            p=[1, 0, 2, 3],
            why="'The individual prescription is therefore rational' in {1} draws on the shared-"
                "resource claim in {0}. 'This is why stewardship is urged' in {2} needs {1}'s "
                "aggregate ruin, and {3} qualifies the appeal only after it has been described.",
        ),
        dict(
            correct=[
                "A diagnosis is usually received as an explanation, and it is more accurately a "
                "classification.",
                "A name groups a patient with others who share features, and the grouping predicts "
                "some things and not others.",
                "This is why two people with the same diagnosis can need different treatments, and "
                "why the name feels like a promise it cannot keep.",
                "The clinician treats the patient and the file treats the category, which is the "
                "distinction that gets lost in the conversation.",
            ],
            p=[1, 2, 3, 0],
            why="'A name groups a patient with others' in {1} defines the classification of {0}. "
                "'This is why two people with the same diagnosis' in {2} needs {1}'s partial "
                "prediction, and {3} closes on the file versus the patient.",
        ),
        dict(
            correct=[
                "A clinical trial is designed to answer one question well, and the question is chosen "
                "before the data exist.",
                "The choice is a judgement about which outcome matters, and it is made by people who "
                "are not the patients.",
                "This is why a drug can succeed on the measure and fail in the clinic without either "
                "result being wrong.",
                "The trial was therefore never a test of whether the drug helps; it was a test of "
                "whether it moves the number.",
            ],
            p=[2, 0, 1, 3],
            why="'The choice is a judgement' in {1} expands the chosen question in {0}. 'This is why "
                "a drug can succeed on the measure' in {2} needs {1}'s point about who chooses, and "
                "'therefore' in {3} closes on the number.",
        ),
        dict(
            correct=[
                "A surgeon's caseload is usually read as evidence of skill, and it is also a product "
                "of referral.",
                "The colleagues who send the difficult cases to one theatre are creating the very "
                "statistic that is then cited as proof.",
                "This is why outcome tables rank hospitals by the patients they receive as much as by "
                "the care they give.",
                "Adjusting for severity is therefore an attempt to undo a selection that the ranking "
                "itself provoked.",
            ],
            p=[3, 0, 2, 1],
            why="'The colleagues who send the difficult cases' in {1} instances the referral in {0}. "
                "'This is why outcome tables rank hospitals' in {2} needs {1}'s created statistic, "
                "and 'therefore' in {3} closes on the adjustment.",
        ),
        dict(
            correct=[
                "A side effect is counted only if someone notices it, and noticing is unevenly "
                "distributed across the population.",
                "A symptom that a patient cannot name is unlikely to reach a form, which is why the "
                "record is quieter than the experience.",
                "This is why the listed risks are a record of what was looked for, and the unlisted "
                "ones are a record of what was not.",
                "Absence from the leaflet is therefore evidence about the surveillance, not about the "
                "drug.",
            ],
            p=[2, 1, 0, 3],
            why="'A symptom that a patient cannot name' in {1} explains the uneven noticing in {0}. "
                "'This is why the listed risks' in {2} needs {1}'s quiet record, and 'therefore' in "
                "{3} closes on surveillance.",
        ),
        dict(
            correct=[
                "Medical evidence is usually graded by the design of the study, and the grading "
                "assumes that a better design answers a more useful question.",
                "A large trial of the wrong outcome answers that outcome precisely and the patient's "
                "question not at all.",
                "This is why a guideline can be well evidenced and still guide badly: the evidence "
                "was assembled around what could be measured.",
                "The hierarchy of designs is therefore a hierarchy of reliability, not of relevance.",
            ],
            p=[3, 2, 0, 1],
            why="'A large trial of the wrong outcome' in {1} tests the assumption in {0}. 'This is "
                "why a guideline can be well evidenced' in {2} needs {1}'s precise wrong answer, and "
                "'therefore' in {3} separates reliability from relevance.",
        ),
        dict(
            correct=[
                "A patient's account of their own body is treated as a symptom report rather than as "
                "evidence, which is a strange arrangement.",
                "The person is the only instrument that has been present throughout, and the "
                "instrument is discounted for being subjective.",
                "This is why conditions that no test detects are dismissed for years and then "
                "recognised in a rush when a test is invented.",
                "The recognition follows the instrument, which tells you what the dismissal was "
                "about.",
            ],
            p=[2, 1, 3, 0],
            why="'The person is the only instrument' in {1} develops the strange arrangement in {0}. "
                "'This is why conditions that no test detects' in {2} needs {1}'s discounted "
                "instrument, and {3} closes on what the dismissal was about.",
        ),
        dict(
            correct=[
                "A hospital is judged on waiting times, and the wait is partly produced by the "
                "judgement.",
                "A patient who is admitted quickly leaves the queue, so the measured wait belongs to "
                "those who were not admitted.",
                "This is why an emergency department can improve its figures by admitting more people "
                "and harm them by doing so.",
                "The number is therefore a description of the queue rather than of the care, and the "
                "queue is a decision.",
            ],
            p=[3, 2, 1, 0],
            why="'A patient who is admitted quickly leaves the queue' in {1} explains how the wait is "
                "produced in {0}. 'This is why an emergency department can improve its figures' in "
                "{2} needs {1}'s surviving queue, and 'therefore' in {3} closes.",
        ),
    ],
)

SETS[8] = dict(
    title="Law and responsibility",
    subtitle="Evidence, deterrence, and where blame stops",
    items=[
        dict(
            correct=[
                "A confession is treated as the strongest evidence available, and it is the weakest, "
                "because it is the only kind that can be manufactured by the interrogation.",
                "A witness who lies can be cross-examined against the record; a person who has been "
                "persuaded of their own guilt has no record to offer.",
                "This is why the safeguards around interrogation matter more than the safeguards "
                "around testimony, though the rules are usually written the other way.",
                "The evidence that requires least corroboration is therefore the evidence that most "
                "requires it.",
            ],
            p=[0, 2, 1, 3],
            why="'A witness who lies can be cross-examined' in {1} explains the contrast drawn in "
                "{0}. 'This is why the safeguards around interrogation' in {2} needs {1}'s point "
                "that a manufactured confession has no record, and 'therefore' in {3} closes.",
        ),
        dict(
            correct=[
                "Deterrence is usually modelled as a calculation about punishment, and the "
                "calculation is done by people who are not calculating.",
                "Most offences that reach a court are committed in a state where the consequences are "
                "not being weighed at all.",
                "This is why certainty of detection moves behaviour more than severity does: "
                "certainty is visible at the moment of decision and severity is not.",
                "The policy that follows is therefore about policing rather than sentencing, which is "
                "not where the political argument is.",
            ],
            p=[0, 2, 3, 1],
            why="'Most offences that reach a court' in {1} tests the calculation assumed in {0}. "
                "'This is why certainty of detection' in {2} needs {1}'s state of not weighing, and "
                "'therefore' in {3} closes on the mismatch with politics.",
        ),
        dict(
            correct=[
                "A company cannot intend anything, and the law attributes intention to it by "
                "borrowing the intention of an officer.",
                "The borrowing works while one person is responsible and fails as soon as "
                "responsibility is distributed, which is the normal condition of a large firm.",
                "This is why serious failures are prosecuted against the organisation as a whole and "
                "why that route is so rarely used.",
                "Criminal responsibility is therefore designed for a single mind, and the modern firm "
                "has none.",
            ],
            p=[1, 0, 2, 3],
            why="'The borrowing works while one person is responsible' in {1} develops the "
                "attribution in {0}. 'This is why serious failures are prosecuted' in {2} needs "
                "{1}'s distributed responsibility, and 'therefore' in {3} closes on the single mind.",
        ),
        dict(
            correct=[
                "A jury is defended as a check on the state, and it is also a check on the law's "
                "claim to be predictable.",
                "Twelve people who do not know the precedent can acquit where the precedent points to "
                "conviction, and the acquittal cannot be appealed.",
                "This is why the same evidence can produce different verdicts in two towns without "
                "either jury being perverse.",
                "The unpredictability is therefore the price of the check, and reformers who want both "
                "are asking for two things that cancel.",
            ],
            p=[1, 2, 3, 0],
            why="'Twelve people who do not know the precedent' in {1} instances the second check in "
                "{0}. 'This is why the same evidence can produce different verdicts' in {2} needs "
                "{1}'s unappealable acquittal, and 'therefore' in {3} closes on the cancellation.",
        ),
        dict(
            correct=[
                "A statute is written in general terms and applied to a particular case, and the "
                "distance between the two is closed by discretion.",
                "Discretion is therefore not an exception to the rule; it is the mechanism by which "
                "the rule reaches the facts.",
                "This is why rules that leave no discretion do not produce consistency, they produce "
                "absurdity at the edges.",
                "The demand for a rule without discretion is therefore a demand for a law that has "
                "stopped working.",
            ],
            p=[2, 0, 1, 3],
            why="'Discretion is therefore not an exception' in {1} renames the closing device in {0}. "
                "'This is why rules that leave no discretion' in {2} needs {1}'s mechanism, and "
                "'therefore' in {3} closes on the demand.",
        ),
        dict(
            correct=[
                "A victim's testimony is evidence about an event and also about the person giving it, "
                "and the two cannot be separated at trial.",
                "The court is asked to believe the account and to assess the witness, and the second "
                "task contaminates the first.",
                "This is why procedure spends so much effort on the manner of questioning and so "
                "little on the content of the answer.",
                "The scepticism that protects the accused is therefore the same scepticism that makes "
                "reporting costly.",
            ],
            p=[3, 0, 2, 1],
            why="'The court is asked to believe the account' in {1} expands the inseparable pair in "
                "{0}. 'This is why procedure spends so much effort' in {2} needs {1}'s contamination, "
                "and 'therefore' in {3} closes on the shared scepticism.",
        ),
        dict(
            correct=[
                "A liability rule is usually justified by the incentive it creates, and the incentive "
                "is weaker than the justification assumes.",
                "A firm that is insured against the loss has no reason to avoid it, and a firm that "
                "cannot pay has none either.",
                "This is why the doctrine keeps returning to who was in the best position to know, "
                "which is a question about information rather than about fault.",
                "The efficient rule is therefore the one that reaches the party who could have found "
                "out, and blame is a by-product.",
            ],
            p=[2, 1, 0, 3],
            why="'A firm that is insured against the loss' in {1} tests the incentive in {0}. 'This is "
                "why the doctrine keeps returning' in {2} needs {1}'s weak incentive, and "
                "'therefore' in {3} closes on information rather than fault.",
        ),
        dict(
            correct=[
                "A precedent binds because it was decided, not because it was right, which is the "
                "whole of its authority and none of its merit.",
                "The value of that arrangement is that people can plan, and planning requires the rule "
                "to hold even when a later court would have written it differently.",
                "This is why overturning a precedent is expensive in a way that deciding it was never "
                "cheap.",
                "The cost of the mistake is therefore paid by everyone who arranged their affairs "
                "around it, long after the court has moved on.",
            ],
            p=[3, 2, 0, 1],
            why="'The value of that arrangement' in {1} explains the authority in {0}. 'This is why "
                "overturning a precedent is expensive' in {2} needs {1}'s planning, and 'therefore' "
                "in {3} closes on who pays.",
        ),
        dict(
            correct=[
                "A right to silence is often defended as a protection of the innocent, and it protects "
                "the guilty at least as well.",
                "That is not an objection, because a protection that could be aimed is not a "
                "protection.",
                "This is why the argument for the right is always about the cases it saves and never "
                "about the cases it costs.",
                "The counting is therefore deliberate, and a proposal to improve the ratio is a "
                "proposal to abolish the right.",
            ],
            p=[2, 1, 3, 0],
            why="'That is not an objection' in {1} answers the point made in {0}. 'This is why the "
                "argument for the right' in {2} needs {1}'s indiscriminate protection, and "
                "'therefore' in {3} closes on the counting.",
        ),
        dict(
            correct=[
                "A regulator is created to be independent of the industry, and it is staffed by people "
                "who learned the industry.",
                "Expertise is the qualification for the job and the reason the job is hard to do "
                "impartially.",
                "This is why capture is not corruption: nobody has to be bribed for the regulator to "
                "share the assumptions of the regulated.",
                "The independence that was written into the statute is therefore a legal fact that the "
                "recruitment advert has already qualified.",
            ],
            p=[3, 2, 1, 0],
            why="'Expertise is the qualification' in {1} draws out the tension in {0}. 'This is why "
                "capture is not corruption' in {2} needs {1}'s shared assumptions, and 'therefore' in "
                "{3} closes on the recruitment advert.",
        ),
    ],
)

SETS[9] = dict(
    title="Ecology and the commons",
    subtitle="Carbon, conservation, and the arithmetic of shared resources",
    items=[
        dict(
            correct=[
                "The atmosphere is a commons, and a commons is not destroyed by wickedness but by "
                "arithmetic.",
                "Each actor's contribution is small enough to be invisible to that actor and large "
                "enough, in aggregate, to matter to everyone.",
                "This is why moral exhortation fails and a price sometimes works: the price makes the "
                "invisible contribution visible at the moment of the decision.",
                "The problem was never that people did not care; it is that caring was not a unit of "
                "account.",
            ],
            p=[0, 2, 1, 3],
            why="'Each actor's contribution is small enough' in {1} spells out the arithmetic in {0}. "
                "'This is why moral exhortation fails' in {2} needs {1}'s invisibility, and {3} "
                "closes by naming the missing unit of account.",
        ),
        dict(
            correct=[
                "A carbon price is usually criticised for being too low, and the criticism concedes "
                "the argument it is trying to win.",
                "A price that is low enough to be politically possible is low enough to change very "
                "little, which is why the instrument is adopted.",
                "This is why the policy's weakness is not a design flaw but its condition of "
                "survival.",
                "The serious question is therefore about what else the revenue can do, not about "
                "whether the price is high.",
            ],
            p=[0, 2, 3, 1],
            why="'A price that is low enough to be politically possible' in {1} develops the criticism "
                "in {0}. 'This is why the policy's weakness' in {2} needs {1}'s condition of "
                "adoption, and 'therefore' in {3} redirects the question.",
        ),
        dict(
            correct=[
                "A protected area is drawn on a map and administered by an office, and the species "
                "inside it do not recognise the boundary.",
                "A reserve that is too small to hold a breeding population is a museum with an "
                "entrance fee.",
                "This is why the size of a reserve matters more than the number of them, and why the "
                "political appeal of many small ones is a problem.",
                "The map is therefore a claim about habitat, and the claim is testable only by the "
                "animals.",
            ],
            p=[1, 0, 2, 3],
            why="'A reserve that is too small' in {1} tests the boundary claim in {0}. 'This is why "
                "the size of a reserve matters' in {2} needs {1}'s breeding population, and "
                "'therefore' in {3} closes on the testable claim.",
        ),
        dict(
            correct=[
                "An invasive species is usually described as a foreigner, and the description "
                "misidentifies what makes it destructive.",
                "The damage comes from arriving without the predators and parasites that kept it in "
                "check, not from the crossing of a border.",
                "This is why a native species moved to an island it never reached does the same damage "
                "as one that came from another continent.",
                "The category is therefore ecological rather than national, and the language of "
                "invasion keeps getting the policy wrong.",
            ],
            p=[1, 2, 3, 0],
            why="'The damage comes from arriving without the predators' in {1} corrects the "
                "foreigner description in {0}. 'This is why a native species moved to an island' in "
                "{2} needs {1}'s missing checks, and 'therefore' in {3} closes.",
        ),
        dict(
            correct=[
                "A river is managed as a channel and functions as a system, which is why engineering "
                "it in one place moves the problem downstream.",
                "A levee that protects a town raises the water that reaches the next one, and the next "
                "one builds a levee.",
                "This is why flood defences can increase total damage while each is individually "
                "justified.",
                "The defence is therefore a transfer of risk rather than a reduction of it, and the "
                "transfer is invisible to the town that receives it.",
            ],
            p=[3, 0, 1, 2],
            why="'A levee that protects a town' in {1} instances the downstream problem in {0}. 'This "
                "is why flood defences can increase total damage' in {2} needs {1}'s sequence, and "
                "'therefore' in {3} closes on the transfer.",
        ),
        dict(
            correct=[
                "Recycling is presented as a solution to consumption, and it is better understood as a "
                "way of making consumption comfortable.",
                "The energy saved by reusing a material is real and smaller than the energy spent "
                "producing it in the first place.",
                "This is why the recycling rate can rise while the total material used rises faster, "
                "without anyone behaving dishonestly.",
                "The measure was therefore never a measure of the thing it was taken to measure.",
            ],
            p=[3, 0, 2, 1],
            why="'The energy saved by reusing a material' in {1} qualifies the solution in {0}. 'This "
                "is why the recycling rate can rise' in {2} needs {1}'s comparison of energies, and "
                "'therefore' in {3} closes on the measure.",
        ),
        dict(
            correct=[
                "A forest is counted as a stock of carbon, and the count depends on a baseline that "
                "somebody chose.",
                "A plantation that replaces an old forest holds less carbon than the forest did, even "
                "if it holds more than an empty field would.",
                "This is why the same hectare can be reported as a gain or a loss depending on which "
                "of the two comparisons is used.",
                "The baseline is therefore the policy, and the trees are the decoration.",
            ],
            p=[3, 1, 0, 2],
            why="'A plantation that replaces an old forest' in {1} supplies the two comparisons behind "
                "{0}. 'This is why the same hectare can be reported' in {2} needs both, and "
                "'therefore' in {3} closes on the baseline.",
        ),
        dict(
            correct=[
                "Extinction is usually imagined as a sudden event, and it is more often a slow "
                "withdrawal that nobody dates.",
                "A population that falls below the number needed to find a mate has already ended, "
                "however many individuals remain.",
                "This is why a species can be listed as present for decades after it has stopped "
                "reproducing.",
                "The record is therefore a record of sightings, and the event it is taken to date is "
                "invisible to it.",
            ],
            p=[3, 2, 0, 1],
            why="'A population that falls below the number needed' in {1} defines the slow withdrawal "
                "in {0}. 'This is why a species can be listed as present' in {2} needs {1}'s "
                "non-reproducing remainder, and 'therefore' in {3} closes on sightings.",
        ),
        dict(
            correct=[
                "A conservation appeal is stronger when it names a large animal, and the animal is "
                "rarely the one whose loss would matter most.",
                "The public gives to the panda and the ecosystem depends on the beetle, because "
                "attention is drawn by a face and function is not visible.",
                "This is why funding follows charisma, and why the species that hold a system together "
                "are usually unglamorous.",
                "The campaign is therefore an accurate measure of sympathy and a poor measure of "
                "importance.",
            ],
            p=[3, 1, 2, 0],
            why="'The public gives to the panda' in {1} instances the naming in {0}. 'This is why "
                "funding follows charisma' in {2} needs {1}'s split between attention and function, "
                "and 'therefore' in {3} closes on the two measures.",
        ),
        dict(
            correct=[
                "A drought is a rainfall deficit and a water shortage is a decision, and the two are "
                "reported as though they were the same event.",
                "A city that grows while its storage stays fixed will run short in an ordinary dry "
                "year, and the blame will attach to the weather.",
                "This is why the shortage arrives as a surprise in places that have been building "
                "towards it for a decade.",
                "The weather is therefore the occasion, and the occasion is the least informative "
                "part of the story.",
            ],
            p=[3, 2, 1, 0],
            why="'A city that grows while its storage stays fixed' in {1} instances the decision in "
                "{0}. 'This is why the shortage arrives as a surprise' in {2} needs {1}'s ordinary "
                "dry year, and 'therefore' in {3} closes on the occasion.",
        ),
    ],
)

SETS[10] = dict(
    title="Schooling and learning",
    subtitle="Exams, curriculum, and what a mark certifies",
    items=[
        dict(
            correct=[
                "A mark is usually read as a measure of ability, and it is more accurately a measure "
                "of performance on one afternoon.",
                "The two correlate, which is why the shortcut is defensible, and they are not the "
                "same, which is why the shortcut fails at the tails.",
                "This is why a candidate who is ill on the day is not unlucky but mis-measured.",
                "The instrument is therefore the examination, and the examination cannot distinguish "
                "between the two explanations.",
            ],
            p=[0, 2, 1, 3],
            why="'The two correlate' in {1} develops the distinction in {0}. 'This is why a candidate "
                "who is ill' in {2} needs {1}'s point about the tails, and 'therefore' in {3} closes "
                "on what the instrument can see.",
        ),
        dict(
            correct=[
                "A syllabus is a selection, and the selection is defended by the claim that the "
                "excluded material can be learned later.",
                "That claim is true and it is also an admission that the syllabus is a statement about "
                "what the examiners value.",
                "This is why a change of syllabus is experienced as a change of status by the teachers "
                "of the dropped subject.",
                "The curriculum is therefore a hierarchy written as a list, and the list is read "
                "correctly by everyone it demotes.",
            ],
            p=[0, 2, 3, 1],
            why="'That claim is true and it is also an admission' in {1} turns the selection in {0} "
                "into a statement of value. 'This is why a change of syllabus' in {2} needs {1}'s "
                "admission, and 'therefore' in {3} closes on the hierarchy.",
        ),
        dict(
            correct=[
                "A good textbook is written to be taught from rather than to be read, which is why it "
                "is often dull.",
                "The exercise after each section exists for the teacher's judgement, and a book "
                "written for a reader would have supplied the answer.",
                "This is why students who teach themselves from a textbook find it unsatisfying and "
                "why they are right.",
                "The book is therefore an incomplete instrument, and the incompleteness is the design.",
            ],
            p=[1, 0, 2, 3],
            why="'The exercise after each section' in {1} explains the dullness in {0}. 'This is why "
                "students who teach themselves' in {2} needs {1}'s missing answer, and 'therefore' in "
                "{3} closes on the design.",
        ),
        dict(
            correct=[
                "An examination that is hard to mark reliably is usually made easier, and the "
                "easiness is then read as a fall in standards.",
                "A question with one defensible answer can be marked by a clerk; a question that "
                "rewards judgement requires a marker who has judgement.",
                "This is why the ambition of an exam and the reliability of its marking pull in "
                "opposite directions.",
                "The reported decline is therefore a fact about the marking, not about the candidates.",
            ],
            p=[1, 2, 3, 0],
            why="'A question with one defensible answer' in {1} explains the easiness in {0}. 'This is "
                "why the ambition of an exam' in {2} needs {1}'s clerk, and 'therefore' in {3} "
                "closes on what the decline is a fact about.",
        ),
        dict(
            correct=[
                "An apprenticeship teaches a trade by putting a learner inside the work, and it "
                "depends on someone being willing to slow down.",
                "The slowing down is a cost to the employer and a benefit to nobody on the balance "
                "sheet, which is why it is the first thing to go in a busy quarter.",
                "This is why the trades that survive are the ones where the cost is visible to the "
                "person paying it.",
                "Training is therefore a commons, and commons are supplied badly by people who cannot "
                "see their share of the benefit.",
            ],
            p=[3, 0, 1, 2],
            why="'The slowing down is a cost to the employer' in {1} converts the willingness in {0} "
                "into a cost. 'This is why the trades that survive' in {2} needs {1}'s invisible "
                "benefit, and 'therefore' in {3} closes on the commons.",
        ),
        dict(
            correct=[
                "Homework is assigned as practice and functions as a test of the household, since the "
                "practice requires a quiet room and an adult with time.",
                "A child with both is practising the subject and a child without is practising "
                "something else.",
                "This is why the assignment widens a gap it was not designed to touch.",
                "The measure that would reveal this is therefore not the child's mark but the "
                "difference between two marks.",
            ],
            p=[3, 0, 2, 1],
            why="'A child with both is practising the subject' in {1} spells out the household test in "
                "{0}. 'This is why the assignment widens a gap' in {2} needs {1}'s two practices, and "
                "'therefore' in {3} closes on the measure.",
        ),
        dict(
            correct=[
                "A class size is debated as a number and experienced as a quantity of attention, and "
                "attention does not scale the way a room does.",
                "Two more students add two more seats and a great deal more marking, which is the part "
                "that is not in the budget.",
                "This is why the research on class size is inconclusive: the studies measure the "
                "number and the teachers experience the marking.",
                "The variable that matters is therefore the one that is hardest to count, and counting "
                "is what the debate can do.",
            ],
            p=[3, 1, 0, 2],
            why="'Two more students add two more seats' in {1} instances the unscalable attention in "
                "{0}. 'This is why the research on class size' in {2} needs {1}'s marking, and "
                "'therefore' in {3} closes on what is countable.",
        ),
        dict(
            correct=[
                "A school league table ranks institutions by the intake they receive as much as by the "
                "teaching they provide.",
                "The table is nonetheless read as a verdict on the teaching, which changes the intake, "
                "which changes the table.",
                "This is why a school that improves can fall and a school that does nothing can rise.",
                "The ranking is therefore a feedback loop, and a loop is not a measurement.",
            ],
            p=[3, 2, 0, 1],
            why="'The table is nonetheless read as a verdict' in {1} develops the intake problem in "
                "{0}. 'This is why a school that improves can fall' in {2} needs {1}'s loop, and "
                "'therefore' in {3} closes on the distinction.",
        ),
        dict(
            correct=[
                "A language is taught as a subject and learned as a practice, and the two have "
                "different failure modes.",
                "A student who has memorised the conjugation can pass and cannot order a meal, which "
                "is not a paradox but a description of what was measured.",
                "This is why the examination and the fluency diverge at exactly the point where the "
                "examination stops.",
                "The syllabus is therefore a map of the exam, and the map is accurate.",
            ],
            p=[3, 1, 2, 0],
            why="'A student who has memorised the conjugation' in {1} instances the two failure modes "
                "in {0}. 'This is why the examination and the fluency diverge' in {2} needs {1}'s "
                "description of what was measured, and 'therefore' in {3} closes.",
        ),
        dict(
            correct=[
                "Attention is treated as a moral quality in a classroom and it is largely a "
                "physiological one.",
                "A child who has not slept, or cannot hear the teacher, is not choosing to be "
                "inattentive and is being disciplined as though they were.",
                "This is why the same behaviour is a discipline problem in one school and a health "
                "referral in another.",
                "The label is therefore a decision about where to look, and it is made before anyone "
                "has looked.",
            ],
            p=[3, 2, 1, 0],
            why="'A child who has not slept' in {1} instances the physiological reading in {0}. 'This "
                "is why the same behaviour is a discipline problem' in {2} needs {1}'s misread "
                "choice, and 'therefore' in {3} closes on the label.",
        ),
    ],
)
