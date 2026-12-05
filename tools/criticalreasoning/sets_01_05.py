"""Critical Reasoning sets 1-5.

Authored from three sources, which is why the stems read the way the paper does:

  * the Notion analysis page ("How IPMAT Indore actually asks questions"), which
    fixes the block counts and the wording of the stems;
  * the Headache Tutorials CR 1-14 documents in Drive, which supply the exact
    question stems Indore borrows (weaken / support / assumption / flaw /
    paradox / inference / "which must be true");
  * the Medium Level -> English -> Critical Reasoning folder, whose items are
    templated and easier than the paper, so they were read for wording and then
    rejected for content. Nothing from that folder is reproduced here.

Every item is written at exam level: the argument has to be reconstructed from
the stem, at least two options are defensible on a first read, and the key is
decided by a named rule (rival cause, selection effect, reverse causation,
denominator shift, scope shift, necessary assumption) rather than by what
sounds sensible.

Options are supplied in printed order A-D; `answer` is the index of the key.
"""

SETS = {
    1: {
        "title": "Evidence and inference",
        "note": "Weaken, support, flaw, paradox, inference and necessary assumption",
        "items": [
            {
                "stem": (
                    "A cost-effective answer to airport congestion is high-speed ground "
                    "transport between major cities 200 to 500 miles apart. The plan would "
                    "cost far less than expanding the airports and would remove aircraft "
                    "from crowded airports and airways alike."
                ),
                "q": "Which of the following, if true, could proponents of the plan most appropriately cite as evidence for its soundness?",
                "options": [
                    "A high-speed network would itself require major repairs to many highways and improvements to mass transit.",
                    "Several of the busiest airports handle a large share of departures to cities between 225 and 400 miles away.",
                    "Most travellers leaving rural airports are flying to cities more than 1,500 miles away.",
                    "Many new airports are being built in areas already served by high-speed ground transport.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a proposal is supported by evidence that the demand it is designed "
                    "to serve actually exists at the length it can serve. The plan only relieves "
                    "congestion if a large block of flights is short enough for rail to replace, "
                    "and B supplies exactly that overlap. A is a cost the proposal did not "
                    "count, C describes trips no rail line of this length could take, and D "
                    "says nothing about whether short flights could be shifted at all."
                ),
            },
            {
                "stem": (
                    "The average normal infant born in the United States weighs between twelve "
                    "and fourteen pounds at three months. Therefore, if a three-month-old child "
                    "weighs only ten pounds, its weight gain has been below the national average."
                ),
                "q": "Which of the following most precisely identifies the flaw in the reasoning above?",
                "options": [
                    "Weight is only one of several measures of normal infant development.",
                    "Some three-month-old infants weigh as much as seventeen pounds.",
                    "The argument treats a figure for weight at one age as though it were a figure for weight gained since birth, and a low weight at three months can simply reflect a low weight at birth.",
                    "Average weight at three months differs from country to country.",
                ],
                "answer": 2,
                "why": (
                    "Rule: an average of a level is not an average of a change. The premise gives "
                    "the mean weight at three months; the conclusion is about the gain since "
                    "birth, which is weight at three months minus birth weight. A child born at "
                    "five pounds who reaches ten has gained exactly what a child born at eight "
                    "pounds and reaching thirteen has gained. {KEY} names that error. A is true but "
                    "attacks the measurement rather than the inference, B merely reports spread, and "
                    "D is about a different population."
                ),
            },
            {
                "stem": (
                    "Red blood cells harbouring the malaria parasite are eliminated from the "
                    "body after about 120 days, and the parasite cannot move into a new "
                    "generation of red cells. It follows that a fever appearing more than 120 "
                    "days after a person has moved to a malaria-free region cannot be caused by "
                    "the malarial parasite."
                ),
                "q": "Which of the following, if true, most seriously weakens the conclusion?",
                "options": [
                    "The fever caused by the malarial parasite closely resembles the fever caused by influenza viruses.",
                    "The mosquito that is the principal carrier of the parasite has been eradicated in many parts of the world.",
                    "In some cases the parasite takes up residence in cells of the spleen, which are eliminated far less frequently than red blood cells.",
                    "Many symptoms of malaria other than fever can reappear within 120 days of stopping antimalarial medication.",
                ],
                "answer": 2,
                "why": (
                    "Rule: an argument built on a 120-day clock fails if the parasite has a "
                    "refuge the clock does not govern. The conclusion needs the parasite to be "
                    "gone with the red cells; C gives it a reservoir that outlives them, so the "
                    "fever can be malarial after 120 days. A only says the fever is hard to "
                    "attribute, which weakens diagnosis rather than the inference, B is about "
                    "transmission elsewhere, and D concerns symptoms that appear *within* the "
                    "120 days and so stays inside the argument's own window."
                ),
            },
            {
                "stem": (
                    "Fact 1: television advertising is becoming less effective, in that the "
                    "proportion of televised brand names viewers can later recall is slowly "
                    "falling. Fact 2: viewers recall commercials shown first or last in a "
                    "consecutive cluster far better than they recall commercials shown in the "
                    "middle."
                ),
                "q": "Fact 2 would contribute to an explanation of Fact 1 if which of the following were also true?",
                "options": [
                    "The average number of commercials in a cluster is increasing.",
                    "The total time allotted to the average cluster is decreasing.",
                    "The average number of hours a day that people spend watching television is decreasing.",
                    "The average number of clusters of consecutive commercials per hour of television is increasing.",
                ],
                "answer": 0,
                "why": (
                    "Rule: for a mechanism to explain a trend, the quantity the mechanism acts on "
                    "must itself be moving the same way. Fact 2 says the middle of a cluster is "
                    "where recall dies. If clusters are getting longer, the middle takes a larger "
                    "share of all commercials, so the overall recall rate falls without anyone "
                    "remembering less per commercial. {KEY} is that mechanism. B shrinks "
                    "clusters and would raise recall; "
                    "C cuts exposure, not recall per commercial; D adds clusters, and every "
                    "cluster has its own remembered first and last, so recall per commercial "
                    "does not fall."
                ),
            },
            {
                "stem": (
                    "The number of people diagnosed with a certain intestinal disease in a rural "
                    "county fell sharply this year. Health officials attribute the fall entirely "
                    "to cleaner water from improved treatment plants, which reduced the incidence "
                    "of the disease."
                ),
                "q": "Which of the following, if true, most seriously weakens the officials' explanation?",
                "options": [
                    "Many new water-treatment plants have been built in the county in the last five years.",
                    "Bottled spring water is consumed in similar quantities by people who contracted the disease and by people who did not.",
                    "A new diagnostic technique means that many people who in earlier years would have been recorded as having this disease are now correctly recorded as having intestinal ulcers.",
                    "Medical advances this year mean that far fewer people who contract the disease develop severe cases.",
                ],
                "answer": 2,
                "why": (
                    "Rule: a fall in recorded cases is not a fall in cases. The evidence is a count "
                    "of diagnoses; the explanation is about incidence. C breaks the link by "
                    "showing the same patients being filed under a different disease, so the "
                    "count could fall while incidence is unchanged. A is consistent with the "
                    "officials' story, B concerns a different exposure and cuts both ways, and D "
                    "changes the severity of illness rather than the number of people who fall "
                    "ill."
                ),
            },
            {
                "stem": (
                    "The price the government pays for standard weapons bought from military "
                    "contractors is set by a method called historical costing, under which the "
                    "previous year's contractual price is increased by the current rate of "
                    "inflation."
                ),
                "q": "Which of the following, if true, is the best basis for criticising historical costing as an economically sound pricing method?",
                "options": [
                    "The inflation rate used is measured from a basket of goods that includes products sold by the contractors themselves.",
                    "A contractor who produces the same weapon more cheaply is paid no less for it, and a contractor whose costs rise for reasons of its own is paid more, so the method gives up any reason to hold costs down.",
                    "Contractors have on occasion delivered weapons later than the date written into the contract.",
                    "Several other governments price their weapons contracts by the same method.",
                ],
                "answer": 1,
                "why": (
                    "Rule: a cost-plus formula is unsound not because it is inaccurate but because "
                    "of the incentive it creates. B shows that the method pays for inflation "
                    "rather than for work, so efficiency is unrewarded and waste is reimbursed, "
                    "a defect of the mechanism itself. A is a measurement quibble that would move "
                    "prices slightly in either direction, C is a problem with contracts generally "
                    "rather than with this pricing rule, and D is an appeal to practice, which "
                    "cannot make the method sound."
                ),
            },
            {
                "stem": (
                    "Opponents of laws requiring drivers and passengers to wear seat belts argue "
                    "that in a free society people may take risks as long as they do not harm "
                    "others by taking them. They conclude that wearing a belt should be each "
                    "person's own decision."
                ),
                "q": "Which of the following, if true, most seriously weakens the conclusion?",
                "options": [
                    "Many new cars are built with belts that fasten automatically when someone sits in the front seat.",
                    "Airline passengers are required to wear belts during take-off and landing.",
                    "Insurance premiums for every car owner are higher because of the cost of treating people who were not belted.",
                    "The rate of road fatalities is higher in states without belt laws than in states with them.",
                ],
                "answer": 2,
                "why": (
                    "Rule: the conclusion rests on a premise, a person's risk harms only that "
                    "person, so the strongest attack is on that premise, not on the policy's "
                    "effects. C exhibits the harm to others the argument says does not exist: "
                    "premiums are pooled, so the unbelted driver's risk is partly paid for by "
                    "everyone else. A makes the decision less meaningful but does not show harm; "
                    "B is an analogy that proves nothing about cars; D shows that a law would "
                    "work, which is not the same as showing that the freedom to refuse is "
                    "unavailable, and does not touch the harm principle at all."
                ),
            },
            {
                "stem": (
                    "Producing radios in Country Q costs ten per cent less than producing them in "
                    "Country Y. Even after transport fees and tariffs are added, it is still "
                    "cheaper for a company to import radios from Q into Y than to produce them in Y."
                ),
                "q": "The statements above, if true, best support which of the following assertions?",
                "options": [
                    "Labour costs in Q are ten per cent below labour costs in Y.",
                    "Importing radios from Q will eliminate ten per cent of manufacturing jobs in Y.",
                    "The combined transport and tariff charge on a radio imported into Y is less than ten per cent of the cost of making it in Y.",
                    "The transport fee alone exceeds ten per cent of the cost of making a radio in Q.",
                ],
                "answer": 2,
                "why": (
                    "Rule: turn the comparison into the one inequality it licenses. If Q's cost is "
                    "0.9 of Y's, then adding friction must still leave less than 1.0 of Y's, so "
                    "the friction is under ten per cent of Y's cost, exactly C. A confuses total "
                    "cost with one component, since the ten per cent is a gap in the whole cost "
                    "and could come from materials or capital. B is a labour-market forecast the "
                    "figures cannot support, and D exceeds what is known: the fee could be nine "
                    "per cent of Y's cost with no tariff at all."
                ),
            },
            {
                "stem": (
                    "During the Second World War about 375,000 American civilians died and about "
                    "408,000 members of the armed forces died overseas. On the basis of those "
                    "figures it is concluded that serving overseas was not much more dangerous "
                    "than staying at home as a civilian."
                ),
                "q": "Which of the following would reveal most clearly the absurdity of the conclusion drawn above?",
                "options": [
                    "Counting deaths among service members who served within the United States in addition to those who served overseas.",
                    "Expressing the difference between the two totals as a percentage of all the deaths.",
                    "Separating deaths from accidents during service from deaths from combat injuries.",
                    "Comparing deaths per thousand members of each group rather than the totals.",
                ],
                "answer": 3,
                "why": (
                    "Rule: a comparison of counts across populations of very different size is not "
                    "a comparison of risk. Millions served and about 400,000 died; the civilian "
                    "population was far larger for a similar count. D puts both figures over their "
                    "own denominators, which is the only form in which the two risks can be "
                    "compared. A changes one numerator without a denominator, B rescales a "
                    "difference that is meaningless until rates exist, and C refines causes "
                    "without addressing size."
                ),
            },
            {
                "stem": (
                    "A state adds a seven per cent sales tax to the price of most goods bought "
                    "within it. Viewed as a tax on income, this tax has the reverse effect of the "
                    "federal income tax: the lower a household's income, the higher the "
                    "percentage of that income the sales tax takes."
                ),
                "q": "The conclusion above would be properly drawn if which of the following were assumed as a premise?",
                "options": [
                    "The amount households spend on taxable goods is roughly the same in money terms across income levels.",
                    "The federal income tax favours high incomes, whereas the sales tax favours low incomes.",
                    "Low-income households can afford to pay a higher share of their income in sales tax because their income tax is low.",
                    "The lower a state's sales tax, the more it redistributes from affluent households to everyone else.",
                ],
                "answer": 0,
                "why": (
                    "Rule: a fixed percentage rate produces a regressive burden only if the base "
                    "does not scale with income. If every household spends a similar number of "
                    "dollars on taxable goods, the same seven per cent is a falling share of a "
                    "rising income. A states that condition. B restates the direction of the two "
                    "taxes, which is what is being proved; C is a claim about ability to pay, not "
                    "about the arithmetic; D is a policy claim that plays no part in the "
                    "inference."
                ),
            },
            {
                "stem": (
                    "Surveys show that each year only ten per cent of cigarette smokers switch "
                    "brands, yet manufacturers spend an amount equal to ten per cent of gross "
                    "receipts on magazine promotion. It follows that inducing smokers to switch "
                    "did not pay, and that the companies would have been no worse off "
                    "economically had they dropped the advertising."
                ),
                "q": "Which of the following, if true, most seriously weakens that conclusion?",
                "options": [
                    "Cigarette advertisements supply a large share of the total advertising revenue of many magazines.",
                    "Cigarette promotion recruits first-time smokers, replacing those who have stopped smoking or died.",
                    "No research conclusively demonstrates that increases in cigarette advertising are related to increases in smoking.",
                    "Advertising is so firmly established as a business activity of cigarette manufacturers that they would be unlikely to drop it.",
                ],
                "answer": 1,
                "why": (
                    "Rule: the argument assumes that switching is the only thing advertising can "
                    "do. B names a second, larger channel, recruitment of new smokers to replace "
                    "the customers who leave, so the ten per cent may be buying the whole "
                    "replacement stream, and dropping it would shrink the market for that firm. A "
                    "is about magazine revenues, not cigarette sales; C is an absence of evidence "
                    "and cuts both ways; D describes habit rather than effect."
                ),
            },
            {
                "stem": (
                    "Toughened hiring standards have not been the primary cause of the present "
                    "staffing shortage in public schools. The shortage is caused chiefly by the "
                    "fact that teachers have seen no improvement in working conditions and that "
                    "their salaries have not kept pace with those in other professions."
                ),
                "q": "Which of the following, if true, would most support the claims above?",
                "options": [
                    "Many teachers already in the profession would not have been hired under the new standards.",
                    "More teachers now enter the profession with a higher level of education than in the past.",
                    "Some teachers have cited higher hiring standards as a reason for the current shortage.",
                    "Large numbers of teachers who have left the profession cite low pay and a lack of professional freedom as their reasons for leaving.",
                ],
                "answer": 3,
                "why": (
                    "Rule: a causal claim about why people leave is supported by what the people "
                    "who left say, when the stated reasons match the proposed cause. D reports the "
                    "defection mechanism directly. A actually supports the rival explanation, "
                    "since it shows the new standards exclude people who would otherwise be "
                    "teaching; B is about quality, not numbers; C is the opposing evidence, "
                    "offered in weakened form ('some') and therefore not support."
                ),
            },
            {
                "stem": (
                    "A proposed ordinance requires automatic fire sprinklers in new homes. A "
                    "builder argues that because more than ninety per cent of residential fires "
                    "are put out by a member of the household, sprinklers would only marginally "
                    "reduce fire damage."
                ),
                "q": "Which of the following, if true, would most seriously weaken the builder's argument?",
                "options": [
                    "Most people have no formal training in how to extinguish a fire.",
                    "New homes are a very small share of the housing stock, so the ordinance would be narrow in scope.",
                    "In the city concerned, the fire department's average response time is below the national average.",
                    "The largest share of the damage from residential fires arises from fires that start when no member of the household is present.",
                ],
                "answer": 3,
                "why": (
                    "Rule: when an argument explains a small effect with a large percentage, check "
                    "whether the percentage covers the cases that matter. Ninety per cent of fires "
                    "being handled by a resident says nothing about damage if the damage is "
                    "concentrated in the fires nobody is home to handle. D makes exactly that "
                    "split, so sprinklers attack the costly tail rather than the cheap majority. A "
                    "and C concern how quickly fires are dealt with, and B concedes the builder's "
                    "narrowness point instead of answering it."
                ),
            },
            {
                "stem": (
                    "Most universities keep the royalties from inventions made by their faculty, "
                    "while faculty keep the royalties from the books and articles they write. "
                    "Therefore faculty should keep the royalties from the educational software "
                    "they develop."
                ),
                "q": "The conclusion would be drawn more reasonably if which of the following were added as a premise?",
                "options": [
                    "Faculty are more likely to produce educational software than to produce inventions.",
                    "Inventions bring universities more prestige than books and articles do.",
                    "In the experience of most universities, software is more marketable than books and articles.",
                    "In the criteria used to award royalties, software is more nearly comparable to books and articles than to inventions.",
                ],
                "answer": 3,
                "why": (
                    "Rule: an argument from two precedents needs a reason to file the new case "
                    "under the right precedent. The conclusion is only forced if software belongs "
                    "with the author-retained category, and D supplies the classification. A is "
                    "about frequency, which changes the size of the stake but not the principle; B "
                    "is irrelevant to who keeps royalties; C is about marketability, which is not "
                    "the criterion the two precedents turn on."
                ),
            },
            {
                "stem": (
                    "Raising the level of high-density lipoprotein in the bloodstream lowers "
                    "cholesterol by increasing the body's capacity to clear excess cholesterol. "
                    "In some people, a programme of regular exercise and weight reduction raises "
                    "high-density lipoprotein substantially."
                ),
                "q": "Which of the following can be correctly inferred from the statements above?",
                "options": [
                    "People who are underweight run no risk of high cholesterol.",
                    "People who do not exercise regularly run a high risk of high cholesterol late in life.",
                    "Exercise and weight reduction are the most effective methods of lowering cholesterol in humans.",
                    "A programme of regular exercise and weight reduction lowers cholesterol in the bloodstream of some people.",
                ],
                "answer": 3,
                "why": (
                    "Rule: from two general statements only the chained instance follows, and only "
                    "for the people the second statement covers. Some people raise their HDL on "
                    "such a programme; raised HDL lowers cholesterol; so for those people the "
                    "programme lowers cholesterol, D. A and B convert 'some' into a claim about "
                    "everyone or about risk classes the passage never mentions, and C needs a "
                    "comparison with every other method, which the passage does not supply."
                ),
            },
            {
                "stem": (
                    "When limits on nuclear-arms testing were in force, people tended to save "
                    "more; when testing increased, they tended to spend more. The perceived threat "
                    "of nuclear catastrophe, therefore, reduces people's willingness to postpone "
                    "consumption in order to save."
                ),
                "q": "Which of the following must be assumed by the argument above?",
                "options": [
                    "the perceived threat of nuclear catastrophe has increased over the years.",
                    "most people supported the development of nuclear arms.",
                    "people's perception of the threat depends on how much nuclear-arms testing is being carried out.",
                    "the people who saved most while testing was limited were those who supported the limits.",
                ],
                "answer": 2,
                "why": (
                    "Rule: a correlation can stand in for a cause only if the two variables are "
                    "linked. The evidence moves with testing; the conclusion is about perceived "
                    "threat, so the argument needs testing to move perception. C supplies that "
                    "bridge, without which the data never touch the conclusion. A is a trend "
                    "claim the evidence does not give, B is about attitudes to weapons rather "
                    "than to risk, and D adds detail about who saved, which the inference does "
                    "not use."
                ),
            },
            {
                "stem": (
                    "A government adviser submits a note: if an oil-supply disruption raises "
                    "international prices, domestic prices in open-market countries rise as well, "
                    "whether those countries import all of their oil or none of it."
                ),
                "q": "If the note's statement is true, which policy in an open-market nation is most likely to reduce the long-term economic impact of sharp, unexpected increases in international oil prices?",
                "options": [
                    "Holding the quantity of oil imported each year at a constant level.",
                    "Increasing the number of oil tankers in the national fleet.",
                    "Suspending diplomatic relations with major oil-producing nations.",
                    "Reducing oil consumption through conservation.",
                ],
                "answer": 3,
                "why": (
                    "Rule: if price is set abroad and cannot be controlled at home, the only "
                    "quantity a government can still influence is the one it consumes. D shrinks "
                    "the base to which the higher price applies, which is the impact being "
                    "measured. A fixes volume but not the bill, since the price per barrel still "
                    "rises; B is transport capacity the country does not control; C would raise "
                    "the risk of exactly the disruption at issue."
                ),
            },
            {
                "stem": (
                    "If an oil-supply disruption raises international prices, domestic prices in "
                    "open-market countries rise as well, whether those countries import all of "
                    "their oil or none of it."
                ),
                "q": "Which of the following conclusions is best supported by the statement above?",
                "options": [
                    "Domestic producers in open-market countries are excluded from the international market during a disruption.",
                    "Disruptions have little effect on domestic prices in an open-market country that can meet its own demand from domestic supply.",
                    "The oil market in an open-market country is part of the international market, even if most of that country's oil is normally sold to consumers within its borders.",
                    "Open-market countries that export little or no oil can keep domestic prices stable when international prices rise sharply.",
                ],
                "answer": 2,
                "why": (
                    "Rule: the statement's force is that self-sufficiency makes no difference, "
                    "which can only be true if domestic oil is priced against the world market. C "
                    "states that conclusion directly. B and D contradict it, they are precisely "
                    "the self-sufficiency claims the statement rules out, and A inverts it by "
                    "having domestic producers leave the international market rather than price "
                    "against it."
                ),
            },
            {
                "stem": (
                    "One of the more reliable ways of reconstructing prehistoric regional "
                    "climates is to examine plant pollen trapped in ancient glacial ice. "
                    "Comparing such pollen with spores from modern vegetation shows roughly what "
                    "the weather was like when the pollen was deposited, and radiocarbon dating "
                    "of the same samples shows when."
                ),
                "q": "Which of the following may be inferred from the passage?",
                "options": [
                    "Radiocarbon dating can be corroborated by glacial evidence.",
                    "Prehistoric and contemporary climates have nothing in common.",
                    "Pollen deposition is a fairly continuous process.",
                    "Certain plants are reliably associated with particular climatic conditions.",
                ],
                "answer": 3,
                "why": (
                    "Rule: an inference must be the step the method depends on. The method reads "
                    "climate off vegetation, which works only if a given plant implies a given "
                    "climate, D. A reverses the direction of corroboration, since dating is used "
                    "on the samples rather than tested by them; B is far too strong and is "
                    "contradicted by the comparison with modern spores; C is a property of "
                    "deposition the passage never needed."
                ),
            },
            {
                "stem": (
                    "Top graduates find it harder to demonstrate superiority to employers than "
                    "top graduates did twenty years ago, when an honours degree was distinction "
                    "enough. Twenty years ago no more than ten per cent of a class graduated with "
                    "honours; now, because of grade inflation, more than fifty per cent do. "
                    "Therefore, to restore confidence in the degrees they award, colleges must "
                    "control grade inflation."
                ),
                "q": "Which of the following is an assumption that, if true, would support the conclusion?",
                "options": [
                    "Today's students are not better, on average, than students of twenty years ago.",
                    "Awarding too many honours degrees causes colleges to inflate grades.",
                    "Employers rely on honours ranking when they make hiring decisions.",
                    "It is not easy for students with low grades to obtain jobs.",
                ],
                "answer": 0,
                "why": (
                    "Rule: an assumption that supports the conclusion must close the gap between "
                    "the evidence and the remedy. The evidence is that the honours label is "
                    "common; the conclusion is that its loss of meaning is caused by inflated "
                    "grades rather than by better students. If today's students were stronger, a "
                    "larger honours class would be accurate and there would be nothing to "
                    "control, so A is required. B reverses cause and effect, C describes how "
                    "employers use the label rather than why it weakened, and D is about students "
                    "at the bottom of the distribution."
                ),
            },
        ],
    },
}
