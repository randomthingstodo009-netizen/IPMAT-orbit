"""Paragraph completion: sets 17 to 20, twenty-five each.

The shape is IPMAT Indore's: a paragraph of about 79 words with one blank where a
whole sentence belongs, and four full-sentence options. The blank is placed at the
start (a topic sentence), in the middle (a link in an argument) or at the end (the
conclusion), which is how the 27 paragraph items in the eight papers are built.

The way the exam makes the item hard is worth copying exactly: the distractors are
usually TRUE statements about the same subject that make a different move. They are
not wrong about the world. They are wrong about where the paragraph is going, which
is why the explanation has to say what job the missing sentence does.
"""

import model  # noqa: E402  (tools/fill_blanks is on the path when this is imported)

SHAPE = {'blanks': 1, 'mode': 'paragraph'}

EXPL = ("Signal: {signal}.\n"
        "Why the key fits: {why}\n"
        "Why the others fail: {others}")

ITEMS = []


def add(qid, prompt, options, answer, signal, why, others):
    ITEMS.append({
        'id': qid,
        'topic': 'Verbal Ability — Paragraph Completion',
        'qtype': 'mcq',
        'difficulty': 'IPMAT Indore · exam standard',
        'prompt': prompt,
        'options': options,
        'answer': answer,
        'explanation': EXPL.format(signal=signal, why=why, others=others),
        'evidence': signal,
        'passage': '',
    })


# --- Set 17: the blank opens the paragraph ----------------------------------
add("fb17-01",
    "____ Infrastructure, in the form of paved surfaces, disrupts water absorption and "
    "lowers water retention. This leads to disastrous levels of flooding which diminishes "
    "the biodiversity of the region, washes away topsoil and, in the months that follow, "
    "leaves the ground too dry to farm. The damage is not caused by the rain, which has "
    "not changed, but by what the rain now meets.",
    ["Climate change is not the only cause of flooding.",
     "Rainfall has grown heavier in every part of the country.",
     "The loss of trees is the single cause of urban flooding.",
     "Farmers should be compensated for the soil they lose."], 0,
    "the paragraph's closing sentence rejects one explanation and names another, so the opening must set both up",
    "The paragraph argues that surfaces, not rainfall, now determine floods, and its last sentence says so outright. An opening that names climate as a cause people reach for too quickly, and implies another, is the one the rest of the paragraph spends its four sentences establishing.",
    "The second option contradicts the closing sentence, which says the rain has not changed. The third replaces paving with trees as the cause, and the paragraph never mentions trees. The fourth is a proposal about compensation, and the paragraph is an account of a mechanism, not a policy.")

add("fb17-02",
    "____ Few look forward to old age and all that it brings in its wake: deteriorating "
    "health, restricted mobility and an increasing dependence on others. Yet the years "
    "after sixty are not simply a decline to be endured. They can be the years in which "
    "obligations fall away and the time to think becomes, for the first time, one's own.",
    ["The old are a burden on their children.",
     "Old age is feared more than it is understood.",
     "Medical science has lengthened life well beyond ninety.",
     "Retirement is a recent invention of industrial society."], 1,
    "'Yet' at the start of the third sentence concedes the fear described in the second and then answers it",
    "The second sentence supplies the list of fears, and the third turns on 'yet' to say the list is not the whole account. An opening that names the fear as disproportionate to the understanding of it sets up that turn exactly.",
    "The first option states the burden as a fact, which the paragraph then goes on to resist, and it says nothing about fear. The third and fourth are true statements about ageing that the paragraph never uses: neither the length of life nor the history of retirement bears on whether the last decades are all decline.")

add("fb17-03",
    "____ The word entered English as a term for a household servant and only later came to "
    "describe a particular kind of writing. By the eighteenth century it had acquired its "
    "modern sense of someone who compiles another's material. The shift is worth noticing "
    "because it preserves an insult: even now, the compiler is imagined as someone who does "
    "the labour while another takes the credit.",
    ["Etymology is a reliable guide to a word's meaning.",
     "The word 'editor' has a history that is easy to misread.",
     "Language changes faster in cities than in the countryside.",
     "Most insults in English are borrowed from French."], 1,
    "the paragraph traces one word's history and ends by saying what that history preserves",
    "Every sentence after the blank is about a single word's movement from servant to compiler, and the last sentence explains why the movement matters. An opening that flags a history worth reading closely, and a risk of misreading it, is what the rest supplies.",
    "The first option makes a general claim about etymology that the paragraph's own example would complicate, since the modern sense is a narrowing rather than an illustration. The third is about regional variation and the fourth about French borrowings, neither of which the paragraph touches.")

add("fb17-04",
    "____ A city that widens its roads to relieve congestion finds, within a few years, that "
    "the congestion has returned. The reason is that the new capacity makes driving cheaper, "
    "and cheaper driving attracts trips that were not made before. The road has not failed "
    "to do its job; it has done its job so well that the job has grown.",
    ["Traffic engineering is a solved problem in most rich countries.",
     "Public transport is always cheaper than road building.",
     "Adding road capacity can make traffic worse rather than better.",
     "Drivers should be charged for the distance they travel."], 2,
    "the paragraph explains a return of congestion, and its last sentence calls the road a success that defeated itself",
    "The paragraph is an account of induced demand: the capacity works, and working attracts more traffic. An opening that states the counter-intuitive result in one sentence is what the three sentences after it then explain.",
    "The first option says the opposite of the paragraph's point. The second is a comparison the paragraph never makes, and 'always' would need evidence the paragraph does not offer. The fourth is a remedy, and the paragraph is a diagnosis, so a proposal would arrive before the problem has been described.")

add("fb17-05",
    "____ When the factory closed, four hundred people lost their jobs and the town was "
    "expected to empty. Instead, the wages that had gone into the factory began to go into "
    "small workshops, and within ten years the town had more employers than it had ever had. "
    "What the town lost was not work but the single employer it had depended on.",
    ["Deindustrialisation destroyed the economies of small towns.",
     "The decline of manufacturing is often described in terms of jobs alone.",
     "Small workshops pay better than factories do.",
     "Government grants saved the town after the closure."], 1,
    "the paragraph sets an expectation against what happened, and the closing sentence corrects the measure",
    "The paragraph's whole movement is from an expected collapse to an unexpected diversification, and its last sentence says the loss was of one employer, not of work. An opening that names the usual way of counting the loss, in jobs, is exactly the assumption the example overturns.",
    "The first option asserts the destruction the paragraph is contradicting. The third is a claim about pay that the paragraph does not make, and the fourth introduces a cause, government grants, that the account replaces with the wages themselves.")

add("fb17-06",
    "____ A map is not a smaller copy of a place. It is a set of decisions about what to "
    "include, made by someone with a purpose. Two maps of the same city can differ in every "
    "line and both be correct, because each answers a different question. What looks like "
    "error in a map is often only a disagreement about the question.",
    ["Maps have become more accurate since satellites.",
     "Reading a map well means asking what it was drawn for.",
     "Paper maps are more reliable than digital ones.",
     "Cartography is a branch of mathematics."], 1,
    "the paragraph denies that a map is a copy and ends by relocating disagreement to the question a map answers",
    "The three sentences after the blank explain that a map is a set of purposive choices, and the last one says apparent error is really a disagreement about purpose. An opening that turns the reader's attention to purpose is what the rest of the paragraph requires.",
    "The first option is about technical accuracy, which the paragraph sets aside. The third is a comparison between media that the paragraph never considers, and the fourth names a discipline of which the paragraph's account is only one small part.")

add("fb17-07",
    "____ Sleep was long thought to be a state in which the brain shut down. Recordings of "
    "brain activity showed otherwise: the sleeping brain runs through a sequence of stages, "
    "some of them as active as waking. What the body gives up in sleep is movement, not "
    "work, and the work it does appears to be the sorting of what was learnt that day.",
    ["Sleep is the body's way of repairing muscle.",
     "Most adults need less sleep than they think.",
     "The brain remains active throughout sleep.",
     "Dreams are the mind's attempt to solve problems."], 2,
    "the paragraph corrects an old belief, and every sentence after the blank supports the correction",
    "The blank opens a paragraph whose second sentence overturns the idea of shutdown and whose last sentence says the body gives up movement but not work. An opening that states the brain's continued activity is precisely the claim the recordings are then said to support.",
    "The first option is about muscle repair, which the paragraph does not discuss. The second is a claim about how much sleep is needed, and the fourth is about dreams, which the paragraph never mentions; the paragraph is about what the brain is doing, not what dreams are for.")

add("fb17-08",
    "____ A language with a hundred speakers is not a small version of a language with a "
    "million. It has fewer speakers but the same grammar, the same capacity for new words and "
    "the same range of things it can say. What it lacks is not complexity but the number of "
    "people who will use it tomorrow. That is a fact about demography, not about the language.",
    ["Endangered languages should be taught in schools.",
     "Linguists disagree about how many languages exist.",
     "A language is not made simpler by having fewer speakers.",
     "Most languages have no written form."], 2,
    "the paragraph separates size of speaker population from the structure of a language",
    "Every sentence after the blank insists that fewer speakers changes nothing about the language itself, and the closing sentence calls the difference demographic. An opening that puts the two things, size and simplicity, apart is what the rest then argues at length.",
    "The first option is a policy proposal the paragraph does not make. The second is about counting languages and the fourth about writing systems, and neither bears on the equation the paragraph is refusing, between few speakers and simple grammar.")

add("fb17-09",
    "____ The first railways were built to carry coal, and passengers were an afterthought "
    "carried in open wagons. Within twenty years the traffic that mattered had reversed: the "
    "companies were laying on carriages, timetables and stations for people, and freight had "
    "become the steady business underneath. The technology did not change. What changed was "
    "who the customer turned out to be.",
    ["Railways transformed the economies of every country they reached.",
     "The railway was invented to move goods, not people.",
     "Steam engines were first used to pump water from mines.",
     "Travel for pleasure was unknown before the railway."], 1,
    "the last sentence names the change as a change of customer, so the opening must establish the original customer",
    "The paragraph's point is that rail began as freight and became passenger traffic. An opening that states the freight origin, and the passenger afterthought, supplies the starting point the reversal is measured against.",
    "The first option is a claim about economic transformation the paragraph never makes. The third is true of steam engines as pumps and is one step further back than the paragraph's subject, and the fourth is about leisure travel, which the paragraph does not distinguish from commuting.")

add("fb17-10",
    "____ An expert's judgement and a novice's guess are not distinguished by confidence. "
    "The expert is often less sure, because she knows how many ways the question can go wrong. "
    "What separates them is the ability to say what would change her mind. The novice has no "
    "such list, and so cannot tell a good reason from a persuasive one.",
    ["Experts are more accurate than novices in every field.",
     "We trust expertise because we cannot check it ourselves.",
     "Confidence is a poor guide to who knows what they are doing.",
     "Professional training should include public speaking."], 2,
    "the paragraph opens with the distinction it means to make and defends it in every sentence",
    "The blank stands where the paragraph's thesis belongs, and the first sentence after it says what does not distinguish expertise. An opening that gives confidence as a false signal, rather than a definition, is what the rest of the paragraph then tests.",
    "The first option is a claim about accuracy that the paragraph replaces with a claim about reasoning. The second is about why we defer to experts and is beside the point being argued, and the fourth is a training recommendation the paragraph never reaches.")

# --- Set 18: the blank sits in the middle of the argument -------------------
add("fb18-01",
    "Cities have always been unhealthy places to be poor, and the poor have always lived "
    "wherever the damage was cheapest. In the nineteenth century it was cholera in the "
    "water; a century later it was lead in the paint and asbestos in the walls. "
    "____ The pattern is not that cities damage everyone, but that they damage whoever is "
    "least able to move away from the damage.",
    ["Industrial cities were far more dangerous than agricultural villages.",
     "In each case the harm was discovered only after decades of exposure.",
     "Today the same role is played by traffic and by air that cannot be breathed.",
     "Public health improved steadily throughout the twentieth century."], 2,
    "the missing sentence must complete a series of three, and the following sentence abstracts the pattern from it",
    "The two sentences before the blank give one nineteenth-century harm and one twentieth-century harm, and the sentence after abstracts a pattern from the series. The blank has to carry the present term of that series, and traffic and air are the contemporary equivalents.",
    "The first option steps outside the series to compare town with country. The second is a claim about when harm was discovered, which sits across the series rather than continuing it, and the fourth is about improvement, which reverses the paragraph's argument that the same thing keeps happening.")

add("fb18-02",
    "The invention of the index is rarely credited with changing how people think, and it is "
    "rarely mentioned beside printing in any history of reading. ____ A book "
    "you can enter at any point, instead of reading from the beginning, is a book that can be "
    "argued with. Readers began to compare passages rather than to follow an author's sequence, "
    "and the practice of citation followed.",
    ["Indexing is a highly skilled and poorly paid occupation.",
     "Yet it did as much as the printing press to make reading selective.",
     "Most readers never use an index at all.",
     "Medieval manuscripts were copied by hand."], 1,
    "'Yet' turns a claim about neglect into a claim about importance, which the following sentences then substantiate",
    "The first sentence says the index is under-credited, so the missing sentence has to make the large claim that the sentence after it then explains in terms of selective reading and citation. 'Yet' is the pivot that carries that reversal.",
    "The first option is about the occupation, not the consequence. The third contradicts the paragraph's premise that readers began to compare passages, and the fourth is background about manuscript production that says nothing about how the index changed reading.")

add("fb18-03",
    "For most of the twentieth century, the cost of sending a message fell and the cost of "
    "moving a person did not. ____ Now that the second cost has also fallen, the pattern is "
    "reversing: people travel to meetings they would once have telephoned about. The direction "
    "of substitution depends entirely on which of the two is cheaper this year.",
    ["Air travel was a luxury enjoyed by very few people.",
     "So communication substituted for travel, and cities grew apart.",
     "Shipping goods by sea has always been cheaper than sending letters.",
     "Video conferencing was predicted to end business travel."], 1,
    "the first sentence sets up a gap between two costs, and 'Now that the second cost has also fallen' requires that gap to have had a consequence",
    "The blank has to say what happened while messages were cheap and travel was not: messages were sent instead of people moving, which is what the third sentence says is now reversing. The direction of substitution is the paragraph's whole subject.",
    "The first option is about who could afford to fly and does not name a substitution. The third compares two different things and breaks the parallel between messages and people, and the fourth is a prediction the paragraph's final sentence answers, so it would arrive twice.")

add("fb18-04",
    "Averages describe a group and are then used to judge an individual, which is a mistake "
    "with a name. ____ A hospital that treats the sickest patients will have worse outcomes than "
    "one that treats the mildest, and a school that takes the hardest cases will look worse than "
    "one that does not. Judging either by its average punishes it for taking the work that "
    "raises the average elsewhere.",
    ["Averages are calculated differently in different countries.",
     "The mistake is called confusing a population with a person.",
     "Statistics are too often used to mislead the public.",
     "Hospitals should publish their individual case records."], 1,
    "the first sentence promises a name, and the examples after the blank illustrate that name",
    "The opening says the mistake with which the paragraph is concerned has a name, so the blank must supply it and the two examples must then illustrate it. The hospital and the school are both cases of judging an institution by an average that depends on whom it serves.",
    "The first option is about how averages are computed, not about how they are misused. The third is a general complaint about statistics that does not pick up the promised name, and the fourth is a transparency proposal the paragraph does not make.")

add("fb18-05",
    "The price of a thing is not a fact about the thing; it is a record of an argument, and "
    "arguments are settled by whoever has the most to lose. ____ "
    "When the argument changes, the price moves, and the movement is not information about "
    "value but about who has gained the power to insist. That is why a price can fall while "
    "nothing about the good itself has improved.",
    ["Prices are set by governments in most planned economies.",
     "Somebody had to want it, somebody had to supply it, and they had to agree.",
     "Inflation erodes the value of savings over time.",
     "Consumers rarely know what a good costs to make."], 1,
    "the second sentence explains the first, and the third draws a conclusion about power from that explanation",
    "If a price records an argument, the blank has to say what the argument is between: a buyer and a seller reaching terms. The third sentence's claim about power then follows, because the terms reflect who can insist.",
    "The first option describes administered prices and would make the paragraph about planning. The third is about inflation, which is a change in the value of money rather than the terms of an exchange, and the fourth is about consumers' knowledge, which the paragraph's account of bargaining does not need.")

add("fb18-06",
    "Nations keep archives of their own decisions, and the archive is never neutral, though "
    "it is almost always presented as a record rather than a choice. ____ What "
    "is filed becomes the past that can be cited; what is not filed becomes a rumour. The "
    "historian who works only from the archive is therefore studying the state's memory of "
    "itself, which is a different object from what happened.",
    ["Archives are usually kept in the capital city.",
     "Somebody decides what is worth keeping, and that decision is made in the present.",
     "Most national archives are now digitised.",
     "Historians disagree about how to date old documents."], 1,
    "the sentence after the blank explains in what sense the archive is not neutral",
    "The paragraph's claim is that filing creates the citable past, so the blank must locate the bias in the act of selection rather than in the documents' accuracy. The sentence that follows then states the consequence for what can be cited at all.",
    "The first is a fact about location and the third about digitisation, neither of which bears on neutrality. The fourth is a technical dispute about dating, which concerns the documents' interpretation rather than which documents exist.")

add("fb18-07",
    "Every measurement carries its instrument with it. ____ A thermometer in a shaft of "
    "sunlight reads the sun as well as the air, and a survey that asks people how they feel "
    "reads the question as well as the feeling. The number is not wrong; it is an answer to a "
    "question slightly different from the one that was asked.",
    ["Instruments are expensive to calibrate and maintain.",
     "What is measured includes whatever the measuring device adds.",
     "Surveys are a less reliable method than interviews.",
     "Temperature has been recorded systematically only since 1850."], 1,
    "the second sentence states the general form of the two examples that follow",
    "The blank carries the paragraph's principle, and the temperature and survey examples are two instances of it. The principle has to say that the device contributes to the reading, which is what the closing sentence calls answering a slightly different question.",
    "The first is about maintenance costs and the fourth about the historical record, neither of which is a principle. The third ranks two survey methods, where the paragraph is arguing that all measurement includes the instrument.")

add("fb18-08",
    "A rumour and a fact travel by the same route and arrive looking similar, and the route "
    "tells you nothing about which is which. ____ The check "
    "that matters is not whether a claim is repeated but whether anyone who could have "
    "contradicted it has tried. Silence from the only people in a position to know is worth "
    "more than agreement from people who are not.",
    ["Social media has made rumours travel faster than ever.",
     "What separates them is not the number of people repeating the claim.",
     "Journalists are trained to verify claims before publishing.",
     "Most rumours turn out to be false."], 1,
    "the third sentence defines the check by contrast with a count, which the blank must have ruled out",
    "The paragraph says repetition is not the test and that the silence of informed people is. The blank must therefore deny what the third sentence is then going to deny, so that the reader arrives at the real test having already put counting aside.",
    "The first is about speed rather than the number of repetitions the paragraph is addressing. The third is about a profession's training, and the fourth is a claim about how rumours usually end, which the paragraph's argument about evidence does not need.")

add("fb18-09",
    "The first cookbooks were written for households that already knew how to cook and needed "
    "only a reminder of proportions. ____ What "
    "changed was not the food but the reader: a book that explains what everyone once knew is a "
    "book written for someone who has moved away from the people who knew it. The recipe is a "
    "document of separation.",
    ["They were expensive and only the rich could own them.",
     "Their instructions assumed a kitchen, a fire and a hand that had watched the work.",
     "Modern cookbooks contain far more detail than old ones.",
     "Cooking has become a hobby rather than a necessity."], 1,
    "the third sentence says what changed was the reader, which the blank must have established",
    "The paragraph's argument is that the recipe records a break with transmission by apprenticeship. The blank has to describe the older book leaning on knowledge it did not supply, so that the following sentence can name what changed and the last can call the recipe a document of separation.",
    "The first is about price, which the paragraph never mentions. The third is a comparison of detail that does not explain a change of reader, and the fourth is about cooking as a hobby, which is a different claim from the loss of a household's shared knowledge.")

add("fb18-10",
    "A constitution is written to bind the future, and it binds by being difficult to change, "
    "which is both its purpose and its weakness. ____ The difficulty is the point, but it is also the danger: a rule that cannot be revised "
    "will eventually be read in whatever way makes it livable, and the reading, not the text, "
    "becomes the constitution.",
    ["Most constitutions are shorter than ordinary statutes.",
     "That difficulty is calibrated, and every generation argues about the calibration.",
     "Judges should have no say in constitutional interpretation.",
     "Countries without written constitutions manage perfectly well."], 1,
    "the third sentence names a difficulty and a danger, so the blank must have introduced difficulty as a deliberate quantity",
    "The paragraph moves from difficulty as design to difficulty as hazard, and its last sentence says the interpretation displaces the text. The blank has to present the difficulty as something adjustable, which is what makes the following sentence's 'the point' and 'the danger' both apply.",
    "The first is about length rather than rigidity. The third is a proposal about judges, and the paragraph is describing a mechanism rather than appointing an authority, and the fourth compares systems the paragraph does not set against each other.")

# --- Set 19: the blank closes the paragraph ---------------------------------
add("fb19-01",
    "For twenty years the department measured its success by how many papers its staff "
    "published, and the number rose every single year without one new idea being tested "
    "anywhere in the department at all. Junior staff learnt that the fastest route to a "
    "published paper was to divide their work into the smallest possible units, and so they "
    "did. ____",
    ["The department therefore became the most productive in the country.",
     "What the measure counted was papers, and what the staffing had produced was fragments.",
     "Peer review is a slow and unreliable process.",
     "Other departments soon copied the same method."], 1,
    "the paragraph's last sentence has to name what the measure actually produced",
    "Every sentence is about a measure that raised its number by changing behaviour, and the account ends with the work divided into smallest units. A closing sentence that plays the count against the product states the paragraph's irony in one line.",
    "The first repeats the measure's own claim without noticing what the paragraph has shown. The third is a remark about peer review that the paragraph never raises, and the fourth extends the practice to other departments, which the account has no evidence for and no need of.")

add("fb19-02",
    "When the city installed lights along the river path, the number of reported incidents "
    "fell sharply within a single month, for the first time in almost a decade of records. The police credited the lights. A later study found that the incidents had not "
    "stopped: people had stopped walking there after dark, so there was no one to report them. "
    "____",
    ["Lighting is therefore the most cost-effective safety measure available.",
     "The fall in reports measured the absence of pedestrians, not the absence of danger.",
     "Cities should install more lights in their parks.",
     "Reported crime is always higher than actual crime."], 1,
    "the paragraph's last sentence must draw the conclusion from the study, not from the police's reading",
    "The account ends on the discovery that the incidents continued while the witnesses left. A closing sentence that says the statistic had been tracking the people present rather than the danger states what the paragraph has established.",
    "The first and third take the lights to be a success, which the study has just undermined. The fourth is a general claim about under-reporting that is true enough but does not follow from this example, where the reports fell because the reporters went away.")

add("fb19-03",
    "The library kept every book that was ever borrowed and discarded none, on the principle "
    "that every volume had someone who wanted it once. After forty years the shelves held two "
    "hundred thousand books and the catalogue could no longer be trusted, because a reader "
    "looking for one title had to be told that it might be in any of four buildings. ____",
    ["The library should have bought fewer books from the start.",
     "The principle that saved every book was the principle that lost them.",
     "Digital catalogues would have solved the problem entirely.",
     "Readers of the period preferred borrowing to buying their own copies."], 1,
    "the closing sentence has to name the trade the paragraph has described",
    "The account sets a policy of keeping everything against the result of finding nothing, and the paragraph is built to end on that reversal. A closing sentence that turns the saving principle into the losing one completes the movement.",
    "The first is advice given after the fact, and the paragraph is describing what the principle did rather than what the library should have done. The third introduces a technology the account does not discuss, and the fourth is a preference the paragraph has no evidence about.")

add("fb19-04",
    "The committee interviewed forty candidates over three days, at the rate of one every "
    "twenty minutes, with no break of any kind, no second opinion and no notes taken by anyone "
    "present. By the last afternoon the members agreed that the final six had been "
    "markedly stronger than the first six, and they offered posts to all of them. ____",
    ["The last six candidates were therefore the best of the forty.",
     "The committee had been measuring the hour of the interview rather than the candidate.",
     "Interviews are an unreliable way to choose employees.",
     "Forty candidates was too many for three days."], 1,
    "the paragraph has established only a change in the interviewers, so the last sentence must locate the effect there",
    "The account gives a rate of one interview every twenty minutes and a judgement that improves as the days go on, which points at the judges rather than the judged. A closing sentence that names fatigue as the variable states what the sequence implies.",
    "The first accepts the committee's own explanation, which is the one the paragraph has arranged to make doubtful. The third is a general claim about interviews that is much wider than this example, and the fourth is about scheduling rather than about what the agreement registered.")

add("fb19-05",
    "The telegraph made it possible to send a message faster than a person could carry it, "
    "and the first effect was not speed but separation, which neither the inventors nor the "
    "companies had designed. A merchant in one city could now instruct an "
    "agent in another by wire, which meant the agent could be told what to do without being "
    "told why. ____",
    ["Telegraphy was quickly replaced by the telephone.",
     "The message and the messenger had come apart, and trust had to be rebuilt around the message alone.",
     "Merchants were the only people who could afford the new service.",
     "Communication has grown faster with every century."], 1,
    "the last sentence must name the consequence of separating instruction from explanation",
    "The paragraph's point is that the wire detached a decision from the person carrying it, and the account ends on an agent instructed without reasons. A closing sentence that identifies the split, and the trust it forced, completes the argument.",
    "The first is about what came next and the third about who could pay, neither of which follows from the separation described. The fourth is a summary of a trend rather than a conclusion about this technology.")

add("fb19-06",
    "The vaccine was tested in a trial of ten thousand people across four countries, and its "
    "effect was clear, large and reproducible in every single one of them. In the "
    "year after it was licensed, the same effect appeared in eight million people, and in the "
    "second year it appeared in twenty. Nothing in the trial had been wrong. ____",
    ["Trials of ten thousand people are too small to be useful.",
     "A result and its proof of scale are different achievements, and only the second changes a country.",
     "Vaccines are the most effective public health measure ever devised.",
     "The second year was more successful than the first."], 1,
    "the paragraph denies that the trial was wrong, so the last sentence must distinguish the two stages rather than grade them",
    "The account moves from a controlled result to a population and ends by insisting the trial was sound. A closing sentence that separates demonstration from delivery, without faulting either, is what the sequence of numbers requires.",
    "The first contradicts the sentence immediately before it, which says nothing in the trial was wrong. The third is a general claim about vaccines that the paragraph does not argue, and the fourth merely restates the figures.")

add("fb19-07",
    "The firm surveyed its customers every quarter for eleven years, at considerable cost, and "
    "changed nothing whatever as a result. The surveys were carefully designed, the response rates were high, and the "
    "reports were read by everyone who mattered. When the firm finally failed, the file of survey reports was "
    "complete and almost the only thing in the building that was. ____",
    ["Customer surveys are usually poorly designed.",
     "The firm had bought information and never bought a decision.",
     "Firms fail most often in their second decade.",
     "The reports should have been shorter."], 1,
    "the paragraph says the surveys were sound, so the last sentence must find the fault somewhere else",
    "Everything in the account insists the measurement was done well, and the failure happened anyway. A closing sentence that separates having information from acting on it places the fault where the paragraph has left it.",
    "The first contradicts the description of careful design and high response rates. The third is a statistic about firms in general, and the fourth is about length, which the paragraph never discusses.")

add("fb19-08",
    "Every generation of scholars has complained that the young no longer read, and every "
    "generation has been wrong in the same way. The complaint appears in the same words in the letters of the 1790s, in the essays of the 1890s and in "
    "the surveys of the 1990s. The books the young were said to be abandoning were different "
    "each time. ____",
    ["Reading has in fact declined sharply in the last thirty years.",
     "What has been constant is not the reading but the complaint about it.",
     "Young people now read more than they did in the 1790s.",
     "Scholars have always been pessimistic about the generation immediately below them."], 1,
    "the paragraph's three dates make the complaint the stable thing, and the last sentence must say so",
    "The account gives the same complaint three times, each attached to different books, which makes the complaint rather than the reading the fixed quantity. A closing sentence that swaps the constant for the variable completes the point.",
    "The first contradicts the paragraph's own evidence, since the complaint appears unchanged across two centuries. The third is a comparison the paragraph does not make, and the fourth is a general remark about temperament that the specific pattern makes unnecessary.")

add("fb19-09",
    "The bridge was designed to last a hundred years and was inspected every year without "
    "fail, by three different engineers in succession. At the "
    "seventieth inspection the engineer noted that the maintenance had been recorded in "
    "duplicate since the beginning, so that every repair appeared twice in the log. The bridge "
    "itself had been repaired half as often as the record showed. ____",
    ["The engineer should have noticed earlier.",
     "The record of care is not the care, and only one of them holds up a bridge.",
     "Bridges rarely reach their design life.",
     "Maintenance logs of this kind should have been computerised long ago."], 1,
    "the paragraph ends by separating the paper from the structure, and the last sentence must name that gap",
    "The account turns entirely on a doubling in the log that never happened on the bridge. A closing sentence that opposes the record to the thing it records states what the arithmetic has shown.",
    "The first is a judgement about the engineer that the paragraph does not support, since the discovery came at an inspection. The third is a claim about design life the example does not test, and the fourth is a remedy the paragraph has no occasion for.")

add("fb19-10",
    "The committee was asked whether the scheme had worked and reported that it had, because "
    "the targets had been met. The targets had been written by the same committee, in the first "
    "year, in consultation with the people who would be measured by them. The scheme had cost "
    "four times its estimate and served a fifth of the people it was meant for. ____",
    ["The committee's report was therefore accurate.",
     "Meeting a target and succeeding are two things, and the first had been arranged to look like the second.",
     "Cost overruns are common in public schemes.",
     "The scheme should be extended to serve more people."], 1,
    "the last sentence must reconcile a true report with the failures the paragraph has listed",
    "The account is constructed so that the targets come out met while the scheme fails on cost and reach. A closing sentence that separates the measure from the purpose, and says who set the measure, resolves it.",
    "The first takes the report at its word, which the paragraph's final details have made untenable. The third is a general observation about overruns, and the fourth recommends an extension the account gives no reason for.")

# --- Set 20: mixed positions, the exam's harder placements ------------------
add("fb20-01",
    "____ The first dictionaries were lists of hard words, not of all words, and they were "
    "compiled for people who already knew the language well enough to need help with the "
    "difficult parts of it. A dictionary was a tool for the few. It became a description of a "
    "whole language only when printing made it cheap enough to sell to the many.",
    ["Samuel Johnson was the first person to write a dictionary.",
     "The dictionary began as a glossary of difficulties rather than a record of a language.",
     "Dictionaries have always been more controversial than their compilers expected.",
     "Most languages have never had a dictionary."], 1,
    "every sentence after the blank elaborates a single distinction, between hard words and all words",
    "The second and third sentences explain that early dictionaries covered difficulties for people who already knew the language, and the last says the whole-language dictionary came later with cheap printing. An opening that states the distinction is exactly what the rest expands.",
    "The first introduces an individual the paragraph never names, and the third a controversy it never raises. The fourth is about languages without dictionaries, which is a different subject from what early dictionaries contained.")

add("fb20-02",
    "The trouble with advice is that it is usually given by someone for whom it worked, and "
    "who has never seen it fail. ____ A "
    "method that rescued one business is offered to another without the observation that the "
    "first was failing for reasons particular to itself. The advice is not false; it is a "
    "single case wearing the clothes of a rule.",
    ["Good advice is hard to find.",
     "That is a sample of one, and it arrives with no note saying so.",
     "Most businesses fail within five years.",
     "Consultants charge more than they are worth."], 1,
    "the third sentence describes a cause that applied to one case only, which the blank must have set up",
    "The paragraph's point is that a single success is offered as a general method. The blank has to name the missing caveat, and the following sentence then gives the instance of it, with the last sentence supplying the image of a case dressed as a rule.",
    "The first is a general complaint that does not name the problem the next sentence illustrates. The third is a statistic about failure rates, and the fourth is an aside about fees; neither explains why advice transfers badly.")

add("fb20-03",
    "A list of the ten best novels is a harmless amusement until it is used to decide what to "
    "teach. ____ The list was made by asking who had heard of what, and the answer describes the "
    "reading of the people who answered rather than the merit of the books. The teaching then "
    "reproduces that description, and the next list confirms it.",
    ["Lists of the best books are compiled by newspapers.",
     "At that point a record of reputation becomes an instrument for making more of it.",
     "Students should read more canonical literature.",
     "Most lists of the best novels are compiled badly."], 1,
    "the last two sentences describe a mechanism that turns a record into a cause",
    "The paragraph follows a harmless record into a teaching decision and then into reproduction of the same record. The blank has to name the moment the record becomes an instrument, which is what the two sentences after it then detail.",
    "The first is about who compiles lists, which does not mark the change of use. The third is a recommendation the paragraph has no stake in, and the fourth says the lists are badly made, whereas the paragraph's point is that a well-made list of reputation still cannot decide what to teach.")

add("fb20-04",
    "Most people who recover from an illness recover without treatment, and most people who "
    "take a treatment recover, which is why so many treatments are believed in, and why so "
    "many are useless. ____ The only "
    "way to tell the two groups apart is to compare those who took the treatment with those who "
    "did not, at the same time, by chance.",
    ["Doctors are trained to distrust their own experience.",
     "The two facts together are enough to persuade a careful person of almost anything.",
     "Modern medicine is based on experiment.",
     "Patients often refuse to take part in trials."], 1,
    "the first sentence gives two facts whose combination is the trap the rest of the paragraph explains",
    "The paragraph's subject is the confusion between recovering and being cured, and the blank has to say what the two overlapping figures do to a reasonable observer before the third sentence names the remedy.",
    "The first is about medical training rather than about the inference the figures invite. The third states that medicine experiments, which is the answer the paragraph is about to give rather than the problem it names, and the fourth is about recruitment to trials.")

add("fb20-05",
    "An archive that grows without limit becomes, eventually, an archive of nothing in "
    "particular. ____ A collection assembled on the principle that everything might one day be "
    "useful has no way of telling a reader what it is for, and a reader with no way in will not "
    "look. The cost of keeping everything is paid in the difficulty of finding anything.",
    ["Archives should be digitised as a matter of urgency.",
     "Selection is not the enemy of a collection; it is what makes one.",
     "Historians rely on archives more than they admit.",
     "Most archived material is never consulted."], 1,
    "the last two sentences describe the failure of a collection without a principle, so the blank must supply the principle",
    "The paragraph turns on the difference between keeping things and making a collection. The blank has to name selection as the making of an archive, and the following sentences then show what its absence costs.",
    "The first is a technical recommendation the paragraph does not make. The third is about historians' habits, and the fourth is a fact about use that supports the paragraph without naming what an archive needs, which is the blank's job.")

add("fb20-06",
    "The interview is a test of how a person behaves in an interview, which is a real skill "
    "and rarely the skill being hired for, though the two are confused every day. ____ What the room sees is a performance prepared for the "
    "room, and the candidates who perform best are those who have most often performed before. "
    "The method selects for rehearsal.",
    ["Interviews should be replaced by written tests.",
     "It is nevertheless used as though it measured competence at the work itself.",
     "Most interviewers make up their minds in the first minute.",
     "Candidates dislike interviews more than employers do."], 1,
    "the first sentence names the gap and the last sentence names what the method actually selects",
    "The paragraph's argument runs from a mismatch to a mechanism to a conclusion about what gets chosen. The blank has to carry the misuse in between, the treating of interview skill as job skill, before the reading of performance is given.",
    "The first is a remedy that arrives before the diagnosis is complete. The third is about how quickly decisions are made rather than about what is being measured, and the fourth is an attitude the paragraph does not deal in.")

add("fb20-07",
    "A language dies when the last people who speak it at home stop doing so, not when the "
    "last person who can recite it dies, though the two events are often confused in the "
    "obituaries. ____ The difference matters for what can be done: a language "
    "kept alive in a dictionary is a record, and a language spoken in a kitchen is a language.",
    ["Most of the world's languages have no written form.",
     "That distinction, between remembering a language and using one, is the whole of the problem.",
     "Schools are the best place to revive a language.",
     "Linguists have recorded thousands of endangered languages."], 1,
    "the third sentence says a difference matters, so the blank must have named it",
    "The paragraph separates domestic use from formal knowledge, and its last sentence draws the practical conclusion from that separation. The blank has to state the distinction as the problem, so that what follows can say what it means for action.",
    "The first is about writing systems, which the paragraph does not need since it speaks of reciting and of kitchens. The third is a policy suggestion, and the fourth is an achievement of the discipline; neither names the distinction the following sentence refers to.")

add("fb20-08",
    "The cost of a thing and the price of a thing are not the same, and the gap between them is "
    "where most political argument lives. ____ A river can be free to use and expensive to lose; "
    "a road can be cheap to drive on and costly to build. Whoever pays which part of that "
    "difference is a question about power, not about arithmetic.",
    ["Economists disagree about how to define cost.",
     "What a thing costs includes what it uses up, and that is not always on anyone's bill.",
     "Taxes are the usual way of closing the gap.",
     "Prices have risen faster than wages since 1980."], 1,
    "the examples after the blank both turn on a cost that falls on the public rather than the user",
    "The paragraph distinguishes cost from price, then illustrates a cost that no one is billed for, and ends by locating the allocation in power. The blank has to define cost as what is used up, so the two examples are instances of the same definition.",
    "The first is about definitions among economists, which does not supply a definition. The third is a mechanism for closing the gap that the paragraph does not endorse, and the fourth is a statistic about wages and prices that is about neither cost nor the allocation of it.")

add("fb20-09",
    "The experiment worked, and then it did not. The first laboratory to try it reported a "
    "large effect, the second a smaller one, and the fourth no effect at all. ____ The first "
    "result was real. What was not real was the assumption that the next result would look like "
    "it, and a discipline that reports only striking findings will keep discovering effects that "
    "do not survive.",
    ["The first laboratory must have made a mistake.",
     "The pattern is what a field looks like when only the loudest results get published.",
     "Replication is a recent concern in science.",
     "Larger samples always produce smaller effects."], 1,
    "the last two sentences deny that the first result was false, so the blank must explain the pattern without blaming it",
    "The paragraph's account is of a shrinking effect across laboratories with the first result genuine. A blank that names the publication pattern explains the series while leaving the first finding intact, which is what the following sentences insist on.",
    "The first contradicts the sentence immediately after it. The third is a claim about the history of the discipline, and the fourth is a rule that would need the very mechanism the blank is there to supply.")

add("fb20-10",
    "Every institution produces two descriptions of itself: the one it publishes and the one its "
    "staff use when talking to each other. The second is not a lie and the first is not a "
    "conspiracy. ____ The gap widens when the published account is used to judge the staff, "
    "because then the only safe thing to say in public is the published account, and the working "
    "knowledge goes underground.",
    ["Institutions should publish far fewer documents than they do at present.",
     "They are two different instruments, one for the outside and one for the inside, and each is accurate in its place.",
     "Staff gossip is a reliable source for journalists.",
     "Most institutions are managed far worse than their own documents suggest."], 1,
    "the third sentence begins from 'the gap', so the blank must have established two accounts as parallel instruments",
    "The paragraph says neither account is false and then explains what happens when one is used to police the other. The blank has to hold the two descriptions as differently purposed rather than as true and untrue, so that the closing sentence's account of widening has something to widen.",
    "The first is a proposal and the third an opinion about journalism, neither of which carries the paragraph's claim about accuracy. The fourth is a general judgement the account has no need of.")

# Deal the keys round A-D once every set is written.
model.balance(ITEMS)
