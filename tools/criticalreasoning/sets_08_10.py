"""Critical Reasoning sets 8-10.

Set 8 is argument structure and method: how the reasoning works, what role a
sentence plays, and which criticism is the strongest. Set 9 is evaluation of
evidence and what a study can support. Set 10 is the mixed set, using the block
mix the paper applies, so a student finishing the nine topical sets meets one
paper-length blend.

Sources and the exam-level rule are stated in sets_01_05.py.
"""

SETS = {
    8: {
        "title": "Argument structure and method",
        "note": "The role of each sentence, the technique used, and the strongest criticism",
        "items": [
            {
                "stem": (
                    "Consultants recommend that firms adopt flat hierarchies. They observe that "
                    "flat-hierarchy firms report faster decisions. But the firms that flatten their "
                    "hierarchies are usually those that are already growing quickly, and rapidly "
                    "growing firms make faster decisions regardless of structure."
                ),
                "q": "The final sentence is used to",
                "options": [
                    "support the consultants' recommendation by explaining why growth matters.",
                    "identify a common cause that makes the observed association unreliable as "
                    "support for the recommendation.",
                    "concede that flat hierarchies are preferable for fast-growing firms.",
                    "reject the evidence about decision speed as fabricated.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a sentence that supplies a third variable linking both the cause and the "
                    "effect is performing a confound attack, and that is what the last sentence "
                    "does, so {KEY} is its role. B gives it the opposite role; C turns an objection "
                    "into a concession; D is too strong, since the association is accepted and only "
                    "its interpretation is challenged."
                ),
            },
            {
                "stem": (
                    "A government defends a new licensing rule on the grounds that unlicensed "
                    "operators caused three serious accidents last year. Asked how many licensed "
                    "operators caused accidents, the ministry replies that it does not collect that "
                    "figure."
                ),
                "q": "The ministry's reply is significant because",
                "options": [
                    "it shows that the licensing rule is unnecessary.",
                    "it concedes that the evidence offered has no comparison group, so the figure of "
                    "three says nothing about whether unlicensed operators are more dangerous than "
                    "licensed ones.",
                    "it proves that licensed operators are dangerous.",
                    "it shows the ministry keeps poor records.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a count of incidents in one group is evidence only against the rate in a "
                    "comparison group, and the reply concedes its absence. B names that and states "
                    "the correct force of the figure. A goes beyond the concession; C is the "
                    "opposite inference from the same absence of data; D is a comment on "
                    "administration rather than on the argument."
                ),
            },
            {
                "stem": (
                    "Some argue that a rise in the number of hospital beds shows the health system "
                    "is improving. Against this, it may be said that a system which keeps patients "
                    "longer needs more beds to treat the same number of people."
                ),
                "q": "Which of the following best describes how the objection works?",
                "options": [
                    "denying that the number of beds rose.",
                    "showing that the same figure is compatible with worse efficiency, so it does not "
                    "by itself indicate improvement.",
                    "arguing that hospitals should not have beds.",
                    "attributing the rise to an increase in population.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a measure that moves the same way under both good and bad news cannot "
                    "carry the inference, and the objection points out that ambiguity. B states it. "
                    "A contradicts the premise; C is absurd; D introduces a cause the objection does "
                    "not mention."
                ),
            },
            {
                "stem": (
                    "A review of a diet says that participants lost weight, that the authors of the "
                    "study hold a patent on the diet, and that the trial was not blinded. The review "
                    "concludes that the results should be treated with caution."
                ),
                "q": "Which of the following best describes the review's method?",
                "options": [
                    "It repeats the study with better controls.",
                    "It identifies features of the study's conduct and of the authors' interests that "
                    "could have produced the result independently of the diet's effect.",
                    "It shows that weight loss is unimportant.",
                    "It argues that diets never work.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a methodological critique works by naming alternative explanations for the "
                    "same result, which is what the patent and the absence of blinding supply. B "
                    "states that. A describes a different activity; C and D are general claims the "
                    "review does not make."
                ),
            },
            {
                "stem": (
                    "A politician says: 'Our opponents claim the tax has hurt small firms. But they "
                    "opposed the tax before it was introduced, so their criticism is not credible.'"
                ),
                "q": "The politician's reply is flawed because",
                "options": [
                    "the tax may be popular.",
                    "it dismisses the criticism by reference to when it was made rather than to "
                    "whether it is correct, and consistent opposition is compatible with accurate "
                    "prediction.",
                    "small firms are not important.",
                    "the opponents may not be in government.",
                ],
                "answer": 1,
                "why": (
                    "Rule: an argument that attacks the timing or the source of a claim instead of "
                    "its content is circumstantial, and being early is not being wrong. B states "
                    "that precisely. A is about popularity; C is a value judgement; D is a fact "
                    "about office that does not bear on the argument's reasoning."
                ),
            },
            {
                "stem": (
                    "A firm's annual report states that its energy use per unit of output fell by 15 "
                    "per cent, that it produced less in total than the year before, and that its "
                    "total energy use rose."
                ),
                "q": "Which of the following best accounts for all three statements?",
                "options": [
                    "The firm changed its accounting year.",
                    "The firm's output mix shifted toward products that need more energy per unit, "
                    "so energy per unit of a mixed basket fell while the fixed energy of running "
                    "the plants over a lower output raised total use.",
                    "The firm bought renewable energy.",
                    "The firm shut a plant.",
                ],
                "answer": 1,
                "why": (
                    "Rule: an intensity ratio and a total can move in opposite directions when the "
                    "base falls and fixed costs do not, and the reconciliation must touch both. B "
                    "does that. A is a bookkeeping change; C concerns the source of energy rather "
                    "than the amount; D would normally lower both use and output, so it does not "
                    "explain the rise."
                ),
            },
            {
                "stem": (
                    "A campaign argues that because countries with stricter environmental rules have "
                    "cleaner air, other countries should adopt those rules. A critic replies that "
                    "countries adopt strict rules after they have become rich, and rich countries "
                    "have cleaner air for many reasons."
                ),
                "q": "The critic's reply is best characterised as",
                "options": [
                    "a denial that the air is cleaner.",
                    "an argument that the rules and the clean air are both consequences of wealth, so "
                    "the observed association cannot show that the rules did the work.",
                    "a claim that rules are unnecessary.",
                    "a suggestion that poorer countries cannot afford clean air.",
                ],
                "answer": 1,
                "why": (
                    "Rule: the reply supplies a prior cause of both variables, which is a confound "
                    "argument rather than a denial of the evidence. B states it. A contradicts the "
                    "premise; C is a policy conclusion the critic does not draw; D is a claim about "
                    "affordability that the reply does not make."
                ),
            },
            {
                "stem": (
                    "A study finds that students in classrooms with more daylight have higher test "
                    "scores. A commentator says this shows that skylights raise attainment."
                ),
                "q": "Which of the following criticisms is the strongest?",
                "options": [
                    "Skylights are expensive.",
                    "Classrooms with more daylight are typically in newer buildings in better-funded "
                    "districts, so the daylight may be a marker of resources rather than their "
                    "cause.",
                    "Some students are shortsighted.",
                    "Test scores are noisy.",
                ],
                "answer": 1,
                "why": (
                    "Rule: the strongest criticism names a specific confound that tracks the "
                    "treatment, rather than a cost or a generic measurement complaint. B does that "
                    "with funding and building age. A is a cost objection that would survive even if "
                    "the effect were real; C is a fact about individuals; D is true of all scores and "
                    "would not by itself explain a systematic difference."
                ),
            },
            {
                "stem": (
                    "'The council must either raise parking charges or accept gridlock. It has "
                    "refused to raise parking charges. So it has accepted gridlock.'"
                ),
                "q": "The argument's force depends on",
                "options": [
                    "the council having considered other options.",
                    "the disjunction being exhaustive, since if a third option exists the refusal to "
                    "raise charges does not entail gridlock.",
                    "parking charges being currently low.",
                    "gridlock being undesirable.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a disjunctive syllogism is only as good as its exhaustiveness, and the "
                    "first premise claims only two options. B names the condition. A points at the "
                    "same weakness from the other side but is about process rather than logic; C and "
                    "D are background facts the argument does not use."
                ),
            },
            {
                "stem": (
                    "A firm says: 'Our customer satisfaction score is 92 per cent. We surveyed all "
                    "customers who contacted support and resolved their issue in the same call.'"
                ),
                "q": "The firm's statement is best criticised on the ground that",
                "options": [
                    "92 per cent is a high score.",
                    "the population surveyed consists only of customers whose problem was solved "
                    "quickly, so the score measures that group rather than customers in general.",
                    "support calls are expensive.",
                    "some customers use email.",
                ],
                "answer": 1,
                "why": (
                    "Rule: the population defines what a percentage can mean, and a success-only "
                    "sample cannot report on the whole. B states it. A accepts the figure; C and D "
                    "are facts about the support channel that do not address the composition of the "
                    "sample."
                ),
            },
            {
                "stem": (
                    "A government announces that its reform will pay for itself because it will "
                    "reduce hospital admissions. Asked for the basis of the reduction, it cites a "
                    "pilot in one region that also introduced a new discharge policy in the same "
                    "period."
                ),
                "q": "The strongest criticism of the announcement is that",
                "options": [
                    "one region is not the whole country.",
                    "the pilot cannot attribute the reduction to the reform, because a second change "
                    "in the same period provides an equally good explanation.",
                    "hospital admissions are hard to measure.",
                    "the reform is expensive to administer.",
                ],
                "answer": 1,
                "why": (
                    "Rule: the internal validity of the pilot is prior to any question of scaling it, "
                    "and the second change destroys the attribution. B states that as the strongest "
                    "point. A is the external-validity objection, which is real but weaker here; C "
                    "and D are practical concerns rather than defects in the evidence."
                ),
            },
            {
                "stem": (
                    "A commentator writes: 'Nobody has proved that the new working practice is "
                    "harmful. Therefore employers may safely adopt it.'"
                ),
                "q": "The commentator's reasoning is flawed because",
                "options": [
                    "the practice may be popular.",
                    "the absence of proof of harm is not proof of safety, and the burden of showing "
                    "that something is safe has been silently reversed.",
                    "employers are not experts.",
                    "some practices are harmful.",
                ],
                "answer": 1,
                "why": (
                    "Rule: an appeal to ignorance treats an unproved claim as disproved, and the "
                    "criticism is to name the reversal. B does that. A is popularity; C is an "
                    "authority point that does not address the logic; D is a generality that would "
                    "apply to any practice without showing the error in this argument."
                ),
            },
            {
                "stem": (
                    "A report argues that the city should build on its green belt because house "
                    "prices are high and the green belt limits supply. A response notes that prices "
                    "are highest in the districts where the green belt is most restrictive and that "
                    "those districts also have the best schools."
                ),
                "q": "The response is best understood as",
                "options": [
                    "denying that house prices are high.",
                    "pointing out that the conjunction of the two facts has a second explanation, so "
                    "the evidence does not by itself establish that releasing land would lower "
                    "prices.",
                    "arguing that schools should be improved.",
                    "supporting the report by showing where the effect is strongest.",
                ],
                "answer": 1,
                "why": (
                    "Rule: an observation consistent with the proposal is not yet evidence for it if "
                    "another cause explains the same pattern, and that is what the school quality "
                    "supplies. B states it. A contradicts the premise; C draws a policy conclusion "
                    "the response does not make; D misreads an objection as support."
                ),
            },
            {
                "stem": (
                    "'We should not trust the industry's own safety figures, because the industry "
                    "has an interest in showing that its products are safe.'"
                ),
                "q": "Which of the following would most strengthen that argument?",
                "options": [
                    "The industry is large.",
                    "An independent audit found that the industry's figures had been compiled by "
                    "staff whose bonuses depended on the reported safety level.",
                    "Some products are safer than others.",
                    "The industry publishes its figures annually.",
                ],
                "answer": 1,
                "why": (
                    "Rule: an interest-based objection becomes an argument when the interest is shown "
                    "to reach the figures themselves. B does that with the bonus link. A is size; C "
                    "is a truism; D describes publication, which is the point at issue rather than "
                    "support for doubting it."
                ),
            },
            {
                "stem": (
                    "A paper finds that neighbourhoods with more parks have higher property values. "
                    "The authors conclude that parks raise property values, and a city uses the "
                    "finding to justify a park-building programme."
                ),
                "q": "Which of the following is the most important question to ask before accepting the city's use of the finding?",
                "options": [
                    "How large are the parks?",
                    "Whether parks were built in neighbourhoods that were already expensive, which "
                    "would reverse the direction of the relationship.",
                    "Whether residents use the parks.",
                    "Whether the paper was peer reviewed.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a policy inference from an association needs the direction of cause, and "
                    "the plausible reverse is that wealth attracts parks. B asks exactly that. A and "
                    "C are details about the parks that do not settle direction; D is about "
                    "publication quality generally rather than this specific vulnerability."
                ),
            },
            {
                "stem": (
                    "A manager says: 'Our new process reduced errors by half. Before the change we "
                    "had twenty errors a month; now we have ten.' A colleague points out that the "
                    "firm also changed what counts as an error in the same month, and that the new "
                    "definition records only errors that reach the customer."
                ),
                "q": "The colleague's point is that",
                "options": [
                    "the manager's arithmetic is wrong.",
                    "the comparison is between two different measures, so the halving cannot be "
                    "attributed to the process.",
                    "the new process is worse.",
                    "errors do not matter.",
                ],
                "answer": 1,
                "why": (
                    "Rule: when the definition changes with the treatment, the before-and-after is "
                    "not a comparison at all. B states it. A is not the defect, since twenty to ten "
                    "is correct arithmetic on a changing base; C is the opposite conclusion; D is a "
                    "claim about priorities that the colleague does not make."
                ),
            },
            {
                "stem": (
                    "A government says: 'Our literacy programme reached two million adults. No other "
                    "programme has reached as many.'"
                ),
                "q": "Which of the following, if true, would most weaken any conclusion that the programme improved literacy?",
                "options": [
                    "The programme was expensive.",
                    "Reach was measured by enrolment, and an evaluation found that fewer than a fifth "
                    "of enrolees completed the course.",
                    "Other programmes reached fewer adults.",
                    "Adult literacy is difficult to measure.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a measure of participation is not a measure of effect, and completion is "
                    "the step between them. B shows the reach figure overstating the treatment "
                    "delivered. A is a cost; C concedes the government's comparative claim instead "
                    "of testing the effect; D is a general measurement worry that applies to any "
                    "evaluation."
                ),
            },
            {
                "stem": (
                    "An article argues: 'Most drivers who have accidents have taken a driving test. "
                    "Therefore the test does not prevent accidents.'"
                ),
                "q": "The argument is flawed because",
                "options": [
                    "driving tests are difficult.",
                    "almost all drivers have taken a test, so the premise is true of everyone and "
                    "cannot distinguish accident-prone drivers from safe ones.",
                    "some drivers never have accidents.",
                    "accidents have many causes.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a characteristic shared by nearly the whole population cannot separate "
                    "cases from controls, and B states the base-rate error. A is difficulty; C is a "
                    "true observation that does not diagnose the flaw; D is a general truth that "
                    "would apply to any proposed cause."
                ),
            },
            {
                "stem": (
                    "A firm's board argues that because the company's share price rose 40 per cent "
                    "under the current chief executive, her strategy is sound, and her contract "
                    "should be extended."
                ),
                "q": "Which of the following, if true, would most weaken the board's reasoning?",
                "options": [
                    "The chief executive is popular with staff.",
                    "The whole sector's share prices rose by more than 40 per cent over the same "
                    "period, and the company's market share fell.",
                    "The company pays a dividend.",
                    "The chief executive was appointed internally.",
                ],
                "answer": 1,
                "why": (
                    "Rule: an absolute gain is not an achievement unless it beats the comparison, and "
                    "B supplies both a sector benchmark and a direct sign of deterioration. A is "
                    "popularity; C is a distribution of profits that says nothing about the strategy; "
                    "D is a fact about the appointment."
                ),
            },
            {
                "stem": (
                    "A council's report argues that its road-safety campaign worked because casualties "
                    "fell by 20 per cent during the campaign. The campaign ran from March to "
                    "September; the figures compared are the whole year before and the whole year "
                    "after."
                ),
                "q": "The report's reasoning is weakest because",
                "options": [
                    "twenty per cent is a small fall.",
                    "the periods compared are years, while the campaign covered half of one of them, "
                    "so a seasonal fall concentrated in the campaign months would produce the same "
                    "annual figures without any campaign effect.",
                    "road safety campaigns are unpopular.",
                    "casualty figures are collected by the police.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a comparison must match the period the treatment covers, and an annual "
                    "figure cannot isolate a six-month intervention. B states that mismatch and the "
                    "seasonal mechanism that exploits it. A disputes the size without addressing the "
                    "design; C is popularity; D is a fact about the source, which would matter only "
                    "if accuracy were at issue."
                ),
            },
        ],
    },
    9: {
        "title": "Evaluating evidence",
        "note": "What a study can support, what it cannot, and which extra fact decides the question",
        "items": [
            {
                "stem": (
                    "A trial randomly assigned 4,000 patients to a new drug or a placebo. After two "
                    "years, the drug group had 18 per cent fewer heart attacks. The trial was stopped "
                    "early because the benefit was clear."
                ),
                "q": "Which of the following is the most reasonable conclusion?",
                "options": [
                    "The drug prevents every heart attack.",
                    "The drug reduced heart attacks in the population studied, and the size of the "
                    "benefit over longer periods and in other groups is not established.",
                    "The drug is safe for everyone.",
                    "The trial was unnecessary because the benefit was obvious.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a randomised trial supports a causal claim about the outcome measured in "
                    "the population enrolled, and nothing beyond it. B stays inside that boundary. A "
                    "overstates a relative reduction; C shifts from efficacy to safety in groups not "
                    "studied; D mistakes the reason for stopping early for a reason the trial was "
                    "superfluous."
                ),
            },
            {
                "stem": (
                    "Two studies examine the same question. The first surveyed 500 people once and "
                    "found an association; the second followed 20,000 people for ten years and found "
                    "a smaller association. A newspaper reports the first study's figure."
                ),
                "q": "Which of the following is the best criticism of the newspaper's choice?",
                "options": [
                    "The first study was published earlier.",
                    "The larger, longer study is better able to separate the effect from confounding "
                    "and chance, so reporting only the first study's larger figure gives the "
                    "impression of a stronger finding than the evidence supports.",
                    "Surveys are always unreliable.",
                    "The second study's authors are better known.",
                ],
                "answer": 1,
                "why": (
                    "Rule: the choice of evidence should follow the design, and larger cohorts with "
                    "longer follow-up handle confounding and chance better while also tending to "
                    "shrink inflated effects. B gives that reasoning. A is a publication fact; C is "
                    "too strong; D is an authority appeal rather than a methodological point."
                ),
            },
            {
                "stem": (
                    "A firm tests a new website design on the first 1,000 visitors on a Monday "
                    "morning and finds a 12 per cent rise in purchases. It rolls the design out to "
                    "all traffic."
                ),
                "q": "Which of the following is the most important weakness of the test?",
                "options": [
                    "The design was tested on a small sample.",
                    "The visitors tested were those who shop on a Monday morning, who differ "
                    "systematically from the rest of the week's visitors, so the result may not "
                    "transfer.",
                    "Purchases are not the only measure of a website.",
                    "The old design was also effective.",
                ],
                "answer": 1,
                "why": (
                    "Rule: the threat to a before-and-after trial is not only size but composition, "
                    "and B identifies the specific selection. A is true but weaker, since a thousand "
                    "visitors can be enough if they are representative; C is a claim about what to "
                    "measure rather than a defect in the test; D is irrelevant to the comparison."
                ),
            },
            {
                "stem": (
                    "A survey asks people whether they would pay more for clothing made without "
                    "child labour. Seventy per cent say yes. A retailer uses the result to justify a "
                    "price rise on such clothing."
                ),
                "q": "Which of the following, if true, would most weaken the retailer's use of the survey?",
                "options": [
                    "The survey was conducted online.",
                    "When the same respondents were offered two identical shirts at different prices, "
                    "only a small minority chose the one labelled as ethically made, and sales of the "
                    "retailer's ethical line fell after the price rise.",
                    "Child labour is illegal in many countries.",
                    "Some respondents did not answer every question.",
                ],
                "answer": 1,
                "why": (
                    "Rule: stated willingness to pay is not revealed willingness to pay, and the best "
                    "evidence against a survey is behaviour in the same market. B supplies both a "
                    "purchase experiment and the retailer's own sales. A describes the medium; C is "
                    "a legal fact; D is a data-quality point that a seventy per cent result can "
                    "survive."
                ),
            },
            {
                "stem": (
                    "A meta-analysis of forty studies finds a small positive effect of a teaching "
                    "method, with wide variation between the studies: the method works well in small "
                    "classes and shows no effect in large ones."
                ),
                "q": "Which of the following is best supported?",
                "options": [
                    "The method works in all circumstances.",
                    "The method's effect depends on class size, and a school with large classes should "
                    "not expect the average effect reported in the summary.",
                    "The studies are unusable.",
                    "Small classes cause good teaching.",
                ],
                "answer": 1,
                "why": (
                    "Rule: heterogeneity in a pooled estimate is itself the finding when it follows a "
                    "variable the studies describe. B reads the variation rather than the average. A "
                    "contradicts the variation; C discards evidence that is informative once "
                    "stratified; D confuses class size with teaching quality and goes beyond the "
                    "data."
                ),
            },
            {
                "stem": (
                    "An airline compares two aircraft types over ten years. Type A had 0.4 accidents "
                    "per million departures, Type B had 0.6. Type A also flies a higher share of its "
                    "departures at night and into mountainous airports."
                ),
                "q": "Which of the following is the most reasonable inference?",
                "options": [
                    "Type A is safer in all circumstances.",
                    "Type A's lower rate was achieved on more demanding routes, which strengthens the "
                    "case that it is the safer aircraft, though other differences between the fleets "
                    "should be checked.",
                    "Type B is safer because it flies easier routes.",
                    "Accident rates cannot be compared between aircraft.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a comparison is strengthened when the disadvantaged group still comes out "
                    "ahead, and a careful conclusion says so while noting remaining differences. B "
                    "does both. A ignores the fleet comparison the stimulus sets up; C reverses the "
                    "direction of the evidence; D overstates the difficulty of the comparison, which "
                    "is exactly what the rates allow."
                ),
            },
            {
                "stem": (
                    "A researcher reports that a gene is associated with a trait in a sample of 200 "
                    "people, with a p-value of 0.04. Two other teams try to replicate the result with "
                    "larger samples and find nothing."
                ),
                "q": "Which of the following is the most reasonable conclusion?",
                "options": [
                    "The original finding was fraudulent.",
                    "The original result is likely to be a chance finding, and the failed "
                    "replications carry more weight than the single result at the edge of "
                    "significance.",
                    "The gene must affect the trait in some populations.",
                    "The replication studies were badly designed.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a result only just past a significance threshold is the kind that arises "
                    "by chance, and replication is the test. B draws that conclusion without "
                    "impugning motives. A is an accusation the evidence does not support; C is "
                    "possible but unsupported by anything in the stimulus; D assumes what it would "
                    "need to show."
                ),
            },
            {
                "stem": (
                    "A city compares two groups of children: those who attended a free summer "
                    "programme and those who did not. Attendees did better on a test in September. "
                    "Parents applied voluntarily and places were allocated first come, first served."
                ),
                "q": "Which of the following, if true, would most strengthen a causal reading of the difference?",
                "options": [
                    "The programme ran for six weeks.",
                    "Among families that applied on the same day, places were allocated by lottery, "
                    "and the children who won places did better than those who just missed out.",
                    "The programme was popular.",
                    "Attendees enjoyed the activities.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a lottery inside the applicant pool creates a randomised comparison between "
                    "families that were equally motivated, which removes the selection objection. B "
                    "supplies exactly that. A is duration; C and D describe demand and enjoyment, "
                    "neither of which addresses the confound."
                ),
            },
            {
                "stem": (
                    "A study finds that people who drink coffee are less likely to develop Parkinson's "
                    "disease. The authors note that coffee drinkers differ from non-drinkers in "
                    "smoking, income and physical activity."
                ),
                "q": "The note about the differences is significant because",
                "options": [
                    "it shows the study should not have been conducted.",
                    "those differences are alternative explanations for the association, so the "
                    "study's result cannot yet be attributed to coffee.",
                    "smoking and income are unimportant.",
                    "coffee is popular.",
                ],
                "answer": 1,
                "why": (
                    "Rule: covariates that predict the outcome are the standard threat to an "
                    "observational association, and naming them concedes the threat until they are "
                    "adjusted for. B states it. A is too strong; C is false in this context and "
                    "contradicts the authors' own note; D is background."
                ),
            },
            {
                "stem": (
                    "A study reports that firms which adopted a new accounting standard in its first "
                    "year had lower reported earnings volatility than firms that adopted it later. "
                    "Adoption was voluntary in that first year."
                ),
                "q": "Which of the following would most weaken the claim that the standard reduces volatility?",
                "options": [
                    "The standard is complex.",
                    "Firms that chose to adopt early were those with simple, stable businesses that "
                    "had low volatility before the standard existed.",
                    "Some firms adopted late for cost reasons.",
                    "Regulators supported the standard.",
                ],
                "answer": 1,
                "why": (
                    "Rule: voluntary adoption selects on the characteristics that predict the "
                    "outcome, and B shows the selection. A is a compliance cost; C explains late "
                    "adoption but not the difference in volatility; D is an authority statement, not "
                    "evidence."
                ),
            },
            {
                "stem": (
                    "An experiment gives participants a difficult puzzle and measures persistence. "
                    "Participants told they are being observed persist longer than those told they "
                    "are not. The authors conclude that observation increases effort."
                ),
                "q": "Which of the following, if true, would most strengthen that conclusion?",
                "options": [
                    "Participants were paid the same in both conditions.",
                    "The effect was larger among participants who scored higher on a test given "
                    "separately and before the experiment, and the pattern held when the observer was "
                    "present in the room but concealed.",
                    "The puzzle was the same in both conditions.",
                    "Some participants gave up quickly.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a dose-response pattern and a variation in the mechanism both support a "
                    "causal reading, and B supplies them while removing the possibility of conscious "
                    "performance. A is a control the design should already have; C is a condition of "
                    "the comparison, not extra support; D describes the outcome's distribution."
                ),
            },
            {
                "stem": (
                    "A health authority studies two towns with similar populations. Town P fluoridated "
                    "its water fifteen years ago; Town Q did not. Dental decay in children is lower in "
                    "P. The authority recommends fluoridation nationally."
                ),
                "q": "Which of the following is the most important further question?",
                "options": [
                    "How much did fluoridation cost?",
                    "Whether the two towns were similar in dental care, sugar consumption and income "
                    "before fluoridation, and whether decay was already lower in P at the start.",
                    "Whether the towns have the same number of dentists.",
                    "Whether residents objected to fluoridation.",
                ],
                "answer": 1,
                "why": (
                    "Rule: with two units and no assignment, the comparison rests entirely on the "
                    "towns being alike on everything else, and a pre-existing difference would "
                    "explain the whole result. B asks for that. A is a cost; C is one component of "
                    "care and is implicit in B; D is a question about acceptance, not about the "
                    "evidence."
                ),
            },
            {
                "stem": (
                    "A company reports that its staff who use the on-site gym take 25 per cent fewer "
                    "sick days than staff who do not. It calculates the saving from an expanded gym."
                ),
                "q": "The calculation rests on which of the following assumptions?",
                "options": [
                    "The gym is well equipped.",
                    "Using the gym causes the lower absence rather than healthy staff being the ones "
                    "who choose to use it, and expanding the gym will draw in staff who are currently "
                    "non-users rather than merely serving existing users.",
                    "Some staff exercise elsewhere.",
                    "Sick days are recorded accurately.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a business case for capacity adds two claims, that the association is "
                    "causal and that new capacity will attract new users, and B states both. A is a "
                    "quality detail; C weakens the case by showing substitution and so is not an "
                    "assumption of it; D is a measurement condition that does not address the "
                    "calculation's logic."
                ),
            },
            {
                "stem": (
                    "Two hospitals report the same rate of surgical complications, but one performs a "
                    "much higher share of complex operations. A review concludes that the two are "
                    "equally safe."
                ),
                "q": "The review's conclusion is most vulnerable to the objection that",
                "options": [
                    "complication rates are hard to define.",
                    "equal overall rates with different case mixes usually mean the hospital taking "
                    "harder cases has better results within each stratum, so a risk-adjusted "
                    "comparison is required.",
                    "one hospital is larger than the other.",
                    "surgery is expensive.",
                ],
                "answer": 1,
                "why": (
                    "Rule: an unadjusted rate is a weighted average of the strata, so equal averages "
                    "with different weights imply unequal strata. B states that inference explicitly. "
                    "A is a general measurement worry; C is size; D is cost, which bears on neither."
                ),
            },
            {
                "stem": (
                    "A government pilot gives cash to small farmers in four districts and finds "
                    "incomes higher after two years than in neighbouring districts. Farmers in the "
                    "pilot districts were chosen because their land was the most productive."
                ),
                "q": "The finding is most seriously limited by",
                "options": [
                    "the small number of districts.",
                    "the selection of the most productive districts, which would show higher incomes "
                    "even without the cash.",
                    "the two-year period.",
                    "the size of the payments.",
                ],
                "answer": 1,
                "why": (
                    "Rule: where treatment is assigned on a variable that predicts the outcome, the "
                    "comparison is confounded before it begins, and B names that. A is a size "
                    "objection that randomization or matching could address; C and D concern "
                    "duration and dose, which do not affect whether the comparison is valid."
                ),
            },
            {
                "stem": (
                    "A survey conducted at a university finds that students who use the library more "
                    "have higher grades. The library proposes to extend its hours, arguing that usage "
                    "drives attainment."
                ),
                "q": "Which of the following, if true, would most weaken the proposal's rationale?",
                "options": [
                    "The library is open until midnight.",
                    "Students in demanding courses are required to use the library for coursework and "
                    "are also graded more strictly on effort, so the association reflects course "
                    "requirements.",
                    "Some students study at home.",
                    "The library has a large collection.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a confound supplied by the curriculum explains both the usage and the "
                    "grades, which is the strongest form of objection. B does that. A is current "
                    "hours; C describes an alternative venue without quantities; D is a quality of "
                    "the collection rather than a rival explanation."
                ),
            },
            {
                "stem": (
                    "A company's survey of departing employees finds that most cite pay as their "
                    "reason for leaving. It raises pay across the board, and departures do not fall."
                ),
                "q": "Which of the following, if true, best explains the failure?",
                "options": [
                    "The survey was anonymous.",
                    "The departing employees who cited pay were mostly leaving for a promotion as well, "
                    "and the raise did not create the advancement they were seeking; the employees "
                    "who then left cited the lack of progression.",
                    "The company has many employees.",
                    "Competitors also raised pay.",
                ],
                "answer": 1,
                "why": (
                    "Rule: exit surveys report the most acceptable reason rather than the decisive one, "
                    "and a remedy must act on the factor that would have kept the person. B shows pay "
                    "as a co-reason with progression and the remedy missing the binding one. A is "
                    "survey design; C is size; D is a market condition that would explain continued "
                    "departures only if the firm fell behind, which the stimulus does not say."
                ),
            },
            {
                "stem": (
                    "An evaluation of a road-safety advertisement finds that areas where it was shown "
                    "had fewer accidents in the following year. The advertisement was placed in areas "
                    "chosen by the broadcaster because they had airtime to spare."
                ),
                "q": "Which of the following, if true, most strengthens the finding?",
                "options": [
                    "The advertisement was short.",
                    "Accident numbers in the chosen areas had been falling at the same rate as "
                    "elsewhere for five years before the campaign, and the fall accelerated only in "
                    "the campaign year.",
                    "The broadcaster donated the airtime.",
                    "Some drivers did not see it.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a parallel pre-trend establishes that the areas were not already on a "
                    "different path, and a change in the trend at the treatment is the strongest "
                    "available support. B does both. A and C describe the intervention; D is an "
                    "expected feature of any mass-media campaign and does not address the comparison."
                ),
            },
            {
                "stem": (
                    "A firm's productivity rose in the year it introduced a four-day week. A union "
                    "cites this as proof that shorter hours raise productivity."
                ),
                "q": "Which of the following would most weaken the union's use of the case?",
                "options": [
                    "The firm is in the service sector.",
                    "The firm also replaced a third of its staff with automation in the same year, so "
                    "output per worker could rise while hours fell.",
                    "Employees preferred the shorter week.",
                    "Other firms have tried four-day weeks.",
                ],
                "answer": 1,
                "why": (
                    "Rule: output per worker is a ratio, and the case does not say which side moved; "
                    "B supplies a change that raises the ratio without any effect of hours. A is a "
                    "sector detail; C is preference; D is diffusion, which says nothing about this "
                    "case."
                ),
            },
            {
                "stem": (
                    "A study finds that children who walk to school have lower obesity rates than "
                    "children driven to school, and recommends that parents stop driving."
                ),
                "q": "Which of the following is the strongest objection to the recommendation?",
                "options": [
                    "Walking is healthy.",
                    "Families who live close enough to walk are different in income, diet and "
                    "neighbourhood from those who drive, and those differences also affect weight, "
                    "so the comparison does not isolate the journey.",
                    "Some schools are far from homes.",
                    "Driving is convenient.",
                ],
                "answer": 1,
                "why": (
                    "Rule: where the behaviour is largely determined by circumstances, the comparison "
                    "measures the circumstances, and B names them. A restates the mechanism the study "
                    "assumes; C is a practical constraint that reinforces the objection without "
                    "identifying the confound; D is convenience, not evidence."
                ),
            },
        ],
    },
    10: {
        "title": "Mixed paper",
        "note": "Exam-standard mix: weaken, support, assumption, flaw, paradox, inference and method",
        "items": [
            {
                "stem": (
                    "A city's cycle-sharing scheme reports 4 million journeys in its first two years, "
                    "and the council says the scheme has cut car traffic in the centre by 6 per cent."
                ),
                "q": "Which of the following, if true, most weakens the council's claim?",
                "options": [
                    "The scheme's bikes are maintained by a private contractor.",
                    "A survey of users found that 70 per cent of journeys replaced walking, cycling on "
                    "their own bike or public transport rather than a car journey, and the centre's "
                    "traffic counts fell mainly on days of heavy rain.",
                    "The scheme has 5,000 bikes.",
                    "The scheme is funded by advertising.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a transport scheme cuts traffic only in proportion to the car journeys it "
                    "actually replaces, and B shows the substitution is largely away from modes that "
                    "were already clean while the traffic fall has a weather explanation. A and C are "
                    "operational details; D is funding."
                ),
            },
            {
                "stem": (
                    "A firm argues that because its factory has run for twenty years without a serious "
                    "accident, its safety procedures are adequate."
                ),
                "q": "Which of the following, if true, most weakens that argument?",
                "options": [
                    "The factory employs 300 people.",
                    "The plant has had three incidents in that period in which a serious accident was "
                    "avoided only by chance, and the industry's recorded near-misses predict later "
                    "accidents.",
                    "The firm has a safety committee.",
                    "Safety training is annual.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a clean record is evidence only if failures would have been visible, and "
                    "near-misses are the signal that they were not. B supplies both the incidents and "
                    "their predictive value. A is scale; C and D describe arrangements that the "
                    "record cannot validate."
                ),
            },
            {
                "stem": (
                    "A study finds that regions which introduced a sugar tax saw soft-drink sales fall "
                    "by 10 per cent, while sales of bottled water rose. The study concludes that the "
                    "tax improved diets."
                ),
                "q": "Which of the following, if true, most weakens that conclusion?",
                "options": [
                    "The tax was small.",
                    "Sales of fruit juice and sweetened milk drinks rose by more than the fall in "
                    "soft-drink sales, and those products contain comparable sugar.",
                    "Bottled water is more expensive than tap water.",
                    "Some regions declined to introduce the tax.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a substitution to another sweetened drink leaves sugar intake unchanged "
                    "even though the taxed category falls, and B gives the quantities. A disputes the "
                    "size of the intervention rather than its effect; C is a price comparison with no "
                    "bearing on diet; D is about the control group."
                ),
            },
            {
                "stem": (
                    "A hospital's board is told that its mortality rate is below the national average, "
                    "and that its rate of emergency readmission is above it. The board concludes that "
                    "the hospital is discharging patients too early."
                ),
                "q": "Which of the following, if true, would most weaken that conclusion?",
                "options": [
                    "The hospital has 900 beds.",
                    "The hospital serves a population with high levels of chronic illness and poverty, "
                    "which raises readmission for reasons unrelated to discharge timing, and its "
                    "readmission rate relative to similar hospitals is average.",
                    "The national average has risen.",
                    "Some patients are readmitted more than once.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a comparison with a national average is not a comparison with peers, and B "
                    "supplies the case mix and the peer benchmark that removes the inference. A is "
                    "size; C concerns the benchmark's movement rather than this hospital's position; "
                    "D is a counting detail that applies everywhere."
                ),
            },
            {
                "stem": (
                    "A firm's marketing team reports that a television campaign increased sales by 8 "
                    "per cent. The campaign ran in two of the firm's twelve sales regions, chosen "
                    "because their sales had been falling fastest."
                ),
                "q": "Which of the following, if true, most weakens the reported effect?",
                "options": [
                    "The campaign was expensive.",
                    "The other ten regions also recovered in the same period, and their recovery was "
                    "as large, so the pattern is a general one that the campaign cannot claim.",
                    "Television advertising is declining.",
                    "The two regions are the smallest.",
                ],
                "answer": 1,
                "why": (
                    "Rule: without a control, a recovery in the treated regions could be the general "
                    "trend, and choosing the worst-performing regions makes an upturn very likely on "
                    "its own. B supplies the comparison that removes the claim. A is cost; C is an "
                    "industry trend with no measurement; D is size."
                ),
            },
            {
                "stem": (
                    "A regulator requires food manufacturers to display a warning label on products "
                    "high in sugar. Manufacturers respond by reducing sugar just enough to avoid the "
                    "label, and the average sugar content of the category falls."
                ),
                "q": "Which of the following is the most reasonable assessment?",
                "options": [
                    "The policy failed because manufacturers changed only the label threshold.",
                    "The policy achieved a real reduction in sugar, though reformulation to a threshold "
                    "means the gain is bounded and may be uneven across products, so the policy should "
                    "be judged on the amount of sugar removed rather than on the number of labels.",
                    "The policy should be withdrawn.",
                    "Warning labels are unnecessary.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a threshold rule produces reformulation up to the threshold, which is a "
                    "genuine benefit with a known limit, and an assessment must state both. B does "
                    "that. A mistakes a bounded benefit for no benefit; C and D draw policy "
                    "conclusions that the evidence does not support."
                ),
            },
            {
                "stem": (
                    "An economist argues that because a country's minimum wage rose and its "
                    "unemployment rate fell, minimum wages do not cost jobs."
                ),
                "q": "Which of the following is the strongest criticism?",
                "options": [
                    "The country is small.",
                    "The economy was growing strongly in the same period for reasons unrelated to the "
                    "minimum wage, and the relevant comparison is employment among the low-paid "
                    "workers covered rather than the whole labour force.",
                    "Minimum wages are popular.",
                    "The rise was large.",
                ],
                "answer": 1,
                "why": (
                    "Rule: an aggregate can move in the opposite direction to a component, and a "
                    "macroeconomy supplies the rival cause. B names both the confound and the "
                    "population that matters. A and D describe the country and the policy rather than "
                    "the inference; C is popularity."
                ),
            },
            {
                "stem": (
                    "A university finds that students who attend every lecture score 15 points higher "
                    "than students who miss more than a quarter of them. It introduces a policy "
                    "requiring attendance."
                ),
                "q": "Which of the following must be assumed for the policy to deliver the reduction it promises?",
                "options": [
                    "lectures are well delivered.",
                    "attendance causes the higher marks rather than reflecting the students who are "
                    "already more engaged and better prepared, and compelling attendance would "
                    "produce the gain.",
                    "the marking is consistent.",
                    "students live on campus.",
                ],
                "answer": 1,
                "why": (
                    "Rule: attendance is a marker of engagement as well as a possible cause, and a "
                    "policy that compels the marker assumes it is a lever. B states both halves. A is "
                    "a quality claim about lectures; C is a precondition for marks to be comparable "
                    "but not the inference's gap; D is accommodation."
                ),
            },
            {
                "stem": (
                    "A city's noise complaint line records fewer complaints after it moves from a "
                    "telephone line to an online form. The council says noise has fallen."
                ),
                "q": "Which of the following, if true, most weakens that claim?",
                "options": [
                    "The online form is available in three languages.",
                    "The form requires a complainant to give an address, a time and a description "
                    "before submission, and complaints about late-night noise are often made by "
                    "people who cannot supply all three at the time.",
                    "The telephone line was open during office hours.",
                    "The council has a noise team.",
                ],
                "answer": 1,
                "why": (
                    "Rule: changing the reporting channel changes the population of complaints, and a "
                    "form with prerequisites filters out the case that matters most. B supplies that "
                    "mechanism. A and C describe the channels' features without linking them to the "
                    "fall; D is an operational fact."
                ),
            },
            {
                "stem": (
                    "'Our product is preferred by four out of five dentists.' The claim is based on "
                    "a survey in which dentists were asked to choose between our product and one other "
                    "brand that the firm has since withdrawn from the market."
                ),
                "q": "Which of the following, if true, would most strengthen the claim?",
                "options": [
                    "The survey was conducted last year.",
                    "The comparison brand was the market leader at the time of the survey, and the "
                    "same proportion was found in a second survey against that brand's replacement.",
                    "Dentists are well informed.",
                    "The product has been on sale for ten years.",
                ],
                "answer": 1,
                "why": (
                    "Rule: the strength of a preference claim depends on the strength of the "
                    "alternative, and a comparison against a market leader is harder and therefore "
                    "more informative, especially when repeated against the successor. B supplies "
                    "both. A is timing; C is a general assumption about dentists; D is longevity."
                ),
            },
            {
                "stem": (
                    "A firm reports that its customer retention rate rose from 80 to 85 per cent after "
                    "it introduced a loyalty scheme, and calculates that the scheme added five points "
                    "of profit."
                ),
                "q": "Which of the following, if true, would most weaken the calculation?",
                "options": [
                    "The scheme is expensive to administer.",
                    "The scheme gives discounts to existing customers who would have stayed anyway, so "
                    "the measured retention gain is largely the effect of counting customers who were "
                    "never at risk, while a fifth of the newly 'retained' customers buy only during "
                    "promotions.",
                    "Some customers dislike loyalty schemes.",
                    "Competitors also have schemes.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a retention rate counts everyone at the start of the period, including "
                    "those who were never going to leave, so a discount can raise the rate without "
                    "changing behaviour. B adds the margin effect of discounting. A is a cost that "
                    "would matter only after the benefit is established; C and D are market facts "
                    "without a mechanism."
                ),
            },
            {
                "stem": (
                    "A country's electricity grid reports that peak demand fell in the year it "
                    "introduced time-of-use tariffs, while total electricity use rose."
                ),
                "q": "Which of the following is the most reasonable inference?",
                "options": [
                    "The country used less electricity overall.",
                    "The tariff shifted consumption away from peak hours, which can lower peak demand "
                    "without reducing total use, and the two facts are consistent.",
                    "The tariff raised revenue.",
                    "Peak demand is not important.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a tariff designed to move consumption is a model of substitution, not of "
                    "conservation, so a fall in peak demand with a rise in the total is the expected "
                    "result. B states it. A contradicts the stimulus; C is a revenue claim the data "
                    "do not support; D is a value judgement."
                ),
            },
            {
                "stem": (
                    "A study of hiring finds that candidates whose interviews were scheduled in the "
                    "morning were rated higher than those scheduled in the afternoon, across many "
                    "interviewers and days."
                ),
                "q": "Which of the following is the most reasonable implication for the firm?",
                "options": [
                    "Morning candidates are better qualified.",
                    "The rating depends in part on when the interview is held, so decisions should be "
                    "made on structured evidence collected in the same way at every time of day.",
                    "Interviews should all be held in the morning.",
                    "Interviews should be abolished.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a rating that varies with an irrelevant feature of the process is not "
                    "measuring the candidate, and the remedy is a consistent instrument rather than "
                    "another manipulation of timing. B says that. A is selection the study does not "
                    "support; C would compress everyone into the favourable window without fixing the "
                    "measure; D discards the method rather than correcting it."
                ),
            },
            {
                "stem": (
                    "A firm's security team reports that the number of attempted intrusions rose by 200 "
                    "per cent after it published a detailed account of a blocked attack, and recommends "
                    "that such accounts never be published."
                ),
                "q": "Which of the following, if true, most weakens the recommendation?",
                "options": [
                    "The account was published on the firm's website.",
                    "Successful intrusions in the sector fell after several firms published similar "
                    "accounts, and the rise in attempts was concentrated in automated scanning that "
                    "targeted every firm in the sector equally.",
                    "The firm employs many engineers.",
                    "Publishing is cheap.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a recommendation must weigh the benefit against the cost, and B shows the "
                    "attempted intrusions were indiscriminate while the publications helped others. A "
                    "is the channel; C is staffing; D is cost with no benefit attached."
                ),
            },
            {
                "stem": (
                    "A museum's visitor numbers doubled after it introduced a blockbuster exhibition, "
                    "but the number of visitors who returned within a year did not change."
                ),
                "q": "Which of the following, if true, most helps to explain the pattern?",
                "options": [
                    "The exhibition ran for six months.",
                    "Most of the additional visitors came once for the exhibition and were drawn by "
                    "its subject rather than by the museum, and the museum did nothing to convert them "
                    "into repeat visitors.",
                    "The museum is in a city centre.",
                    "Tickets were sold online.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a temporary draw increases first visits without building a relationship, and "
                    "the explanation must name the audience and the absence of conversion. B does "
                    "both. A is duration; C is location; D is a sales channel."
                ),
            },
            {
                "stem": (
                    "An analysis finds that countries which spend more on primary education have "
                    "higher literacy, and recommends that a low-spending country increase its budget."
                ),
                "q": "Which of the following is the most important objection?",
                "options": [
                    "Literacy is measured inconsistently.",
                    "Richer countries spend more on everything and also have higher literacy for many "
                    "reasons, so the association may reflect national income rather than the spending "
                    "itself.",
                    "Teachers are underpaid.",
                    "Some countries spend efficiently.",
                ],
                "answer": 1,
                "why": (
                    "Rule: the confound here is income, which drives both spending and outcomes, and an "
                    "objection that names it is stronger than any general doubt. B does that. A is a "
                    "measurement worry; C is a related policy issue, not an objection to the "
                    "inference; D concedes variation in efficiency without identifying the confound."
                ),
            },
            {
                "stem": (
                    "A hospital's waiting list fell after it began offering patients a choice of "
                    "hospital. The health authority concludes that choice reduced waiting."
                ),
                "q": "Which of the following, if true, most weakens that conclusion?",
                "options": [
                    "Patients value choice.",
                    "The fall coincided with a national programme that sent patients to private "
                    "providers at the authority's expense, and the authority's own surgical capacity "
                    "did not change.",
                    "The authority has several hospitals.",
                    "Waiting lists are measured monthly.",
                ],
                "answer": 1,
                "why": (
                    "Rule: the alternative explanation must account for the same movement, and B shows "
                    "the waiting list falling because patients were treated elsewhere rather than "
                    "because choice improved throughput. A is a preference; C is the setting; D is a "
                    "measurement frequency."
                ),
            },
            {
                "stem": (
                    "'The new bridge has reduced average commuting times across the city by four "
                    "minutes. It has therefore improved the welfare of commuters.'"
                ),
                "q": "Which of the following, if true, most weakens the conclusion?",
                "options": [
                    "The bridge cost more than budgeted.",
                    "The bridge drew traffic onto formerly quiet streets that residents now avoid, and "
                    "commuters who changed route gained more than the average while those who did not "
                    "gained nothing.",
                    "The bridge has six lanes.",
                    "Some commuters walk.",
                ],
                "answer": 1,
                "why": (
                    "Rule: an average gain can conceal a distribution and a set of costs imposed on "
                    "people outside the measured group, so welfare does not follow from a mean. B "
                    "supplies both. A is cost; C is capacity; D describes a group outside the "
                    "measurement, which reinforces rather than weakens the objection."
                ),
            },
            {
                "stem": (
                    "A fund manager claims that because the fund beat its benchmark in each of the "
                    "five years since he took over, his stock selection adds value."
                ),
                "q": "Which of the following, if true, most weakens the claim?",
                "options": [
                    "The fund charges higher fees than its competitors.",
                    "The fund's investments are concentrated in one sector, and that sector outperformed "
                    "the benchmark in all five years, so the fund's return follows its exposure rather "
                    "than the choices made within the sector.",
                    "The manager has worked in finance for twenty years.",
                    "The benchmark is calculated by a third party.",
                ],
                "answer": 1,
                "why": (
                    "Rule: beating a benchmark can be a consequence of what the portfolio holds rather "
                    "than of skill in choosing between holdings, and the comparison that separates the "
                    "two is against a sector-matched benchmark. B supplies the exposure. A is a fee "
                    "difference that does not bear on returns before fees; C is experience; D concerns "
                    "who computes the benchmark, not whether the fund's excess return is skill."
                ),
            },
            {
                "stem": (
                    "A city introduces a scheme that guarantees a rental payment to landlords who let "
                    "to tenants receiving housing support. After two years the supply of rental homes "
                    "in the city has not increased, and rents have risen."
                ),
                "q": "Which of the following, if true, most helps to explain the outcome?",
                "options": [
                    "The scheme was administered by the council.",
                    "The guarantee removed the risk that made landlords unwilling to let to these "
                    "tenants, so landlords took the guarantee on properties they already owned while "
                    "building nothing new, and the extra demand from tenants with a reliable payment "
                    "bid up rents on a fixed stock.",
                    "Some tenants moved out of the city.",
                    "The scheme was advertised in local newspapers.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a subsidy can raise demand without raising supply, and when the stock is "
                    "fixed the result is a higher price, not more homes. B names both halves and "
                    "accounts for the unchanged stock. A and D are administrative facts; C would "
                    "reduce demand and so should lower rents, which contradicts the outcome."
                ),
            },
        ],
    },
}
