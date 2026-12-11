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
    "____ Few look forward to old age and all that it brings in its wake: deteriorating health, restricted mobility and an increasing dependence on others. Yet the years after sixty are not simply a decline to be endured. They can be the years in which obligations fall away and the time to think becomes, for the first time, one's own. The years that follow are not a footnote to the working life that preceded them.",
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
    ["Small towns that lost their mills have been slow to attract any other employer since.",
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
    ["Satellite images have made the coastline, the road and the field more exact than they ever were.",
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
     "The number of speakers is one of the least informative facts that can be recorded about a language.",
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
    "____ An expert's judgement and a novice's guess are not distinguished by confidence. The expert is often less sure, because she knows how many ways the question can go wrong. What separates them is the ability to say what would change her mind. The novice has no such list, and so cannot tell a good reason from a persuasive one. The distinction matters most in fields where a confident manner is cheap to acquire.",
    ["Experts are more accurate than novices in every field.",
     "A confident manner is cheap to acquire and expensive to test, which is what makes the error so durable.",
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
    ["Cities have always hurt the poor first, and the mechanism has changed while the pattern has not.",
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
    ["Indexing is a skilled trade, badly paid, and it is one of the least visible forms of intellectual work.",
     "Yet it did as much as the printing press to make reading selective.",
     "Most readers never use an index at all.",
     "Medieval manuscripts were copied by hand."], 1,
    "'Yet' turns a claim about neglect into a claim about importance, which the following sentences then substantiate",
    "The first sentence says the index is under-credited, so the missing sentence has to make the large claim that the sentence after it then explains in terms of selective reading and citation. 'Yet' is the pivot that carries that reversal.",
    "The first option is about the occupation, not the consequence. The third contradicts the paragraph's premise that readers began to compare passages, and the fourth is background about manuscript production that says nothing about how the index changed reading.")

add("fb18-03",
    "For most of the twentieth century, the cost of sending a message fell and the cost of moving a person did not. ____ Now that the second cost has also fallen, the pattern is reversing: people travel to meetings they would once have telephoned about. The direction of substitution depends entirely on which of the two is cheaper this year. The account of the change is usually written by the people who sold the service, which is a further difficulty.",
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
    ["In most planned economies the price is set by a ministry, and what it records is a decision rather than a bargain.",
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
     "Historians dating a document are working from the vocabulary of its own moment, not from the moment they read it."], 1,
    "the sentence after the blank explains in what sense the archive is not neutral",
    "The paragraph's claim is that filing creates the citable past, so the blank must locate the bias in the act of selection rather than in the documents' accuracy. The sentence that follows then states the consequence for what can be cited at all.",
    "The first is a fact about location and the third about digitisation, neither of which bears on neutrality. The fourth is a technical dispute about dating, which concerns the documents' interpretation rather than which documents exist.")

add("fb18-07",
    "Every measurement carries its instrument with it. ____ A thermometer in a shaft of sunlight reads the sun as well as the air, and a survey that asks people how they feel reads the question as well as the feeling. The number is not wrong; it is an answer to a question slightly different from the one that was asked. The instrument is part of the finding, whether or not the paper says so in its method section.",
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
     "Journalists are trained to check a claim before printing it, and the training is what a rumour imitates.",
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
     "Modern cookbooks carry far more detail than the old ones, and the detail is there because the reader is assumed to know nothing.",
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
     "Countries without a written constitution manage perfectly well, which is why the argument is about practice rather than text."], 1,
    "the third sentence names a difficulty and a danger, so the blank must have introduced difficulty as a deliberate quantity",
    "The paragraph moves from difficulty as design to difficulty as hazard, and its last sentence says the interpretation displaces the text. The blank has to present the difficulty as something adjustable, which is what makes the following sentence's 'the point' and 'the danger' both apply.",
    "The first is about length rather than rigidity. The third is a proposal about judges, and the paragraph is describing a mechanism rather than appointing an authority, and the fourth compares systems the paragraph does not set against each other.")

# --- Set 19: the blank closes the paragraph ---------------------------------
add("fb19-01",
    "For twenty years the department measured its success by how many papers its staff published, and the number rose every single year without one new idea being tested anywhere in the department at all. Junior staff learnt that the fastest route to a published paper was to divide their work into the smallest possible units, and so they did. The number went up every year, and the thing the number was supposed to describe did not. ____",
    ["The department became the most productive in the country by the measure it had itself chosen.",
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
    ["Lighting is now regarded as the most cost-effective safety measure a city can buy, on this evidence.",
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
    "The committee interviewed forty candidates over three days, at the rate of one every twenty minutes, with no break of any kind, no second opinion and no notes taken by anyone present. By the last afternoon the members agreed that the final six had been markedly stronger than the first six, and they offered posts to all of them. The first candidate set a standard that the next five were quietly measured against. ____",
    ["The last six candidates were placed highest, and nobody on the committee could say why they had been.",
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
     "Only merchants could afford the new service, and the law spent fifty years catching up with what they did with it.",
     "Communication has grown faster with every century."], 1,
    "the last sentence must name the consequence of separating instruction from explanation",
    "The paragraph's point is that the wire detached a decision from the person carrying it, and the account ends on an agent instructed without reasons. A closing sentence that identifies the split, and the trust it forced, completes the argument.",
    "The first is about what came next and the third about who could pay, neither of which follows from the separation described. The fourth is a summary of a trend rather than a conclusion about this technology.")

add("fb19-06",
    "The vaccine was tested in a trial of ten thousand people across four countries, and its effect was clear, large and reproducible in every single one of them. In the year after it was licensed, the same effect appeared in eight million people, and in the second year it appeared in twenty. Nothing in the trial had been wrong. The ministry reported the first as though it were the second, and the newspapers repeated the report. ____",
    ["Trials of ten thousand people are too small to be useful.",
     "A result and its proof of scale are different achievements, and only the second changes a country.",
     "Vaccines are the most effective public health measure ever devised, and the ministry was claiming a different kind of success.",
     "The second year was more successful than the first."], 1,
    "the paragraph denies that the trial was wrong, so the last sentence must distinguish the two stages rather than grade them",
    "The account moves from a controlled result to a population and ends by insisting the trial was sound. A closing sentence that separates demonstration from delivery, without faulting either, is what the sequence of numbers requires.",
    "The first contradicts the sentence immediately before it, which says nothing in the trial was wrong. The third is a general claim about vaccines that the paragraph does not argue, and the fourth merely restates the figures.")

add("fb19-07",
    "The firm surveyed its customers every quarter for eleven years, at considerable cost, and "
    "changed nothing whatever as a result. The surveys were carefully designed, the response rates were high, and the "
    "reports were read by everyone who mattered. When the firm finally failed, the file of survey reports was "
    "complete and almost the only thing in the building that was. ____",
    ["Customer surveys are usually competently designed, and a competently designed survey can still be useless.",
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
     "Logs of this kind should have been computerised decades ago, and the paper file was mistaken for the maintenance."], 1,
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
     "The scheme should be extended, on the ministry's figures, to reach four times as many people as it does."], 1,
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
     "Dictionaries have always been more controversial than their compilers expected, and the controversy is about which words are let in.",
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
     "Consultants charge a great deal more than their advice is worth, and the reader has no way of telling a good one from a poor one."], 1,
    "the third sentence describes a cause that applied to one case only, which the blank must have set up",
    "The paragraph's point is that a single success is offered as a general method. The blank has to name the missing caveat, and the following sentence then gives the instance of it, with the last sentence supplying the image of a case dressed as a rule.",
    "The first is a general complaint that does not name the problem the next sentence illustrates. The third is a statistic about failure rates, and the fourth is an aside about fees; neither explains why advice transfers badly.")

add("fb20-03",
    "A list of the ten best novels is a harmless amusement until it is used to decide what to "
    "teach. ____ The list was made by asking who had heard of what, and the answer describes the "
    "reading of the people who answered rather than the merit of the books. The teaching then "
    "reproduces that description, and the next list confirms it.",
    ["Lists of the best books are compiled by newspapers every December, and the books left off them are the ones that stop being read.",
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
    ["Doctors are trained to distrust their own experience, and the training is right even when the reasoning is sound.",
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
    ["Archives should be digitised far more quickly than they are, and selection is a separate question from preservation.",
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
     "Most interviewers make up their minds in the first minute, and the rest of the hour is spent justifying that minute.",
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
     "Linguists have recorded thousands of endangered languages, and a recording is not the same thing as a speaker."], 1,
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
     "Prices have risen faster than wages since 1980, and what most policy arguments leave out is the part nobody is billed for."], 1,
    "the examples after the blank both turn on a cost that falls on the public rather than the user",
    "The paragraph distinguishes cost from price, then illustrates a cost that no one is billed for, and ends by locating the allocation in power. The blank has to define cost as what is used up, so the two examples are instances of the same definition.",
    "The first is about definitions among economists, which does not supply a definition. The third is a mechanism for closing the gap that the paragraph does not endorse, and the fourth is a statistic about wages and prices that is about neither cost nor the allocation of it.")

add("fb20-09",
    "The experiment worked, and then it did not. The first laboratory to try it reported a "
    "large effect, the second a smaller one, and the fourth no effect at all. ____ The first "
    "result was real. What was not real was the assumption that the next result would look like "
    "it, and a discipline that reports only striking findings will keep discovering effects that "
    "do not survive.",
    ["The first laboratory must have made a mistake, which is what everyone concluded at the time and what the record now shows.",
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
     "Most institutions are managed far worse than their own documents suggest, and the documents are what the public has to judge them by."], 1,
    "the third sentence begins from 'the gap', so the blank must have established two accounts as parallel instruments",
    "The paragraph says neither account is false and then explains what happens when one is used to police the other. The blank has to hold the two descriptions as differently purposed rather than as true and untrue, so that the closing sentence's account of widening has something to widen.",
    "The first is a proposal and the third an opinion about journalism, neither of which carries the paragraph's claim about accuracy. The fourth is a general judgement the account has no need of.")

add("fb17-11",
    "____ A vaccine is judged by whether it prevents disease in the people who receive it, and "
    "that is what the trials measured. But a person who is not infected cannot pass the "
    "infection on, so the protection of one body is felt in another. The benefit is real and "
    "it is not the one the trial set out to test.",
    ["The idea of herd immunity is often invoked and rarely understood.",
     "Trials should be redesigned to measure transmission directly, which would answer the question this one could only gesture at.",
     "Vaccines are less effective than the public has been told.",
     "Public health measures matter more than any single drug."], 0,
    "the paragraph's last sentence separates a real benefit from the one the trial tested",
    "The paragraph contrasts what a trial measured with a benefit that follows from it, and the closing sentence calls that second benefit real but untested. An opening that says the effect is much talked about and little understood sets up exactly that contrast.",
    "The second is a proposal about trial design, and the paragraph is explaining a gap rather than recommending a fix. The third contradicts 'the benefit is real', and the fourth is a claim about policy that the four sentences never reach.")

add("fb17-12",
    "____ Every insurance policy is a bet that the buyer hopes to lose. The buyer pays a sum "
    "that is certain in exchange for cover against a loss that is not. The company keeps the "
    "difference between what it collects and what it pays out, and it stays solvent only "
    "because it holds enough policies that the losses, taken together, are predictable.",
    ["The language of gambling and the language of insurance have always overlapped.",
     "Insurance companies are among the most profitable firms in any economy, which is what makes the resemblance to gambling worth arguing about.",
     "Most people buy more insurance than they need.",
     "Governments should provide insurance where markets will not."], 0,
    "the rest of the paragraph describes a wager whose risk is pooled, which is what the opening has to name",
    "A certain payment against an uncertain loss is a wager, and the paragraph then explains how the firm survives by holding many of them. The opening must point at that resemblance between betting and cover for the other sentences to be an explanation of it.",
    "The second is a judgement about profits that the mechanism described neither supports nor needs. The third is a claim about how much cover people buy, and the fourth a proposal of a kind the paragraph never makes.")

add("fb17-13",
    "____ The first census takers counted people in order to know whom to tax and whom to conscript. Modern censuses count in order to allocate seats, funds and services, and the categories they use decide which groups those are. A question added to the form is never only a question; it is a decision about who will be seen. The form has never been a neutral instrument, and the people who design it have always known that.",
    ["Counting a population is always an act of government rather than an act of description.",
     "Censuses have become more accurate with every decade.",
     "Some countries have stopped holding a census altogether.",
     "Citizens should be allowed to refuse to answer census questions, which is a right that goes unmentioned when the form is explained."], 0,
    "the paragraph moves from two historical purposes to a general claim about the form itself",
    "The paragraph gives two eras of counting, both with a purpose beyond description, and ends by saying a question on the form decides visibility. The opening must assert the governing claim the examples then support.",
    "The second is a claim about accuracy, and nothing here measures it. The third is a fact about some countries that would interrupt the argument, and the fourth is a right the paragraph does not discuss.")

add("fb17-14",
    "____ A river does not respect the map that divides it. Upstream withdrawals decide the "
    "flow that reaches a downstream city, and the city has no vote in the upstream district. "
    "The result is a set of arrangements in which each authority can do exactly as it likes "
    "within its own boundary and none can do anything about the water that arrives from "
    "beyond it.",
    ["Water is the clearest case of a problem that boundaries are designed not to solve.",
     "Rivers should be managed by a single national authority, which is the remedy most often proposed and least often achieved.",
     "Cities consume far more water than rural districts do.",
     "Dams have made downstream flooding more likely."], 0,
    "'a river does not respect the map' is the thesis, and the rest of the paragraph works it out",
    "The paragraph's subject is the mismatch between a natural unit and a political one, and its closing sentence states the consequence for authority. The opening must name that mismatch in general terms for the river to be the example.",
    "The second is an institutional remedy, and the paragraph has not yet argued for one. The third is a comparison of consumption the sentences never make, and the fourth a claim about dams, which are not mentioned.")

add("fb17-15",
    "____ The first printed books copied the look of the manuscripts they replaced, down to "
    "the shape of the letters and the space left for a hand-painted initial. Nothing about the "
    "new process required this. It was done because a reader in 1470 trusted a page that "
    "looked like the pages he already knew, and it took two generations for printing to "
    "develop a page of its own.",
    ["A new technology usually arrives wearing the clothes of the one it displaces.",
     "Printed books were cheaper than manuscripts almost from the beginning, and the same was true of the telegraph and the cinema.",
     "Scribes resisted the printing press and were right to.",
     "The invention of printing changed reading more than writing."], 0,
    "the paragraph gives an example and then says nothing required it, which is the general claim the opening must carry",
    "Old form on new process, adopted for the reader's trust rather than for any technical reason, is the pattern the four sentences describe. An opening that states the pattern generally makes the printed page an instance of it.",
    "The second is a claim about price the paragraph does not make. The third attributes a motive to a group it never mentions, and the fourth compares two effects that the sentences do not separate.")

add("fb17-16",
    "____ A city that plants trees for shade finds after twenty years that it has also planted "
    "a maintenance bill, a set of roots under the pavement and a canopy that the next "
    "generation must decide whether to keep. None of this makes the planting a mistake. It "
    "makes it a decision with a horizon longer than the term of the council that took it.",
    ["Public goods are usually paid for by people other than the ones who choose them.",
     "Trees are the cheapest way for a city to cool itself.",
     "Urban trees do more harm than good to pavements.",
     "Councils should stop planting trees they cannot maintain, which is what most of them do in practice anyway."], 0,
    "the closing sentence names the horizon, and the benefits and costs fall on different generations",
    "The paragraph says the benefit arrives with a bill and that the bill reaches a later council. The opening must name that separation between the decision and its cost for the closing sentence to land.",
    "The second is a comparison of cost the sentences do not make. The third takes the costs as decisive, which 'none of this makes the planting a mistake' denies. The fourth is the policy the paragraph explicitly refuses to draw.")

add("fb17-17",
    "____ A dictionary that records how a word is used and a dictionary that rules on how it "
    "ought to be used are doing different jobs, and the argument between them is old. The "
    "recording dictionary will enter a usage it dislikes because the usage exists; the ruling "
    "dictionary will leave it out because it should not. Neither is lying about the language, "
    "and neither can settle the question the other is asking.",
    ["The dispute between descriptive and prescriptive dictionaries is a dispute about purpose, not about facts.",
     "Dictionaries have become less reliable since they moved online, which is a charge their editors answer by describing their method.",
     "Language changes too quickly for any dictionary to keep up.",
     "Schoolteachers are the real authors of standard English."], 0,
    "the closing sentence says neither can settle the other's question, which is a claim about purpose",
    "The paragraph sets out two practices, gives each its reason, and concludes that they are answering different questions. The opening must name the difference as one of purpose rather than of accuracy, which is what the last sentence states.",
    "The second is a claim about reliability that the paragraph's own fairness contradicts. The third is about speed of change, and the fourth about who sets the standard; neither is the distinction the sentences draw.")

add("fb17-18",
    "____ The stethoscope did not make doctors better at hearing the heart; it made them better at hearing one heart in a room of people. The instrument's contribution was as much social as acoustic, because it allowed a physician to examine a patient without the intimacy that examination had previously required. The same could be said of the X-ray, and of the laboratory test that replaced the physician's nose.",
    ["Some instruments change medicine by changing the distance between doctor and patient.",
     "The stethoscope was invented by accident and patented reluctantly, and the same could be said of the X-ray forty years later.",
     "Doctors relied on their ears long before any instrument existed.",
     "Hospitals became safer once patients were examined separately."], 0,
    "the paragraph's last clause is about distance and intimacy, not about sound",
    "The sentences concede the acoustic gain and then say the real contribution was social, naming the distance the instrument created. The opening must make distance the point for the concession to mean anything.",
    "The second is a fact about the invention the paragraph does not use. The third is true and irrelevant: the paragraph is about what the instrument changed, not what preceded it. The fourth is a claim about safety the sentences never make.")

add("fb17-19",
    "____ A law that is obeyed because it is enforced and a law that is obeyed because it is "
    "believed are obeyed by the same people on the same days, and the difference shows only "
    "when enforcement is withdrawn. A tax collected by inspection and a tax collected by habit "
    "look identical in the accounts and behave very differently in a crisis.",
    ["The strength of an institution is visible only when its coercion is removed.",
     "Tax evasion is more common than official figures suggest.",
     "Laws should be justified to citizens before they are enforced, which would make the test this paragraph describes unnecessary.",
     "Modern states rely too heavily on surveillance."], 0,
    "the paragraph's two examples both turn on what happens when the enforcement is taken away",
    "Two things that look the same while supported and differ once support is removed is exactly the paragraph's test, stated in its closing clause. The opening must name that test.",
    "The second is an empirical claim about evasion that the sentences do not make. The third is a recommendation, and the fourth a complaint about surveillance; the paragraph is describing a diagnostic, not arguing a position.")

add("fb17-20",
    "____ Most people who are told a number will remember the number and forget the caveat attached to it. A forecast published as a range is quoted as its midpoint, an estimate given with an error bar is repeated without one, and the writer who supplied the doubt is then blamed for the precision of a summary he never wrote. The caveat is the first thing to go and the last thing anyone thinks to check.",
    ["A qualification is the part of a statement least likely to survive being passed on.",
     "Forecasters are less accurate than they claim to be.",
     "Statistics should never be reported without their margins of error, which is a rule that would change the shape of most headlines.",
     "Readers are less numerate than they were a generation ago."], 0,
    "the three examples all show the caveat being dropped rather than the number being wrong",
    "The paragraph's subject is what survives transmission, and each example removes a qualification rather than changing a figure. The opening must say that the caveat is the fragile part.",
    "The second blames the forecaster, whom the paragraph defends. The third is a rule for reporting, which the sentences illustrate rather than recommend, and the fourth is a claim about numeracy the examples do not test.")

add("fb17-21",
    "____ A queue forms wherever a service is cheaper than the demand for it, and the queue is the price. The person who waits an hour for a subsidised consultation has paid for it in time rather than money, and the person who cannot afford an hour has been excluded by a charge that never appears on any bill. Every system that prices a service below its cost produces a queue, and the queue is not a malfunction.",
    ["Charging no money for a thing does not make it free; it changes the currency.",
     "Queues are a sign that a service is badly managed.",
     "Subsidised services should always be rationed by price instead.",
     "Waiting times are the fairest way to allocate scarce appointments, and the poor feel the unfairness of a queue more sharply than anyone."], 0,
    "the paragraph converts a wait into a payment, which is what the opening must set up",
    "The sentences say the wait is a price and that the exclusion happens in time instead of money. An opening that says the currency changed, rather than that the cost vanished, is what the last sentence's invisible charge depends on.",
    "The second reads the queue as a fault, which the paragraph's argument denies. The third recommends a policy the paragraph does not, and the fourth asserts fairness, which is a different claim from the one about what the wait is.")

add("fb17-22",
    "____ A photograph of a crowd and a count of the crowd can disagree without either being a "
    "lie. The photograph shows how dense the crowd looks from one position; the count shows how "
    "many people passed a line. A reader who compares them is comparing an impression with a "
    "measurement and concluding that one of the two must be false.",
    ["Two records of the same event can be accurate and still contradict each other.",
     "Photographs are more reliable evidence than official counts, which is exactly the assumption that makes the disagreement so hard to settle.",
     "Crowd sizes are usually exaggerated by organisers.",
     "The police should publish their counting methods."], 0,
    "the paragraph's last sentence describes a comparison of two kinds of record, not a contest between true and false",
    "An impression and a measurement, each accurate in its own terms and disagreeing, is the situation the four sentences lay out. The opening must assert that coexistence for the closing complaint to have a target.",
    "The second ranks the two records, which the paragraph refuses to do. The third supplies a motive the sentences never mention, and the fourth is a demand for transparency that the paragraph is not making.")

add("fb17-23",
    "____ A committee asked to advise is a committee asked to share responsibility, and it usually knows this. The report that names every consideration and commits to none is not a failure of nerve; it is the document that will survive being read by everyone it affects. Its vagueness is its achievement. It is also the document that a minister can read aloud without committing to anything at all.",
    ["An advisory body is judged by whether it can be agreed with, not by whether it decides anything.",
     "Committees are an inefficient way to reach a decision, and the ministers know it as well as the committee does.",
     "Advisory reports should be shorter and more direct.",
     "Ministers ignore advice they do not like."], 0,
    "the closing sentence calls vagueness an achievement, which only makes sense if the body's job is agreement",
    "The paragraph explains a document that commits to nothing as a success in its own terms, and its last three words name the criterion. The opening must supply that criterion.",
    "The second is the ordinary complaint the paragraph is written against. The third recommends what the paragraph has just shown to be against the body's interest, and the fourth is a claim about ministers who are not mentioned.")

add("fb17-24",
    "____ A road built to reduce congestion attracts drivers who had been staying at home, and the traffic returns to its old level on a wider road. This is not a failure of engineering but a property of demand: the capacity created is used, because the thing being supplied is the ability to travel, which people had been going without. The extra lane fills, and the journey takes the same time it did before the road was widened.",
    ["Adding capacity to a crowded system can leave the system exactly as crowded as before.",
     "Public transport is the only lasting answer to congestion, and the same argument has been made against every extra lane built since 1950.",
     "Roads should be priced according to how busy they are.",
     "Traffic forecasts have consistently overestimated demand."], 0,
    "the paragraph's own explanation turns on capacity being used up rather than on engineering failing",
    "The sentences describe a supply that creates its own demand and then name that as a property rather than a fault. The opening must state the outcome plainly for the explanation to follow.",
    "The second and third are remedies, and the paragraph is an account. The fourth is a claim about forecasts, which the paragraph does not discuss.")

add("fb17-25",
    "____ A witness who is certain and a witness who is accurate are two different things, and courts have learned this slowly. Confidence rises with rehearsal, with the number of times a story has been told and with the encouragement of the person asking, none of which improves the memory the story rests on. The courts have taken a long time to accept what the psychologists have been saying for decades.",
    ["How sure a person is of a memory is a poor guide to whether the memory is right.",
     "Eyewitness testimony should be abolished in criminal trials.",
     "Jurors are easily persuaded by confident witnesses.",
     "Memory improves when an event is described soon after it happens, and the courts have been slow to build that finding into their procedure."], 0,
    "the last clause separates confidence from accuracy, which is the distinction the opening must name",
    "The paragraph lists what raises confidence and says none of it improves the memory, which is the point an opening has to make before the list means anything.",
    "The second goes further than the paragraph, which is describing a weakness rather than proposing abolition. The third is about jurors, who are not mentioned, and the fourth is a claim about timing the sentences do not address.")

# --- Set 18: the blank sits inside the argument ------------------------------
add("fb18-11",
    "A museum that displays everything it owns is a warehouse with admission. ____ The selection is the argument, and a visitor who is shown a hundred objects learns less than one who is shown twelve chosen to make a point. What looks like a loss of access is usually a gain in intelligibility. A warehouse has no argument to make, which is why the visitor leaves it remembering the building rather than the objects.",
    ["What a collection leaves out is what makes it a collection.",
     "Museums should return more objects to the places they came from.",
     "Visitors prefer smaller displays to larger ones.",
     "Storage is the largest cost most museums carry."], 0,
    "the sentence after the blank says the selection is the argument, so the blank must have made selection the subject",
    "The paragraph moves from a definition of a bad museum to a claim about selection as meaning, and the closing sentence converts an apparent loss into a gain. The blank has to name the act of leaving out as the thing that makes a collection.",
    "The second is a claim about repatriation, which the paragraph never raises. The third is a preference the paragraph argues for rather than reports, and the fourth is a cost the sentences do not discuss.")

add("fb18-12",
    "The first maps were drawn for travellers who needed to know where the next town was and how far. ____ Modern maps answer a different question: not what lies between two places but how to get from one to the other without thinking about it. The distance survived the change; the sense of a journey did not. The traveller wanted a list of places in order; the driver wants a line on a screen that says turn left in four hundred metres.",
    ["They recorded the sequence of places, and the space between them was left blank.",
     "They were drawn by monks and were often inaccurate.",
     "Paper maps are now almost entirely obsolete.",
     "Early cartographers had no way of measuring distance."], 0,
    "the second half of the paragraph contrasts two questions, so the blank must name the first one",
    "A traveller's map of towns in order is a record of sequence, and the modern map that replaces it with a route is a different kind of answer to a different question. The blank has to characterise the old map on its own terms.",
    "The second adds an origin and a verdict the paragraph does not need. The third is about paper, which the paragraph never mentions, and the fourth contradicts 'how far', which the first sentence says the maps showed.")

add("fb18-13",
    "The price of a thing is not a fact about the thing; it is a record of what someone was "
    "willing to pay at a moment. ____ Two identical chairs, one sold at an auction and one "
    "inherited, are the same chair and are not the same chair, because the price has attached "
    "a history to one of them that the other does not have.",
    ["That record then travels with the object and becomes part of what it is.",
     "Prices should reflect the labour that went into making a thing, which is a principle the two chairs quietly disobey.",
     "Auction houses create value that does not exist outside them.",
     "Inherited objects are usually worth less than they appear."], 0,
    "the chairs differ only by their history, which the blank must have supplied",
    "The paragraph's closing sentence says the price attached a history, and the two chairs are identical except for that history. The blank has to make the record travel with the object so the chairs can differ as they do.",
    "The second is a theory of just price, which the paragraph does not argue. The third is a claim about auction houses, and the fourth about inheritance values; neither explains why identical chairs differ.")

add("fb18-14",
    "Every measurement carries its instrument with it. ____ A thermometer is accurate to a "
    "tenth of a degree because of how it was made, and a survey that finds a difference of two "
    "points is reporting a difference twice the size of what its method can resolve. The "
    "figure is not wrong; it is more precise than the thing it measures.",
    ["What the instrument cannot resolve cannot be found by reading the number more closely.",
     "Instruments have become far more accurate in the last century.",
     "Scientists should report their results as ranges rather than averages, and a table of point values cannot tell you which of the two you have.",
     "A thermometer is a simpler instrument than a survey."], 0,
    "the survey example turns on a difference smaller than the method can resolve, which the blank has to have established",
    "The paragraph says the instrument's limit is part of the measurement, and then gives a survey whose finding is below its own resolution. The blank must state that a limit cannot be read past.",
    "The second is about progress in instruments and would interrupt a paragraph about their limits. The third is a rule for reporting, which the paragraph illustrates rather than recommends, and the fourth is a comparison the argument does not need.")

add("fb18-15",
    "The first cookbooks were written for households that already knew how to cook. ____ What "
    "they recorded was the exception: the banquet dish, the preserve, the thing done once a "
    "year. The everyday was left out precisely because nobody needed to be told it, which is "
    "why the history of ordinary food is so much harder to write than the history of feasts.",
    ["They assumed the reader had learned the ordinary dishes at a mother's side.",
     "They were written by professional chefs for other professional kitchens, and the assumption of prior knowledge was explicit.",
     "Most households in that period could not read.",
     "Recipes have changed less than cooking techniques."], 0,
    "the closing clause says the everyday was left out because nobody needed telling, which the blank must have set up",
    "The paragraph's explanation is that the ordinary was assumed and the exceptional was written down, and the last clause draws the historiographical consequence. The blank must supply the assumption.",
    "The second is about who wrote and read the books, which the paragraph does not raise. The third is a claim about literacy that would undercut the explanation, and the fourth is about change over time rather than about what was recorded.")

add("fb18-16",
    "Averages describe a group and are then used to judge an individual, which is a mistake "
    "of a particular kind. ____ A school whose pupils score above average may contain no pupil "
    "who scores at the average, and a treatment that helps most patients may harm the one in "
    "front of you. The statistic is true and the inference from it is not.",
    ["The average need not be a description of anything that exists.",
     "Averages are the most misused statistic in public life.",
     "Schools should be judged by their weakest pupils rather than their average.",
     "Most patients respond to most treatments in much the same way."], 0,
    "both examples produce a case that the average does not describe, which the blank must have named",
    "A school where no pupil scores the average and a treatment that helps most and harms one are both cases of the average existing while the particular does not match it. The blank must say that much.",
    "The second is a general complaint the paragraph does not need. The third is a policy for judging schools, and the fourth contradicts the treatment example.")

add("fb18-17",
    "Nations keep archives of their own decisions, and the archive is never neutral. ____ What is filed becomes the record, what is not filed becomes a rumour, and the official who chose the filing rules has decided, without ever saying so, what the future will be able to prove. The filing rules are written by officials who have no idea what a historian will want in fifty years.",
    ["The decision about what to keep is taken before anyone knows what will matter.",
     "Archives should be opened to the public sooner, which would at least let historians see the decision while its reasons are still alive.",
     "Most government documents are destroyed within a decade.",
     "Historians rely too heavily on official sources."], 0,
    "the closing clause credits the filing rules with deciding what can be proved, which the blank must set up",
    "An archive's neutrality fails at the moment of selection, when nobody can know the future use. The blank must name that selection as the act that decides what the record will support.",
    "The second is about access, which is a different question from selection. The third is a claim about destruction rates, and the fourth is a complaint about historians who are not the paragraph's subject.")

add("fb18-18",
    "A rumour and a fact travel by the same route and arrive looking similar. ____ The fact "
    "carries a source that can be checked and the rumour carries the same source, cited second "
    "hand. The difference is invisible at the point of arrival and decisive at the point of "
    "checking, which is why corrections travel so much more slowly than the thing corrected.",
    ["What separates them is not their appearance but what lies behind them.",
     "Social media has made rumours travel faster than ever, and it has not made the difference between a rumour and a fact any easier to see.",
     "People believe rumours because they want them to be true.",
     "Newspapers should verify every claim before printing it."], 0,
    "the third sentence distinguishes the two by what supports them, which the blank must anticipate",
    "Two statements that look alike and differ in what stands behind them is what the paragraph is built on, and its last clause explains why the difference is discovered late. The blank must locate the difference in the backing rather than the surface.",
    "The second is about speed of travel through a medium the paragraph does not name. The third is a motive, and the fourth a rule for newspapers; neither is the distinction between checkable and second-hand.")

add("fb18-19",
    "The interview is a test of how a person behaves in an interview, which is a narrow skill "
    "and a real one. ____ A candidate who is fluent under questioning may be fluent and wrong, "
    "and a candidate who is slow may be slow and careful. The interview measures performance "
    "under the conditions of an interview and is then read as a measure of the person.",
    ["The trouble begins when that skill is taken as a sign of the others.",
     "Interviews should be replaced by work samples.",
     "Interviewers are biased towards candidates like themselves.",
     "Fluency is a better predictor of success than qualifications, which is a claim the two candidates in this paragraph are here to test."], 0,
    "the closing sentence says the measurement is read as something else, which the blank must introduce",
    "The paragraph grants the interview measures something and objects to what is inferred from it, and the two candidates show fluency and care coming apart. The blank must name that inference.",
    "The second is a remedy, and the paragraph is diagnosing. The third is a claim about bias, and the fourth asserts the opposite of what the examples show.")

add("fb18-20",
    "A language dies when the last people who speak it at home stop doing so, and the last "
    "people are usually a handful of elderly speakers in one place. ____ A grammar written "
    "down after that point is a description of a system nobody used, and a dictionary of it "
    "records words that were correct and had stopped being said. What can be preserved is the "
    "record, not the language.",
    ["The loss is therefore a matter of a few households rather than of a generation.",
     "Governments should fund bilingual education in every region, which is a policy that addresses the speakers rather than the record.",
     "Languages have always died and always will.",
     "Recording a language is more valuable than teaching it."], 0,
    "the second half says what a record made at that point amounts to, so the blank must have located the moment of loss precisely",
    "The paragraph fixes the loss to a small number of households and then says what a later document can and cannot be. The blank must make the scale of the event small enough for the closing claim to follow.",
    "The second is a policy, and the paragraph is describing an outcome. The third is fatalism the paragraph does not take up, and the fourth ranks two activities the sentences do not compare.")

add("fb18-21",
    "An archive that grows without limit becomes, eventually, an archive of everything and "
    "therefore of nothing. ____ The catalogue that lists ten thousand items and the catalogue "
    "that lists ten select the same way: by a rule about what matters. The first rule is "
    "written down and argued over; the second is not, which is why the smaller archive is "
    "often the more honest one.",
    ["The choice between keeping and discarding is made whether or not it is acknowledged.",
     "Digital storage has removed the need to discard anything.",
     "Archivists should be trained as historians rather than librarians, and the smaller archive is usually the better staffed of the two.",
     "Most archives are consulted by almost nobody."], 0,
    "the sentence after the blank says both catalogues select by the same kind of rule",
    "The paragraph's claim is that selection happens either way and only its visibility differs, and the closing contrast between a written rule and an unspoken one depends on that. The blank must say the choice is unavoidable.",
    "The second would dissolve the problem the paragraph is about. The third is about training, and the fourth about use; neither is the point about acknowledged and unacknowledged selection.")

add("fb18-22",
    "The cost of a thing and the price of a thing are not the same, and the gap between them "
    "is where most arguments about policy go wrong. ____ A factory that discharges into a "
    "river has a low price and a high cost, and the cost is paid by people who were not party "
    "to the sale. Getting the two to agree is not a matter of morality but of accounting.",
    ["What the buyer pays need not include what the making took from anyone else.",
     "Prices have risen faster than wages for forty years.",
     "Factories should be required to publish what they discharge, which is the sort of disclosure that makes the accounting possible.",
     "Consumers care more about price than about cost."], 0,
    "the factory example separates what was paid from what was taken from people outside the sale",
    "A price that leaves out a cost borne by strangers is exactly the gap the first sentence names, and the last sentence calls closing it a matter of accounting. The blank must say what the price leaves out.",
    "The second is a claim about wages and prices, which the paragraph does not make. The third is a disclosure rule, and the fourth a claim about consumers; neither describes the gap.")

add("fb18-23",
    "A constitution is written to bind the future, and it binds by being difficult to change. "
    "____ A rule that can be altered by the government of the day is a policy, whatever it is "
    "called, and the whole point of the other kind is that it survives the government that "
    "wrote it. The difficulty is the guarantee, which is also the problem.",
    ["That difficulty is the mechanism, not an obstacle to it.",
     "Most constitutions are amended far more often than their authors expected.",
     "Judges should have less power over constitutional questions.",
     "A constitution should be rewritten by every generation."], 0,
    "the paragraph's last clause names the difficulty as both the guarantee and the problem, which the blank must set up",
    "The blank has to convert 'difficult to change' from a defect into the operative mechanism, so that the closing sentence can name it as guarantee and problem at once.",
    "The second is an empirical claim about amendment rates, which the paragraph does not measure. The third is about judicial power, and the fourth a proposal that would undo the mechanism the paragraph describes.")

add("fb18-24",
    "The invention of the index is rarely credited with changing how people read, and it should "
    "be. ____ A book with an index can be consulted; a book without one must be read in order "
    "or not at all. The index turned a text from a thing you went through into a thing you "
    "went into, and the reader who enters at page four hundred is the reader the index made "
    "possible.",
    ["Before it, finding a passage meant remembering where the passage was.",
     "Indexes were invented by printers rather than by authors.",
     "Most books published today have inadequate indexes.",
     "Reading in order was once considered the only proper way to read, and a concordance was an event for the same reason an index was."], 0,
    "the contrast between consulting and reading in order is what the blank must supply a cause for",
    "The paragraph's claim is that the index changed the possible uses of a book, and its closing sentence describes a reader who could not have existed before. The blank must name the older difficulty.",
    "The second is an attribution the argument does not need. The third is a complaint about contemporary publishing, and the fourth is about propriety rather than about the mechanics of finding a passage.")

add("fb18-25",
    "For most of the twentieth century, the cost of sending a message fell and the cost of receiving one fell with it. ____ The change is not that messages became cheaper but that the receiver stopped paying, and an inbox that costs the sender almost nothing is a different institution from a postbox that costs the sender a stamp. The two costs had moved together for so long that nobody had thought of them as separate things at all.",
    ["Then the two costs came apart, and the sender's fell faster.",
     "Postal services were nationalised in most countries during this period.",
     "People now receive far more messages than they can read.",
     "Cheap communication has made writing worse."], 0,
    "the last clause contrasts a sender who pays nothing with one who pays a stamp, which the blank must have separated",
    "The paragraph's subject is the divergence of two costs that had moved together, and its closing sentence compares two institutions built on different payers. The blank must record that divergence.",
    "The second is a fact about ownership the argument does not use. The third is an effect the paragraph explains rather than asserts, and the fourth is a judgement about quality the sentences never make.")

# --- Set 19: the blank closes the paragraph ----------------------------------
add("fb19-11",
    "The council planted four hundred trees along the new ring road to mark the millennium and recorded the planting in every annual report since. ____ Of the four hundred, sixty-one survived their fifth summer, and the reports for those years describe the scheme as complete, which in the sense the reports intended it was. The planting was a success in every document the council kept, and the trees were a failure in every sense a visitor could see.",
    ["Nobody recorded the watering, so the failure was invisible in the file.",
     "The scheme was widely praised when it was announced.",
     "Trees are difficult to establish in compacted soil.",
     "The ring road was widened eight years later."], 0,
    "the blank has to explain how a scheme can be complete and nearly all dead, and the reports are the subject of the last clause",
    "The paragraph's irony is between what was recorded and what happened, and its last clause defends the word 'complete' in the reports' own sense. The blank must name the thing nobody wrote down, which is what makes the record complete and the outcome otherwise.",
    "The second and fourth are facts about the scheme's reputation and the road, neither of which explains the discrepancy. The third is a general truth about soil that could apply to any planting and so explains nothing about the record.")

add("fb19-12",
    "When the city installed lights along the river path, the number of reported incidents fell by a third in the first year. ____ The fall was taken as evidence that the lights worked, and the budget for the following year was approved on the strength of it, though nobody had counted the incidents that went unreported before the lights arrived. The count was taken from the same reports that the lighting was meant to encourage, which nobody thought to mention.",
    ["What also changed was the number of people willing to walk there and report what happened.",
     "The lights were installed at a cost well above the estimate, and the money was the only part of the scheme anyone measured.",
     "Crime in the city centre rose over the same period.",
     "Residents had asked for the lights for several years."], 0,
    "the closing clause says the comparison has no baseline, which the blank must make concrete",
    "The paragraph's complaint is an inference from a count that moved for reasons other than the one credited. The blank must name the other thing that changed, so that the last clause's missing baseline becomes the reason the inference fails.",
    "The second and fourth concern the decision to install the lights rather than the measurement of their effect. The third is a claim about a different area, which the argument does not need and the sentences do not support.")

add("fb19-13",
    "The library kept every book that was ever borrowed and discarded none, so its catalogue "
    "records the reading of a town for ninety years. ____ The shelves hold what was asked for, "
    "and the requests that were refused, the books bought and never borrowed, and the readers "
    "who never came are all outside the record, which is why a history written from it reads "
    "as a history of demand.",
    ["A record of what was used is not a record of what was wanted.",
     "The library was funded by a single charitable trust, which is why the record it kept was never sold or dispersed.",
     "Most of the books were novels borrowed once.",
     "The building was extended twice in that period."], 0,
    "the closing clause distinguishes what the record shows from what it cannot, which the blank must state",
    "The paragraph lists what falls outside the catalogue and concludes that a history written from it is a history of one thing only. The blank must make that distinction between use and desire.",
    "The second and fourth are facts about the institution the argument does not draw on. The third is a pattern within the record rather than a limit of it.")

add("fb19-14",
    "The committee interviewed forty candidates over three days, at the rate of one every thirty-five minutes, and ranked them. ____ The ranking is therefore a record of how each candidate compared with the one immediately before, since that is the comparison each interviewer had most recently in mind, and the first candidate of each morning was compared with nothing. Each interviewer wrote a paragraph after each candidate, and the paragraphs were then ranked against one another rather than against a standard.",
    ["Nobody interviewed them against a fixed standard.",
     "The interviews were held in a hotel near the station.",
     "Most candidates had prepared answers to the same questions.",
     "The committee had been appointed only a month before."], 0,
    "the last clause explains the ranking as a product of sequence, which the blank must have set up",
    "The paragraph's explanation of the ranking turns on comparison with a neighbour rather than with a standard, and the closing clause about the first candidate of the morning confirms it. The blank must say what was missing.",
    "The second and fourth are circumstances that explain nothing about the ranking. The third describes the candidates rather than the method, and shared preparation would not produce the pattern the paragraph describes.")

add("fb19-15",
    "The telegraph made it possible to send a message faster than a person could travel, and the first effect was not speed but separation. ____ A message and its bearer had always arrived together, so a claim and the person making it could be examined at the same time; after the telegraph, they could not. Speed was the advertised advantage, and it was real, but it was not the change that mattered most.",
    ["For the first time the words arrived without anyone standing behind them.",
     "The telegraph was expensive and used mainly by businesses, and the change it made was felt first in courts and markets.",
     "Railways spread more slowly than the telegraph did.",
     "Governments quickly took control of the new network."], 0,
    "the closing clause contrasts a claim arriving with and without its maker, which the blank must introduce",
    "The paragraph's claim is that the change was in who accompanies a message, and the two clauses of the last sentence draw the contrast exactly. The blank must state the separation in those terms.",
    "The second is about cost and users, which the argument does not need. The third compares two networks, and the fourth is about ownership; neither bears on the arrival of words without a bearer.")

add("fb19-16",
    "The vaccine was tested in a trial of ten thousand people across four countries, and the "
    "result was clear enough to stop the trial early. ____ What the trial could not say was how "
    "the vaccine would behave in the people it had excluded: the very old, the very sick and "
    "those taking other medicines, who are usually a large share of the patients a doctor "
    "actually sees.",
    ["The people in it were chosen to be as unlike patients in general as a trial can manage.",
     "The vaccine was approved in six countries within a year, and the approval rested on a population this trial had deliberately excluded.",
     "Trials of this size are expensive and rarely repeated.",
     "The four countries had similar health systems."], 0,
    "the closing clause lists the groups excluded, which the blank must have accounted for",
    "The paragraph grants a strong result and then names what it cannot cover, and the closing list of the excluded is what limits it. The blank must say that the trial's population was selected away from ordinary patients.",
    "The second is a fact about approval that the argument does not use. The third is about cost and repetition, and the fourth about similarity between countries; neither explains the limit.")

add("fb19-17",
    "The firm surveyed its customers every quarter for eleven years, at considerable expense, and acted on the results twice. ____ The survey was well designed, the samples were large and the reports were read, and the number of changes it produced in eleven years was two, which is the number one would expect from a survey designed to produce none. The reports were circulated to every department and read in the meetings where nothing was decided.",
    ["The questions were chosen so that no answer could require a decision.",
     "Customers were paid a small sum for taking part, and the reports were written as though the payments had no bearing on the answers.",
     "The survey was conducted by an outside agency.",
     "Most customers did not remember taking part."], 0,
    "the last clause says the survey was designed to produce no changes, which the blank must make plausible",
    "The paragraph's irony is a survey that worked perfectly and could not have changed anything, and its closing clause names the design as the reason. The blank must supply the property of the questions that produces that outcome.",
    "The second and third describe how the survey was run rather than what it could conclude. The fourth is about customers' memory, which affects accuracy rather than the possibility of a decision.")

add("fb19-18",
    "Every generation of scholars has complained that the young no longer read the books that matter, and the complaint is almost as old as writing. ____ What has changed is not the reading but the number of things that can be read instead, and a canon defended against abundance is defending a different position from one defended against scarcity. The complaint is older than the printing press and has survived every change in how books are made and sold.",
    ["What has not changed is that some of the young read them.",
     "Reading has declined sharply since the arrival of the screen.",
     "The canon was always a political construction.",
     "Schools should teach fewer books in greater depth."], 0,
    "the last clause contrasts a defence against abundance with one against scarcity, which the blank must set up",
    "The paragraph says the complaint is ancient and names abundance as the new condition, so the blank must hold the reading steady while the field of alternatives changes. That is what makes the final contrast work.",
    "The second contradicts 'what has changed is not the reading'. The third is a claim about the canon's origins the paragraph does not make, and the fourth is a curricular proposal.")

add("fb19-19",
    "The bridge was designed to last a hundred years and was inspected every year for sixty of "
    "them. ____ The inspections recorded the condition of the parts that had failed before, and "
    "the part that failed in the sixtieth year had never failed, so there was no record to "
    "compare it with and nothing in the file to suggest it was worth looking at.",
    ["The list of things to inspect was drawn from the list of things that had gone wrong.",
     "The bridge carried far more traffic than it was designed for, and the inspection never looked at the part that had no history.",
     "The inspecting engineers changed three times.",
     "Maintenance was suspended during two budget crises."], 0,
    "the closing clause describes a file built from past failures, which the blank must name",
    "The paragraph's explanation is that the inspection regime was derived from history, and the last clause shows the consequence for the one part with no history. The blank must state that derivation.",
    "The second would explain a failure but not the blindness to it. The third and fourth concern continuity of staff and funding, neither of which explains why the file was silent.")

add("fb19-20",
    "The committee was asked whether the scheme had worked and reported that it had reached four thousand people. ____ Four thousand was the number the scheme was funded to reach, so the report answered a question about delivery in the language of a question about effect, and both the committee and the ministry were satisfied. The distinction between a question about delivery and a question about effect is one that committees are rarely asked to keep.",
    ["Nobody asked whether reaching them had changed anything.",
     "The scheme cost more per head than comparable programmes.",
     "Most of the four thousand were already known to the agency.",
     "The committee had only six weeks to report."], 0,
    "the last clause contrasts a question about delivery with one about effect, which the blank must establish",
    "The paragraph's subject is a question quietly replaced by another, and the closing clause names the two. The blank must say which one went unasked.",
    "The second is a comparison of cost, which the paragraph does not make. The third would undercut the reach figure, and the fourth is about the time available rather than the question asked.")

add("fb19-21",
    "The first cookbooks assumed a reader who already knew how to cook, and the first "
    "dictionaries assumed a reader who already knew most of the language. ____ Both were "
    "records of the difficult case, and both became, in time, the place where a beginner looks "
    "for the ordinary, which is why a modern dictionary contains the word 'the' and a modern "
    "cookbook explains how to boil water.",
    ["Each was written for the exception rather than for the rule.",
     "Both were expensive and owned by few households.",
     "Both were compiled by a single author over many years, which is why the ordinary case is missing from both.",
     "Neither was intended for use in schools."], 0,
    "the closing clause contrasts the original purpose with the later use, which the blank must set up",
    "The paragraph's pattern is a reference work written for the hard case that later becomes the beginner's guide, and the closing examples of 'the' and boiling water show the inversion. The blank must name the original purpose.",
    "The second and fourth are facts about ownership and schools that explain nothing about the inversion. The third is an attribution, and the paragraph is about purpose, not authorship.")

add("fb19-22",
    "The experiment worked, and then it did not. ____ The first laboratory to try it reported a "
    "large effect, the next three reported none, and the field concluded that the first was "
    "wrong. It is at least as likely that the first was right and the effect is real in one "
    "setting and absent in the others, which is a finding about scope rather than about error.",
    ["The second result was read as a refutation rather than as a boundary.",
     "The first laboratory was better funded than the others, which is the explanation the field settled on and the one this paragraph doubts.",
     "Replication is the foundation of all good science.",
     "The original paper was never formally retracted."], 0,
    "the last clause offers scope as the alternative reading, which the blank must have made available",
    "The paragraph contrasts two explanations of a failed replication and argues the second has been overlooked. The blank must name the reading everyone settled on too quickly so the alternative can be set against it.",
    "The second is a fact about funding that would explain the first result rather than the interpretation of it. The third is a truism the paragraph is qualifying, and the fourth is about retraction, which never happened.")

add("fb19-23",
    "The town grew a ring of suburbs in the 1970s and a ring of retail parks in the 1990s, and "
    "the centre emptied between them. ____ The shops followed the roads and the roads followed "
    "the houses, and by the time anyone proposed a policy to bring people back the two had "
    "settled into a shape that no single decision had chosen.",
    ["Neither ring was planned with the other in view.",
     "The town's population grew by a third over the same period.",
     "The retail parks were built by a single developer.",
     "The centre was pedestrianised in 1985."], 0,
    "the last clause says the outcome was chosen by nobody, which the blank must explain",
    "The paragraph describes two developments, each reasonable on its own, producing a result nobody intended, and the closing clause draws the moral. The blank must supply the mutual blindness.",
    "The second is a demographic fact that does not explain the shape. The third and fourth are single decisions, which would contradict the claim that no single decision produced the outcome.")

add("fb19-24",
    "The orchestra played the same programme in the same hall for three nights and the reviews were progressively warmer. ____ The players were not told which night each critic attended, and the critics wrote as though they had heard three different performances, which in the sense that matters to a reader they had. The critics did not compare notes before filing, and each of them believed he had heard what he described.",
    ["Nothing about the performance changed except the audience and the expectation.",
     "The hall's acoustics were improved between the first and second nights, which is the explanation the critics themselves rejected.",
     "The soloist was unwell on the first night.",
     "Ticket prices were reduced for the third night."], 0,
    "the reviews differ while the programme did not, which the blank must state",
    "The paragraph's point is that a judgement can move while its object does not, and the closing clause grants the critics a sense in which they heard something different. The blank must hold the performance constant.",
    "The second and third supply changes to the performance, which would remove the phenomenon. The fourth is about price, which the reviews do not discuss.")

add("fb19-25",
    "The map of the flood plain was drawn from records of the worst flood in living memory and "
    "was accurate for forty years. ____ The houses built inside it in the fifth decade were "
    "outside the area the record described, because a record of what has happened contains "
    "nothing about what has not happened yet, and the worst flood since was larger than the "
    "worst flood then.",
    ["What nobody had done was ask how far the record could be extrapolated.",
     "The map was redrawn by a different agency in the third decade.",
     "Insurance companies refused to cover the new houses.",
     "The flood plain had been drained for agriculture in the nineteenth century."], 0,
    "the closing clause explains the failure as a limit of records, which the blank must name",
    "The paragraph's explanation is that a record of the past cannot bound the future, and the last clause draws that out. The blank must name the question nobody asked, which is the extrapolation.",
    "The second is a change of author that would not affect the limit. The third is a consequence the paragraph does not follow, and the fourth is a piece of history that would not explain the error.")

# --- Set 20: mixed positions --------------------------------------------------
add("fb20-11",
    "____ Neither the restaurant that has never lost a customer nor the one that has never kept "
    "one is a good business. The first has no evidence that anyone outside its founding circle "
    "would come, and the second has no evidence that anyone would stay. What a firm knows is "
    "what it has paid for in failure, and a firm that has paid for nothing knows nothing.",
    ["A business learns from its mistakes and from almost nothing else.",
     "Restaurants fail more often than most new businesses.",
     "Customer loyalty is worth more than customer acquisition.",
     "Small firms retain customers better than large ones, and the lesson is one that only the customers can teach."], 0,
    "the closing sentence makes knowledge a purchase with a price, which the two restaurants illustrate",
    "The paragraph's claim is that understanding comes from having been wrong, and the two extremes show a firm that has never been tested. The opening must state that learning comes from error.",
    "The second is a statistic the argument does not need. The third and fourth are claims about retention and firm size, neither of which is the point about what a failure buys.")

add("fb20-12",
    "A question asked in a survey is a constraint on the answer, and the constraint is invisible "
    "in the data it produces. ____ The respondent who is offered four reasons for leaving a job "
    "gives one of the four, and the researcher who reads the table sees a population whose "
    "reasons were among those four. Nothing in the numbers records the person who left for a "
    "reason nobody had thought to offer.",
    ["What the options leave out cannot appear as a category.",
     "Surveys are less reliable than interviews for this reason.",
     "Most respondents answer quickly and without much thought.",
     "Large samples correct for the limits of the question."], 0,
    "the closing clause is about a reason nobody offered, which the blank must have made impossible to record",
    "The paragraph's point is that the instrument's categories bound what can be counted, and the unrecorded person is the demonstration. The blank must say that what is not offered cannot appear.",
    "The second compares two methods, which the paragraph does not. The third is about how respondents behave, and the fourth is false in a way the paragraph's own argument exposes.")

add("fb20-13",
    "Every institution produces two descriptions of itself: the one it publishes and the one its staff use when talking to each other. ____ The gap widens when the published account is used to judge the staff, because then the only safe thing to say in public is the published account, and the working knowledge goes underground. The gap between them is not a measure of dishonesty; it is a measure of how much an institution needs its staff to believe.",
    ["Neither is a lie; they are instruments with different jobs.",
     "The published account is usually written by the communications department.",
     "Staff should be encouraged to speak more openly in public.",
     "Most institutions publish far more than they need to."], 0,
    "the closing sentence measures a gap between the two accounts, which the blank must have established as a normal state",
    "The paragraph is about a distance between two accurate accounts, and its last sentence describes that distance growing under pressure. The blank must present the two as legitimate and distinct rather than as true and false.",
    "The second is about who drafts the document, which explains nothing about the gap. The third is a recommendation, and the fourth a claim about volume; neither sets up the widening.")

add("fb20-14",
    "A library that buys only what its readers ask for will not have what they need, because "
    "the request comes from a reader who already knows the book exists. ____ The collection "
    "that is only a mirror of demand becomes, over time, a smaller collection, since each "
    "purchase teaches the reader what is available and nothing teaches the reader what is not.",
    ["Somebody has to buy the book nobody has heard of yet.",
     "Libraries should survey their readers more often.",
     "Most readers ask for novels rather than for reference works.",
     "Interlibrary loans have made local collections less important."], 0,
    "the closing clause says nothing teaches the reader what is not there, which the blank must have named as the risk",
    "The paragraph's argument is that demand cannot generate the unfamiliar, and the last clause describes the shrinking that follows. The blank must supply the missing function of buying beyond demand.",
    "The second would strengthen the mechanism the paragraph criticises. The third is a claim about which subjects readers request, and the fourth about loans, neither of which addresses the unfamiliar.")

add("fb20-15",
    "The best evidence that a policy worked is a comparison with what would have happened "
    "without it, and that comparison is never available. ____ A fall in the rate after a new "
    "law is consistent with the law working and with the rate having been about to fall anyway, "
    "and no amount of data from after the law can settle which of the two it was.",
    ["What is observed is the world after the change and not the world instead of it.",
     "Policies are usually evaluated by the departments that introduced them, which is one reason the comparison is never commissioned.",
     "Randomised trials should be used for all public policy.",
     "Most laws are passed without any evaluation at all."], 0,
    "the closing clause says data from after cannot settle the question, which the blank must explain",
    "The paragraph's subject is a missing counterfactual, and the last clause states that no later observation supplies one. The blank must say exactly what was not observed.",
    "The second is about who evaluates, which is a different problem. The third is a recommendation, and the fourth a complaint about practice rather than about what can be known.")

add("fb20-16",
    "The two accounts of the meeting were written on the same evening by two people in the same room and they disagree about who spoke first. ____ Neither is lying and neither is right, because the question they were asked was what happened, and what each of them has is what happened where they were sitting. Two honest witnesses to the same event routinely disagree, and the disagreement is evidence about position rather than about honesty.",
    ["What a witness records is what a witness noticed.",
     "Minutes of meetings should be circulated for correction.",
     "One of the two must have been more attentive than the other.",
     "Meetings are a poor way to reach decisions."], 0,
    "the last clause locates the difference in where each was sitting, which the blank must have set up",
    "The paragraph's explanation is that observation is positional, and the closing clause says so directly. The blank must make noticing the content of a record.",
    "The second is a procedure, and the third contradicts the paragraph's claim that neither is right. The fourth is an opinion about meetings the sentences never argue.")

add("fb20-17",
    "A building is designed for the climate of the year it is built in, and it stands for eighty years. ____ The glass that kept a south-facing office warm in 1970 makes it uninhabitable in a summer fifty years later, and the correction is not a window but a different building, which is not a correction anyone can make. Nobody designs a building for the climate of 2060, and nobody demolishes one because the climate of 2020 has arrived early.",
    ["The assumptions it was built on will be wrong for most of its life.",
     "Modern buildings are cheaper to cool than older ones.",
     "Architects should design for the worst case rather than the average.",
     "Most buildings are demolished long before eighty years."], 0,
    "the glass example shows an assumption that was right and became wrong, which the blank must generalise",
    "The paragraph's claim is about the ratio between the life of a structure and the life of the conditions it was designed for, and the closing clause draws the consequence. The blank must state that the assumptions will not last.",
    "The second is a comparison the paragraph does not make. The third is a design rule that would not solve a changing climate, and the fourth contradicts the eighty years the paragraph is about.")

add("fb20-18",
    "The word 'natural' does most of its work in arguments about food, and it does the work by being unclear. ____ A substance can be natural and lethal, synthetic and safe, and the label will be read as a claim about safety by everyone who sees it, whatever the writer intended. A word that names an origin is heard as a word that delivers a verdict, and the two meanings are not the same.",
    ["What it names is an origin, and what it is heard as is a verdict.",
     "Natural foods are usually more expensive than processed ones, which has nothing to do with the gap this paragraph is describing.",
     "Regulators should ban the word from packaging.",
     "Most consumers cannot define the word when asked."], 0,
    "the closing clause separates what the writer intended from what the reader hears, which the blank must set up",
    "The paragraph's claim is a gap between the word's literal content and its received meaning, and the lethal-and-safe example shows the gap. The blank must name both sides.",
    "The second is a price comparison the argument does not need. The third is a regulatory proposal, and the fourth is about definitions rather than about what the word is heard to mean.")

add("fb20-19",
    "A referee sees one incident and a video sees all of them. ____ The camera has not made judgement easier; it has moved the argument from whether something happened to which of forty replays counts, and the second question is harder because it has no end. The camera records everything within its frame and nothing outside it, and the frame is chosen by whoever set the camera up.",
    ["What it has done is replace a scarcity of evidence with an excess of it.",
     "Referees should be replaced by technology wherever possible.",
     "Video reviews take longer than most spectators will tolerate, which is a complaint about the new argument rather than about the old one.",
     "Camera angles can be more misleading than a referee's view."], 0,
    "the closing clause moves the argument to 'which of forty replays', which the blank must explain",
    "The paragraph's point is that more evidence creates a different problem rather than an easier one, and the last clause names the change. The blank must supply the exchange of scarcity for excess.",
    "The second is a proposal the paragraph does not make. The third is about duration, and the fourth contradicts the paragraph's claim that the camera sees all the incidents.")

add("fb20-20",
    "A diagnosis names a category and the category decides the treatment, and both decisions are made under uncertainty that does not go away when the name is given. ____ The patient who is told he has a condition hears a fact, and the doctor who has just assigned a probability to a set of symptoms has told him a decision. A category is a decision that has been given the grammar of a fact, and the grammar is what the patient hears.",
    ["The name sounds like a discovery and functions as a choice.",
     "Diagnostic errors are more common than most doctors admit.",
     "Patients should be told the probability rather than the name.",
     "Medical categories are revised every few years."], 0,
    "the closing clause contrasts a fact heard with a decision given, which the blank must set up",
    "The paragraph's claim is that a label is an act of classification read as an act of discovery, and its last sentence states both sides. The blank must name the mismatch.",
    "The second is a claim about error rates the sentences do not make. The third is a communication recommendation, and the fourth is about revision, neither of which is the point about what a name is.")

add("fb20-21",
    "The first railways carried coal and the passengers were an afterthought, accommodated in trucks that had been built for something else. ____ The carriage with windows, seats and a timetable was invented when it became clear that the people were not a by-product of the freight but a business of their own. The trucks were built for coal, and the first passengers were carried in them because the trucks were going that way anyway.",
    ["What changed was not the vehicle but the assumption about who the customer was.",
     "Railway travel was dangerous in its first decades.",
     "Freight remained more profitable than passengers for a century, which is why the carriage was such a long time arriving.",
     "The first timetables were printed by private companies."], 0,
    "the last clause distinguishes a by-product from a business, which the blank must name as the change",
    "The paragraph's subject is a shift in who the customer was taken to be, and the closing clause states it. The blank must locate the change in the assumption rather than in the equipment.",
    "The second and third are facts about safety and profitability the argument does not use. The fourth is about who printed timetables, which is a detail the paragraph's claim does not rest on.")

add("fb20-22",
    "A list of the ten best novels is a harmless amusement until it is used to decide what gets taught, and then it becomes a description of a culture's memory. ____ The list was a recommendation and it functions as a boundary, and the books left off it do not merely go unread; they stop being candidates. A recommendation can be ignored and a boundary cannot, and the difference between the two is what the paragraph is about.",
    ["The trouble is not the list but the promotion of a list to a curriculum.",
     "Lists of this kind are usually compiled by critics rather than by readers.",
     "Students should read widely rather than from a fixed list.",
     "Most of the novels on such lists were written in the nineteenth century."], 0,
    "the closing clause describes a recommendation becoming a boundary, which the blank must name",
    "The paragraph's argument is about a change of function rather than a change of content, and the closing clause states it. The blank must make the promotion the problem.",
    "The second is an attribution the argument does not need. The third is a curricular recommendation, and the fourth is a claim about the lists' contents rather than about their use.")

add("fb20-23",
    "A city keeps the records that its departments were required to keep, and the requirement was written when the departments were smaller. ____ The file that would explain a decision often exists as a note in someone's drawer, and the file that was formally required records that the decision was taken, which was never in doubt. The requirement was written for departments that kept a dozen files a year, and it has never been rewritten since.",
    ["What is preserved is what was once auditable, not what is now interesting.",
     "Most municipal records are now kept electronically.",
     "Cities employ more record-keepers than they did a century ago, and the records they keep are of a different kind.",
     "Records are frequently lost when administrations change."], 0,
    "the last clause contrasts a formal record of a decision with an explanation of it, which the blank must set up",
    "The paragraph's point is that a record system preserves the auditable trace rather than the reason, and the closing clause gives both kinds of document. The blank must name the mismatch between what was required and what is wanted.",
    "The second is about media, which changes nothing in the argument. The third is about staffing, and the fourth about loss rather than about what survives.")

add("fb20-24",
    "The advice column and the medical textbook answer different questions and are read by people who cannot always tell them apart. ____ The column tells one reader what to do on Tuesday; the textbook tells no one in particular what is true on average, and the reader who applies the average to himself has made a category mistake with consequences. The column answers a question the reader has; the textbook answers a question the reader may not yet be able to ask.",
    ["One speaks to a person in a situation and the other speaks about a population.",
     "Advice columns are more widely read than textbooks.",
     "Newspapers should employ qualified doctors to write their columns, which would improve the advice and not the confusion about what kind it is.",
     "Most medical advice in newspapers is inaccurate."], 0,
    "the closing clause contrasts one reader with no one in particular, which the blank must name",
    "The paragraph's distinction is between the particular and the general as objects of advice, and the closing clause states the mistake of substituting one for the other. The blank must supply the contrast.",
    "The second is about circulation and the third about qualifications, neither of which is the distinction. The fourth is a claim about accuracy that the paragraph does not make; its point is about kind, not error.")

add("fb20-25",
    "The trouble with advice is that it is usually given by someone for whom it worked, which is the one qualification it cannot have. ____ The survivor of a risky career recommends the risk, and the thousand who took it and did not survive are not writing columns, so the recommendation is a selection and not a finding. The advice is sincere, and its sincerity is exactly what makes it hard to argue with.",
    ["What the adviser knows is his own case and not the class of cases he belongs to.",
     "Most advice is ignored and that is usually for the best.",
     "Successful people are poor judges of their own success.",
     "Advice should be based on evidence rather than on experience, which is easy to say and hard to do in a column about one's own life."], 0,
    "the closing clause calls the recommendation a selection, which the blank must set up",
    "The paragraph's point is a selection effect, and the closing clause names it. The blank must say what the adviser has access to, which is a single case rather than the class.",
    "The second is a claim about how advice is received, not given. The third is close but asserts a judgement about people rather than about what they can know, and the fourth is a recommendation the paragraph stops short of making.")

# --- Set 24: paragraph completion, mixed positions ---------------------------
# The five sets the shelf needs for this shape. Each paragraph is about eighty
# words, the blank falls wherever the argument needs it, and the distractors are
# true statements about the same subject that make a different move - which is how
# the 27 paragraph items in the eight papers are built.
add("fb24-01",
    "____ A telephone call and a letter carry the same words and are not the same message. "
    "The call obliges both parties to be present, which makes it a claim on the other person's "
    "time; the letter obliges nobody, which is why it can be put aside and taken up again later. The medium has decided "
    "the obligation before a word is spoken or written.",
    ["A medium of communication carries a social demand as well as a content.",
     "Letters are taken more seriously than telephone calls.",
     "The telephone was initially considered rude to use in company, which is a judgement about the demand rather than about the words.",
     "Written records are more reliable than spoken ones."], 0,
    "the closing sentence locates the obligation in the medium rather than in the words",
    "The paragraph's claim is that the channel fixes what one party owes the other, and the call and the letter are the demonstration. The opening must name that second thing a medium carries.",
    "The second ranks the two rather than distinguishing them, and the third reports a historical etiquette that the paragraph never mentions. The fourth is about reliability, which is a different property from obligation."),

add("fb24-02",
    "A queue is a way of allocating a scarce thing without deciding who deserves it. ____ The queue settles the question by accident of arrival and lets everyone pretend that nobody chose, which is why it survives in places where an explicit rule would be rejected on sight. Nobody is refused and nobody is chosen, which is the whole of its political appeal.",
    ["It is a decision that has been arranged to look like an absence of decision.",
     "Queues are more efficient than appointments.",
     "People dislike waiting more than they dislike being refused, which is why the queue survives as a way of refusing them.",
     "Queues form wherever demand exceeds supply."], 0,
    "the closing clause contrasts an accident of arrival with a choice somebody made, which the blank must set up",
    "An allocation that pretends not to be one, and so survives where a rule would not, is what the four sentences describe. The blank must name the disguise.",
    "The second is a comparison the paragraph does not make. The third is a claim about preferences, and the fourth is the condition for a queue rather than an account of what a queue does."),

add("fb24-03",
    "The census asked how many people lived in the house and the answers were entered as a number. ____ The household of eleven was recorded as nine because two lodgers were sleeping in the shed, and the return was complete and accurate by the standard the form set. The form asked one question and the household had several answers to it.",
    ["What the form could not record was the shape of the household.",
     "The census was conducted in the winter of that year.",
     "Two lodgers were common in households of that size.",
     "The enumerator was paid by the return rather than by the visit, and the return was complete by the standard it was paid against."], 0,
    "the closing clause calls the return complete by the form's own standard, which the blank must explain",
    "The paragraph's irony is a count that is right by its own rule and wrong about the world, and the shed is the demonstration. The blank must locate the limit in the category rather than in the enumerator.",
    "The second and third are circumstances the argument does not use, and the third in particular would explain the household rather than the record. The fourth blames the enumerator, whom the last clause exonerates."),

add("fb24-04",
    "The two reports describe the same fire and disagree about the floor it began on. ____ Neither witness was lying, and the question each was asked was where the smoke was when they first saw it, which is a question about where each of them was standing at the time. Two accounts of one event can be honest and irreconcilable at the same time.",
    ["What each of them recorded was an observation taken from a position.",
     "The building's floor plan was inaccurate.",
     "One witness was closer to the building than the other.",
     "The fire service report should have settled the question."], 0,
    "the closing clause turns on where each witness was standing, which the blank must make the point",
    "The paragraph's explanation is positional rather than moral, and the closing clause says so. The blank must convert the disagreement into a record of position.",
    "The second is about the plan rather than the accounts, and the third explains a difference in view by distance rather than by position. The fourth is a remedy for a question the paragraph is showing cannot be answered that way."),

add("fb24-05",
    "Every forecast is a statement about a range and every headline is a statement about a point. ____ The range is what the forecaster published and the point is what the reader remembers, and the reader then blames the forecaster for the point he never wrote. A range and a point are different objects, and only one of them fits in a headline.",
    ["The distance between the two is where most of the argument about forecasts takes place.",
     "Forecasters are usually more accurate than the public believes, which is a defence that does not answer the question of the range.",
     "Newspapers should print the full range in every report.",
     "Public understanding of statistics has declined."], 0,
    "the last clause separates what was published from what was remembered, which the blank must set up",
    "The paragraph's subject is the gap between a range and a point, and its closing clause describes the blame that crosses it. The blank must name that gap as the place where the disagreement happens.",
    "The second is a defence of forecasters that the paragraph is not making. The third is a rule for newspapers, and the fourth is a claim about the public that the sentences do not test."),

add("fb24-06",
    "The map showed the flood plain as it had been in the wettest year on record. ____ The houses built inside it in the fifth decade were outside the area the record described, because a record of what has happened contains nothing about what has not happened yet. A map drawn from memory is a map of the past and is trusted as a map of the future.",
    ["What it could not show was the flood that had not arrived.",
     "The map was redrawn by a different agency twenty years later.",
     "Lenders grew nervous about the new streets and raised the premium on every one of them.",
     "The flood plain had been drained for farming in the previous century, which is why the older record showed no flood there at all."], 0,
    "the closing clause is about a record's silence on the future, which the blank must name",
    "The paragraph's explanation is that a record can only bound what it has seen, and the houses show the consequence. The blank must state that limit.",
    "The second is a change of author that leaves the limit intact. The third is a consequence the paragraph does not follow, and the fourth is a piece of history that would not explain the error."),

add("fb24-07",
    "A library that bought only what its readers asked for would slowly stop being useful. ____ "
    "The request comes from someone who already knows the book exists, so a collection built "
    "from requests is a collection built from what its readers have already heard of, and each "
    "purchase teaches them what is available and nothing in the process teaches them what is not there at all.",
    ["Somebody has to buy the book that nobody has asked for.",
     "Libraries should survey their readers every year.",
     "The novels are what disappear from the shelves while the reference works sit untouched.",
     "Interlibrary loans have made local collections less important, which is a separate argument from the one about the unfamiliar book."], 0,
    "the closing clause says nothing teaches the reader what is not there, which the blank must have named as the gap",
    "The paragraph's argument is that demand cannot produce the unfamiliar, and the last clause describes the shrinking that follows. The blank must supply the missing function.",
    "The second strengthens the mechanism the paragraph is criticising. The third is a claim about which subjects readers request, and the fourth about loans; neither addresses the unfamiliar."),

add("fb24-08",
    "The referee saw one incident and the camera saw all of them. ____ The camera has not settled the argument; it has moved it from whether something happened to which of forty replays counts, and the second question is harder because it has no natural end. More evidence is not the same thing as less argument, and the paragraph below is about the difference.",
    ["What it changed was the kind of disagreement rather than the amount of it.",
     "Referees should be replaced by technology wherever it is available, which is the conclusion the paragraph is at pains to avoid.",
     "Video reviews take longer than most spectators will tolerate.",
     "Camera angles can mislead more than a referee's view."], 0,
    "the closing clause names a change of kind rather than a reduction, which the blank must state",
    "The paragraph's point is that more evidence produced a different problem rather than an easier one, and the last clause says so. The blank must supply that substitution.",
    "The second is a proposal the paragraph does not make. The third is about duration, and the fourth contradicts the claim that the camera sees every incident."),

add("fb24-09",
    "The first clinical trial that stopped early did so because the result was too good to continue withholding the treatment. ____ Every later trial that stopped early did so for the same reason, and the published record is now a record of trials that stopped early, which is not the same thing as a record of treatments that work. The rule is right and its consequence for the literature is not, and the two facts sit together awkwardly.",
    ["That is a rule about ethics, and it has an effect on what gets published.",
     "Early stopping is always the correct decision in a trial, which is true of the trial and has consequences for the literature.",
     "Most trials run to their planned end without incident.",
     "Patients in trials are usually paid for taking part."], 0,
    "the closing clause turns an ethical rule into a bias in the published record, which the blank must connect",
    "The paragraph traces one rule to its consequence for what the literature contains, and its last clause names the difference. The blank must hold the ethics and the bias together.",
    "The second overstates a claim the paragraph is qualifying. The third describes trials that do not appear in the record the paragraph is discussing, and the fourth is irrelevant to it."),

add("fb24-10",
    "The city had counted the number of reported crimes for thirty years and the number had "
    "fallen every year for the last ten. ____ The count came from reports, the reports came "
    "from callers, and the number of callers had fallen faster than the number of crimes, "
    "which nobody had thought to check because the figure was the only one available.",
    ["Nobody had asked what the numerator was a proportion of.",
     "The police had been given more resources over the same period, which is the explanation the city reached for and the one the paragraph doubts.",
     "Crime is falling in most comparable cities.",
     "Reporting a crime has become easier since the telephone."], 0,
    "the closing clause says the figure was the only one available, which the blank must explain the need for",
    "The paragraph's complaint is a count without a denominator, and the callers show why the numerator moved. The blank must name the missing comparison rather than the missing data.",
    "The second would explain a fall rather than the measurement of it. The third is a comparison between cities the paragraph does not make, and the fourth is about the means of reporting rather than the rate."),

add("fb24-11",
    "Every institution has a published account of itself and a working account its staff use with each other. ____ Neither is a lie, and the distance between them grows whenever the published account is used to judge the staff, because then the only safe thing to say in public is the published account. The published account is written for the outside and the working account is written for the inside, and each is true where it is used.",
    ["They are two instruments with different jobs, and each is accurate in its own place.",
     "The published account is usually written by the communications department, which is a fact about authorship and not about the gap.",
     "Staff should be encouraged to speak more openly.",
     "Most institutions publish more than they need to."], 0,
    "the closing clause measures a distance between two accounts, which the blank must establish as normal",
    "The paragraph is about a gap between two accurate accounts and what pressure does to it. The blank must present them as instruments rather than as truth and falsehood.",
    "The second explains nothing about the gap. The third is a recommendation, and the fourth a claim about volume; neither sets up the widening."),

add("fb24-12",
    "The interview measures how a person behaves in an interview, which is a narrow skill and a real one. ____ A candidate who is fluent under questioning may be fluent and wrong, and a candidate who is slow may be slow and careful. The interview is then read as a measure of the person. The candidate who does well under questioning is being measured on the thing the interview can see.",
    ["The mistake is in what is inferred from it, not in what it measures.",
     "A work sample would measure the thing the interview is being credited with measuring.",
     "Interviewers are biased towards candidates like themselves, which is a different fault from the one the two candidates illustrate.",
     "Fluency predicts success better than qualifications do."], 0,
    "the closing clause describes an inference, which the blank must locate as the fault",
    "The paragraph grants the interview its real measurement and objects to what is read from it, and the two candidates show fluency and care coming apart. The blank must name the inference.",
    "The second is a remedy for a fault the paragraph has not yet named. The third is a claim about bias, and the fourth asserts what the examples are designed to deny."),

add("fb24-13",
    "A word that names an origin is heard as a word that delivers a verdict. ____ A substance can be natural and lethal, synthetic and safe, and the label will be read as a claim about safety by everyone who sees it, whatever the writer intended. The word names where a thing came from and it is heard as a statement about whether the thing is good for you.",
    ["The gap between the two is what does the persuading.",
     "Natural foods are usually more expensive than processed ones, which is a fact about price and not about what the word is heard to mean.",
     "The word should be struck from the packet and the ingredient named instead.",
     "Ask a shopper what the word means and the answer describes a feeling rather than an origin."], 0,
    "the closing clause separates what a writer intended from what a reader hears, which the blank must set up",
    "The paragraph's claim is a gap between the word's content and its received meaning, and the lethal-and-safe example demonstrates it. The blank must name that gap as the source of the effect.",
    "The second is a price comparison the argument does not need. The third is a proposal, and the fourth is about definitions rather than about what the word is heard to mean."),

add("fb24-14",
    "The archive kept every file its departments were required to keep, and the requirement was written when the departments kept a dozen files a year. ____ The file that would explain a decision survives as a note in somebody's drawer, and the file that was required records that the decision was taken, which was never in doubt. The requirement was written to make spending auditable, and auditability is not the same as explanation.",
    ["What is preserved is what was once auditable rather than what is now interesting.",
     "The registers are digital now, and the requirement that governs them is still written for paper.",
     "Cities employ more record-keepers than they did a century ago, and the requirement has never been rewritten to say what any of them are for.",
     "Every change of administration takes a box of files with it and returns none of them."], 0,
    "the last clause sets a record of a decision against an explanation of it, which the blank must have divided",
    "The paragraph's point is that a system preserves the trace it was designed to audit rather than the reason anyone would want. The blank must name that mismatch.",
    "The second is about media and changes nothing here. The third is about staffing, and the fourth about loss rather than about what survives."),

add("fb24-15",
    "The two costs had moved together for most of a century, and nobody had thought of them as separate things. ____ The change is not that messages became cheaper but that the receiver stopped paying, and an inbox that costs the sender nothing is a different institution from a postbox that costs the sender a stamp. The sender had paid and the receiver had paid, and the two payments were part of the same bargain.",
    ["Then they came apart, and the sender's fell faster than the receiver's.",
     "Postal services were nationalised in most countries during that century, which is a fact about ownership and not about who paid for the message.",
     "People now receive more messages than they can read.",
     "The volume of writing has risen enormously and the standard of it has not risen with the volume."], 0,
    "the closing clause contrasts a sender who pays nothing with one who pays a stamp, which the blank must have separated",
    "The paragraph's subject is the divergence of two costs that had travelled together, and its last sentence compares two institutions built on different payers. The blank must record the split.",
    "The second is a fact about ownership the argument does not use. The third is an effect the paragraph explains rather than asserts, and the fourth is a judgement about quality."),

add("fb24-16",
    "A recommendation can be ignored and a boundary cannot. ____ A list of ten good novels is harmless until it decides what is taught, and then the books left off it do not merely go unread; they stop being candidates for anybody at all. A list that is only a recommendation can be argued with, and a list that decides what is taught cannot be argued with at all.",
    ["What changes when a list is adopted is its function, not its contents.",
     "Lists of this kind are usually compiled by critics.",
     "A syllabus built from a list teaches the list rather than the habit of reading.",
     "Most novels on such lists were written in the nineteenth century, which is a fact about their contents and not about their function."], 0,
    "the closing clause describes a change of function, which the blank must name",
    "The paragraph's argument is about a document acquiring authority rather than about what is on it, and the last clause states the consequence. The blank must make function the subject.",
    "The second is an attribution the argument does not need. The third is a curricular recommendation, and the fourth is a claim about contents rather than use."),

add("fb24-17",
    "A diagnosis names a category, and the category decides the treatment, and both decisions are made under uncertainty that does not disappear when the name is given. ____ The patient who is told he has a condition hears a fact; the doctor who has just assigned a probability to a set of symptoms has told him a decision. A category is a decision that has been given the grammar of a fact, and the grammar is what the patient hears.",
    ["The name sounds like a discovery and works as a choice.",
     "The error rate in diagnosis is higher than the profession's own figures allow for.",
     "Patients should be told the probability rather than the name, which is a proposal that presupposes everything this paragraph is arguing.",
     "The categories in the manual are rewritten on a cycle of roughly a decade."], 0,
    "the closing clause contrasts a fact heard with a decision given, which the blank must have set up",
    "The paragraph's claim is that a label is classification read as discovery, and its last sentence states both sides. The blank must name the mismatch.",
    "The second is a claim about error rates the sentences do not make. The third is a communication recommendation, and the fourth is about revision; neither is the point about what a name is."),

add("fb24-18",
    "The advice column and the medical textbook answer different questions, and are read by people who cannot always tell them apart. ____ The column tells one reader what to do on Tuesday; the textbook tells no one in particular what is true on average, and the reader who applies the average to himself has made a category mistake. The column answers a question the reader has; the textbook answers a question the reader may not yet be able to ask.",
    ["One speaks to a person in a situation, the other about a population.",
     "The column reaches a million readers and the textbook reaches the students in one course.",
     "Newspapers should employ qualified doctors to write their columns, which would not change the difference between the two kinds of answer.",
     "The medical claims in the popular press are wrong more often than they are right."], 0,
    "the closing clause contrasts one reader with no one in particular, which the blank must name",
    "The paragraph's distinction is between the particular and the general as objects of advice, and the closing clause states the cost of confusing them. The blank must supply the contrast.",
    "The second is about circulation and the third about qualifications, neither of which is the distinction. The fourth is a claim about accuracy the paragraph does not make; its point is about kind."),

add("fb24-19",
    "The trouble with advice is that it comes from someone for whom it worked, which is the one qualification it cannot carry. ____ The survivor of a risky career recommends the risk, and the thousand who took it and did not survive are not writing columns, so the recommendation is a selection and not a finding. The advice is sincere, and its sincerity is what makes it hard to argue with.",
    ["What the adviser knows is his own case, not the class of cases he belongs to.",
     "Most advice is ignored, which is usually for the best.",
     "The people who did well cannot see the ones who did the same thing and did not.",
     "Advice should rest on evidence rather than on experience, which is a rule the adviser in this paragraph cannot possibly follow."], 0,
    "the closing clause calls the recommendation a selection, which the blank must set up",
    "The paragraph's point is a selection effect, and the closing clause names it. The blank must say what the adviser has access to, which is a single case.",
    "The second is about how advice is received rather than given. The third asserts a judgement about people instead of about what they can know, and the fourth is a recommendation the paragraph stops short of making."),

add("fb24-20",
    "A building is designed for the climate of the year it goes up and stands for eighty years. ____ The glass that kept a south-facing office warm in 1970 makes it uninhabitable in a summer fifty years later, and the correction is not a window but a different building. Nobody designs a building for the climate of 2060, and nobody pulls one down because the climate of 2020 came early.",
    ["The assumptions it was designed around will be wrong for most of its life.",
     "The newer stock is better sealed and costs less to keep at a steady temperature.",
     "Architects should design for the worst case rather than the average, which is a rule that has nothing to say about a climate that moves.",
     "The average commercial building is pulled down in under forty years."], 0,
    "the glass example is an assumption that was right and became wrong, which the blank must generalise",
    "The paragraph's claim is about the ratio between a structure's life and the life of the conditions it was built for. The blank must state that the assumptions will not hold.",
    "The second is a comparison the paragraph does not make. The third is a design rule that would not answer a changing climate, and the fourth contradicts the eighty years."),

add("fb24-21",
    "The first railways carried coal, and the passengers were carried in the trucks because the trucks were going that way. ____ The carriage with windows, seats and a timetable was invented when it became clear that the people were not a by-product of the freight but a business of their own. The trucks were built to carry coal, and the people rode in them because the trucks were going that way in any case.",
    ["The rolling stock was the same and the idea of a passenger was not.",
     "The early lines killed a great many people, and the safety record improved only slowly.",
     "Freight remained more profitable than passengers for a century, which is why nobody built a carriage until the passengers became a business.",
     "The companies printed their own schedules and sold them at the station door."], 0,
    "the closing clause distinguishes a by-product from a business, which the blank must name as the change",
    "The paragraph's subject is a shift in who the customer was taken to be, and the closing clause states it. The blank must locate the change in the assumption rather than the equipment.",
    "The second and third are facts about safety and profitability the argument does not use. The fourth is a detail the paragraph's claim does not rest on."),

add("fb24-22",
    "The best evidence that a policy worked is a comparison with what would have happened without it, and that comparison is never available. ____ A fall in the rate after a new law is consistent with the law working and with the rate having been about to fall anyway. A rate that falls after a law is passed has fallen in a world where the law exists, and that is the only world anyone can see.",
    ["What is observed is the world after the change, never the world instead of it.",
     "Policies are usually evaluated by the departments that introduced them, which is a fact about who is looking and not about the counterfactual.",
     "Every policy should be tested by random assignment before it is rolled out nationally.",
     "The great majority of statutes are never assessed for whether they did what they claimed."], 0,
    "the closing clause sets two readings against each other, which the blank must explain the impossibility of separating",
    "The paragraph's subject is a missing counterfactual, and the last clause shows that later observation cannot supply it. The blank must say exactly what was not observed.",
    "The second is about who evaluates, which is a different problem. The third is a recommendation, and the fourth a complaint about practice rather than about what can be known."),

add("fb24-23",
    "The contract was awarded to the firm that had done the work before, and the tender had been written by someone who knew the firm's methods. ____ Nothing improper had happened, and the document had been drafted to describe the job rather than the contractor, which is a distinction that survives only if nobody already knows who will win. The tender was written by an engineer who had spent a decade working alongside the firm that went on to win it.",
    ["What made the outcome predictable was the vocabulary rather than the dealing.",
     "The firm was the cheapest of the four that tendered.",
     "Tendering is a costly process for small firms.",
     "The contract should have been put out again the following year, which would have been a remedy applied after the wording had done its work."], 0,
    "the closing clause says the document described the job rather than the contractor, which the blank must build on",
    "The paragraph's claim is that a fair process can have a foregone outcome because of how the requirement was worded. The blank must locate the prediction in the language.",
    "The second is about price and would explain the award differently. The third is about cost to bidders, and the fourth is a recommendation the paragraph does not make."),

add("fb24-24",
    "The two histories agree about what happened, differ about why, and contradict each other about what it meant. ____ A reader who wants the sequence can use either, a reader who wants the cause must choose, and a reader who wants the lesson has to decide which of the two he believes about the cause first. A history can be right about the sequence, uncertain about the cause and wrong about the lesson, all at once.",
    ["That division of labour is what makes both of them usable rather than one of them wrong.",
     "Historians rarely agree about anything for long.",
     "The later history is the more reliable of the two.",
     "Readers should be given the documents and left to judge, which is a proposal that ignores how much of the sequence the documents settle."], 0,
    "the three uses in the closing sentence divide the two books by what they can supply",
    "The paragraph shows a division of labour across three questions and then allocates readers to them. The blank must present that division as the reason both books stand.",
    "The second is a general remark the paragraph is refining. The third ranks the two, which the closing clause declines to do, and the fourth is a proposal about publishing."),

add("fb24-25",
    "The inspection recorded the condition of the parts that had failed before, and it did so consistently for sixty years. ____ The part that failed in the sixtieth year had never failed, so there was no record to compare it with and nothing in the file to suggest it was worth looking at. The inspection was designed around the record of what had gone wrong, and it was thorough within that design.",
    ["What the file measured was the history of failure and not the risk of it.",
     "The bridge carried far more traffic than it was designed for.",
     "The inspecting engineers changed three times over those years, and each of them inherited the file exactly as the last had left it.",
     "Two rounds of cuts stopped the work for eighteen months and the file records neither."], 0,
    "the closing clause describes a file silent about the one part with no history, which the blank must explain",
    "The paragraph's explanation is that the inspection regime was derived from the record of what had gone wrong. The blank must name that derivation as the limit.",
    "The second would explain a failure but not the blindness to it. The third and fourth concern continuity of staff and funding, neither of which explains why the file said nothing."),

SETS = [
    {'id': 'fill-blank-17', 'title': 'Paragraph Completion 17',
     'subtitle': 'The missing sentence opens the paragraph',
     'note': 'Twenty-five paragraphs of about eighty words with the blank at the start, so the missing sentence is the thesis the rest of the paragraph works out. The distractors are true statements on the same subject that make a different move, which is how the papers build these items.',
     'durationMin': 25,
     'ids': ['fb17-%02d' % i for i in range(1, 26)]},
    {'id': 'fill-blank-18', 'title': 'Paragraph Completion 18',
     'subtitle': 'The missing sentence is a link in the argument',
     'note': 'Twenty-five more with the blank in the middle. What decides the item is the sentence on each side of the gap: the blank has to be the step that turns the first into the second, which is why an option that is true but argues the wrong way fails.',
     'durationMin': 25,
     'ids': ['fb18-%02d' % i for i in range(1, 26)]},
    {'id': 'fill-blank-19', 'title': 'Paragraph Completion 19',
     'subtitle': 'The missing sentence closes the paragraph',
     'note': 'Twenty-five with the blank at the end. Each paragraph reports a set of facts and the closing sentence is what those facts add up to, so the options are rival conclusions rather than rival facts.',
     'durationMin': 25,
     'ids': ['fb19-%02d' % i for i in range(1, 26)]},
    {'id': 'fill-blank-20', 'title': 'Paragraph Completion 20',
     'subtitle': 'Three positions, mixed',
     'note': 'Twenty-five more with the blank at the opening, in the middle or at the close, in no fixed order, which is how the papers present them. The first task is to work out what job the missing sentence has before judging which sentence does it.',
     'durationMin': 25,
     'ids': ['fb20-%02d' % i for i in range(1, 26)]},

    {'id': 'fill-blank-24', 'title': 'Paragraph Completion 24',
     'subtitle': 'The five sets the shape needs',
     'note': 'Twenty-five paragraphs of about eighty words with the blank falling wherever the argument needs it. Each distractor is a true statement about the same subject that makes a different move, so the item turns on the job the missing sentence has to do.',
     'durationMin': 25,
     'ids': ['fb24-%02d' % i for i in range(1, 26)]},
]

# Deal the keys round A-D once every set is written.
model.balance(ITEMS)
