"""Critical Reasoning sets 6-10.

Set 6 is explanation and paradox, Set 7 is assumption and necessary condition,
Set 8 is argument structure and method, Set 9 is evaluation and evidence
sufficiency, Set 10 is a mixed exam-standard set in the proportions the paper
uses, so a student who has worked the nine topical sets meets the mix.

Sources and the exam-level rule are stated in sets_01_05.py.
"""

SETS = {
    6: {
        "title": "Explanation and paradox",
        "note": "Two facts that pull apart, and the mechanism that reconciles them",
        "items": [
            {
                "stem": (
                    "A city's buses have become slower over a decade in which it added no new bus "
                    "lanes and its population grew. Journey times have risen, but the number of "
                    "buses in service has risen too."
                ),
                "q": "Which of the following most helps to explain the rise in journey times?",
                "options": [
                    "The buses are modern and reliable.",
                    "Additional buses increase the number of vehicles competing for the same road "
                    "space, so each bus spends longer in traffic and the service slows despite "
                    "running more frequently.",
                    "Some passengers buy season tickets.",
                    "The city has more bus stops than before.",
                ],
                "answer": 1,
                "why": (
                    "Rule: where a service shares a congested resource, adding capacity can worsen "
                    "the very measure it is meant to improve, the classic congestion feedback. B "
                    "states it. A describes punctuality of vehicles, not road conditions; C is a "
                    "ticketing fact; D adds stopping time but is not implied by the stimulus, which "
                    "mentions only buses and population."
                ),
            },
            {
                "stem": (
                    "A library's borrowing figures rose sharply after it removed late fees, while "
                    "the number of items it had to replace because they were never returned also "
                    "rose. The library's overall costs fell."
                ),
                "q": "Which of the following, if true, most helps to explain why costs fell?",
                "options": [
                    "The library bought more books.",
                    "The administrative cost of chasing overdue items and processing fines exceeded "
                    "the cost of the items lost, so ending the fees saved more in staff time than it "
                    "lost in stock.",
                    "Some borrowers said they were pleased with the change.",
                    "The library extended its opening hours.",
                ],
                "answer": 1,
                "why": (
                    "Rule: two cost lines can move in opposite directions, and the total follows "
                    "the larger. B compares the saved administration with the lost stock and finds "
                    "the former larger, which is the only way the total can fall while replacements "
                    "rise. A would raise costs; C is sentiment; D affects activity but not the "
                    "fine-versus-stock comparison."
                ),
            },
            {
                "stem": (
                    "A region's vineyards produced a smaller grape harvest than usual, yet the "
                    "region's wine growers earned more from that vintage than from the previous "
                    "one."
                ),
                "q": "Which of the following, if true, most helps to explain that outcome?",
                "options": [
                    "The harvest took place earlier than usual.",
                    "The region's wines are sold by reputation, and a scarce vintage allows growers "
                    "to raise prices by more than the fall in volume, with buyers seeking the "
                    "vintage precisely because it is scarce.",
                    "The growers employed fewer seasonal workers.",
                    "The previous vintage was sold at a discount.",
                ],
                "answer": 1,
                "why": (
                    "Rule: revenue is price times quantity, so a smaller quantity can earn more if "
                    "the price response is larger than the volume response, and scarcity itself can "
                    "drive that response. B supplies both halves. A is a timing fact; C lowers "
                    "costs rather than raising revenue; D explains the previous year's low figure "
                    "but not the current one."
                ),
            },
            {
                "stem": (
                    "A hospital's average length of stay has fallen every year for five years, "
                    "while the number of patients it readmits within thirty days has risen. Its "
                    "overall spending per patient has risen."
                ),
                "q": "Which of the following best reconciles those three facts?",
                "options": [
                    "The hospital has fewer beds.",
                    "Patients are being discharged sooner, and a share of them return as readmissions "
                    "that count as new episodes of care, so the shorter stays are partly moved "
                    "rather than removed and the repeat episodes cost more.",
                    "Readmission is a sign of good care.",
                    "The hospital treats older patients than before.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a length-of-stay measure ends at discharge, so any cost deferred past "
                    "that point leaves the measure untouched while remaining in the budget. B "
                    "explains all three facts together. A is capacity; C is an interpretation of "
                    "readmission the stimulus does not support; D would explain the trend in "
                    "readmissions but not why spending rose despite shorter stays."
                ),
            },
            {
                "stem": (
                    "A country's electricity use fell by 8 per cent in a year in which its economy "
                    "grew by 3 per cent. Energy analysts described the outcome as decoupling."
                ),
                "q": "Which of the following, if true, most weakens that description?",
                "options": [
                    "The country imports most of its fuel.",
                    "The year was exceptionally mild, so less heating and cooling was needed, and "
                    "the country also shifted some energy-intensive manufacturing abroad, importing "
                    "the finished goods instead.",
                    "Electricity prices were stable.",
                    "The country's population grew slowly.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a single year's divergence between output and energy use is not "
                    "decoupling unless the use has actually gone away. B supplies weather and "
                    "offshoring, either of which breaks the claim: the first is temporary and the "
                    "second moves the consumption across a border. A is a trade fact about fuel; C "
                    "would if anything support the claim by removing price as a cause; D is a slow "
                    "demographic trend."
                ),
            },
            {
                "stem": (
                    "A retailer's online sales grew by 30 per cent while its store sales fell by 5 "
                    "per cent, and its total profit fell. Its chief executive said the online "
                    "business was growing faster than expected."
                ),
                "q": "Which of the following, if true, best explains why growth was accompanied by lower profit?",
                "options": [
                    "Online customers return fewer items.",
                    "Online orders are small and are delivered individually, so the delivery and "
                    "packaging cost per rupee of sales is far higher than in stores, and the "
                    "migrating customers took their high-margin store purchases with them.",
                    "The retailer opened new stores.",
                    "Online prices are the same as store prices.",
                ],
                "answer": 1,
                "why": (
                    "Rule: revenue growth and profit can diverge when the new channel's unit "
                    "economics are worse and when it takes volume from a better channel. B "
                    "supplies both, so the growth is a mix shift rather than an addition. A would "
                    "raise profit; C is contradicted by falling store sales; D removes the pricing "
                    "difference but not the cost difference that matters."
                ),
            },
            {
                "stem": (
                    "A university's applications rose by a quarter in the year it made its "
                    "application free. The share of applicants who were offered places fell, and "
                    "the share of offers accepted rose."
                ),
                "q": "Which of the following best explains the pattern?",
                "options": [
                    "The university's reputation improved.",
                    "Removing the fee brought in many applicants who would not have applied "
                    "otherwise and who were less likely to be admitted, so the offer rate fell, "
                    "while the applicants who were strong enough to be admitted were, on average, "
                    "keener to attend.",
                    "The university reduced its number of places.",
                    "Application fees are common elsewhere.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a free application lowers the cost of trying, which changes who applies "
                    "as well as how many, and the composition change drives both ratios. B "
                    "supplies that mechanism. A would suggest a higher offer rate, not a lower one; "
                    "C would fall on the offer rate but not on acceptance; D is a remark about the "
                    "sector."
                ),
            },
            {
                "stem": (
                    "A city reports that its air is cleaner than a decade ago on every pollutant it "
                    "measures, while hospital admissions for asthma have risen."
                ),
                "q": "Which of the following, if true, most helps to reconcile the two facts?",
                "options": [
                    "The city has more cars than before.",
                    "The city's population has aged and grown, and its housing has become denser, "
                    "so more people live near the remaining traffic corridors and are exposed to "
                    "concentrations the citywide average does not capture.",
                    "Asthma is better diagnosed than before.",
                    "The city measures more pollutants than it used to.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a citywide mean can improve while the exposure of the people who fall "
                    "ill worsens, because location matters more than the average. B supplies both "
                    "a larger susceptible population and a concentration of exposure. A is "
                    "consistent with cleaner air, since vehicle standards also changed; C is a "
                    "plausible partial explanation but leaves the mismatch between measurement and "
                    "exposure untouched; D concerns the list, not the levels."
                ),
            },
            {
                "stem": (
                    "A firm moved its call centre to a cheaper location and its average call "
                    "handling time fell, while customer satisfaction also fell."
                ),
                "q": "Which of the following, if true, most helps to explain both movements?",
                "options": [
                    "The new location has lower rents.",
                    "Staff at the new location are paid partly by the number of calls handled, so "
                    "they end conversations sooner; the reduction in handling time reflects shorter "
                    "calls rather than faster work.",
                    "The firm trained its staff.",
                    "Some customers prefer email.",
                ],
                "answer": 1,
                "why": (
                    "Rule: when the measure of productivity is an input to the worker's pay, the "
                    "measure stops measuring service and starts measuring compliance with the "
                    "incentive. B supplies that and shows why satisfaction would fall at the same "
                    "time. A is a cost saving already implied; C would predict better service; D is "
                    "a channel preference with no link to either figure."
                ),
            },
            {
                "stem": (
                    "A country's birth rate rose in the year its government introduced a generous "
                    "child benefit. Three years later the birth rate had returned to its previous "
                    "level, and the benefit remained in place."
                ),
                "q": "Which of the following, if true, best explains the pattern?",
                "options": [
                    "The benefit is paid monthly.",
                    "The initial rise was largely couples who had already planned to have a child "
                    "bringing the birth forward to qualify, so the policy changed the timing of "
                    "births rather than the number, and the level returned once that group had "
                    "passed.",
                    "The country's population is ageing.",
                    "Childcare is expensive.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a temporary spike after a benefit is the signature of timing rather than "
                    "of a change in the total, and the return to trend confirms it. B states the "
                    "mechanism. A is a payment detail; C and D are standing conditions that did not "
                    "change when the rise and the fall occurred, so neither can explain the "
                    "pattern."
                ),
            },
            {
                "stem": (
                    "A town's recycling rate is the highest in its region, but the amount of waste "
                    "it sends to landfill has not fallen."
                ),
                "q": "Which of the following, if true, most helps to explain the two facts?",
                "options": [
                    "Recycling bins are collected fortnightly.",
                    "The town recycles a high share of a waste stream that has itself grown, because "
                    "it has more households and more packaging per household, so the tonnage left "
                    "over is unchanged.",
                    "Some residents compost at home.",
                    "The landfill is outside the town.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a rate and a tonnage answer different questions, and a rising total can "
                    "leave a constant remainder even as the share recycled climbs. B supplies the "
                    "arithmetic. A is a collection detail that does not change either figure; C "
                    "would reduce the waste stream, which makes the constant landfill harder to "
                    "explain; D is geography."
                ),
            },
            {
                "stem": (
                    "A government's literacy programme raised reading scores in the schools that "
                    "volunteered for it, but the national average reading score did not change."
                ),
                "q": "Which of the following, if true, most helps to explain the national result?",
                "options": [
                    "The programme was expensive.",
                    "The schools that volunteered were a small share of the country's schools and "
                    "already had above-average scores, so a gain within them moves the national "
                    "average by very little.",
                    "Some teachers opposed the programme.",
                    "The national test changed.",
                ],
                "answer": 1,
                "why": (
                    "Rule: an effect on a small, unrepresentative subset cannot move a national "
                    "mean, and B supplies both the size and the selection. A is a cost; C is "
                    "opposition that the reported gain suggests did not prevent implementation; D "
                    "would make the whole comparison meaningless, which the stimulus's claim of "
                    "gains in volunteer schools rules out."
                ),
            },
            {
                "stem": (
                    "A ferry company cut its fares and its passenger numbers rose by a fifth, but "
                    "its revenue fell."
                ),
                "q": "Which of the following, if true, most helps to explain the fall in revenue?",
                "options": [
                    "The ferries are old.",
                    "The cut was larger than the rise in passengers, since the extra passengers "
                    "were mostly people who had previously travelled at off-peak times and now "
                    "travelled at the same off-peak times for less.",
                    "The company advertised the cut.",
                    "Some passengers travel with cars.",
                ],
                "answer": 1,
                "why": (
                    "Rule: revenue falls when the price cut exceeds the volume gain and when the "
                    "additional volume is drawn from existing customers rather than new ones. B "
                    "supplies both, and the twenty per cent rise against a larger cut is the "
                    "arithmetic that settles it. A and D are facts about the service; C is "
                    "marketing spend, which affects costs rather than the revenue comparison."
                ),
            },
            {
                "stem": (
                    "A country's manufacturing employment fell over a decade in which its "
                    "manufacturing output rose. The government attributed the fall in employment to "
                    "import competition."
                ),
                "q": "Which of the following, if true, most weakens that attribution?",
                "options": [
                    "Imports rose over the decade.",
                    "Output rose because firms replaced labour with machinery, and the sectors most "
                    "exposed to imports were the ones that automated most, so the employment fall "
                    "tracks investment rather than trade.",
                    "Some manufacturers relocated abroad.",
                    "Wages in manufacturing rose.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a correlation between exposure and job loss does not identify the cause "
                    "if the exposed sectors also changed their production method. B shows the "
                    "employment fall following automation, and its rise in output is the pattern "
                    "automation predicts. A is the correlation the government already used; C is "
                    "relocation, a mechanism the stimulus does not measure; D is a wage trend that "
                    "would if anything push employment down, but it is not the government's claim."
                ),
            },
            {
                "stem": (
                    "A bookshop that opened a cafe found that its book sales rose, while its gross "
                    "margin fell."
                ),
                "q": "Which of the following, if true, most helps to explain the fall in margin?",
                "options": [
                    "The cafe employs six people.",
                    "Books are sold at a discount to attract cafe customers, and the cafe's own "
                    "margins are thin, so the mix shifted toward lower-margin sales even as the "
                    "total rose.",
                    "The shop is in a city centre.",
                    "Some customers buy only coffee.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a margin is a ratio, so it can fall while sales rise if the growth comes "
                    "from the cheaper product. B shows the discount and the mix, which is exactly "
                    "the ratio effect. A is a cost, which lowers profit but not the margin's "
                    "composition; C is location; D describes a customer type without the "
                    "quantities needed."
                ),
            },
            {
                "stem": (
                    "A vaccine programme reaches 90 per cent of children in a district, yet cases of "
                    "the disease rise in the district the following year, while cases fall "
                    "nationally."
                ),
                "q": "Which of the following, if true, most helps to explain the district's rise?",
                "options": [
                    "The vaccine is administered in two doses.",
                    "The district's programme began later than the national one and its cases this "
                    "year are concentrated among adults who were never vaccinated, so coverage of "
                    "children has not yet affected the group now falling ill.",
                    "Some parents refused the vaccine.",
                    "The district's population is growing.",
                ],
                "answer": 1,
                "why": (
                    "Rule: coverage in one group does not protect a different group, and a late "
                    "start means the effect has not arrived. B identifies both the group and the "
                    "timing. A is a dosing detail that applies nationally; C explains incomplete "
                    "coverage but the district reached ninety per cent; D is a demographic trend "
                    "that would affect counts of any disease."
                ),
            },
            {
                "stem": (
                    "A museum made entry free and its visitor numbers quadrupled, while its income "
                    "from donations and shop sales rose by less than the cost of the lost tickets."
                ),
                "q": "Which of the following, if true, best explains the shortfall?",
                "options": [
                    "The museum is in a tourist city.",
                    "Most of the additional visitors were local people on short repeat visits who "
                    "spent little in the shop, while the paying visitors the museum lost had been "
                    "tourists who typically bought a catalogue.",
                    "The shop sells postcards.",
                    "Some visitors came in groups.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a free-entry policy changes who comes as well as how many, and the "
                    "revenue per visitor can fall even as the count rises. B names both groups and "
                    "their spending, which explains the arithmetic. A is location; C is an "
                    "inventory detail; D is a fact about party size with no revenue implication."
                ),
            },
            {
                "stem": (
                    "A firm's employee survey shows that satisfaction with pay is high, but "
                    "voluntary departures have risen for two years."
                ),
                "q": "Which of the following, if true, most helps to explain the rise?",
                "options": [
                    "The firm has a pension scheme.",
                    "Departures are concentrated among staff in their late twenties, who report that "
                    "pay is fair but that they see no route to a more senior role, so the effective "
                    "complaint is promotion rather than pay.",
                    "Some staff work from home.",
                    "The firm's revenues have grown.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a survey measures what it asks, and satisfaction with pay says nothing "
                    "about the reason people leave when the reason lies elsewhere. B identifies the "
                    "group, the stated cause and the gap in the survey. A is a benefit; C is a "
                    "working arrangement; D is a financial fact that does not show why individuals "
                    "left."
                ),
            },
            {
                "stem": (
                    "A city's parks department reports that reported vandalism fell after it "
                    "installed brighter lighting, while the cost of repairs to park furniture rose."
                ),
                "q": "Which of the following, if true, most helps to explain the two facts?",
                "options": [
                    "The lighting is energy-efficient.",
                    "The brighter lighting allows staff and the public to see damage that was "
                    "previously not noticed, so more damage is now reported and repaired, and the "
                    "same is true of the reporting line used for vandalism.",
                    "Some parks are closed at night.",
                    "The city has more parks than before.",
                ],
                "answer": 1,
                "why": (
                    "Rule: better visibility changes both the behaviour and the record, and the two "
                    "effects can run in opposite directions on the two measures. B shows detection "
                    "rising, which raises repairs while the deterrent lowers incidents, and notes "
                    "that the reporting line was also affected. A is a running cost; C and D are "
                    "facts about access and scale that do not touch the measurement."
                ),
            },
            {
                "stem": (
                    "A country raised the legal age for buying cigarettes from 16 to 18. Smoking "
                    "among 16- and 17-year-olds fell, but total cigarette sales rose."
                ),
                "q": "Which of the following, if true, most helps to explain the rise in sales?",
                "options": [
                    "The price of cigarettes was unchanged.",
                    "The country's population of people over 18 grew, and smokers who had previously "
                    "bought informally because they were under the legal age began buying from shops "
                    "once they turned 18, moving purchases into the counted figures.",
                    "Some shops were fined for selling to minors.",
                    "Smuggling exists in the country.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a change in the legal boundary moves transactions between the counted and "
                    "uncounted economy as well as changing behaviour. B supplies both the larger "
                    "adult population and the shift of existing purchases into shops. A removes "
                    "price as an explanation, which is helpful but not sufficient; C supports the "
                    "policy; D would move sales the other way."
                ),
            },
        ],
    },
    7: {
        "title": "Assumption and necessary conditions",
        "note": "What the argument must take for granted, and what it merely finds convenient",
        "items": [
            {
                "stem": (
                    "A company plans to cut its marketing budget by a third, arguing that its brand "
                    "is well known and that customers will keep buying without prompting."
                ),
                "q": "The plan depends on which of the following assumptions?",
                "options": [
                    "Competitors spend more on marketing.",
                    "Customers' awareness of the brand will not decay faster than their repeat "
                    "purchases can sustain it, and no competitor will take the opportunity the "
                    "withdrawal creates.",
                    "The company's products are of high quality.",
                    "Marketing has never increased sales.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a saving justified by a stock of goodwill assumes the stock does not "
                    "deplete and that nobody else is drawing on it. B states both conditions, "
                    "either of which would defeat the plan. A describes the industry, not the "
                    "inference; C is about the product, which the argument does not question; D is "
                    "far too strong and is not needed."
                ),
            },
            {
                "stem": (
                    "A city proposes to reduce congestion by giving employers a tax credit for each "
                    "employee who works from home at least three days a week."
                ),
                "q": "Which of the following must be assumed for the proposal to reduce congestion?",
                "options": [
                    "Employees prefer working from home.",
                    "A significant share of peak road traffic is commuting, and enough employers will "
                    "claim the credit for the reduction in commuting to outweigh any extra "
                    "non-work journeys the arrangement creates.",
                    "Employers pay tax in the city.",
                    "Broadband is available.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a policy aimed at a component must reach a large enough share of the "
                    "total and must not generate an offsetting flow. B states both requirements. A "
                    "is a preference that the credit is designed to override; C is a fiscal detail "
                    "about who pays the credit; D is a precondition for the mechanism but not "
                    "sufficient, and it is not the largest of the gaps."
                ),
            },
            {
                "stem": (
                    "An education charity reports that students who read for pleasure for twenty "
                    "minutes a day score higher in every subject, and concludes that schools should "
                    "require twenty minutes of daily reading."
                ),
                "q": "The conclusion requires which of the following assumptions?",
                "options": [
                    "Twenty minutes is the optimal amount of reading.",
                    "The association is not produced by something the reading reflects, such as a "
                    "settled home and a habit of sustained attention, and requiring the reading "
                    "would produce the same benefit as choosing it.",
                    "Schools have twenty minutes to spare.",
                    "Some students already read for pleasure.",
                ],
                "answer": 1,
                "why": (
                    "Rule: moving from an observed association to a compulsory policy assumes the "
                    "cause runs in the direction claimed and survives the change from choice to "
                    "requirement. B states both, and the second is what usually fails. A is a "
                    "dosage question the study cannot settle; C is a scheduling objection; D "
                    "describes the current distribution rather than the inference."
                ),
            },
            {
                "stem": (
                    "A firm's internal audit finds that projects approved by the chief executive "
                    "deliver worse returns than projects approved by the investment committee, and "
                    "recommends that the chief executive stop approving projects."
                ),
                "q": "Which of the following must be assumed if the recommendation is to follow?",
                "options": [
                    "the investment committee has more members.",
                    "the projects reaching the chief executive are not different in kind, larger, "
                    "riskier or more speculative, in a way that would explain the lower returns "
                    "without any difference in the quality of the decision.",
                    "the chief executive is too busy.",
                    "returns are measured consistently.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a recommendation to change a decision-maker assumes the two decision "
                    "classes are comparable, since otherwise the comparison measures the portfolio "
                    "rather than the judgement. B is that assumption. A and C are descriptions of "
                    "the office; D is a precondition for any comparison at all and is weaker than "
                    "the confound B names."
                ),
            },
            {
                "stem": (
                    "A government argues that because its new rail line will cut journey times "
                    "between two cities from four hours to two, businesses will relocate to the "
                    "smaller city."
                ),
                "q": "Which of the following is a necessary assumption of that argument?",
                "options": [
                    "The line will be profitable.",
                    "Travel time is a material constraint on where the businesses locate, and the "
                    "remaining differences between the two cities do not offset the saving.",
                    "The smaller city has cheaper housing.",
                    "The line will carry freight as well as passengers.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a mechanism must be the thing that binds, and other factors must not "
                    "swamp it. B states both halves. A is a financial condition of the operator, "
                    "not a condition of relocation; C is one of the differences that could cut "
                    "either way; D is a service feature the argument does not need."
                ),
            },
            {
                "stem": (
                    "An online retailer says its recommendation system increases sales, because "
                    "customers who use the recommendations spend more than customers who do not."
                ),
                "q": "The claim depends on which of the following?",
                "options": [
                    "The recommendation system is proprietary.",
                    "Customers who use the recommendations would not have spent as much without "
                    "them, since heavier spenders may simply be the ones who seek recommendations.",
                    "The retailer has many products.",
                    "Some customers ignore recommendations.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a comparison between users and non-users supports a causal claim only if "
                    "the users were not already the bigger spenders. B states that counterfactual. "
                    "A is ownership; C is catalogue size; D describes the control group's "
                    "behaviour rather than the inference."
                ),
            },
            {
                "stem": (
                    "A city plans to reduce ambulance response times by adding four ambulances. An "
                    "analyst notes that response times are worst in the outer suburbs."
                ),
                "q": "Which of the following must be true for the plan to work?",
                "options": [
                    "The city has four fire stations.",
                    "The delay is caused by the number of vehicles available rather than by distance, "
                    "traffic or the location of the stations, and the new vehicles can be stationed "
                    "where the worst times occur.",
                    "The suburbs are growing.",
                    "Ambulance crews are well trained.",
                ],
                "answer": 1,
                "why": (
                    "Rule: capacity is one possible binding constraint, and adding capacity helps "
                    "only if capacity is what binds and if the addition can be placed where the "
                    "problem is. B states both. A is a fact about another service; C would worsen "
                    "the problem regardless of the plan; D is about quality of care rather than "
                    "arrival time."
                ),
            },
            {
                "stem": (
                    "A company announces that it will stop selling a product after reports linking it "
                    "to a health risk, saying that it acts on precaution even though the evidence is "
                    "not conclusive."
                ),
                "q": "The company's stated reasoning assumes that",
                "options": [
                    "the product is unprofitable.",
                    "the cost of the risk, weighted by the possibility that the reports are correct, "
                    "exceeds the cost of withdrawing before the evidence is settled.",
                    "the health risk will eventually be proved.",
                    "competitors will withdraw similar products.",
                ],
                "answer": 1,
                "why": (
                    "Rule: precaution is a decision under uncertainty, and it is only coherent if "
                    "the expected cost of acting is lower than the expected cost of waiting. B "
                    "states that comparison. A is a different motive the announcement does not "
                    "give; C is stronger than precaution requires, since the whole point is acting "
                    "without proof; D concerns the market rather than the reasoning."
                ),
            },
            {
                "stem": (
                    "A newspaper argues that because readership of its foreign coverage has fallen, "
                    "it should close its foreign bureaux and rely on wire services."
                ),
                "q": "Which of the following is an assumption the argument requires?",
                "options": [
                    "Wire services are cheaper than bureaux.",
                    "The bureau's value to readers is exhausted by the readership of the pages it "
                    "fills, and wire copy would serve those readers no worse, including the "
                    "readers who buy the paper for its foreign reporting.",
                    "Foreign news is expensive to produce.",
                    "Readers prefer domestic news.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a cost decision based on one measure assumes that measure captures the "
                    "whole value and that the substitute is equivalent. B states both; the second "
                    "half matters because bureaux can support the paper's standing even when the "
                    "page count is small. A and C are cost facts that motivate the question rather "
                    "than answer it; D is the same readership evidence restated."
                ),
            },
            {
                "stem": (
                    "A study shows that firms with a works council have lower staff turnover, and a "
                    "politician proposes to require works councils in all firms."
                ),
                "q": "Which of the following must be assumed for the proposal to work?",
                "options": [
                    "works councils are inexpensive.",
                    "the lower turnover in firms with councils is caused by the councils rather than "
                    "by the kinds of firms that choose to have them, and a mandated council would "
                    "work as a voluntary one does.",
                    "turnover is costly.",
                    "workers want councils.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a mandate generalises a voluntary arrangement, so it assumes both that "
                    "the effect is causal and that mandatory adoption reproduces voluntary "
                    "adoption. B states both. A and C are reasons the policy might be worthwhile but "
                    "not conditions of the inference; D is about preference, which is not the claim "
                    "being made."
                ),
            },
            {
                "stem": (
                    "A chief executive argues that because the firm's customer complaints have fallen "
                    "for three years, its service has improved and its bonus targets should be met."
                ),
                "q": "Which of the following must be assumed by the argument above?",
                "options": [
                    "complaints are recorded accurately and completely.",
                    "the fall in complaints reflects better service rather than fewer customers, a "
                    "harder-to-use complaints channel or a change in what customers expect, and the "
                    "target was defined in terms of complaints rather than service quality.",
                    "customers are satisfied.",
                    "the firm's competitors have similar records.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a falling count has at least four explanations, and an argument that "
                    "moves from the count to a quality claim must exclude the other three. B lists "
                    "them and adds the definitional point that decides whether the target is met. A "
                    "is a measurement assumption but covers only one of the alternatives; C restates "
                    "the conclusion; D is an industry comparison."
                ),
            },
            {
                "stem": (
                    "A philanthropist funds a programme that gives every student in a district a "
                    "laptop, arguing that access to a computer is the main barrier to learning to "
                    "code."
                ),
                "q": "Which of the following must be assumed by the argument above?",
                "options": [
                    "the laptops are of good quality.",
                    "students have the time, teaching and connectivity to use the laptops, and that "
                    "the barrier the programme removes is the one that is actually binding.",
                    "coding is a valuable skill.",
                    "other districts lack laptops.",
                ],
                "answer": 1,
                "why": (
                    "Rule: removing one obstacle helps only if that obstacle was the binding one. B "
                    "states it and names the complements the laptops need. A is a quality detail "
                    "within the same obstacle; C is a value judgement the argument does not need; D "
                    "compares districts rather than testing the mechanism."
                ),
            },
            {
                "stem": (
                    "A city argues that because traffic fatalities fell after it lowered the speed "
                    "limit on its ring road, other cities should lower theirs."
                ),
                "q": "Which of the following is the most important assumption behind that advice?",
                "options": [
                    "The ring road is busy.",
                    "The fall in fatalities was caused by the lower limit rather than by other "
                    "changes in the same period, and the conditions that made it work, enforcement, "
                    "road design, traffic mix, are present in the other cities.",
                    "Drivers objected to the change.",
                    "Fatalities are the only relevant outcome.",
                ],
                "answer": 1,
                "why": (
                    "Rule: generalising a policy requires both internal validity and external "
                    "validity, and B names one of each. A is a description of the site; C is "
                    "opposition; D is a claim about which outcomes matter, which concerns the "
                    "policy's merits rather than the inference from one city to others."
                ),
            },
            {
                "stem": (
                    "A teacher argues that because students who submit drafts early get higher "
                    "marks, the school should require early drafts."
                ),
                "q": "Which of the following must be assumed by the argument above?",
                "options": [
                    "early drafts are easy to produce.",
                    "submitting early is a cause of the higher marks rather than a marker of the "
                    "students who were already organised and able, and requiring drafts from "
                    "everyone would produce the same benefit.",
                    "teachers have time to read drafts.",
                    "marks are fair.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a trait correlated with success is usually a marker of other traits, so a "
                    "policy that requires the trait must show it is a lever. B states both halves of "
                    "that. A is a difficulty claim; C is a resourcing objection; D is about the "
                    "reliability of marks rather than the causal direction."
                ),
            },
            {
                "stem": (
                    "A retailer plans to cut opening hours to save costs, arguing that most sales "
                    "occur in the middle of the day."
                ),
                "q": "Which of the following must be assumed for the plan to save money?",
                "options": [
                    "staff are paid hourly.",
                    "the customers who shop at the margins do not contribute a disproportionate share "
                    "of profit, and the sales lost by closing early are smaller than the costs saved.",
                    "the afternoon is the quietest period.",
                    "the retailer has other stores.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a count of transactions is not a count of profit, and a saving must exceed "
                    "the revenue forgone. B states both. A is a pay structure that makes the saving "
                    "possible but does not make it worthwhile; C restates the premise; D is "
                    "irrelevant to the calculation."
                ),
            },
            {
                "stem": (
                    "A public-health body recommends that all adults take a daily vitamin tablet, "
                    "citing studies in which people with low vitamin levels had worse health "
                    "outcomes."
                ),
                "q": "Which of the following must be assumed if the recommendation is to follow?",
                "options": [
                    "vitamin tablets are safe.",
                    "raising vitamin levels by supplementation improves outcomes for people whose "
                    "levels are low, rather than low levels being a marker of illness or of poor "
                    "diet that the tablet does not address.",
                    "most adults have low vitamin levels.",
                    "the studies were large.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a marker of illness is not a cause of it, and the recommendation needs the "
                    "supplement to act on the mechanism. B states that and names the rival account. "
                    "A is a safety question that matters but is not the inference's gap; C would "
                    "widen the target group without fixing the causal problem; D concerns study "
                    "size, not direction."
                ),
            },
            {
                "stem": (
                    "A transport authority argues that because cycle-hire schemes in other cities "
                    "reduced car use, its own scheme will reduce congestion."
                ),
                "q": "Which of the following must be assumed by the argument above?",
                "options": [
                    "cycling is healthy.",
                    "the cities' reductions were caused by the schemes and this city has the "
                    "conditions, density, trip lengths, existing cycle infrastructure, that made "
                    "those reductions possible.",
                    "the scheme will be popular with tourists.",
                    "the authority can fund the scheme.",
                ],
                "answer": 1,
                "why": (
                    "Rule: an argument from other cities needs both a causal reading of their "
                    "experience and comparable conditions here. B states both. A is a benefit "
                    "unrelated to congestion; C and D are demand and funding questions that affect "
                    "whether the scheme exists rather than whether it reduces congestion."
                ),
            },
            {
                "stem": (
                    "A regulator proposes to require that all financial advice be given by "
                    "commission-free advisers, arguing that commissions led advisers to recommend "
                    "products that paid them most."
                ),
                "q": "Which of the following must be assumed for the proposal to work?",
                "options": [
                    "advisers are well qualified.",
                    "removing the commission removes the incentive to favour expensive products, and "
                    "a fee paid by the client does not create a comparable incentive to recommend "
                    "more or costlier advice than the client needs.",
                    "clients do not understand commissions.",
                    "products are easy to compare.",
                ],
                "answer": 1,
                "why": (
                    "Rule: replacing one incentive with another requires showing the new one is not "
                    "equivalent, and B states both halves. A is a qualification question; C explains "
                    "why the original problem existed but not why the remedy works; D concerns "
                    "comparability of products rather than the adviser's motive."
                ),
            },
            {
                "stem": (
                    "A coaching institute publishes that nine out of ten of its students who sat a "
                    "particular entrance test were offered a place, and charges a premium on the "
                    "strength of that figure."
                ),
                "q": "Which of the following, if true, most weakens the inference from that figure?",
                "options": [
                    "The institute has been running for twelve years.",
                    "The institute admits students by its own test and only enters those who score "
                    "in the top fifth of it for the entrance examination, so the offer rate reflects "
                    "whom it admitted rather than what it taught them.",
                    "The institute's fees are higher than its competitors'.",
                    "Some students sit the test more than once.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a success rate is meaningless without the admission policy that produced "
                    "the cohort, because selection does the work that the teaching is credited with. "
                    "B supplies it. A is longevity; C is a price comparison the stimulus already "
                    "implies; D is a detail about the test rather than the selection."
                ),
            },
            {
                "stem": (
                    "A government reports that its apprenticeship scheme placed 30,000 young people "
                    "in work, and claims that the scheme reduced youth unemployment."
                ),
                "q": "Which of the following, if true, most weakens the claim?",
                "options": [
                    "The scheme cost more per place than expected.",
                    "Youth unemployment fell by far less than 30,000 across the country, and many of "
                    "the placements were with employers who had taken on apprentices in earlier years "
                    "without any subsidy.",
                    "The scheme was advertised on television.",
                    "Some participants left before completing the course.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a gross placement count is not a net change in employment, and deadweight "
                    "placements account for the difference. B supplies both the aggregate comparison "
                    "and the reason the places would have existed anyway. A is cost; C and D are "
                    "delivery facts that do not measure the counterfactual."
                ),
            },
        ],
    },
}
