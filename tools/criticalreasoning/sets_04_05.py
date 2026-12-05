"""Critical Reasoning sets 4 and 5.

Set 4 is policy and institutional reasoning, the kind of argument the paper uses
when the passage describes a rule, an incentive or a reform and asks what
follows. Set 5 is principle, paradox and parallel reasoning, including the
'which must be true' and 'which is the flaw' variants that appear in CR 1.

Sources and the exam-level rule are stated in sets_01_05.py.
"""

SETS = {
    4: {
        "title": "Policy, incentives and institutions",
        "note": "Rules and their side effects, incentive design, and what a reform can and cannot show",
        "items": [
            {
                "stem": (
                    "A city introduces a fine for households whose recycling bins contain more "
                    "than ten per cent non-recyclable material. Six months later, the "
                    "contamination rate in collected recycling has fallen, but the total tonnage "
                    "of recycling collected has fallen by a fifth."
                ),
                "q": "Which of the following is the most reasonable inference?",
                "options": [
                    "Households have become better at sorting their waste and are recycling more of it.",
                    "The fine has improved the quality of what is collected, while some households now put recyclable material in the general waste to avoid the risk of a fine.",
                    "The city's waste problem has been solved.",
                    "The fine was set too low to change behaviour.",
                ],
                "answer": 1,
                "why": (
                    "Rule: read a quality measure and a quantity measure together, because a "
                    "penalty on contamination creates an incentive to hide material as well as to "
                    "sort it. B accounts for both movements at once. A explains only the "
                    "contamination figure and contradicts the tonnage; C ignores the material now "
                    "going to landfill; D is contradicted by the fall in both numbers, which shows "
                    "behaviour did change."
                ),
            },
            {
                "stem": (
                    "A hospital pays its consultants a fixed salary. A review finds that patients "
                    "waiting for routine operations wait longer at this hospital than at nearby "
                    "hospitals that pay consultants for each operation performed."
                ),
                "q": "Which of the following, if true, most weakens the inference that payment by operation would shorten waits here?",
                "options": [
                    "The consultants at this hospital are more experienced than those nearby.",
                    "The hospital's operating theatres are fully booked and there are not enough "
                    "anaesthetists to staff additional lists, so the number of operations is "
                    "limited by capacity rather than by consultants' willingness.",
                    "Patients at this hospital are on average older.",
                    "The nearby hospitals also pay some staff a fixed salary.",
                ],
                "answer": 1,
                "why": (
                    "Rule: an incentive works only on the margin it controls. B shows the binding "
                    "constraint is theatre time and anaesthetists, so paying per operation cannot "
                    "increase the number performed, the comparison elsewhere reflects different "
                    "capacity. A describes quality and, with C, would if anything predict worse "
                    "waits without explaining them; D shows the contrast is not clean, which is a "
                    "reason to distrust the original comparison rather than a reason the reform "
                    "would work."
                ),
            },
            {
                "stem": (
                    "A government offers a subsidy for every electric bus an operator buys. After "
                    "three years the number of electric buses on the road has risen sharply, but "
                    "the total number of bus journeys has barely changed and fares have risen."
                ),
                "q": "Which of the following best explains the outcome?",
                "options": [
                    "Electric buses are more expensive to buy than diesel buses.",
                    "Operators replaced buses at the end of their normal life and used the "
                    "subsidy to cover the higher purchase price, so the fleet turned over without "
                    "growing and the subsidy went to a replacement that would have happened anyway.",
                    "Passengers prefer electric buses.",
                    "The subsidy was paid only to operators with more than fifty buses.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a subsidy for an input raises the quantity of that input, not "
                    "necessarily the output the policy is aimed at. B describes full "
                    "substitution at the moment of natural replacement, which leaves journeys "
                    "unchanged and lets the operator keep fares high. A gives the reason a subsidy "
                    "was needed but not why journeys stayed flat; C concerns preference, not "
                    "supply; D restricts eligibility without explaining the pattern."
                ),
            },
            {
                "stem": (
                    "A professional body requires every member to complete twenty hours of "
                    "continuing education each year. Members who complete the requirement are no "
                    "less likely to be the subject of a misconduct finding than members who fall "
                    "short of it."
                ),
                "q": "Which of the following, if true, most weakens the conclusion that the requirement does not improve conduct?",
                "options": [
                    "The requirement is easy to satisfy.",
                    "Most members satisfy the requirement by attending lectures they would have "
                    "attended anyway, but a minority who would otherwise have done no training "
                    "are required to do some, and their misconduct rate has fallen.",
                    "Misconduct findings are rare.",
                    "Some members complete more than twenty hours.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a policy that binds only part of the population will show little effect "
                    "in a whole-population average even when it works where it binds. B isolates "
                    "the group the requirement actually changes and reports an improvement there, "
                    "which is what the aggregate masks. A is about ease, not effect; C is a base "
                    "rate, which would make any effect harder to detect rather than show there is "
                    "none; D is a detail about a subset already satisfying the rule."
                ),
            },
            {
                "stem": (
                    "A country raises the minimum wage by 12 per cent. A year later, employment in "
                    "the low-wage sectors it covers is unchanged, and average hourly earnings in "
                    "those sectors have risen by 11 per cent."
                ),
                "q": "Which of the following is best supported by those figures?",
                "options": [
                    "Raising the minimum wage never reduces employment.",
                    "Either employers absorbed the increase, passed it on in prices, or made "
                    "offsetting savings elsewhere, since the same number of people are working "
                    "fewer total hours at higher hourly pay is not the pattern shown.",
                    "The policy had no economic effect.",
                    "Workers in those sectors now earn more per hour than workers elsewhere.",
                ],
                "answer": 1,
                "why": (
                    "Rule: an unchanged headcount with higher hourly pay leaves the cost somewhere, "
                    "and the conclusion must name the possibilities rather than none of them. B "
                    "does that, while noting the hours pattern the figures do not show. A turns "
                    "one episode into a general law; C mistakes an unchanged count for an "
                    "unchanged economy, when wage costs clearly rose; D requires a comparison "
                    "with other sectors the passage never makes."
                ),
            },
            {
                "stem": (
                    "A university introduces anonymous marking, in which examiners do not see "
                    "students' names. The share of first-class degrees awarded to students from "
                    "state schools rises, while the share awarded to students from private schools "
                    "falls."
                ),
                "q": "Which of the following, if true, would most weaken the claim that anonymous marking removed bias against state-school students?",
                "options": [
                    "The university has more state-school students than private-school students.",
                    "Examiners had previously been able to infer a student's background from the "
                    "choice of optional modules and from the writing style of coursework, which "
                    "anonymous marking does not cover, and the shift appeared only in coursework "
                    "marks, not in blind-marked exams.",
                    "The overall share of first-class degrees did not change.",
                    "Anonymous marking was introduced in all faculties at once.",
                ],
                "answer": 1,
                "why": (
                    "Rule: to attribute a change to a mechanism, check whether the change appears "
                    "where the mechanism operates. B shows the shift confined to coursework, "
                    "which remained identifiable, so the explanation and the pattern do not line "
                    "up. A is a composition fact that does not address the change; C is consistent "
                    "with redistribution between groups; D describes the rollout rather than the "
                    "effect."
                ),
            },
            {
                "stem": (
                    "A city requires developers of new office buildings to provide one secure "
                    "bicycle parking space for every two hundred square metres of floor area. "
                    "Cycling to work in the city has not increased in the three years since the "
                    "rule took effect."
                ),
                "q": "Which of the following, if true, most helps to explain why the rule did not increase cycling?",
                "options": [
                    "The city has a temperate climate.",
                    "The rule applies only to buildings completed after it took effect, and those "
                    "buildings house a small fraction of the city's office workers, most of whom "
                    "still commute to older buildings with no such facility.",
                    "Some developers objected to the rule.",
                    "Bicycle parking is cheaper to provide than car parking.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a policy can be well designed and still invisible if its coverage is "
                    "tiny relative to the population it is meant to move. B quantifies the "
                    "coverage and so accounts for the flat result. A is a condition that applies "
                    "to the whole city and would predict low cycling with or without the rule; C "
                    "is political reaction, not a mechanism; D explains why developers can comply "
                    "cheaply, which makes the rule easier to meet rather than ineffective."
                ),
            },
            {
                "stem": (
                    "A regulator requires banks to hold more capital against risky loans. Banks "
                    "respond by moving some lending into subsidiaries that are not covered by the "
                    "requirement."
                ),
                "q": "Which of the following is the most reasonable conclusion for the regulator to draw?",
                "options": [
                    "The requirement was unnecessary.",
                    "The requirement may have raised the measured capital ratio without reducing "
                    "the risk in the banking system, so the rule needs to be extended to the "
                    "subsidiaries rather than withdrawn.",
                    "Banks are insolvent.",
                    "Risky lending has stopped.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a ratio is a measure, and a rule attached to a measure invites "
                    "rearrangement of the book rather than a change in the risk. B states both "
                    "the diagnosis and the proportionate response. A goes too far, since the "
                    "problem is circumvention rather than the goal; C and D are contradicted by "
                    "the stimulus, which shows lending continuing elsewhere."
                ),
            },
            {
                "stem": (
                    "A scholarship programme gives a full fee waiver to the top one per cent of "
                    "each school's graduating class, at any university they attend. An evaluation "
                    "finds that recipients graduate at higher rates than students with similar "
                    "school results who did not receive the award."
                ),
                "q": "Which of the following, if true, most weakens the conclusion that the scholarship causes higher graduation rates?",
                "options": [
                    "The scholarship covers fees but not living costs.",
                    "Recipients are chosen within their own school, so a student at a weak school "
                    "can win with results far below those of a non-recipient at a strong school, "
                    "and the comparison group is drawn from the strongest schools.",
                    "The programme is funded by a private donor.",
                    "Some recipients attend universities far from home.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a comparison group must be comparable, and 'similar school results' is "
                    "not similar if the results come from different schools. B shows the two "
                    "groups drawn from different distributions, which destroys the control. A and "
                    "D describe features of the award that would affect recipients' finances or "
                    "location but do not break the comparison; C is a fact about funding."
                ),
            },
            {
                "stem": (
                    "A government publishes waiting-time data for its hospitals monthly and "
                    "attaches a financial penalty to any hospital that misses the target. Over two "
                    "years the published figures improve substantially, and clinicians report that "
                    "patients are being kept on trolleys in corridors until a bed is officially "
                    "recorded as available."
                ),
                "q": "Which of the following is the most reasonable conclusion?",
                "options": [
                    "The waiting-time data are fabricated.",
                    "The target measures the moment a patient is recorded as admitted rather than "
                    "the care actually received, so the improvement is in the measurement and the "
                    "penalty has produced gaming rather than shorter waits.",
                    "Clinicians are unreliable witnesses.",
                    "The penalty should be increased.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a target attached to a definition will be met at the definition. B names "
                    "the mechanism and the evidence for it, trolley care continuing while the "
                    "clock is stopped, and so distinguishes gaming from fraud. A is an accusation "
                    "the stimulus does not support; C dismisses testimony without reason; D would "
                    "strengthen the incentive to game, which is the opposite of the diagnosis."
                ),
            },
            {
                "stem": (
                    "A local authority bans cars from its high street between ten in the morning "
                    "and six in the evening. Footfall rises, but takings at the shops on the "
                    "street fall slightly."
                ),
                "q": "Which of the following, if true, most helps to explain the pattern?",
                "options": [
                    "The street has forty shops.",
                    "The shops' customers previously arrived by car and bought bulky goods, while "
                    "the additional footfall consists mainly of passers-through buying nothing.",
                    "Parking in nearby streets is unrestricted.",
                    "The ban was opposed by some retailers.",
                ],
                "answer": 1,
                "why": (
                    "Rule: footfall is a count of people, not of spend, and the two can move in "
                    "opposite directions when the composition of the crowd changes. B supplies "
                    "both the lost high-value customers and the low-value arrivals. A is scale "
                    "without content; C concerns the alternative to the banned street but does not "
                    "explain the divergence; D is opposition, not a mechanism."
                ),
            },
            {
                "stem": (
                    "A firm switches from annual performance reviews to continuous feedback. "
                    "Turnover among new hires falls, and the average tenure of the firm's "
                    "engineers rises."
                ),
                "q": "Which of the following, if true, most strengthens the claim that continuous feedback caused those changes?",
                "options": [
                    "The firm also raised salaries that year.",
                    "New hires in a comparable division that kept annual reviews, and whose pay and "
                    "work were otherwise unchanged, showed no change in turnover over the same "
                    "period.",
                    "Continuous feedback was popular with managers.",
                    "The firm's overall headcount grew.",
                ],
                "answer": 1,
                "why": (
                    "Rule: the strongest support for a cause is a comparison group that differed "
                    "only in that cause. B supplies one and finds the effect absent, which rules "
                    "out firm-wide trends. A introduces a rival cause that could explain the same "
                    "result; C is a preference, not an outcome; D is growth, which says nothing "
                    "about why people stayed."
                ),
            },
            {
                "stem": (
                    "A country's courts publish every judgment with the judge's name attached. A "
                    "reform proposes removing the names from first-instance judgments, arguing that "
                    "anonymity will reduce the influence of a judge's reputation on the outcome."
                ),
                "q": "Which of the following is the most serious objection to the reform as stated?",
                "options": [
                    "Publishing judgments is expensive.",
                    "The argument assumes that reputation influences outcomes, but the influence it "
                    "identifies is on the parties and lawyers appearing before the judge rather "
                    "than on judges deciding, and anonymous judgments would not prevent either "
                    "party from knowing who is hearing the case.",
                    "Some judges have served for many years.",
                    "Other countries publish judgments differently.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a reform must act on the channel the problem uses. B shows the effect "
                    "runs through the identity of the judge in the courtroom, which anonymity in "
                    "the published text leaves untouched, so the reform cannot deliver its stated "
                    "benefit. A is a cost; C is a fact about tenure; D is comparative description "
                    "with no argument attached."
                ),
            },
            {
                "stem": (
                    "An insurer offers a discount to policyholders who install a device that "
                    "records their driving. Take-up is highest among drivers who already describe "
                    "themselves as careful, and the claims rate among those drivers is lower than "
                    "the insurer's average."
                ),
                "q": "Which of the following, if true, most weakens the conclusion that the device reduced claims?",
                "options": [
                    "The device requires a smartphone.",
                    "Drivers who describe themselves as careful have lower claims rates whether or "
                    "not they install the device, so the discount selects low-risk drivers rather "
                    "than changing their driving.",
                    "The discount reduces the insurer's revenue per policy.",
                    "Some drivers removed the device after a year.",
                ],
                "answer": 1,
                "why": (
                    "Rule: when take-up is voluntary, the enrolled group differs from the average "
                    "before any device is fitted. B shows the difference pre-exists and is "
                    "measured by self-description, which is selection. A is an access condition; C "
                    "is a pricing consequence; D describes later attrition without addressing the "
                    "comparison the conclusion rests on."
                ),
            },
            {
                "stem": (
                    "A city's fire service responds to more false alarms than real fires. It "
                    "proposes to stop responding to automatic alarms from buildings that have "
                    "produced three false alarms in a year."
                ),
                "q": "Which of the following, if true, is the most important consideration in "
                    "assessing the proposal?",
                "options": [
                    "Automatic alarms are expensive to install.",
                    "Buildings with repeated false alarms are also, in a disproportionate number "
                    "of cases, buildings where a real fire would endanger many people, so the "
                    "savings in call-outs would be offset by a slower response where the cost of "
                    "delay is highest.",
                    "Firefighters prefer fighting real fires.",
                    "The city has grown in recent years.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a de minimis rule trades a certain cost against a contingent one, and it "
                    "is only sound if the contingent cases are small. B shows the excluded "
                    "buildings are exactly those where delay is most costly, which is the fact "
                    "that decides the policy. A is a cost to building owners rather than to the "
                    "decision; C and D do not bear on the trade-off."
                ),
            },
            {
                "stem": (
                    "A country's tax authority publishes a list of the largest taxpayers, ranked by "
                    "amount paid. The largest companies have objected, and the authority has "
                    "withdrawn the list, saying that publication put commercially sensitive "
                    "information in the public domain."
                ),
                "q": "Which of the following, if true, most weakens the authority's stated reason?",
                "options": [
                    "The authority collects less tax than it is owed.",
                    "The amounts paid are already disclosed in the companies' audited accounts, "
                    "and the list added no figure that was not previously public.",
                    "Small businesses were never on the list.",
                    "The list was published once a year.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a claim that publication disclosed sensitive information fails if "
                    "nothing new was disclosed. B shows the list added only a ranking to figures "
                    "already public, so the stated reason cannot be the real one. A is a "
                    "different criticism of the authority; C identifies who was omitted rather "
                    "than what was revealed; D is a frequency, not a disclosure."
                ),
            },
            {
                "stem": (
                    "A charity gives cash to households in a drought-affected region rather than "
                    "distributing food. An evaluation finds that households receiving cash ate "
                    "better, but that the price of staple grain in the region rose during the "
                    "programme."
                ),
                "q": "Which of the following is the most reasonable conclusion?",
                "options": [
                    "Cash transfers are always better than food distribution.",
                    "The cash improved recipients' diets, while the rise in grain prices suggests "
                    "part of the benefit may have been transferred to local sellers and possibly "
                    "to non-recipients who now pay more, so the net gain is smaller than the "
                    "recipients' improvement.",
                    "The programme failed.",
                    "The price rise proves the programme was badly designed.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a benefit measured on recipients can coexist with a cost imposed on "
                    "others, and a conclusion must count both. B does that without overturning the "
                    "measured gain. A generalises from one region to a rule; C ignores the "
                    "improvement in diets; D attributes to design a price effect that may be "
                    "supply-driven and is not evidence of poor design by itself."
                ),
            },
            {
                "stem": (
                    "A firm announces that it will no longer ask candidates for their current "
                    "salary. Internal data show that the salaries offered to new hires became more "
                    "variable after the change, while the average offer was unchanged."
                ),
                "q": "Which of the following, if true, most helps to explain why average offers did not fall?",
                "options": [
                    "The firm advertises widely.",
                    "Managers previously anchored offers on the candidate's current salary, which "
                    "compressed offers toward the low end for candidates who had been underpaid "
                    "elsewhere; without the anchor, offers were set against the firm's own pay "
                    "bands, which had not changed.",
                    "Some candidates declined offers.",
                    "The labour market is competitive.",
                ],
                "answer": 1,
                "why": (
                    "Rule: removing an anchor redistributes offers around the reference that "
                    "replaces it, so the mean moves only if the new reference differs from the "
                    "old average. B explains both the wider spread and the unchanged mean. A and "
                    "D are market descriptions with no mechanism; C explains the firm's "
                    "difficulty, not the level of its offers."
                ),
            },
            {
                "stem": (
                    "A regulator requires that every drug advertisement in a medical journal carry "
                    "a balanced summary of the drug's risks. Studies show that journals with the "
                    "requirement publish fewer advertisements for new drugs than journals without "
                    "it."
                ),
                "q": "Which of the following conclusions is best supported?",
                "options": [
                    "The requirement improves the safety of prescribing.",
                    "The requirement raises the cost of advertising new drugs, which reduces the "
                    "volume of such advertising, and the effect on prescribing cannot be "
                    "established from these studies.",
                    "New drugs are more dangerous than old ones.",
                    "Doctors do not read advertisements.",
                ],
                "answer": 1,
                "why": (
                    "Rule: the studies measure advertising volume, and only claims about volume "
                    "follow. B states that limit and names the plausible mechanism behind it. A "
                    "requires evidence about prescribing, which the studies do not contain; C is "
                    "a general claim about risk unsupported by an advertising rule; D contradicts "
                    "the premise that journals carry advertising at all."
                ),
            },
            {
                "stem": (
                    "A city's buses accept contactless cards, and boarding is faster. Average "
                    "journey times have nevertheless risen slightly since the change."
                ),
                "q": "Which of the following, if true, most helps to explain the rise?",
                "options": [
                    "Contactless cards are widely held.",
                    "Faster boarding made the service more attractive, so more passengers now use "
                    "it and buses spend longer at stops picking them up, and dwell time at busy "
                    "stops has increased.",
                    "Some passengers still pay in cash.",
                    "The city has bought new buses.",
                ],
                "answer": 1,
                "why": (
                    "Rule: an improvement in service quality increases demand, and demand adds "
                    "time at the very place the improvement was meant to save it. B supplies that "
                    "loop and names the measured quantity, dwell time. A is about the payment "
                    "method's diffusion; C is the residual of the old system; D describes the "
                    "fleet without a mechanism."
                ),
            },
        ],
    },
    5: {
        "title": "Principles, paradoxes and parallel reasoning",
        "note": "Which must be true, which is the flaw, and which argument has the same structure",
        "items": [
            {
                "stem": (
                    "Either Perry's faction or Tucker's faction, but not both, will win control of "
                    "the government. If Perry's faction wins, the nation will suffer economically. "
                    "If Tucker's faction wins, the nation will suffer militarily."
                ),
                "q": "Given those statements, which of the following must be true?",
                "options": [
                    "It is possible, but not certain, that the nation will suffer neither economically nor militarily.",
                    "If the nation suffers economically, it is certain that Perry's faction has won.",
                    "It is certain that the nation will suffer either economically or militarily, and certain that it will not suffer both.",
                    "If the nation suffers militarily, it is possible, but not certain, that Tucker's faction has won.",
                ],
                "answer": 2,
                "why": (
                    "Rule: exactly one branch will occur, and each branch has a consequence, so one "
                    "of the two consequences must occur and, since the branches exclude each other, "
                    "not both, C. A denies the consequence the second premise guarantees; B "
                    "affirms the consequent, since economic suffering could be caused by something "
                    "else; D weakens a conditional into a possibility when the premises already "
                    "fix the outcome."
                ),
            },
            {
                "stem": (
                    "A magazine reports that the ancient city was destroyed by an earthquake, "
                    "citing a layer of collapsed masonry across the site. A reader objects that the "
                    "same layer could have been produced by the city's own abandonment and "
                    "gradual collapse."
                ),
                "q": "The reader's objection is best described as",
                "options": [
                    "a claim that the evidence is fabricated.",
                    "a demonstration that the proposed cause is not the only one consistent with the evidence, so the conclusion is not established.",
                    "an argument that earthquakes never destroy cities.",
                    "a demand for more excavation before any conclusion is drawn.",
                ],
                "answer": 1,
                "why": (
                    "Rule: an argument to the best explanation is defeated by showing a rival "
                    "explanation fits the same evidence equally well. B names that move exactly. A "
                    "accuses the magazine of invention, which the reader does not do; C overstates "
                    "the objection into a general denial; D asks for more work, which is a "
                    "procedure rather than the logical point the reader makes."
                ),
            },
            {
                "stem": (
                    "Every student who is awarded the prize has submitted an original project. "
                    "Some students who submitted an original project did not attend the summer "
                    "school. Therefore some students who were awarded the prize did not attend the "
                    "summer school."
                ),
                "q": "Which of the following most precisely identifies the flaw?",
                "options": [
                    "The argument assumes that every original project deserves a prize.",
                    "The middle term is undistributed: the students who did not attend the summer "
                    "school may be exactly the original-project students who were not awarded the "
                    "prize, so nothing follows about the prizewinners.",
                    "The argument confuses a necessary condition with a sufficient one.",
                    "The premises are about different years.",
                ],
                "answer": 1,
                "why": (
                    "Rule: from 'all prizewinners are original' and 'some original are "
                    "non-attenders' nothing follows about prizewinners, because the non-attenders "
                    "may be outside the prizewinner set. B states that gap. A introduces a value "
                    "judgement absent from the argument; C describes the reverse of the error, "
                    "which is treating a necessary condition as sufficient; D adds a fact the "
                    "stimulus does not contain."
                ),
            },
            {
                "stem": (
                    "A columnist writes that because a hospital's death rate is higher than its "
                    "neighbours', a patient should choose a different hospital. A surgeon replies "
                    "that the hospital takes the region's most severe trauma cases, and that its "
                    "death rate among patients with the same severity of injury is the lowest in "
                    "the region."
                ),
                "q": "The surgeon's reply works by",
                "options": [
                    "denying the accuracy of the original figures.",
                    "showing that the comparison is between groups that differ in a way that "
                    "affects the outcome, and that when the groups are made comparable the "
                    "hospital's performance is better.",
                    "arguing that death rates are not a legitimate measure of hospital quality.",
                    "pointing out that the columnist is not a clinician.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a comparison that ignores case mix is not a comparison, and the "
                    "correction is to stratify. B names both steps, the confound and the "
                    "stratum-specific result. A would be a factual dispute, which the surgeon "
                    "does not make; C would reject the measure altogether, whereas the surgeon "
                    "uses it; D attacks the speaker rather than the argument."
                ),
            },
            {
                "stem": (
                    "A firm's staff restaurant raised its prices by a fifth. Revenue from the "
                    "restaurant rose, and the caterer concluded that demand was insensitive to "
                    "price."
                ),
                "q": "Which of the following, if true, most weakens that conclusion?",
                "options": [
                    "The restaurant serves hot meals at lunchtime only.",
                    "At the same time the firm closed the two nearby sandwich shops' access to its "
                    "building and stopped staff using the car park to leave at lunch, so the "
                    "restaurant became the only practical option.",
                    "The caterer's contract was renewed.",
                    "Some staff bring food from home.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a price rise with rising revenue measures the options available, not "
                    "the strength of preference. B removes the substitutes at the same moment, so "
                    "the higher revenue reflects captivity rather than insensitivity. A is a "
                    "trading-hours detail; C is a contract fact; D is a residual behaviour that "
                    "does not bear on the change."
                ),
            },
            {
                "stem": (
                    "Some philosophers hold that a promise creates an obligation only if the "
                    "promisee could reasonably rely on it. On this view, a promise made to someone "
                    "who knows it will not be kept creates no obligation."
                ),
                "q": "Which of the following is the best statement of the principle underlying that view?",
                "options": [
                    "Promises are always binding on the speaker.",
                    "An obligation to keep a promise depends on the other party's reasonable "
                    "reliance, not merely on the words spoken.",
                    "Promises made in writing are more binding than oral promises.",
                    "Only promises that benefit the promisee are binding.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a principle must be general enough to generate the stated case and "
                    "specific enough to explain it. B does both: reliance is the ground, and the "
                    "case of the promisee who knows follows because reliance is absent. A is the "
                    "view being rejected; C introduces a distinction the passage does not use; D "
                    "confuses benefit with reliance, and the passage's exception turns on "
                    "knowledge, not advantage."
                ),
            },
            {
                "stem": (
                    "In Country X, all university places are free and admission is by examination "
                    "only. In Country Y, places are free and admission is by examination or by "
                    "family donation. The share of students from low-income families is higher in "
                    "X than in Y."
                ),
                "q": "Which of the following, if true, would most weaken the inference that the absence of a donation route explains the difference?",
                "options": [
                    "Country X has more universities than Country Y.",
                    "In Country X, secondary schooling in low-income areas is substantially better "
                    "funded than in Country Y, and this difference predates the admissions rules.",
                    "Country Y's examination is easier than Country X's.",
                    "Some students in Country Y receive scholarships.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a cross-country difference invites every difference between the two "
                    "countries, and the strongest objection is the one that produces the outcome "
                    "through the same channel, preparation. B supplies a prior cause that would "
                    "raise the low-income share in X regardless of admissions. A and C affect "
                    "numbers and difficulty but not that mechanism directly, and D shows the "
                    "donation route is not the only one, which is a point about Y rather than "
                    "about the explanation."
                ),
            },
            {
                "stem": (
                    "A council votes to pedestrianise a market square. Traders object that their "
                    "takings will fall. The council replies that in three other towns, takings rose "
                    "in the year after pedestrianisation."
                ),
                "q": "The council's reply would be most strengthened by which of the following?",
                "options": [
                    "The three towns are in the same region.",
                    "In each of the three towns, takings were measured over a comparable period "
                    "and in shops of the same kind as those in the market square, and takings in "
                    "comparable streets that were not pedestrianised did not rise.",
                    "The three towns pedestrianised their squares at different times.",
                    "The council has consulted residents as well as traders.",
                ],
                "answer": 1,
                "why": (
                    "Rule: an analogy supports a prediction when the cases share the features that "
                    "matter and when the change is isolated from the trend. B does both, adding a "
                    "control street. A establishes proximity, not comparability; C spreads the "
                    "intervention over time without controlling for anything; D describes process "
                    "rather than evidence."
                ),
            },
            {
                "stem": (
                    "A hospital introduces a checklist that must be completed before surgery. "
                    "Surgical complications fall by a fifth. The checklist's designers say the fall "
                    "proves that the checklist prevents errors."
                ),
                "q": "Which of the following, if true, would most strengthen that claim?",
                "options": [
                    "Surgeons found the checklist useful.",
                    "Complications fell only in the operating theatres that used the checklist "
                    "consistently, and not in the theatres of the same hospital that adopted it "
                    "late, where patients and procedures were similar.",
                    "The checklist takes two minutes to complete.",
                    "The hospital performs more operations than before.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a dose-response pattern inside one institution is strong evidence, "
                    "because the comparison holds the setting constant and varies the treatment. B "
                    "supplies exactly that. A is a satisfaction measure; C is a cost of the "
                    "intervention, not evidence of effect; D changes the population and could "
                    "affect complication counts in either direction."
                ),
            },
            {
                "stem": (
                    "A shopkeeper raises the price of a popular item and finds that sales of it fall "
                    "while sales of a cheaper alternative rise by more than the lost revenue."
                ),
                "q": "Which of the following is best supported?",
                "options": [
                    "The shopkeeper should lower the price of the popular item.",
                    "Customers treated the two items as substitutes, and the shift in the mix "
                    "raised total revenue even though the popular item sold less.",
                    "The popular item is now overpriced.",
                    "Demand for the popular item is elastic.",
                ],
                "answer": 1,
                "why": (
                    "Rule: the supported claim is the one the figures describe, at the scope the "
                    "figures cover. B names the substitution and reads the revenue consequence "
                    "the stimulus states. A is a recommendation the data do not settle, because "
                    "the cheaper item is now selling more; C is a judgement about value; D is "
                    "true of the item but does not account for the alternative selling more, "
                    "which is the fact needing explanation."
                ),
            },
            {
                "stem": (
                    "'No one who has read the file can doubt that the contract was breached. The "
                    "committee has read the file. So the committee cannot doubt that the contract "
                    "was breached.'"
                ),
                "q": "Which of the following most precisely describes the weakness of that argument?",
                "options": [
                    "The first premise is unsupported.",
                    "It moves from what the evidence shows to what people believe, treating a "
                    "conclusion that follows from the file as one that anyone who has read the file "
                    "must accept.",
                    "The committee may not have read the whole file.",
                    "Breach of contract is a legal question, not a factual one.",
                ],
                "answer": 1,
                "why": (
                    "Rule: 'can doubt' and 'cannot doubt' are about belief, while the premise is "
                    "about what the evidence establishes, and the two come apart when readers are "
                    "careless or have other commitments. B names that slide. A questions the "
                    "premise instead of the inference; C is a factual possibility that the "
                    "premise excludes; D is a jurisdictional point that does not address the "
                    "logic."
                ),
            },
            {
                "stem": (
                    "An airline charges for checked bags and reports that the number of bags lost "
                    "per thousand passengers has fallen since the charge was introduced."
                ),
                "q": "Which of the following, if true, most weakens the conclusion that the charge improved baggage handling?",
                "options": [
                    "The airline also changed its handling contractor.",
                    "Passengers now check far fewer bags, so the denominator of the loss rate "
                    "contains a much smaller number of bags while the number of bags mishandled "
                    "has barely changed.",
                    "The charge is lower than at rival airlines.",
                    "Some passengers carry only hand luggage.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a rate per passenger is not a rate per bag, and a policy that changes "
                    "the number of bags changes the meaning of the published figure. B shows the "
                    "rate falling because the base shrank, which is the arithmetic of the charge "
                    "rather than an improvement in handling. A is a rival cause but the weaker "
                    "explanation, since it does not follow from the policy; C and D describe the "
                    "charge's level and the passengers' habits without touching the ratio."
                ),
            },
            {
                "stem": (
                    "'Every measure that reduces traffic congestion also reduces air pollution. "
                    "The new toll reduces air pollution. Therefore it reduces traffic congestion.'"
                ),
                "q": "Which of the following has the same logical form as the argument above?",
                "options": [
                    "Every measure that reduces congestion also reduces pollution; the toll reduces "
                    "congestion; therefore it reduces pollution.",
                    "Every metal expands when heated; this rod expanded; therefore it was heated.",
                    "Some tolls reduce congestion; this is a toll; therefore it reduces congestion.",
                    "If the toll reduces congestion then it reduces pollution; it does not reduce "
                    "pollution; therefore it does not reduce congestion.",
                ],
                "answer": 1,
                "why": (
                    "Rule: the form is 'all A are B; x is B; therefore x is A', the fallacy of "
                    "affirming the consequent. B has exactly that shape with metals, expansion and "
                    "heating. A is the valid modus ponens the original reverses; C has a "
                    "particular rather than a universal premise; D is modus tollens, which is "
                    "valid but in the opposite direction."
                ),
            },
            {
                "stem": (
                    "A city's air quality improved sharply in the year it closed a coal plant. A "
                    "campaign group says the closure caused the improvement. A meteorologist notes "
                    "that the year was unusually windy."
                ),
                "q": "The meteorologist's remark is best understood as",
                "options": [
                    "a denial that the plant closed.",
                    "an alternative explanation for the improvement, which makes the campaign "
                    "group's conclusion premature until the weather effect is separated from the "
                    "closure.",
                    "evidence that the closure was unnecessary.",
                    "a claim that air-quality measurements are unreliable.",
                ],
                "answer": 1,
                "why": (
                    "Rule: an alternative cause does not refute a claim, it suspends it, because "
                    "both explanations remain live. B says exactly that and names the step needed "
                    "to choose between them. A and D contradict or dismiss facts the stimulus "
                    "gives; C draws a policy conclusion that the meteorologist does not make."
                ),
            },
            {
                "stem": (
                    "A school's league-table position improved after it began admitting pupils by "
                    "lottery rather than by test. It credited the lottery with raising standards."
                ),
                "q": "Which of the following, if true, most weakens that claim?",
                "options": [
                    "The lottery is administered by an independent body.",
                    "Pupils admitted by lottery are less selected than the pupils previously "
                    "admitted, and the school's raw results fell, but the league table adjusts "
                    "for pupils' prior attainment, so the improvement is in the adjusted figure.",
                    "The school has more applicants than places.",
                    "Parents supported the change.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a change in selection changes the school's intake and therefore changes "
                    "an adjusted measure even without any change in teaching. B shows the "
                    "improvement arising from the adjustment's mechanics, since the intake became "
                    "less selected and the raw results fell. A describes who ran the lottery; C is "
                    "oversubscription; D is parental opinion."
                ),
            },
            {
                "stem": (
                    "A government wants to reduce the number of short car journeys. It proposes a "
                    "congestion charge covering the city centre, and notes that a third of all car "
                    "journeys in the city begin or end there."
                ),
                "q": "Which of the following, if true, most undermines the proposal's expected effect?",
                "options": [
                    "The charge would raise revenue.",
                    "Most short journeys neither begin nor end inside the zone, and drivers who "
                    "cross it can reroute around its boundary.",
                    "Some residents work in the city centre.",
                    "Public transport in the city is subsidised.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a charge changes behaviour only where it applies and where there is no "
                    "way around it. B shows the target journeys lie outside the zone and the "
                    "traffic can evade it, which removes most of the expected effect. A is a "
                    "benefit the proposal claims elsewhere; C and D are facts about the city that "
                    "do not bear on the coverage of the charge."
                ),
            },
            {
                "stem": (
                    "A firm offers its sales staff a bonus for every contract signed. Signings rise, "
                    "but cancellations within ninety days also rise, and revenue is flat."
                ),
                "q": "Which of the following best explains the pattern?",
                "options": [
                    "The bonus is too small to motivate staff.",
                    "The bonus rewards the signature rather than the paid contract, so staff sell "
                    "to customers who are likely to cancel, and the extra signings do not survive "
                    "long enough to produce revenue.",
                    "Customers are more cautious than before.",
                    "The firm's prices are uncompetitive.",
                ],
                "answer": 1,
                "why": (
                    "Rule: an incentive attached to a proxy will produce the proxy rather than the "
                    "outcome the proxy was meant to stand for. B states that mechanism and "
                    "accounts for both movements. A is contradicted by the rise in signings; C and "
                    "D are demand-side explanations that do not use the incentive the stimulus "
                    "describes."
                ),
            },
            {
                "stem": (
                    "A study reports that students who take notes by hand remember lectures better "
                    "than students who type their notes. It recommends that universities ban "
                    "laptops in lecture halls."
                ),
                "q": "Which of the following, if true, most weakens the recommendation?",
                "options": [
                    "Some students have disabilities that make handwriting difficult.",
                    "Students in the handwriting group knew they had been chosen for the "
                    "handwriting condition and reported taking more care, and the advantage "
                    "disappeared when both groups were told the comparison was being made.",
                    "Typing is faster than writing by hand.",
                    "Lectures last fifty minutes.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a recommendation to institutions must rest on an effect that survives "
                    "changing the conditions, and an effect that disappears under observation is "
                    "an artefact of the experiment. B reports exactly that collapse. A is a serious "
                    "equity objection but does not bear on whether the effect is real; C and D are "
                    "facts about typing speed and lecture length that do not address the "
                    "comparison."
                ),
            },
            {
                "stem": (
                    "A journal rejects a paper because the finding was not statistically "
                    "significant. The authors argue that the journal is suppressing a true effect."
                ),
                "q": "Which of the following responses is the most reasonable?",
                "options": [
                    "The journal should publish every submission.",
                    "Non-significance is compatible with a true effect and with no effect, so the "
                    "result is uninformative about which; the appropriate response is to report the "
                    "estimate and its uncertainty, not to assume the effect exists.",
                    "Statistical significance is never relevant.",
                    "The authors should collect more data until they reach significance.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a failure to reject is not evidence for the null, and it is not evidence "
                    "for the alternative either. B states that symmetry and names the reporting "
                    "practice that would settle it. A ignores the selection problem entirely; C "
                    "overcorrects into dismissing the measure; D describes the practice that "
                    "produces publication bias."
                ),
            },
            {
                "stem": (
                    "A town's independent shops report that business fell after a large supermarket "
                    "opened on its edge, and the council proposes to refuse permission for a "
                    "second supermarket."
                ),
                "q": "Which of the following, if true, most weakens the case for refusing permission?",
                "options": [
                    "The second supermarket would employ local people.",
                    "The town's population has grown and the losses at independent shops began "
                    "before the first supermarket opened, when a bypass diverted passing trade, so "
                    "the shops' decline is not attributable to the supermarket.",
                    "Supermarkets are popular with shoppers.",
                    "The council has refused such applications before.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a policy to prevent a harm must be aimed at a cause that actually "
                    "operates, and B removes the causal link by dating the decline to an earlier "
                    "event and adding population growth to the market. A is a benefit that does "
                    "not answer the harm; C is popularity rather than evidence; D is precedent."
                ),
            },
        ],
    },
}
