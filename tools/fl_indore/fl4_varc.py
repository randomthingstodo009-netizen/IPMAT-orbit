"""Paper 04 — Verbal Ability & Reading Comprehension (45).

Block structure copied from the 2026 paper: two passages of six questions,
vocabulary and idiom seven, error correction five, paragraph completion four,
sentence-completion six, a conversation-analysis set of six on one shared
exchange, and five typed paragraph jumbles last.

Passages are new arguments on topics the exam has not used: the economics of
repair, and the language of probability. Questions ask for inference, function
and stance rather than recall.
"""
from __future__ import annotations

P1 = (
    "The cheapest object in a household is usually the one that lasts longest, and this is the "
    "opposite of what most people expect. A cheap kettle is bought more often than an expensive one, "
    "so its total cost over twenty years is higher; the expensive kettle is bought once and "
    "forgotten. Economists have a name for the arithmetic of this, but not for the reason it stays "
    "invisible. The reason is that replacement is an event and durability is an absence. Nobody "
    "notices the kettle that did not break.\n\n"
    "The consequence is a systematic bias in how consumers and firms judge value. A product that "
    "fails dramatically and is replaced generates a story, a warranty claim, and a purchase "
    "decision. A product that simply keeps working generates nothing, and because nothing is what "
    "it generates, it is priced by comparison with products that fail. This penalises exactly the "
    "manufacturers who build well. If a firm's goods outlast its rivals', the firm sells fewer "
    "units over the same period while bearing the higher cost of better materials, and the market "
    "rewards the rival.\n\n"
    "The usual remedy proposed is regulation: mandate a minimum lifespan, or require that "
    "repairability be disclosed. Both have merit, and both miss something. A disclosure rule is "
    "only as good as the reader's ability to act on it, and a consumer standing in a shop, "
    "deciding between two boxes on a shelf, is not in a position to weigh a ten-year horizon "
    "against a price difference payable today. The informational fix assumes a decision-maker who "
    "is already thinking in the timescale the problem lives in.\n\n"
    "There is a harder answer, and it is uncomfortable because it does not blame anyone in "
    "particular. The bias exists because replacement and durability are experienced on different "
    "clocks, and no amount of labelling changes which clock a person is standing in front of. What "
    "changes behaviour is not better information about the future but a different location in the "
    "present. Repair shops, second-hand markets and lending libraries all do the same thing: they "
    "put the long horizon inside the transaction, so that the person choosing a kettle is also, "
    "immediately and visibly, the person who will have to live with it."
)

P2 = (
    "Weather forecasts are stated in probabilities, and almost everyone who uses them misunderstands "
    "what the number refers to. 'A 30 per cent chance of rain' does not mean that it will rain on 30 "
    "per cent of the day, nor that 30 per cent of the region will be wet. It means that on days "
    "with these atmospheric conditions, it rained on roughly 30 per cent of them. The forecast is a "
    "claim about a class of days, and the user is standing inside one member of the class.\n\n"
    "This is not a failure of public understanding so much as a mismatch of grammars. The forecaster "
    "speaks in frequencies over an ensemble; the commuter asks a question about a single afternoon "
    "and needs a yes or a no. Because the forecast cannot supply the yes or the no, the user "
    "substitutes one, and the substitution is invisible. A person who takes an umbrella on a 30 per "
    "cent day and stays dry may conclude that the forecast was wrong, when the forecast was exactly "
    "right and the outcome simply fell in the other 70 per cent.\n\n"
    "The same structure appears wherever experts communicate uncertainty to people who must act "
    "once. A doctor saying that a treatment works in 60 per cent of cases is describing a class; the "
    "patient is a sample of one and will either respond or not. A bank quoting a default "
    "probability is describing a portfolio; the borrower is a single loan. In each case, the "
    "expert's statement is true and the listener's experience is not a test of it, and in each case "
    "the listener will treat it as one.\n\n"
    "What follows is not that experts should stop quantifying. It is that the number is doing less "
    "work than its precision suggests. A probability is a compressed summary of a population, and "
    "the compression is invisible precisely where it matters most: at the level of the single case. "
    "The honest response is not to abandon the number but to say what it is a number about, at the "
    "moment it is delivered, rather than in a footnote. A forecaster who says 'this is what happened "
    "on days like today' has given the commuter something the percentage alone cannot."
)

# ---- vocabulary items --------------------------------------------------
VOCAB = [
    ("fl4-va-13", "Lucid",
     "In the sentence 'Her explanation of the ruling was lucid, and even the reporters who had "
     "covered the case for years found they had misunderstood it', the word lucid most nearly means",
     ["clear and easy to follow", "brief to the point of being dismissive",
      "legally accurate but emotionally cold", "openly partisan"],
     0,
     "Lucid means expressed clearly, so that it is easy to understand. The second half of the "
     "sentence is the evidence: people who knew the case still learned something, because the "
     "explanation was clear rather than merely short.",
     "Pair lucid with light: both come from lux, and a lucid explanation is one the listener can "
     "see through.",
     "Confusing lucid with laconic, which means using very few words. Brevity is not clarity, and "
     "the sentence is praising comprehensibility, not economy.",
     "Vocabulary in Context"),
    ("fl4-va-14", "Capricious",
     "In the sentence 'The committee's capricious rulings left even its own members unable to "
     "predict what the following month would bring', the word capricious most nearly means",
     ["given to sudden changes without apparent reason", "excessively severe in punishment",
      "deliberately secretive about its methods", "consistent but slow to act"],
     0,
     "Capricious describes decisions that change abruptly on a whim. The clause 'unable to predict "
     "what the following month would bring' is the definition restated in plain words.",
     "Think of the caprice of weather: arbitrary change, not severity.",
     "Choosing 'excessively severe', which is draconian. Capriciousness is about unpredictability, "
     "and a severe rule applied consistently is not capricious at all.",
     "Vocabulary in Context"),
    ("fl4-va-15", "Enervate",
     "In the sentence 'The heat and the endless procedural delays enervated the whole team, so "
     "that by the fourth week nobody could summon the energy to object', the word enervated most "
     "nearly means",
     ["drained of energy", "irritated into open complaint", "filled with nervous anticipation",
      "united in common purpose"],
     0,
     "Enervate means to weaken or drain of vigour. The clause 'nobody could summon the energy to "
     "object' gives the meaning away.",
     "Enervate is not energise with a negative prefix doing the work; the word itself means to "
     "weaken.",
     "Reading it as energise with the en- prefix, which reverses the meaning entirely. The sentence "
     "is about exhaustion, not stimulation.",
     "Vocabulary in Context"),
    ("fl4-va-16", "Pragmatic",
     "In the sentence 'Her approach to the negotiations was pragmatic: she gave up the demand for "
     "a public apology in exchange for the clause that actually protected her clients', the word "
     "pragmatic most nearly means",
     ["concerned with practical results rather than principle", "unwilling to compromise on any "
      "point", "guided by legal precedent", "motivated by personal ambition"],
     0,
     "Pragmatic means dealing with things practically, judging by results. Trading a symbolic "
     "demand for a substantive clause is the textbook example.",
     "A pragmatist asks what works; a dogmatist asks what is correct.",
     "Choosing 'unwilling to compromise', which is the exact opposite: the sentence describes "
     "someone who compromised precisely because it worked.",
     "Vocabulary in Context"),
    ("fl4-va-17", "Idiom: 'to bite the bullet'",
     "In the sentence 'The board had delayed the factory closure for two years, but in the end it "
     "bit the bullet and announced the decision', the phrase bite the bullet most nearly means",
     ["to endure an unpleasant necessity that has been deferred", "to act rashly without planning",
      "to make a decision in anger", "to avoid a decision indefinitely"],
     0,
     "To bite the bullet is to face something painful that cannot be postponed. The contrast with "
     "'had delayed for two years' is the signal: the idiom marks the end of the delay.",
     "The idiom carries the sense of a cost already unavoidable; the delay is what preceded it.",
     "Reading it as a synonym for acting rashly. The board acted late, not hastily, and the idiom "
     "names the acceptance of a cost rather than the speed of the decision.",
     "Idioms"),
    ("fl4-va-18", "Idiom: 'to pull strings'",
     "In the sentence 'It was not the strongest application that won, he said; someone had pulled "
     "strings on the candidate's behalf', the phrase pull strings most nearly means",
     ["to use private influence to obtain an advantage", "to withdraw from an agreement at the "
      "last moment", "to work unusually hard on someone else's behalf", "to expose a hidden "
      "conflict of interest"],
     0,
     "To pull strings refers to using personal connections to influence an outcome secretly, a "
     "metaphor from puppetry. The contrast with 'the strongest application' supplies the meaning.",
     "Strings implies a puppeteer: someone is moving a decision from behind the scenes.",
     "Choosing 'to work unusually hard', which turns an act of influence into an act of effort. The "
     "idiom is about leverage, not labour.",
     "Idioms"),
    ("fl4-va-19", "Word usage: economic or economical",
     "The reform was justified on ____ grounds, but the cars it encouraged were not ____ to "
     "run: the policy makers were thinking about the national accounts, while the buyers were "
     "thinking about their monthly outgoings.",
     ["economic; economical", "economical; economic", "economic; economic",
      "economical; economical"],
     0,
     "Economic relates to the economy; economical means thrifty or cheap to operate. The first "
     "blank concerns grounds of economic policy, the second concerns the cost of running a car.",
     "If you can replace the word with 'cheap to run', you want economical; if it means 'of the "
     "economy', you want economic.",
     "Filling both blanks with the same word. The two adjectives look interchangeable and are not: "
     "one describes a subject matter, the other a saving.",
     "Word Usage"),
]

# ---- error correction ---------------------------------------------------
GRAMMAR = [
    ("fl4-va-20",
     "Each of the following sentences is divided into four parts (1) to (4). Identify the part "
     "containing an error, or choose (5) if there is no error.\n\n"
     "(1) Neither the manager nor the employees / (2) was informed about the change / "
     "(3) in the schedule, / (4) which had been announced only that morning.",
     ["(1)", "(2)", "(3)", "5. No error"], 1,
     "With 'neither ... nor', the verb agrees with the subject nearer to it. The nearer subject is "
     "'the employees', which is plural, so the verb must be 'were', not 'was'. Part (2) is the "
     "error.",
     "Check the conjunction first: correlative pairs decide agreement by the second element.",
     "Choosing '5. No error', because 'was' sounds acceptable next to the singular 'the manager'. "
     "With nor, the nearer noun governs, and that noun is plural."),
    ("fl4-va-21",
     "(1) One of the reasons / (2) the proposal was rejected / (3) were that it had never been "
     "costed properly / (4) before being put to the board.",
     ["(1)", "(2)", "(3)", "5. No error"], 2,
     "The subject is 'one', which is singular, so the verb must be 'was'. 'One of the reasons ... "
     "were' is the standard proximity trap.",
     "Strip the prepositional phrase: 'one ... were that' reads wrong at once.",
     "Being distracted by 'reasons' immediately before the verb. The head of the subject is 'one'."),
    ("fl4-va-22",
     "(1) Hardly had the session begun / (2) when the network failed, / (3) leaving the panel and "
     "the audience / (4) with no way of continuing or rescheduling.",
     ["(1)", "(2)", "(3)", "5. No error"], 3,
     "'Hardly ... when' is the correct pairing, the tense inversion after the negative opener is "
     "correct, and 'leaving ... with no way' is idiomatic. There is no error.",
     "When a sentence with a negative opener looks suspicious but each construction is licensed, "
     "the answer is (5).",
     "Correcting 'when' to 'than' by analogy with 'no sooner ... than'. Both pairings exist; "
     "'hardly' takes 'when', 'no sooner' takes 'than'."),
    ("fl4-va-23",
     "(1) The committee, after deliberating for six hours, / (2) finally agreed on a set of "
     "recommendations / (3) that was both expensive to implement / (4) and unlikely to be accepted "
     "by the ministry.",
     ["(1)", "(2)", "(3)", "5. No error"], 3,
     "The relative clause 'that was both expensive ... and unlikely' correctly modifies 'a set', "
     "which is singular, and the parallel structure after 'both' is intact. There is no error.",
     "Check agreement and parallelism separately; here both hold.",
     "Reading 'expensive ... and unlikely' as a parallelism failure. Both are adjectives, so the "
     "pairing is sound."),
    ("fl4-va-24",
     "(1) The report suggests that the number of households / (2) without access to clean water / "
     "(3) have fallen sharply / (4) over the last decade.",
     ["(1)", "(2)", "(3)", "5. No error"], 2,
     "The subject of 'have fallen' is 'the number', which is singular, so the verb must be 'has "
     "fallen'. 'A number of' takes a plural verb, but 'the number of' does not.",
     "Distinguish 'the number of' (singular) from 'a number of' (plural); it is the single most "
     "tested agreement distinction in this format.",
     "Being pulled by 'households', the nearest plural. The head noun is 'number'."),
]

# ---- paragraph completion -----------------------------------------------
COMPLETION = [
    ("fl4-va-25",
     "Most organisations collect far more data than they can use. The cost of storage has fallen "
     "so far that keeping everything seems obviously rational, and the decision to discard is "
     "deferred indefinitely. But a collection that nobody has curated is not an asset; it is a "
     "liability with a low carrying cost. ____",
     ["The expense is small enough today that the question of what to keep never gets asked at "
      "all.",
      "Data storage will therefore become more expensive in the coming decade.",
      "Organisations that discard data routinely outperform those that do not.",
      "Curating a collection is a task that only specialists can perform."],
     0,
     "The passage's claim is that deferral is the mechanism: low cost means the discard decision is "
     "never made. The blank should complete that mechanism, not introduce a new claim.",
     "Look at the sentence just before the blank: it supplies the idea the blank must complete.",
     "Choosing the third option, which introduces a comparison to performance that the passage "
     "never makes. A plausible-sounding claim is not the same as the passage's next step.",
     "Paragraph Completion"),
    ("fl4-va-26",
     "The case for open review is usually made in terms of fairness: an author deserves to know "
     "who judged the work and why. That argument is sound but it is not the strongest one. ____ "
     "A reviewer whose name will be published writes differently, and the difference is not "
     "primarily politeness; it is specificity.",
     ["The stronger argument is about the quality of the criticism itself.",
      "Fairness is in any case a matter of opinion rather than principle.",
      "Most reviewers already sign their reports voluntarily.",
      "Anonymous review has a long history in every academic field."],
     0,
     "The passage promises a stronger argument than fairness and then describes a change in how "
     "reviewers write. The blank must announce that shift of ground to quality.",
     "The sentence after the blank describes writing and specificity, so the blank must be about "
     "the quality of criticism.",
     "Choosing the second option, which attacks fairness. The passage says fairness is sound, so it "
     "cannot be dismissed in the same breath.",
     "Paragraph Completion"),
    ("fl4-va-27",
     "Cities plant trees for shade and then discover, decades later, that they have built a "
     "maintenance obligation they cannot fund. The tree that was a gift at planting becomes an "
     "annual cost at maturity, and the budget cycle that paid for it is long gone. ____ The "
     "cheapest moment to decide whether a city can afford a tree is before it is in the ground.",
     ["This is why the most expensive trees in a city are often the oldest ones.",
      "Tree cover has been shown to reduce summer temperatures measurably.",
      "Municipal budgets are usually set on a three-year cycle.",
      "Residents rarely notice the maintenance work being done."],
     0,
     "The passage's arc is cost deferred from the planting decision to an unfunded future. The "
     "blank should name that deferral before the final sentence draws the lesson.",
     "The final sentence is a conclusion about timing, so the blank should be the diagnosis it "
     "concludes from.",
     "Choosing the second option because it is true of trees in general. Relevance is not the test; "
     "continuity of the argument is.",
     "Paragraph Completion"),
    ("fl4-va-28",
     "Every map is an argument disguised as a description. The choice of what to include is a "
     "claim about what matters, and the choice of projection is a claim about which distortions are "
     "acceptable. ____ A map that presents itself as neutral is therefore making the loudest claim "
     "of all.",
     ["Neither claim is usually stated anywhere on the map itself.",
      "Modern digital maps are more accurate than paper ones.",
      "Cartographers receive little training in rhetoric.",
      "Most users of maps never consult the legend."],
     0,
     "The passage says two claims are made, then concludes that apparent neutrality is itself a "
     "claim. The blank must note that the claims go unstated, which is what makes the pretence "
     "possible.",
     "The word 'therefore' after the blank tells you the blank is the premise, not a conclusion.",
     "Choosing the last option, which is about users rather than about the map's silence. The "
     "subject of the paragraph is the map, not its audience.",
     "Paragraph Completion"),
]

# ---- multi-blank --------------------------------------------------------
MULTIBLANK = [
    ("fl4-va-29",
     "The senator's speech was praised as ____, but its substance was ____: every sentence was "
     "graceful and none of them committed her to anything.",
     [("eloquent", "evanescent"), ("blunt", "durable"), ("tedious", "substantial"),
      ("cautious", "reckless")], 0,
     "The colon explains both blanks: graceful sentences with no commitment. Eloquent covers the "
     "grace, evanescent covers the vanishing substance. The two words must pull in opposite "
     "directions.",
     "The colon is a definition marker: everything after it describes the two words before it.",
     "Choosing blunt and durable, which are internally consistent but contradict 'graceful' and "
     "'committed to nothing'.",
     "Vocabulary in Context"),
    ("fl4-va-30",
     "Far from being ____, the new evidence was so ____ that the original theory had to be "
     "abandoned within a year.",
     [("marginal", "damaging"), ("decisive", "trivial"), ("contested", "ambiguous"),
      ("irrelevant", "negligible")], 0,
     "'Far from being X, it was so Y that the theory collapsed.' The frame demands X weak and Y "
     "strong: marginal evidence that turned out to be damaging.",
     "The 'far from X, so Y' frame forces the two words to oppose each other in force.",
     "Choosing contested and ambiguous, which are both weak and leave nothing to force the "
     "abandonment.",
     "Vocabulary in Context"),
    ("fl4-va-31",
     "Her memoir is ____ rather than ____: it records what happened without ever attempting to "
     "explain why it mattered, and the reader is left to supply the ____ judgements the book "
     "itself refuses to make.",
     [("descriptive", "interpretive", "evaluative"), ("candid", "evasive", "moral"),
      ("lyrical", "prosaic", "historical"), ("faithful", "inventive", "aesthetic")], 0,
     "'Rather than' sets the first two words in opposition, and the colon explains the contrast: "
     "it records what happened and does not explain why it mattered. So descriptive, not "
     "interpretive, and the judgements it refuses to make are the evaluative ones.\n"
     "The book is neither evasive nor prosaic: it tells everything and explains nothing.",
     "Split the pair: the first word is what the first clause says the book does, the second is "
     "what the clause says it declines to do.",
     "Choosing candid and evasive, which asks the book to be candid and evasive at once rather "
     "than candid and unexplanatory.",
     "Vocabulary in Context"),
    ("fl4-va-32",
     "The committee's report was ____ in tone and ____ in substance, a combination that satisfied "
     "nobody: it offended the ministry without proposing anything it could act on.",
     [("conciliatory", "vacuous"), ("hostile", "radical"), ("neutral", "detailed"),
      ("apologetic", "decisive")], 0,
     "'Satisfied nobody' plus offending the ministry while proposing nothing actionable: the tone "
     "was soothing and the content empty.",
     "The colon after the two blanks supplies the test: the words must explain both halves of the "
     "complaint.",
     "Choosing neutral and detailed, which describes a good report rather than the one the "
     "sentence complains about.",
     "Vocabulary in Context"),
    ("fl4-va-33",
     "What looks like ____ in a young writer is often only ____: the willingness to imitate is "
     "frequently mistaken for the ____ to originate.",
     [("originality", "mimicry", "confidence"), ("talent", "industry", "desire"),
      ("ambition", "caution", "courage"), ("discipline", "mimicry", "patience")], 0,
     "The colon restates the contrast: imitating is mistaken for originating. So the quality on "
     "show is taken to be originality, it is really mimicry, and what the imitator lacks is the "
     "confidence to originate.\nTalent and industry are not opposites, and caution is not what "
     "imitation is mistaken for.",
     "Read the third blank as the quality the writer would need but does not have; that names "
     "what the imitation is standing in for.",
     "Choosing ambition, caution and courage, where caution is not a virtue that imitation could "
     "plausibly be mistaken for.",
     "Vocabulary in Context"),
    ("fl4-va-34",
     "The policy was ____ in design but ____ in execution, and the gap between the two is where "
     "most of its failures are to be found.",
     [("elegant", "clumsy"), ("flawed", "faithful"), ("modest", "ambitious"),
      ("simple", "efficient")], 0,
     "A gap between design and execution that produces failures means the plan was good and the "
     "delivery was poor: elegant and clumsy.",
     "The final clause tells you which word must be positive and which negative.",
     "Choosing simple and efficient, which describes a success and leaves no gap for the failures.",
     "Vocabulary in Context"),
]

# ---- conversation analysis ----------------------------------------------
CONV = (
    "The following exchange is from a school committee meeting about whether to keep the annual "
    "science fair.\n\n"
    "RAMESH: We should cancel it. Last year we spent four lakh rupees and the projects were, "
    "frankly, poor. Half of them were bought from a shop rather than built.\n"
    "SUNITA: I agree about the bought projects, and I would go further. The problem is not the fair "
    "but the rule that lets students submit anything at all. Fix the rule and the spending becomes "
    "defensible.\n"
    "RAMESH: A rule will not stop a parent with money and a spare afternoon. If the incentive to "
    "buy a good project is still there, the rule will only be honoured by the honest.\n"
    "SUNITA: Then we change the incentive. Judge the project on the student's notebook and the "
    "questions they can answer, not on the object they bring.\n"
    "RAMESH: That is a fair point, and it does not cost anything. But it still leaves the four lakh "
    "rupees of stalls and prizes, which is money the library has been asking for since 2019."
)

CONVQ = [
    ("fl4-va-35",
     "In the exchange, what does Ramesh concede to Sunita?",
     ["That changing what is judged could reduce the incentive to buy a project.",
      "That the science fair should be cancelled outright.",
      "That the fair is a good use of four lakh rupees.",
      "That parents are the only cause of the problem."], 0,
     "'That is a fair point' concedes Sunita's proposal about judging the notebook rather than the "
     "object. It is a concession about the rule's design, not about cancelling the fair.",
     "Locate the words of agreement: 'that is a fair point' is the only concession, and it points "
     "back to the previous speaker's proposal.",
     "Reading the concession as agreement with the whole argument. Ramesh concedes one point and "
     "immediately returns to the cost.",
     "Conversation Analysis"),
    ("fl4-va-36",
     "Sunita's claim that the problem is 'not the fair but the rule' implies that she believes",
     ["the fair would be worth its cost if the submission rule were changed.",
      "the fair should be cancelled and the rule changed instead.",
      "the four lakh rupees are irrelevant to the decision.",
      "students should not have to submit projects at all."], 0,
     "If the rule is the problem and not the fair, then fixing the rule makes the spending "
     "defensible, which is exactly what she says in her second sentence.",
     "Take the structure 'not A but B' seriously: it relocates the fault, which means A can stand "
     "once B is fixed.",
     "Assuming that opposing the diagnosis means opposing the fair. She explicitly defends the fair "
     "by attacking the rule instead.",
     "Conversation Analysis"),
    ("fl4-va-37",
     "Ramesh's response about 'a parent with money and a spare afternoon' is best described as",
     ["a challenge to the effectiveness of Sunita's proposed rule.",
      "an attack on Sunita's honesty.",
      "a restatement of his original demand to cancel the fair.",
      "a concession that rules are usually unnecessary."], 0,
     "He argues the rule would be honoured only by the honest, which is an argument that the "
     "proposed remedy would not work. That is a challenge to effectiveness, not to character.",
     "Classify the move before reading the options: is it an objection about facts, about "
     "character, or about values?",
     "Choosing the second option because the objection is pointed. It questions whether a rule "
     "would work, not whether Sunita is trustworthy.",
     "Conversation Analysis"),
    ("fl4-va-38",
     "Which assumption underlies Sunita's suggestion to judge 'the notebook and the questions they "
     "can answer'?",
     ["That the work done by a student is harder to purchase than the finished object.",
      "That notebooks are a more reliable record than teachers' observations.",
      "That judging by questions is cheaper than judging by objects.",
      "That all parents are willing to help their children with projects."], 0,
     "Her proposal only defeats the bought-project problem if the evidence she names cannot be "
     "bought in the same way; otherwise the incentive survives, as Ramesh says it will.",
     "Ask what must be true for the remedy to work at all.",
     "Choosing the cheaper option because Ramesh later mentions cost. The saving is not part of her "
     "argument at that point.",
     "Conversation Analysis"),
    ("fl4-va-39",
     "Ramesh's final sentence functions in the exchange to",
     ["introduce a consideration that none of the proposed fixes addresses.",
      "repeat his original objection in stronger terms.",
      "concede that Sunita has answered every objection.",
      "withdraw his concern about bought projects."], 0,
     "He accepts the point and then raises the stall-and-prize expenditure as a separate cost that "
     "the judging fix does not touch. It is a new consideration, not a restatement.",
     "Watch what a speaker does after conceding: the next clause usually opens new ground rather "
     "than returning to old.",
     "Choosing the second option because his first and last sentences both mention money. The "
     "earlier objection was about quality, the later one about an alternative use of the same sum.",
     "Conversation Analysis"),
    ("fl4-va-40",
     "It can be inferred that Ramesh and Sunita would agree on which of the following?",
     ["That some students submitted projects they did not build themselves.",
      "That the fair should be cancelled in its current form.",
      "That the library deserves the four lakh rupees more than the fair does.",
      "That judging should be based on what a student can explain."], 0,
     "Sunita says 'I agree about the bought projects', so that fact is common ground. Cancellation, "
     "the library, and the judging method all divide them.",
     "The shared premise is usually stated explicitly early, before the disagreement begins.",
     "Choosing the last option because Sunita proposes it. Ramesh calls it a fair point but does "
     "not adopt it as his position.",
     "Conversation Analysis"),
]

# ---- jumbles ------------------------------------------------------------
# Each entry gives the sentences in their correct order, plus the order in which
# they are actually printed. Printing them in correct order would make every key
# "12345", which is answerable without reading a word, so the display order is
# scrambled and the key is the permutation that restores the paragraph.
JUMBLES = [
    ("fl4-va-41", [
        "It is a mistake to think of boredom as an absence.",
        "In fact the state has a structure, and the structure is what makes it useful.",
        "The mind, deprived of the task in front of it, begins to search for another one.",
        "That search is uncomfortable precisely because it is undirected.",
        "And the ideas it eventually produces are often the ones that no directed task would have "
        "reach for.",
    ], [1, 3, 0, 2, 4],
     "The pair 'that search' and 'the mind ... begins to search' fixes those two sentences in "
     "consecutive order, and 'it is a mistake' can only open the paragraph.",
     "Chase the pronoun: 'that search' has no antecedent until the mind is described as searching.",
     "Putting the consequences before the mechanism. The discomfort follows the search, and the "
     "ideas follow the discomfort.",
     "Para Jumble"),
    ("fl4-va-42", [
        "The first railway timetables were a response to a problem of physics rather than of "
        "management.",
        "Towns a hundred miles apart kept their own local noon, and a train could not.",
        "Standard time was therefore imposed on Britain by the companies before any government "
        "thought to require it.",
        "Resistance came chiefly from places that felt their own sky was being taken from them.",
        "Within a generation, the objection had become a curiosity.",
    ], [2, 0, 4, 1, 3],
     "'Therefore' in the standard-time sentence needs the problem stated first, and the resistance "
     "needs a policy to resist, so that sentence comes third and the objection fourth.",
     "The logical spine is problem, cause, solution, opposition, and then the disappearance of the "
     "opposition.",
     "Placing the resistance before the change it resisted. 'Resistance came' has nothing to attach "
     "to until standard time is on the page.",
     "Para Jumble"),
    ("fl4-va-43", [
        "A library's value is usually measured by what it holds.",
        "This measure is easy to take and tells you almost nothing.",
        "What a library actually does is lend, and lending leaves no trace in an inventory.",
        "Two buildings with identical catalogues can therefore serve their towns very "
        "differently.",
        "The interesting statistic has always been the one nobody records.",
    ], [3, 1, 0, 4, 2],
     "'This measure' points back to the measured-by-holdings sentence, so that pair is fixed. The "
     "general lesson about the unrecorded statistic closes the paragraph.",
     "Two pronouns do the work: 'this measure' and 'therefore'. Both need a specific antecedent "
     "immediately before them.",
     "Opening with the general lesson. It reads like a conclusion, and everything before it is the "
     "argument that earns it.",
     "Para Jumble"),
    ("fl4-va-44", [
        "Not every long silence in a conversation is an accident.",
        "Some are negotiated, though never explicitly.",
        "One speaker stops, and the other chooses not to fill the gap.",
        "That choice is itself a signal, and both parties read it as one.",
        "What is being communicated in that moment is that nothing needs to be said.",
    ], [4, 2, 1, 3, 0],
     "'Some are negotiated' requires the category of silences introduced by the opening claim, and "
     "'that choice' requires the sentence in which the second speaker chooses.",
     "The paragraph narrows from a general claim to a mechanism to a meaning; find the widest "
     "statement first.",
     "Ending on the mechanism rather than the meaning. The last sentence names what the signal "
     "conveys, which is the paragraph's pay-off.",
     "Para Jumble"),
    ("fl4-va-45", [
        "The invention of the shipping container is usually told as a story about cranes.",
        "It is better told as a story about paperwork.",
        "A standard steel box is only useful if a customs officer somewhere agrees to treat it as "
        "a single sealed unit.",
        "That agreement, not the steel, was the innovation.",
        "The ports that adopted it early were the ones whose officials were willing to sign.",
    ], [1, 4, 0, 3, 2],
     "The correction ('better told') must follow the popular account, and 'that agreement' needs "
     "the customs officer's consent before it. The evidence about ports closes the paragraph.",
     "Two anchors: the pivot 'it is better told' and the demonstrative 'that agreement'. Both point "
     "backwards to a specific sentence.",
     "Separating the evidence from the claim it supports. The ports sentence must come after the "
     "agreement is named as the innovation.",
     "Para Jumble"),
]

ITEMS = []


def _mcq(qid, block, prompt, options, answer, explanation, shortcut, trap, topic,
         passage=None, qtype="mcq"):
    item = dict(
        id=qid, section="varc", qtype=qtype, topic=topic, difficulty="Hard" if block in (
            "Reading Comprehension", "Paragraph Completion") else "Medium",
        prompt=prompt, options=list(options), answer=answer,
        explanation=explanation + "\nAnswer: "
        + str(options[answer]).rstrip().rstrip(".") + ".",
        # The option text usually ends in its own full stop; appending another
        # produced 22 "Answer: ... thing.." lines across the verbal section.
        shortcut=shortcut, trap=trap,
    )
    if passage:
        item["passage"] = passage
    return item


# Reading comprehension: two passages of six.
RC = [
    ("fl4-va-01", P1, "Reading Comprehension",
     "Which of the following best states the central argument of the passage?",
     ["Products that last are penalised by markets because durability produces no visible event, "
      "and remedies that only improve information do not fix that.",
      "Consumers are irrational and prefer cheap goods even when the total cost is higher.",
      "Manufacturers deliberately build short-lived products in order to sell replacements.",
      "Regulation of minimum lifespans is the only workable solution to the problem."], 0,
     "The passage builds from the invisibility of durability to a critique of disclosure rules and "
     "ends by preferring structural remedies. That is the whole arc, and only the first option "
     "carries both halves.",
     "A central-argument question wants the whole passage, so prefer the option with the passage's "
     "structure in it, not one of its steps.",
     "Choosing the third option because it sounds like the passage's complaint. The passage blames "
     "an incentive structure, not a conspiracy, and it never accuses manufacturers of intent."),
    ("fl4-va-02", P1, "Reading Comprehension",
     "The author says 'nobody notices the kettle that did not break' in order to",
     ["explain why the bias survives without anyone intending it.",
      "show that consumers are careless about their possessions.",
      "argue that cheap kettles are better value than expensive ones.",
      "introduce the economic term for the arithmetic of replacement."], 0,
     "The sentence is offered as the reason the arithmetic 'stays invisible' — the mechanism by "
     "which an unnoticed absence produces a systematic bias.",
     "Ask what the sentence is doing at that point in the paragraph: it answers the question just "
     "raised about invisibility.",
     "Choosing the fourth option because the previous sentence mentions a name for the arithmetic. "
     "The kettle sentence explains the invisibility, not the terminology."),
    ("fl4-va-03", P1, "Reading Comprehension",
     "Which of the following, if true, would most weaken the author's claim about why disclosure "
     "rules are insufficient?",
     ["Consumers in shops routinely consult a repairability score and pay more for the higher "
      "one, even when the price difference is immediate and the benefit is years away.",
      "Some governments have imposed minimum lifespan requirements on household appliances.",
      "Repair shops in most cities are small businesses with limited capital.",
      "Second-hand markets for appliances have grown steadily over the past decade."], 0,
     "The claim is that information does not help because the shopper is not thinking on a ten-year "
     "horizon. Evidence that shoppers do act on long-horizon information attacks precisely that.",
     "Locate the specific claim being attacked, then find the option that contradicts it rather "
     "than merely being about the same topic.",
     "Choosing the second option because it is about regulation. The passage already grants that "
     "regulation may have merit, so it does not weaken the disclosure argument."),
    ("fl4-va-04", P1, "Reading Comprehension",
     "The passage suggests that repair shops, second-hand markets and lending libraries are alike "
     "in that they",
     ["place the long-term consequence of a purchase inside the moment of choosing.",
      "reduce the total cost of ownership for poor households.",
      "operate outside the formal economy and are therefore unregulated.",
      "depend on consumers already understanding the durability argument."], 0,
     "The final sentence names the common function: they 'put the long horizon inside the "
     "transaction'. Everything else in that sentence is elaboration of that point.",
     "When three examples are listed together, the passage usually states the shared feature "
     "immediately afterwards.",
     "Choosing the second option because it is plausible economics. The passage is making a claim "
     "about where the horizon sits, not about who benefits."),
    ("fl4-va-05", P1, "Reading Comprehension",
     "The author's attitude towards mandatory minimum lifespans and repairability disclosure is best "
     "described as",
     ["acknowledging their value while judging them unequal to the problem.",
      "dismissive of both as regulatory overreach.",
      "enthusiastic about disclosure and sceptical of minimum lifespans.",
      "neutral, presenting both without evaluation."], 0,
     "'Both have merit, and both miss something' is the whole attitude: credit plus a limit.",
     "Attitude questions turn on concession words. 'Both have merit' prevents a dismissive reading.",
     "Choosing the second option by reading 'both miss something' as rejection. The sentence "
     "concedes merit first, and the order matters."),
    ("fl4-va-06", P1, "Reading Comprehension",
     "All of the following are consistent with the passage EXCEPT:",
     ["A firm that builds unusually durable goods is likely to increase its market share over "
      "time.",
      "A warranty claim provides information that an unbroken product never provides.",
      "The cost of replacement is more visible than the benefit of durability.",
      "Consumers compare a durable product with products that fail more often."], 0,
     "The passage argues the durable manufacturer sells fewer units while bearing higher costs and "
     "that the market rewards the rival. Gaining market share contradicts its claim.",
     "For an EXCEPT question, test each option for agreement with the passage; three will agree.",
     "Choosing the fourth option because it sounds critical of consumers. The passage says exactly "
     "this: products are priced by comparison with those that fail."),
    ("fl4-va-07", P2, "Reading Comprehension",
     "The passage is chiefly arguing that",
     ["probability statements describe classes while their users must act once, and the mismatch is "
      "what produces misunderstanding.",
      "weather forecasters should stop issuing probabilities because the public cannot understand "
      "them.",
      "people are generally incapable of reasoning about uncertainty.",
      "forecasts are frequently inaccurate and should be stated in ranges rather than percentages."],
     0,
     "The passage repeatedly frames the problem as a mismatch of grammars between the class and the "
     "single case, and explicitly declines to blame public understanding.",
     "The correct main point usually appears in the passage as an explicit refusal of a simpler "
     "reading — here, 'not a failure of public understanding so much as a mismatch of grammars'.",
     "Choosing the third option because the passage describes errors. It goes out of its way to say "
     "the listener's reasoning is not the defect."),
    ("fl4-va-08", P2, "Reading Comprehension",
     "The example of the person who takes an umbrella and stays dry serves to",
     ["show that a correct forecast can feel wrong to the person who acts on it.",
      "prove that forecasts are less reliable than the public believes.",
      "illustrate the difficulty of predicting rain in a single afternoon.",
      "suggest that umbrellas are a rational response to a 30 per cent chance."], 0,
     "The example shows the forecast being exactly right while the user's experience suggests "
     "otherwise, which is the passage's point about invisible substitution.",
     "Ask what the example demonstrates that the preceding sentence asserted.",
     "Choosing the third option because the example is about rain. The difficulty of prediction is "
     "not at issue: the forecast was accurate."),
    ("fl4-va-09", P2, "Reading Comprehension",
     "Which statement would the author be most likely to endorse?",
     ["A probability is more useful when its audience is told what population it summarises.",
      "Probabilities should be replaced by categorical predictions wherever decisions must be made.",
      "Experts should present uncertainty in ranges rather than as point probabilities.",
      "Public misunderstanding of statistics is primarily a problem of numeracy."], 0,
     "The final paragraph asks for the number to be accompanied by a statement of what it is a "
     "number about. The endorsement option restates that.",
     "For endorsement questions, find the passage's own recommendation, usually in the last "
     "paragraph.",
     "Choosing the fourth option because it sounds reasonable. The passage explicitly denies that "
     "numeracy is the problem."),
    ("fl4-va-10", P2, "Reading Comprehension",
     "The phrase 'the number is doing less work than its precision suggests' most nearly means that",
     ["the apparent exactness of a probability overstates how much it can tell a single decision-"
      "maker.",
      "forecasters calculate probabilities to more decimal places than they need.",
      "probabilities are usually wrong and should be treated with suspicion.",
      "quantitative statements are less persuasive than qualitative ones."], 0,
     "The passage's point is about the compression of a population into a number that cannot speak "
     "to one case; precision overstates the work done at the level of the single case.",
     "Interpret the phrase in the sentence's own terms: precision against work done, not accuracy "
     "against error.",
     "Choosing the third option, which reads the sentence as a claim about accuracy. The passage "
     "insists the forecast 'was exactly right'."),
    ("fl4-va-11", P2, "Reading Comprehension",
     "The doctor and the bank examples are used to show that",
     ["the class-versus-single-case structure is not peculiar to weather forecasting.",
      "medical and financial decisions are more consequential than weather decisions.",
      "experts in different fields give inconsistent advice.",
      "patients and borrowers are worse at statistics than commuters are."], 0,
     "The paragraph opens by saying 'the same structure appears wherever experts communicate "
     "uncertainty', so the examples demonstrate generality.",
     "When two examples follow a generalisation, the function is almost always to establish that "
     "the point travels.",
     "Choosing the second option because the examples are weightier. Consequence is not the claim; "
     "generality is."),
    ("fl4-va-12", P2, "Reading Comprehension",
     "Which of the following is the author's principal criticism of quantified uncertainty?",
     ["It hides, at the moment of delivery, the population that it summarises.",
      "It is mathematically unsound when applied to single events.",
      "It encourages experts to overstate their confidence.",
      "It is understood by too few people to be a useful public tool."], 0,
     "The criticism is that the compression is invisible precisely where it matters most, and the "
     "remedy proposed is to say what the number is about when it is delivered.",
     "The principal criticism is usually the one the recommended remedy answers.",
     "Choosing the second option because applying a population figure to one case feels invalid. "
     "The author says the statement is true, not unsound."),
]


def _build():
    items = []
    for (qid, pas, topic, prompt, options, answer, expl, short, trap) in RC:
        items.append(_mcq(qid, topic, prompt, options, answer, expl, short, trap, topic,
                          passage=pas))

    for (qid, word, prompt, options, answer, expl, short, trap, topic) in VOCAB:
        items.append(_mcq(qid, topic, prompt, options, answer, expl, short, trap, topic))

    for (qid, prompt, options, answer, expl, short, trap) in GRAMMAR:
        items.append(_mcq(qid, "Error Correction", prompt, options, answer, expl, short, trap,
                          "Error Correction"))

    for (qid, prompt, options, answer, expl, short, trap, topic) in COMPLETION:
        items.append(_mcq(qid, topic, prompt, options, answer, expl, short, trap, topic))

    for (qid, prompt, pairs, answer, expl, short, trap, topic) in MULTIBLANK:
        # Two blanks print as a pair; the three-blank items of the 2026 kind
        # print as a triple, joined the same way.
        opts = [" ... ".join(pair) for pair in pairs]
        items.append(_mcq(qid, topic, prompt, opts, answer, expl, short, trap, topic))

    for (qid, prompt, options, answer, expl, short, trap, topic) in CONVQ:
        items.append(_mcq(qid, topic, prompt, options, answer, expl, short, trap, topic,
                          passage=CONV))

    for (qid, sents, display, expl, short, trap, topic) in JUMBLES:
        # position[i] is the label printed on sentence i, and display[k] is the
        # sentence printed at position k. The key is read off the correct order.
        position = {correct_index: printed + 1
                    for printed, correct_index in enumerate(display)}
        key = "".join(str(position[i]) for i in range(len(sents)))
        numbered = "\n".join(
            f"{printed + 1}. {sents[correct_index]}"
            for printed, correct_index in enumerate(display)
        )
        # The Indore paper prints the sentences and takes a TYPED order, with no
        # options at all, from 2021 onwards. A four-option jumble is a habit from
        # other exams and would make these items easier than the real ones, so the
        # key is the typed digit string and qtype is 'pj'.
        word = ["", "one", "two", "three", "four", "five", "six"][len(sents)]
        prompt = (
            "The sentences below form a paragraph when arranged in the correct order. Type the "
            f"resulting {word}-digit order, for example "
            + "".join(str(i + 1) for i in range(len(sents))) + ".\n\n" + numbered
        )
        items.append(dict(
            id=qid, section="varc", qtype="pj", topic="Para Jumbles", difficulty="Medium",
            prompt=prompt, answerText=key,
            explanation=(
                "Reading the sentences in the correct order, the digits are " + key + ".\n"
                + expl + "\nAnswer: " + key + "."
            ),
            shortcut=short, trap=trap,
        ))

    return items


ITEMS = _build()
