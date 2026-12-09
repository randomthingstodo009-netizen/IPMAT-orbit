"""Critical Reasoning sets 2-5.

Set 2 works causal claims and rival causes; Set 3 works numbers, samples and
scope, which is the block the paper uses to separate candidates who read the
argument from candidates who read the statistics. Sets 4 and 5 cover policy
arguments and principle/paradox items.

Sources and the rule for what counts as exam level are stated in sets_01_05.py.
Every key here is decided by a named rule, and no item is answerable by
eliminating three obviously wrong options.
"""

SETS = {
    2: {
        "title": "Causal claims and rival causes",
        "note": "Confounders, self-selection, regression to the mean and the wrong denominator",
        "items": [
            {
                "stem": (
                    "After the city introduced a fifteen-minute grace period on parking fines, "
                    "recorded late payments fell by a third. The council concluded that the grace "
                    "period had made drivers more punctual."
                ),
                "q": "Which of the following, if true, most weakens the council's conclusion?",
                "options": [
                    "In the same month the council stopped recording payments under twenty rupees as late.",
                    "Drivers said in a survey that they welcomed the grace period.",
                    "The grace period applies only to on-street parking, not to council car parks.",
                    "The city has about forty thousand marked parking spaces.",
                ],
                "answer": 0,
                "why": (
                    "Rule: before explaining a fall in a count, establish that the same thing is "
                    "being counted. A changes the recording threshold, so a third of the fall can "
                    "be a relabelling rather than a change in behaviour, and the conclusion is "
                    "left without its evidence. B reports approval, which is not punctuality; C "
                    "narrows the policy without touching the measurement; D is context the "
                    "argument never uses."
                ),
            },
            {
                "stem": (
                    "In a postal survey of its customers a firm found that eighty per cent of the "
                    "people who replied rated its service good. It concluded that most of its "
                    "customers are satisfied."
                ),
                "q": "The conclusion depends on which of the following assumptions?",
                "options": [
                    "The survey was conducted online rather than by post.",
                    "The firm's prices are competitive with those of its rivals.",
                    "Customers value service more highly than they value price.",
                    "Customers who did not reply are no less satisfied, on average, than the customers who did.",
                ],
                "answer": 3,
                "why": (
                    "Rule: a conclusion about a whole population from the people who chose to "
                    "answer needs the answers to be unconnected with the thing measured. "
                    "Complaints are a common reason to reply, so D is exactly the gap. A "
                    "contradicts the stimulus and changes nothing about who replied; B is a "
                    "different attribute; C is about what customers value, not about how many are "
                    "satisfied."
                ),
            },
            {
                "stem": (
                    "A stationery manufacturer doubled the price of its flagship fountain pen and "
                    "found that revenue from the pen rose over the following year, even though it "
                    "sold fewer units."
                ),
                "q": "Which of the following, if true, most helps to explain the outcome?",
                "options": [
                    "The cost of the brass used in the pen's barrel rose during the same year.",
                    "The pen is bought mainly as a gift, and buyers take a high price as evidence that it is a suitable present.",
                    "Cheaper imitations of the pen entered the market in the same year.",
                    "The firm spends more on advertising than on manufacturing.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a price rise that raises revenue despite lower volume needs a demand "
                    "side explanation, not a cost side one. B says the price is itself part of the "
                    "product's value to gift buyers, so the higher price can hold volume among "
                    "those buyers while every remaining sale earns more. A explains costs, not "
                    "revenue; C predicts the opposite movement; D is a fact about the firm's "
                    "accounts with no link to the pen."
                ),
            },
            {
                "stem": (
                    "A study of people who joined a gym found that members who attended at least "
                    "three times a week lost more weight over a year than members who attended "
                    "less often. The authors concluded that frequent attendance causes weight loss."
                ),
                "q": "Which of the following most precisely identifies the weakness in that conclusion?",
                "options": [
                    "The study did not record what the members ate.",
                    "More frequent attendance and greater weight loss may both be consequences of how easy the member found exercise at the start, so the comparison does not show which came first.",
                    "Some members never attended at all.",
                    "Weight loss varies a great deal between individuals.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a comparison between people who chose different behaviours cannot "
                    "establish direction of cause. B states the actual defect, both variables can "
                    "be downstream of an unmeasured starting condition, which a controlled trial "
                    "would break. A names a missing measurement but not the error in the "
                    "inference; C describes the tail of the distribution; D is true of any "
                    "physiological measure and would make every such study worthless."
                ),
            },
            {
                "stem": (
                    "Ridership on a new light-rail line came in well above the official forecast. "
                    "The transport authority concluded that its forecasters had underestimated "
                    "demand."
                ),
                "q": "Which of the following, if true, most strengthens that conclusion?",
                "options": [
                    "Construction of the line cost more than the budget approved for it.",
                    "Fares were set a third above the level the forecast had assumed, and the parallel bus route kept running.",
                    "Two of the line's stations are not yet open.",
                    "The line runs for twenty-two kilometres across the city.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a forecast is only shown to be too low if the conditions it assumed were "
                    "no better, and preferably worse, than what happened. B makes the journey more "
                    "expensive and keeps the substitute service in place, so ridership came in "
                    "high against every factor pushing it down, which isolates the error in the "
                    "forecast. A concerns capital cost, which is not demand; C actually weakens "
                    "the conclusion by removing capacity; D is a description of the asset."
                ),
            },
            {
                "stem": (
                    "Surveys of damaged reefs show that the reefs which recovered fastest after "
                    "bleaching were those with large populations of herbivorous fish. These fish "
                    "crop the algae that would otherwise smother young coral."
                ),
                "q": "Which of the following is best supported by the information above?",
                "options": [
                    "Reducing fishing of herbivorous fish is likely to improve the recovery prospects of bleached reefs.",
                    "Reefs with herbivorous fish never bleach.",
                    "Bleaching is caused by algae.",
                    "Coral recovery depends more on fish than on water temperature.",
                ],
                "answer": 0,
                "why": (
                    "Rule: the supported claim is the one the mechanism licenses, at the strength "
                    "the evidence gives. The evidence identifies a step, herbivores remove algae, "
                    "algae hinder recovery, so protecting the step helps recovery, which is A. B "
                    "turns 'recovers faster' into immunity; C reverses the order of cause and "
                    "effect; D needs a comparison the data never makes and that the passage's own "
                    "topic, bleaching, does not address."
                ),
            },
            {
                "stem": (
                    "A regional health authority ranks hospitals by the share of admitted patients "
                    "who die in hospital. The hospital with the worst rank argues that the ranking "
                    "misrepresents its care."
                ),
                "q": "Which of the following, if true, most strengthens the hospital's argument?",
                "options": [
                    "The hospital is the largest employer in its district.",
                    "The hospital's doctors are more likely than average to be named in patient complaints.",
                    "The hospital is the region's referral centre for the sickest cases, and the ranking makes no adjustment for how ill patients were on arrival.",
                    "The hospital's waiting times for elective surgery are shorter than the regional average.",
                ],
                "answer": 2,
                "why": (
                    "Rule: a league table that does not risk-adjust is not measuring care, and the "
                    "strongest support for that objection shows the hospital's case mix driving "
                    "the number. C supplies both halves: it admits the sickest patients and the "
                    "measure does not correct for it. A is size without relevance; B introduces a "
                    "second criticism rather than answering this one; D describes a different "
                    "service."
                ),
            },
            {
                "stem": (
                    "A firm cut its training budget sharply last year. Its annual employee "
                    "satisfaction score, which had been falling, rose in the same year."
                ),
                "q": "Which of the following, if true, most helps to resolve the apparent paradox?",
                "options": [
                    "The firm also raised entry-level salaries during the year.",
                    "The money had been spent on a compulsory weekend programme that staff consistently named as their main grievance.",
                    "The satisfaction score is collected once a year, in November.",
                    "Several competitors cut their training budgets in the same year.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a paradox dissolves when the two apparently opposed facts turn out to "
                    "concern different things, here, the spend and the thing the spend bought. B "
                    "shows the budget bought the programme, and removing the programme removes the "
                    "grievance, so satisfaction can rise as the budget falls. A introduces a "
                    "second cause that the stem did not mention; C is a fact about timing that "
                    "affects neither total; D explains an industry pattern, not this firm's score."
                ),
            },
            {
                "stem": (
                    "Across countries, per-capita chocolate consumption correlates strongly with "
                    "the number of Nobel laureates per capita. A commentator concludes that "
                    "flavonoids in chocolate raise national intellectual achievement."
                ),
                "q": "Which of the following, if true, most weakens that conclusion?",
                "options": [
                    "Chocolate is consumed in greater quantities in colder countries.",
                    "Both chocolate consumption and the funding of research laboratories rise with national income, and rich countries produce most laureates.",
                    "Some laureates dislike chocolate.",
                    "Chocolate sales have grown faster than the number of laureates.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a cross-sectional correlation is defeated by a variable that drives both "
                    "sides. B supplies income as the common cause and shows that the second "
                    "variable is produced by research funding, not by diet. A is another correlate "
                    "with no route to laureates; C is an anecdote about individuals and cannot "
                    "speak to a national rate; D compares trends over time, which is a different "
                    "comparison from the one made."
                ),
            },
            {
                "stem": (
                    "A supermarket chain introduced a five-pence charge for carrier bags. Bag use "
                    "in its stores fell by eighty-five per cent, and the chain announced that the "
                    "charge had cut plastic waste."
                ),
                "q": "Which of the following, if true, is the most serious objection to the announcement?",
                "options": [
                    "Some customers said the charge was inconvenient.",
                    "The chain's stores are concentrated in cities.",
                    "Sales of bin liners and small rubbish bags in the same stores rose by an amount that roughly offset the plastic saved on carrier bags.",
                    "Several other chains introduced similar charges at the same time.",
                ],
                "answer": 2,
                "why": (
                    "Rule: a policy is judged on the outcome named, and bag use is a proxy for "
                    "plastic waste, not the thing itself. C shows the plastic reappearing in "
                    "another product, so the saving in waste is close to nil even though the "
                    "saving in carrier bags is real. A is a complaint rather than a consequence; B "
                    "is geography; D suggests the national effect may be larger, which supports "
                    "rather than undermines the announcement."
                ),
            },
            {
                "stem": (
                    "Employees who volunteered for a company wellness programme took 40 per cent "
                    "fewer sick days last year than employees who did not. The company concluded "
                    "that the programme reduced absence."
                ),
                "q": "Which of the following, if true, most weakens that conclusion?",
                "options": [
                    "The programme offered fitness classes and dietary advice.",
                    "Employees who volunteered were, on every health measure taken at the start of the year, healthier than those who did not.",
                    "The company also changed its sick-leave policy during the year.",
                    "Absence rates in the industry as a whole were falling.",
                ],
                "answer": 1,
                "why": (
                    "Rule: when participation is voluntary, the participants differ from "
                    "non-participants before the programme starts. B shows the two groups were "
                    "already unequal on exactly the variable that predicts absence, which is "
                    "selection and not effect. A describes the treatment, which is neutral; C is a "
                    "rival cause but applies to everyone equally and so cannot explain the gap "
                    "between the groups; D is a trend that both groups share."
                ),
            },
            {
                "stem": (
                    "In a twelve-month trial, patients given a new drug together with a course of "
                    "structured counselling improved more than patients given the drug alone. The "
                    "researchers reported that the drug works best when combined with counselling."
                ),
                "q": "Which of the following, if true, would most weaken the researchers' report?",
                "options": [
                    "The trial was conducted at a single hospital.",
                    "The drug alone produced no measurable improvement in either group.",
                    "Patients assigned to counselling were also seen by a nurse every fortnight, and the patients given the drug alone were seen once at the start.",
                    "The counselling was delivered by experienced staff.",
                ],
                "answer": 2,
                "why": (
                    "Rule: where two arms differ in more than one respect, the extra difference is "
                    "a rival explanation for the whole gap. C shows the counselling arm also "
                    "received regular clinical contact, so the advantage may be attention rather "
                    "than counselling, and the report's specific claim is unsupported. A limits "
                    "generalisability but not the internal comparison; B makes the drug look "
                    "useless rather than undermining the claim about the combination; D describes "
                    "quality of delivery, which the comparison already controls for."
                ),
            },
            {
                "stem": (
                    "A tax on sugary drinks reduced sales of those drinks in supermarkets by "
                    "twelve per cent over a year. Public-health officials nonetheless found that "
                    "total sugar consumed from drinks did not change."
                ),
                "q": "Which of the following, if true, most helps to explain that finding?",
                "options": [
                    "Supermarkets are the largest outlet for sugary drinks by volume.",
                    "The tax was set at a level below the tax on alcoholic drinks.",
                    "Consumers bought the same drinks in larger volumes from discount stores just outside the taxed area, and sales of fruit juice rose.",
                    "The tax raised less revenue than the government had forecast.",
                ],
                "answer": 2,
                "why": (
                    "Rule: an aggregate that does not move while one component does needs a "
                    "displacement, and the displacement must be to something outside the measured "
                    "channel. C sends the purchases across a border and into a substitute drink, "
                    "which accounts for a stable total on falling supermarket sales. A describes "
                    "the measured channel, not the escape from it; B compares two unrelated tax "
                    "rates; D concerns revenue, which is not consumption."
                ),
            },
            {
                "stem": (
                    "A study of ancient bones at a coastal settlement found that the residents ate "
                    "large quantities of shellfish. Archaeologists concluded that the settlement "
                    "was abandoned after a volcanic eruption because the eruption destroyed the "
                    "shellfish beds."
                ),
                "q": "Which of the following, if true, most seriously weakens the archaeologists' explanation?",
                "options": [
                    "The volcano is known to have erupted at about the time the settlement was abandoned.",
                    "Shellfish are easy to collect and were probably a staple of many coastal settlements.",
                    "Shell middens at the site continue above the ash layer, showing that shellfish were collected and eaten for at least two generations after the eruption.",
                    "The bones show signs of repetitive strain consistent with diving.",
                ],
                "answer": 2,
                "why": (
                    "Rule: a causal story that names a mechanism is refuted by evidence that the "
                    "mechanism did not operate, not by evidence that the timing fits. C shows the "
                    "food supply surviving the eruption, which removes the only stated reason for "
                    "abandonment. A supplies the correlation the explanation already assumes; B is "
                    "about other settlements; D describes how the shellfish were gathered and says "
                    "nothing about their survival."
                ),
            },
            {
                "stem": (
                    "A city installed speed cameras on its ten most dangerous roads. Crashes on "
                    "those roads fell by thirty per cent, while crashes on neighbouring residential "
                    "streets rose by a similar amount."
                ),
                "q": "Which of the following is the most reasonable conclusion to draw?",
                "options": [
                    "The cameras made driving safer overall in the city.",
                    "The cameras caused drivers to slow down on the ten roads.",
                    "Some of the reduction on the camera roads was offset by displacement onto nearby streets, so the cameras changed where crashes happened as well as how many.",
                    "Cameras should be removed because they do not work.",
                ],
                "answer": 2,
                "why": (
                    "Rule: read the whole ledger before drawing a conclusion. The fall and the rise "
                    "are of similar size on adjacent roads, which is the signature of traffic "
                    "moving rather than disappearing, and C is the only conclusion that states "
                    "both halves. A ignores the rise; B is plausible but the stimulus gives no "
                    "measurement of speed, only of crashes; D goes beyond the evidence in the "
                    "opposite direction."
                ),
            },
            {
                "stem": (
                    "A planning reform will allow buildings of up to eight storeys within walking "
                    "distance of a new metro line, where four storeys are currently permitted. "
                    "The mayor states that the reform will lower rents in the district."
                ),
                "q": "Which of the following is an assumption the mayor's claim requires?",
                "options": [
                    "The metro line will open on schedule.",
                    "Developers will build the additional storeys that the reform permits, rather than leaving the sites as they are.",
                    "Residents of the district support the reform.",
                    "Eight storeys is the height of the tallest building in the city.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a supply argument needs the permission to become building. If owners "
                    "hold the sites, the reform changes no quantity and rents cannot fall, so B is "
                    "required. A affects when benefits arrive, not whether they arrive; C is "
                    "political support, which is not part of the mechanism; D is a comparison with "
                    "no bearing on the district's supply."
                ),
            },
            {
                "stem": (
                    "A country's road deaths fell by four per cent last year, but deaths per "
                    "billion vehicle-kilometres rose. Motoring organisations pointed to the "
                    "increase in the rate and demanded tougher enforcement."
                ),
                "q": "Which of the following must be true if the two figures are accurate?",
                "options": [
                    "The number of vehicles on the road fell.",
                    "Total distance driven fell by more than four per cent.",
                    "Enforcement was weaker last year than the year before.",
                    "The population of the country fell.",
                ],
                "answer": 1,
                "why": (
                    "Rule: for a count to fall while its rate rises, the denominator must have "
                    "fallen faster than the numerator. Deaths fell four per cent, so the rate can "
                    "only rise if distance driven fell by more than four per cent, which is B and "
                    "the only statement forced by the arithmetic. A and D are possible but not "
                    "required, and C is the campaigners' claim, which the figures do not establish."
                ),
            },
            {
                "stem": (
                    "Firms that adopted profit-related pay, under which wages rise and fall with "
                    "the firm's profits, showed productivity per worker thirteen per cent higher "
                    "than competitors on traditional contracts. It is argued that profit-related "
                    "pay raises productivity."
                ),
                "q": "Which of the following, if true, most seriously weakens that argument?",
                "options": [
                    "Profit-related pay makes individual pay less predictable.",
                    "Most firms in the industry that adopted profit-related pay also installed new machinery in the same year, and firms that did not adopt it did not.",
                    "Negotiating a profit-related contract takes time and legal advice.",
                    "Some firms abandoned profit-related pay after a year.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a cross-firm comparison supports a cause only if the firms differ in "
                    "that cause and little else that raises output. B shows the adopters also "
                    "rebuilt their plants, so capital, not the contract, may explain the gap. A "
                    "describes a drawback rather than an alternative explanation; C is a "
                    "transaction cost that would if anything lower productivity; D concerns the "
                    "fate of the policy, not the source of the thirteen per cent."
                ),
            },
            {
                "stem": (
                    "When a rare disease affects one person in ten thousand, a screening test "
                    "correctly identifies 99 per cent of people who have it and wrongly flags 1 "
                    "per cent of people who do not. A person with no symptoms and no family "
                    "history tests positive."
                ),
                "q": "Which of the following is the most important thing to know before concluding that this person probably has the disease?",
                "options": [
                    "Whether the test is available in other countries.",
                    "How expensive the test is.",
                    "How many people in the tested population have the disease, since at a rate of one in ten thousand almost all positive results will be false.",
                    "Whether the person has previously taken the test.",
                ],
                "answer": 2,
                "why": (
                    "Rule: with a rare condition, the false positives from the large healthy group "
                    "outnumber the true positives from the small affected group. At one in ten "
                    "thousand, roughly a hundred healthy people are flagged for each genuine case, "
                    "so C is the base rate that decides the reading. A and B concern access and "
                    "cost, and D is a detail about the individual's history that does not change "
                    "the arithmetic of the population."
                ),
            },
            {
                "stem": (
                    "After an inspection regime was introduced, the four schools with the lowest "
                    "test scores in a district all improved the following year. Inspectors "
                    "concluded that the regime raised standards."
                ),
                "q": "Which of the following, if true, most weakens that conclusion?",
                "options": [
                    "The inspectors visited each school once.",
                    "Schools are assessed on the same test each year.",
                    "The same four schools had also improved the previous year, before any inspection, and the four highest-scoring schools fell back in both years.",
                    "The district has sixty schools in total.",
                ],
                "answer": 2,
                "why": (
                    "Rule: choosing the worst performers guarantees a rise if scores contain any "
                    "noise, because extremes tend to move toward the middle. C shows the movement "
                    "happening in both directions and before the regime existed, which is the "
                    "pattern of regression to the mean rather than of a policy working. A and B "
                    "concern the design of the measurement; D gives scale but not the comparison "
                    "that would test the claim."
                ),
            },
        ],
    },
    3: {
        "title": "Numbers, samples and scope",
        "note": "Base rates, denominators, survivorship, regression and the shift in what is measured",
        "items": [
            {
                "stem": (
                    "During the Second World War, engineers examined aircraft that returned from "
                    "missions and mapped where they had been hit. They proposed adding armour "
                    "where the bullet holes were densest, on the wings and fuselage."
                ),
                "q": "Which of the following is the strongest objection to that proposal?",
                "options": [
                    "Armour is heavy, and added weight reduces range.",
                    "The aircraft examined are the ones that survived, so the areas without holes are the areas where a hit was fatal and armour is most needed there.",
                    "Modern aircraft are built from different materials.",
                    "Anti-aircraft fire was the main cause of losses.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a sample defined by survival cannot report on the failures. The "
                    "holes in returning aircraft mark damage that was survivable; the empty areas "
                    "mark what killed the aircraft that did not come back, which is exactly where "
                    "armour belongs, B. A is a genuine trade-off but not an objection to the "
                    "inference; C is irrelevant to the wartime decision; D concerns the source of "
                    "damage, not its distribution."
                ),
            },
            {
                "stem": (
                    "Road X has more accidents per year than any other road in the county, and "
                    "the council has voted to spend its entire safety budget on Road X."
                ),
                "q": "Which of the following, if true, most undermines the council's decision?",
                "options": [
                    "Road X is the longest road in the county and carries six times the traffic of any other.",
                    "Road X was resurfaced last year.",
                    "Most accidents on Road X happen at one junction.",
                    "The council's safety budget is small.",
                ],
                "answer": 0,
                "why": (
                    "Rule: a count without an exposure denominator says nothing about danger. A "
                    "gives both the length and the traffic that produce the count, so Road X may "
                    "be the safest road per vehicle-kilometre and the budget would be spent where "
                    "the risk is lowest. B and D are context; C is the opposite kind of fact, "
                    "since a single junction concentrates the problem and makes a targeted "
                    "spending case stronger."
                ),
            },
            {
                "stem": (
                    "A firm reports that the average salary of its employees rose by six per cent "
                    "last year. The union replies that most employees received a rise of two per "
                    "cent or less."
                ),
                "q": "Which of the following best explains how both statements can be accurate?",
                "options": [
                    "The firm made an arithmetic error.",
                    "The union counted only employees who are members.",
                    "A small number of very senior employees received large increases, which raised the mean far more than the typical employee's rise.",
                    "The firm hired many new employees during the year.",
                ],
                "answer": 2,
                "why": (
                    "Rule: a mean is pulled by the tail, and 'average' in the firm's statement need "
                    "not be the median the union describes. C reconciles the two figures without "
                    "either side being wrong. A is an accusation the arithmetic does not support; "
                    "B changes the population slightly but not the shape of the distribution; D "
                    "would affect the mean through the composition of the workforce, not through "
                    "the size of anyone's rise."
                ),
            },
            {
                "stem": (
                    "A hospital trust reports that the number of patients waiting more than a year "
                    "for surgery fell by half. It attributes the fall to a new scheduling system."
                ),
                "q": "Which of the following would be the most useful additional information in judging that attribution?",
                "options": [
                    "The cost of the scheduling system.",
                    "How many surgeons the trust employs.",
                    "Whether the trust also changed the definition of a one-year wait during the year, so that more patients were reclassified as under a year.",
                    "Whether other trusts use scheduling software.",
                ],
                "answer": 2,
                "why": (
                    "Rule: when the outcome is a count defined by a threshold, the threshold is "
                    "part of the measurement and must be checked before the cause is assigned. C "
                    "tests whether the fall is a change in waiting or a change in who is counted "
                    "as waiting. A and B are resources that the mechanism would use but do not "
                    "test the number; D is about diffusion of practice elsewhere."
                ),
            },
            {
                "stem": (
                    "A county's health department reports that smoking among adults fell from "
                    "twenty-four per cent to twenty-one per cent over a decade, while the number "
                    "of adults who smoke rose."
                ),
                "q": "Which of the following must be true if both figures are correct?",
                "options": [
                    "People who smoke now smoke fewer cigarettes each.",
                    "The adult population of the county grew faster than the smoking rate fell.",
                    "Taxes on tobacco rose during the decade.",
                    "The county's population aged during the decade.",
                ],
                "answer": 1,
                "why": (
                    "Rule: prevalence falling while a count rises means the base grew faster than "
                    "the rate. B is the only statement the two figures force. A is a different "
                    "measure, intensity, not prevalence, which the data do not mention; C is a "
                    "plausible policy but the figures give no evidence for it; D could shift "
                    "prevalence in either direction and is not entailed."
                ),
            },
            {
                "stem": (
                    "A market research firm asked readers of a gardening magazine to rate four "
                    "brands of secateurs. Brand K won with 61 per cent of the votes, and the "
                    "magazine announced it as the readers' choice."
                ),
                "q": "Which of the following is the most serious limitation of the announcement?",
                "options": [
                    "The poll was conducted online.",
                    "Only readers who chose to respond were counted, and readers of a gardening magazine are not representative of people who buy secateurs.",
                    "Four brands is a small number to compare.",
                    "The magazine accepts advertising from garden-tool makers.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a self-selected sample drawn from a special population cannot support a "
                    "claim about buyers in general, and the magazine's wording overreaches on both "
                    "counts. B names both defects. A describes the medium, which is not itself a "
                    "bias; C is a complaint about the design the stimulus describes, not about the "
                    "inference; D raises a conflict of interest without showing that the votes "
                    "were misread."
                ),
            },
            {
                "stem": (
                    "A twelve-week trial of a new painkiller enrolled 900 patients with "
                    "chronic back pain. Twenty per cent of those given the drug withdrew "
                    "because of side effects, compared with five per cent of those given a "
                    "placebo. At the end of the trial, pain scores among the patients who "
                    "remained were slightly better on the drug."
                ),
                "q": "Which of the following is the most serious problem in concluding that the drug relieves pain?",
                "options": [
                    "Pain scores are subjective.",
                    "The trial did not last long enough.",
                    "The patients who could not tolerate the drug left the trial, so the comparison at the end is between patients who tolerated it and a largely unselected placebo group.",
                    "Some patients in the placebo group also improved.",
                ],
                "answer": 2,
                "why": (
                    "Rule: differential dropout breaks randomisation, because the groups compared "
                    "at the end are no longer the groups that were assigned. C is exactly that "
                    "attrition bias, and it removes the comparison the conclusion needs. A would "
                    "apply equally to both arms; B is about duration rather than the groups; D is "
                    "expected in any trial and is the reason a comparison arm exists."
                ),
            },
            {
                "stem": (
                    "A railway reports that in the last five years it has had no fatal accidents. "
                    "Its safety director concludes that the network is now safer than that of any "
                    "comparable operator."
                ),
                "q": "Which of the following, if true, most weakens that conclusion?",
                "options": [
                    "The railway carried fewer passengers last year than five years ago.",
                    "The railway runs far fewer train-kilometres than the operators it is being compared with, so no accident is what its exposure would predict.",
                    "The railway has replaced much of its rolling stock.",
                    "Its drivers receive regular training.",
                ],
                "answer": 1,
                "why": (
                    "Rule: the absence of accidents is a count, and a count must be judged against "
                    "exposure. A small operator with a short network will have long clean runs "
                    "without being safer per kilometre, which is B. A affects exposure too but far "
                    "too weakly to explain a five-year run and is given without the comparison "
                    "figure; C and D are measures the network takes, not objections to the "
                    "inference from silence."
                ),
            },
            {
                "stem": (
                    "A study found that children who ate breakfast every day scored higher on a "
                    "standard test than children who skipped it. A newspaper concluded that eating "
                    "breakfast raises test scores."
                ),
                "q": "Which of the following, if true, would most weaken that conclusion?",
                "options": [
                    "Breakfast cereals vary in their sugar content.",
                    "Families that can provide a reliable breakfast also tend to have more books at home, steadier routines and more time to help with homework.",
                    "Some children dislike eating in the morning.",
                    "The test was taken in the morning.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a household characteristic that produces both the behaviour and the "
                    "outcome is a rival cause, and a strong one when it acts through the same "
                    "channel as the proposed cause. B supplies that cluster and shows breakfast is "
                    "a marker of the household rather than a lever. A is about the content of the "
                    "meal, which the study did not measure; C explains why some children skip; D "
                    "is a scheduling detail with no bearing on the inference."
                ),
            },
            {
                "stem": (
                    "A government reports that the proportion of households owning their home rose "
                    "from 64 per cent to 68 per cent over a decade, and claims credit for its "
                    "housing policy."
                ),
                "q": "Which of the following, if true, most weakens the claim?",
                "options": [
                    "The number of households in the country fell over the decade as the population aged.",
                    "House prices rose faster than incomes over the decade.",
                    "The government spent more on housing than the previous administration.",
                    "The definition of a household changed in the middle of the decade to count single people living alone as separate households, which mechanically raised the ownership share.",
                ],
                "answer": 3,
                "why": (
                    "Rule: a change in what counts as a unit changes the ratio without anything "
                    "happening in the world. D alters the denominator by splitting households, "
                    "which raises the share even if no one buys a home. A also moves the "
                    "denominator but in the opposite direction, and does not by itself produce "
                    "the rise; B makes ownership harder and so would need explaining, not "
                    "dismissing; C describes spending, which is the claim rather than a test of it."
                ),
            },
            {
                "stem": (
                    "A study of 2,000 people aged 55 to 70 found that those who drank two cups of "
                    "coffee a day were less likely to develop a particular heart condition over "
                    "ten years than those who drank none. The authors recommend that people in "
                    "that age group start drinking coffee."
                ),
                "q": "Which of the following is the strongest reason to hesitate before following the recommendation?",
                "options": [
                    "Coffee contains caffeine.",
                    "Two cups is a modest amount.",
                    "People who already have a heart condition or a family history of one may have been advised to avoid coffee, so the abstainers were the higher-risk group from the start.",
                    "The study did not include people under 55.",
                ],
                "answer": 2,
                "why": (
                    "Rule: when a behaviour is medically discouraged for the people most at risk, "
                    "abstention is a symptom of risk rather than a cause of it. C is that reverse "
                    "causation, and it inverts the recommendation. A is a property of the drink "
                    "rather than a defect in the study; B concerns dose and the study measured "
                    "exactly that dose; D describes the population studied, which is the "
                    "population advised."
                ),
            },
            {
                "stem": (
                    "A retailer's sales of own-brand goods rose from 30 per cent of its total to 45 "
                    "per cent in a year in which total sales fell. The retailer says customers are "
                    "trading down because of the economy."
                ),
                "q": "Which of the following, if true, most weakens that explanation?",
                "options": [
                    "The retailer closed twelve of its largest stores during the year.",
                    "The retailer cut the price of own-brand goods and removed three national brands from its shelves.",
                    "Unemployment rose during the year.",
                    "Own-brand goods carry a higher margin than national brands.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a share can rise because the numerator grew, because the denominator "
                    "shrank, or because the menu changed. B changes the menu and the relative "
                    "price, so the shift is the retailer's own doing rather than a change in "
                    "customer behaviour. A shrinks the denominator too but does not explain why "
                    "the mix moved; C supports the trading-down story; D is a margin fact that "
                    "concerns profit, not the customers' reason."
                ),
            },
            {
                "stem": (
                    "A city reports that cycling injuries rose by 30 per cent in the three years "
                    "after it built twenty kilometres of protected cycle lanes, and a councillor "
                    "concludes that the lanes made cycling more dangerous."
                ),
                "q": "Which of the following, if true, most weakens the councillor's conclusion?",
                "options": [
                    "The lanes cost more per kilometre than expected.",
                    "Some cyclists ride on the pavement rather than in the lanes.",
                    "The number of people cycling daily more than doubled over the same three years, and injuries per million kilometres cycled fell.",
                    "The city's population grew over the same three years.",
                ],
                "answer": 2,
                "why": (
                    "Rule: injury counts follow exposure, and a policy that increases cycling will "
                    "increase counts while reducing risk per trip, the standard result, and the "
                    "reason counts cannot answer the question. C gives the rate, which is the "
                    "measure of danger, and it fell. A is a cost, B describes a minority "
                    "behaviour, and D is a general population trend too small to explain a "
                    "doubling of cyclists."
                ),
            },
            {
                "stem": (
                    "A survey finds that 70 per cent of the graduates of a university's law "
                    "programme are working in law within six months of graduating. The university "
                    "advertises this as evidence that the programme is an effective route into the "
                    "profession."
                ),
                "q": "Which of the following, if true, would most weaken the advertisement's claim?",
                "options": [
                    "Some graduates work in law part-time.",
                    "The university's law programme is the largest in the country.",
                    "The survey covered only graduates who responded to an emailed questionnaire, and graduates without law jobs were less likely to respond.",
                    "Law salaries vary between cities.",
                ],
                "answer": 2,
                "why": (
                    "Rule: a response rate that is correlated with the outcome makes the reported "
                    "share an upper bound, not an estimate. C shows the missing graduates are "
                    "disproportionately the ones whose answer would lower the figure. A would if "
                    "anything lower the reported number rather than inflate it; B is scale; D "
                    "concerns pay rather than employment."
                ),
            },
            {
                "stem": (
                    "A firm's customer complaints fell by 40 per cent in the year it introduced an "
                    "automated complaints portal, and it concluded that service quality had "
                    "improved."
                ),
                "q": "Which of the following, if true, most seriously weakens that conclusion?",
                "options": [
                    "The portal was expensive to build.",
                    "The portal requires customers to select a category before submitting a complaint, and complaints that do not fit a category cannot be submitted.",
                    "Some customers prefer to telephone.",
                    "The firm handled more orders in that year than in the previous one.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a fall in recorded complaints is evidence about the recording system "
                    "until the system is shown to be neutral. B builds a filter that discards "
                    "exactly the complaints that are hardest to classify, so the count can fall "
                    "while the experience worsens. A is a cost; C describes a preference, which "
                    "affects channel not quality; D would if anything predict more complaints, "
                    "which makes the fall more puzzling but does not identify its cause."
                ),
            },
            {
                "stem": (
                    "Two neighbouring districts have similar populations and incomes. District P "
                    "spends twice as much per pupil as District Q, yet average test scores in the "
                    "two districts are the same."
                ),
                "q": "Which of the following, if true, would best explain the pattern without concluding that spending does not matter?",
                "options": [
                    "District P has more teachers per pupil than District Q.",
                    "District P spends much of its additional money on transport and on buildings that are expensive to maintain, and its pupils arrive at school with lower reading levels than District Q's.",
                    "District Q's teachers are paid less than District P's.",
                    "Both districts use the same test.",
                ],
                "answer": 1,
                "why": (
                    "Rule: equal outputs from unequal inputs are consistent with the extra input "
                    "being absorbed elsewhere or with the districts facing different starting "
                    "points. B names both: non-teaching costs and a lower starting level, so the "
                    "spending may be buying ground that was lost before school. A and C describe "
                    "how the money is used within teaching and point toward P doing better, which "
                    "deepens the puzzle rather than resolving it; D is a condition of the "
                    "comparison."
                ),
            },
            {
                "stem": (
                    "A manufacturer advertises that nine out of ten dentists who expressed a "
                    "preference chose its brand. The claim was based on a survey of 200 dentists "
                    "who were sent a free sample and asked to name their preferred brand."
                ),
                "q": "Which of the following is the most serious problem with using the survey in that advertisement?",
                "options": [
                    "Two hundred dentists is a small number.",
                    "Dentists are not representative of the general public.",
                    "The dentists were given the product free and asked to compare it with brands they may not have had to hand, so the preference is about a gift rather than about a market choice.",
                    "The advertisement does not name the other brands.",
                ],
                "answer": 2,
                "why": (
                    "Rule: a preference expressed under conditions that favour one option is not a "
                    "preference between options. C identifies the asymmetry, one brand free and "
                    "in hand, the others absent, which is what invalidates the comparison. A is a "
                    "sample-size objection that a large effect can survive; B attacks a population "
                    "the claim is not about; D is a transparency point, not a defect in the "
                    "inference."
                ),
            },
            {
                "stem": (
                    "Over ten years a country's spending on policing rose by 50 per cent, and "
                    "recorded crime rose by 20 per cent. An opposition party says the extra "
                    "spending failed."
                ),
                "q": "Which of the following, if true, most weakens the party's claim?",
                "options": [
                    "The police force hired more officers than it had planned to.",
                    "Reporting rates for several categories of crime rose sharply over the decade, so offences that were previously not reported are now in the figures.",
                    "The country's population grew over the decade.",
                    "Policing is only one of several factors that affect crime.",
                ],
                "answer": 1,
                "why": (
                    "Rule: recorded crime is a measure of reporting as well as of offending, so a "
                    "rise in the series cannot be read as a rise in crime without checking "
                    "reporting. B shows the series changing meaning, which removes the premise of "
                    "the party's argument. A is a staffing detail; C affects both figures and does "
                    "not by itself explain a twenty per cent rise; D is a general truth that "
                    "excuses nothing in particular."
                ),
            },
            {
                "stem": (
                    "A weight-loss app reports that users who logged their meals every day lost an "
                    "average of five kilograms in six months, while users who logged less often "
                    "lost an average of one. The app's marketing says daily logging drives weight "
                    "loss."
                ),
                "q": "Which of the following, if true, most weakens the marketing claim?",
                "options": [
                    "The app is free to download.",
                    "Users who log diligently tend to be those already following a supervised diet, and they log because the diet requires it.",
                    "Some users stopped using the app altogether.",
                    "Five kilograms in six months is a modest loss.",
                ],
                "answer": 1,
                "why": (
                    "Rule: compliance and outcome can both follow from a third commitment, which "
                    "makes compliance a marker rather than a cause. B shows the logging is a "
                    "requirement of the diet that is doing the work. A is a pricing fact; C "
                    "describes attrition without linking it to the comparison; D disputes the size "
                    "of the effect rather than its cause."
                ),
            },
            {
                "stem": (
                    "A retailer reports that stores which installed self-checkout tills have 20 per "
                    "cent fewer staff hours per week than stores which did not, and plans to install "
                    "the tills everywhere."
                ),
                "q": "Which of the following, if true, most weakens the basis of the plan?",
                "options": [
                    "Customers sometimes need help with the tills.",
                    "The stores that installed the tills are the smaller, quieter branches, where "
                    "staffing was already lower per square metre, and the chain's own trial in three "
                    "busy branches showed no change in hours.",
                    "The tills cost more than a checkout lane.",
                    "Some customers prefer being served by a person.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a comparison across stores is only about the tills if the stores were "
                    "alike, and the chain's own trial supplies the within-store check that the "
                    "comparison lacks. B gives both. A and D are customer-service observations that "
                    "do not touch the hours; C is a cost that would matter only once the saving is "
                    "established."
                ),
            },
        ],
    },
}
