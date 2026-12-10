"""Critical-reasoning items written for the year-labelled Rohtak papers.

Why this file exists
--------------------
The reasoning section is mostly generated devices -- arrangement, series,
syllogism, coding, blood relation, direction, clock, ranking, cubes -- and any
number of papers can be dealt from them. Critical Reasoning is the exception:
it lives in the bank as authored prose, and after the typed papers and the
practice shelf have taken theirs, six qualified items remain. Five papers at
eight each need forty.

So they are written here. Each is a real argument with a conclusion, not a
comprehension question: the key follows from the structure of the reasoning,
and every wrong option is wrong for a nameable logical reason (it restates a
premise, it strengthens, it is out of scope, or it attacks a different claim).

Authoring rules followed here
-----------------------------
* One argument per item, with an explicit conclusion.
* The key is the option that, taken as true, does the logical work asked for.
* No option is correct merely because it is true in the real world.
* The trap names the specific logical error the wrong options invite; the
  shortcut names the test that separates them.

Each entry: (prompt, [four options], answer_index, explanation, trap, shortcut)
"""
from __future__ import annotations

ITEMS = [
    (
        "Which of the following, if true, most weakens the conclusion? A city "
        "replaced its fixed bus fares with a flat monthly pass. Riders "
        "who already bought monthly passes bought more of them, and the "
        "authority concluded that the pass had made travel cheaper and so "
        "increased demand. Which of the following, if true, most weakens that "
        "conclusion?",
        ["The increase came entirely from riders who had previously paid per "
         "journey and now made the same number of journeys for less money",
         "The pass was priced below the cost of providing the journeys",
         "Bus punctuality improved in the same year",
         "Some riders bought passes they never used"],
        0,
        "The conclusion is that the pass made travel cheaper AND so increased "
        "demand. Option one concedes the cheaper price but denies the increased "
        "demand: the same journeys were merely paid for differently, so revenue "
        "fell without any new travel. That breaks the causal claim the "
        "authority needs.",
        "Option two is a fact about the authority's finances and says nothing "
        "about whether demand rose; option four, riders buying unused passes, "
        "is a small leakage that does not touch the aggregate claim.",
        "Separate 'cheaper' from 'more travel'. The conclusion needs both, so an "
        "option that grants the first and denies the second does the work.",
    ),
    (
        "Which of the following, if true, most seriously weakens the "
        "conclusion? A "
        "hospital found that patients treated by senior doctors were more "
        "likely to die than patients treated by junior doctors, and concluded "
        "that senior doctors were less careful. Which of the following most "
        "seriously undermines that conclusion?",
        ["The sickest patients are assigned to senior doctors precisely because "
         "they are the sickest",
         "Senior doctors treat many more patients than junior doctors do",
         "Junior doctors receive more supervision than senior doctors",
         "Some senior doctors have been in practice for thirty years"],
        0,
        "If severity drives assignment, then severity drives the outcome and not "
        "the doctor: the groups differ before treatment begins. That is a "
        "confounding explanation, and it removes the inference entirely.",
        "Option two gives a volume difference, which cannot raise a death RATE "
        "on its own; option three suggests juniors are safer supervised, which "
        "would support the conclusion if anything.",
        "Ask whether the two groups were comparable before the treatment "
        "started. An option that shows they were not explains the outcome "
        "without blaming anyone.",
    ),
    (
        "Which of the following is the most serious criticism of the "
        "conclusion drawn? A study of 5,000 people found that those who drank "
        "coffee every day "
        "were less likely to develop a particular heart condition over ten "
        "years. The researchers concluded that coffee protects the heart. "
        "Which of the following is the most serious criticism of that "
        "conclusion?",
        ["Coffee drinkers in the sample were also more likely to exercise "
         "regularly, and exercise is known to protect the heart",
         "The study did not measure how much coffee each person drank",
         "Some participants dropped out of the study before it ended",
         "The condition is rare in the population studied"],
        0,
        "The conclusion is causal, but the study is observational. If the coffee "
        "drinkers differed in another respect that protects the heart, the "
        "association is explained without coffee doing anything. Option one "
        "supplies exactly that alternative cause.",
        "Option two concerns dose, which would blur a real effect rather than "
        "invent one; option three is attrition, a limitation that does not by "
        "itself create the association.",
        "For any 'X protects against Y' from an observational study, the "
        "weakness to look for is a third factor that travels with X and causes "
        "the absence of Y.",
    ),
    (
        "Every employee who completed the safety course was given a new "
        "uniform, and every employee who was given a new uniform passed the "
        "safety inspection. Therefore every employee who passed the safety "
        "inspection completed the safety course. Which of the following "
        "identifies the flaw in this reasoning?",
        ["It treats a sufficient condition as though it were a necessary one",
         "It generalises from a sample to a population",
         "It confuses a correlation with a cause",
         "It assumes what it sets out to prove"],
        0,
        "Completing the course guarantees the uniform, and the uniform "
        "guarantees passing. That makes completing the course sufficient for "
        "passing, not necessary for it: an employee could pass without ever "
        "taking the course. The argument reverses the implication.",
        "Option three is the standard distractor for any argument with two "
        "linked conditions, but no causal claim is made here at all; option "
        "four is circular reasoning, which this argument is not.",
        "Lay the chain out as arrows. 'If A then B' licences B from A, never A "
        "from B; the flaw is always a reversed arrow.",
    ),
    (
        "Which of the following, if true, best explains the pattern without "
        "accepting that conclusion? A shopkeeper noticed that on days when he "
        "sold more umbrellas he also "
        "sold more ice cream, and concluded that selling umbrellas encourages "
        "customers to buy ice cream. Which of the following, if true, best "
        "explains the pattern without accepting that conclusion?",
        ["Both sell better on hot, sunny days when passers-by are out in "
         "numbers",
         "Umbrella buyers are usually tourists",
         "Ice cream is more profitable than umbrellas",
         "The shopkeeper stocks more of both in summer"],
        0,
        "A common cause explains two variables moving together with no effect of "
        "one on the other. Weather raises footfall, which raises both sales, and "
        "the association is fully accounted for.",
        "Option four describes a stocking decision that follows the same weather, "
        "which is a symptom of the common cause rather than an independent "
        "explanation; option two is irrelevant to ice cream.",
        "When two things move together, look first for the third thing that "
        "moves both; that is the cheapest explanation and usually the right one.",
    ),
    (
        "Which of the following would be most useful to establish before "
        "accepting the proposal? A country's government argues that because "
        "the number of road "
        "accidents fell after it lowered the speed limit, the lower limit saved "
        "lives, and it proposes to lower the limit again. Which of the following "
        "would be most useful to establish before accepting the proposal?",
        ["Whether the fall in accidents outpaced the fall in traffic",
         "Whether drivers approved of the lower limit",
         "Whether other countries have speed limits",
         "Whether the roads were resurfaced in the same year"],
        0,
        "Accidents per vehicle-kilometre is the measure the policy is supposed to "
        "move. If traffic fell just as much, the accident count would fall with "
        "nothing having been made safer, and the case for a further cut "
        "disappears.",
        "Option four is a plausible alternative cause and worth knowing, but "
        "resurfacing is one-off and could not support a further cut anyway; the "
        "rate question bears directly on whether the mechanism exists.",
        "Convert a count into a rate before crediting a policy. A fall in counts "
        "can be a fall in exposure.",
    ),
    (
        "Which of the following, if true, most weakens the case for the "
        "decision? A firm "
        "found that its most productive engineers were those who had "
        "attended the most internal training sessions, and decided to make "
        "training compulsory for everyone in order to raise productivity. "
        "Which of the following, if true, most undermines the decision?",
        ["The engineers who attend most training already had the best projects",
         "Compulsory training is expensive to administer and takes delivery "
         "time away from the teams",
         "Some engineers dislike attending training",
         "Productivity is difficult to measure precisely"],
        0,
        "If the difficult projects come first and the training follows, then the "
        "training marks out the already-productive rather than producing them. "
        "Making it compulsory would then add nothing.",
        "Option two is a cost, which affects whether the decision pays but not "
        "whether the mechanism works; option four questions measurement, which "
        "the firm has already done.",
        "Ask which came first, the training or the productivity. A selection "
        "effect reverses the causal story without contradicting any of the "
        "figures.",
    ),
    (
        "Which of the following, if true, most calls the conclusion of the "
        "board into question? A library reports that lending of printed books "
        "has fallen every year "
        "for a decade, while use of its electronic resources has risen. Its "
        "board concludes that readers have abandoned the printed book. Which of "
        "the following, if true, most calls that conclusion into question?",
        ["The library cut its printed acquisitions by half over the same period "
         "and closed two branches",
         "Electronic resources are cheaper to provide than printed books",
         "Some readers use both printed and electronic resources",
         "The library's membership has grown over the decade"],
        0,
        "Lending cannot exceed what is available to borrow. Halving acquisitions "
        "and closing branches reduces supply and access, so a fall in lending is "
        "consistent with unchanged demand and says nothing about preference.",
        "Option three is true of many readers but does not explain the trend; "
        "option four, growth in membership, would if anything make the fall more "
        "striking rather than less.",
        "Before reading a fall as a change in preference, check whether the "
        "supply or the access changed. Demand cannot show through a closed door.",
    ),
    (
        "Which of the following is the most serious criticism of the "
        "recommendation? A researcher finds that students who eat breakfast "
        "score higher on "
        "tests than students who do not, and recommends that all students be "
        "required to eat breakfast before examinations. Which of the following "
        "is the strongest objection to the recommendation?",
        ["Students who eat breakfast may come from households that also provide "
         "more support for study",
         "Some students feel unwell if they eat early in the morning",
         "Breakfast foods vary widely in nutritional value",
         "Test scores are only one measure of learning"],
        0,
        "The recommendation assumes breakfast is doing the work. If household "
        "support explains both the breakfast and the scores, then compelling "
        "breakfast from every student would change nothing at all.",
        "Option two is a practical objection about a minority and does not "
        "address the inference; option three raises a real question about which "
        "breakfast, not whether the association is causal.",
        "A recommendation to intervene is only as good as the causal claim "
        "behind it. Look for the third factor that would survive the "
        "intervention.",
    ),
    (
        "Which of the following, if true, would most strengthen the claim that "
        "the redesign caused the rise? A company's sales rose sharply in the "
        "quarter after it redesigned its "
        "website, and the marketing director claims the redesign caused the "
        "rise. Which of the following, if true, would most strengthen that "
        "claim?",
        ["Sales rose only in the regions where the new website had been "
         "launched, and nowhere else",
         "The redesign was completed on schedule and under budget",
         "Customer satisfaction surveys improved in the same quarter",
         "The company also increased its advertising spend in that quarter"],
        0,
        "A staggered launch gives a natural comparison: where the change "
        "happened, sales rose; where it had not yet happened, they did not. That "
        "removes the rival explanation of a general upturn.",
        "Option four weakens the claim by naming another cause; option three is "
        "consistent with the claim but could follow from the same sales rather "
        "than the design.",
        "To strengthen a causal claim, show the effect appears with the cause and "
        "is absent without it. A comparison group does more than any amount of "
        "corroboration.",
    ),
]
