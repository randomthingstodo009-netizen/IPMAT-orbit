"""One-blank items: sets 05 to 08, twenty-five each.

Built to what IPMAT Indore actually asks (docs/FILL_BLANKS_INDORE_CALIBRATION.md):

  * sets 05-06  idioms and phrasal verbs -- 38 of the 125 blank items in the eight
    papers, one blank, short phrase options, distractors that are malformed
    variants of the same expression differing by one preposition or one noun;
  * sets 07-08  vocabulary in context -- 46 of the 125, one blank, same-register
    near-misses, settled by the contrast the sentence draws.

Every explanation names the fixed expression, or the contrast, that decides the
blank first.
"""

import model  # noqa: E402  (tools/fill_blanks is on the path when this is imported)

SHAPE = {'blanks': 1, 'mode': 'sentence'}

EXPL = ("Signal: {signal}.\n"
        "Why the key fits: {why}\n"
        "Why the others fail: {others}")

ITEMS = []


def add(qid, prompt, options, answer, signal, why, others):
    ITEMS.append({
        'id': qid,
        'topic': 'Verbal Ability — One Blank',
        'qtype': 'mcq',
        'difficulty': 'IPMAT Indore · exam standard',
        'prompt': prompt,
        'options': options,
        'answer': answer,
        'explanation': EXPL.format(signal=signal, why=why, others=others),
        'evidence': signal,
        'passage': '',
    })


# --- Set 05: fixed expressions, one preposition -------------------------------
add("fb5-01",
    "Deepak is an unpleasant person, but we all ____ because his sister is a close "
    "friend of ours.",
    ["put him down", "put him aside", "put up with him", "put him off"], 2,
    "'but' asks for tolerating someone unpleasant for a reason outside him",
    "The clause after 'but' explains why the speaker endures him in spite of what he is, and 'put up with' is the fixed expression for tolerating something unwelcome. The verb 'put' is the same in all four options; the particle decides the meaning.",
    "'Put him down' is to criticise or to kill an animal, and neither fits; 'put him aside' is to set something aside for later; 'put him off' is to discourage someone. Only 'put up with' takes a person as its object and means to bear them.")

add("fb5-02",
    "We hope that the government's new policies will ____ a period of economic growth.",
    ["set in", "usher in", "turn up", "set forth"], 1,
    "policies begin an era, so the verb needs the sense of inaugurating",
    "'Usher in' is the fixed expression for being the beginning of a period. The sentence makes policies the agent of a new era, which only this phrase allows.",
    "'Set in' is used of something unwelcome starting and takes no object, so it cannot take 'a period of growth' after it; 'turn up' means to arrive, usually of a person; 'set forth' means to begin a journey or to explain at length, and it cannot be done by policies.")

add("fb5-03",
    "The standards set by the examination board are so high that it would be difficult "
    "for poorly prepared students to ____.",
    ["pass most errors", "past muster", "pass in review", "pass muster"], 3,
    "the idiom is 'pass muster' — the preposition-less noun form is the test here",
    "'Pass muster' means to reach an acceptable standard, which is exactly what high standards make difficult. The expression is fixed: 'muster' is a noun after 'pass', and no preposition belongs between them.",
    "'Past muster' uses the wrong part of speech, since 'past' is a preposition; 'pass most errors' invents a phrase; 'pass in review' is a military parade term for troops being inspected, not for meeting a standard.")

add("fb5-04",
    "After all the alliances and arithmetic, the party is likely to ____ a majority in "
    "the assembly election.",
    ["scrape through", "scrape together", "tape together", "shape together"], 1,
    "the object is 'a majority' — the party must assemble one, not survive something",
    "A majority cobbled from alliances is assembled with difficulty, and 'scrape together' is the expression for gathering something in short supply. The object after the blank is the clue: it is a quantity being collected.",
    "'Scrape through' takes no object and means barely to survive a test; 'tape together' and 'shape together' are not idioms at all, though they borrow the sound of the real one.")

add("fb5-05",
    "We have no agenda for the meeting, so we shall have to ____.",
    ["face the music", "play it by ear", "break the ice", "call the tune"], 1,
    "no agenda means improvising as the meeting goes",
    "'Play it by ear' is the expression for deciding how to proceed as you go, which is what the absence of an agenda forces. The phrase keeps the sense of acting without a plan.",
    "'Face the music' means to accept unpleasant consequences; 'break the ice' means to ease initial awkwardness between strangers; 'call the tune' means to be the one who decides, which the missing agenda rules out.")

add("fb5-06",
    "The minister had been warned that the report would be hostile, and he decided to "
    "____ rather than send an assistant.",
    ["face the music", "break the news", "make the music", "face the tune"], 0,
    "'rather than send an assistant' makes this about attending to something unpleasant in person",
    "'Face the music' is to meet the unpleasant consequences of one's actions directly, which is what attending in person amounts to. The 'rather than' sets his decision against the easier course.",
    "'Break the news' means to tell someone something bad, and he is not telling it; 'make the music' and 'face the tune' are malformed -- the expression has 'face' with 'music', and no other pairing.")

add("fb5-07",
    "Nobody at the table knew anyone else, so the host told a joke to ____.",
    ["break the ice", "break the news", "melt the ice", "crack the ice"], 0,
    "a room of strangers and a host's joke — the situation names the expression",
    "A remark made to get strangers talking is 'breaking the ice', the fixed expression for dissolving the awkwardness of a first meeting.",
    "'Break the news' means to announce something bad; 'crack the ice' and 'melt the ice' are not English idioms, though both keep the image and so sound plausible.")

add("fb5-08",
    "She had put aside a small ____ from every salary, and it was that money which paid "
    "for the operation.",
    ["nest egg", "nests and eggs", "bird's nest", "nestled eggs"], 0,
    "money saved gradually against a future need is the definition of the expression",
    "'Nest egg' is the fixed term for savings put by for a future purpose, and the sentence supplies both halves of its meaning: small regular amounts, and a use that arrives later.",
    "'Nests and eggs' is not an expression; 'bird's nest' is a real thing but not a term for savings; 'nestled eggs' takes the sound of the real phrase and means nothing.")

add("fb5-09",
    "The introduction ran to four pages, so the editor asked the author to ____ and reach "
    "the argument.",
    ["cut to the chase", "cut the chase", "curb the chase", "cut to the case"], 0,
    "reach the argument — the expression means coming to the point",
    "'Cut to the chase' means to get to the point without preamble, which is what an editor asks for when the introduction has run long.",
    "'Cut the chase' drops the preposition that the expression needs; 'curb the chase' and 'cut to the case' substitute a similar-sounding word for the real one.")

add("fb5-10",
    "He let ____ that the firm was about to be sold, and by lunchtime half the office "
    "knew.",
    ["the cat out of the bag", "the cat from the bag", "the cats out of bags", "the bag out of the cat"], 0,
    "a secret escaping to everyone is the situation the expression names",
    "'Let the cat out of the bag' means to reveal a secret carelessly, and the second clause is the evidence: half the office knew by lunchtime.",
    "'The cats out of bags' and 'the bag out of the cat' scramble the two nouns; the article and the preposition in 'the cat from the bag' are equally part of the expression, and changing any one of them produces a phrase no English speaker uses.")

add("fb5-11",
    "The board knew the decision would cost them their bonuses, and they decided to ____ "
    "and approve the closure anyway.",
    ["bite the bullet", "bite the dust", "bite the bait", "bite the bullet down"], 0,
    "doing something unpleasant because it must be done is what the expression means",
    "'Bite the bullet' is to accept an unavoidable unpleasantness and act, which is what approving the closure is. The 'and approve ... anyway' shows the act following the resolve.",
    "'Bite the dust' means to fail or to die, which reverses the sentence; 'bite the bait' is not an idiom; 'bite the bullet down' adds a particle the expression does not have.")

add("fb5-12",
    "When asked whether the merger had failed, the chairman ____ for ten minutes and never "
    "answered.",
    ["beat about the bush", "beat around the bush", "beat the bush about", "beat up the bush"], 1,
    "the expression has a fixed form, and the sentence says he avoided the point",
    "To 'beat about the bush' is to avoid coming to the point. The sentence's 'and never answered' is the definition of it. Either 'about' or 'around' is used in English, and of the two only 'around' is offered in a well-formed phrase here.",
    "'Beat up the bush' changes the verb's particle, and 'beat the bush about' puts the preposition after the noun where no English speaker puts it; 'beat about the bush' is a genuine variant that the sentence supports no better than the standard 'around', which is the key.")

add("fb5-13",
    "She ____ for three weeks before the deadline, and the report was finished with an "
    "hour to spare.",
    ["burned the midnight oil", "burned the midday oil", "burnt the candle both sides", "burned the night lamp"], 0,
    "working late over a long stretch is the situation, and the expression has fixed words",
    "'Burn the midnight oil' means to work late into the night, which is what three weeks before a deadline produces. The tense of 'burn' may vary; the noun may not.",
    "'Midday oil' contradicts the sense of working at night; 'burn the candle at both ends' is a real idiom but not the one offered, and 'burn the night lamp' is an invention that keeps the image.")

add("fb5-14",
    "Asked why sales had fallen, the analyst ____: she named the distribution change and "
    "the price rise in one sentence.",
    ["hit the nail on the head", "hit the nail in the head", "hit the head on the nail", "hit the hammer on the nail"], 0,
    "one sentence that names the real causes is what the expression praises",
    "'Hit the nail on the head' means to identify exactly the right thing, and the colon supplies the evidence: two causes named in one sentence.",
    "'Hit the nail in the head' and 'hit the head on the nail' move the phrase to a different position, and 'hit the hammer on the nail' swaps the noun; the idiom's precision lies in the particle and the collocation.")

add("fb5-15",
    "He visits his parents ____ now that he works in another city, perhaps twice a year.",
    ["once in a blue moon", "once in a blue sky", "once in blue moon", "once on a blue moon"], 0,
    "'perhaps twice a year' is the gloss the expression needs",
    "'Once in a blue moon' means very rarely, which 'perhaps twice a year' confirms. The article is part of the expression, and so is 'in'.",
    "'Once in blue moon' drops the article; 'once in a blue sky' and 'once on a blue moon' change the fixed noun and preposition.")

add("fb5-16",
    "The inspector had noticed the missing records for months and chose to ____, because "
    "the officer was retiring.",
    ["turn a blind eye", "turn a blind eye to", "turn blind eyes", "turn the blind eye"], 0,
    "no object follows the blank, so the expression must stand without a preposition",
    "To 'turn a blind eye' is to choose not to notice something, which is exactly what the sentence says he did for months, and the phrase stops at the blank with no object after it.",
    "'Turn a blind eye to' needs an object it does not get here; 'blind eyes' changes the fixed singular; 'the blind eye' changes the article, which is part of the expression.")

add("fb5-17",
    "It took him a fortnight to ____ the new software, but he now works faster than "
    "anyone in the team.",
    ["get the hang of", "get the hang on", "get a hang of", "catch the hang of"], 0,
    "'it took a fortnight' implies learning by practice, which is what the expression means",
    "'Get the hang of' means to learn how to use something through practice, and the fortnight is the practice it takes.",
    "'Get the hang on' changes the particle; 'get a hang of' changes the article; 'catch the hang of' swaps the verb -- all three are the same trick of one altered word.")

add("fb5-18",
    "The audit ____ several payments that had been recorded twice, and the practice was "
    "stopped at once.",
    ["brought to light", "brought to the light", "brought in light", "brought out light"], 0,
    "the audit revealed something hidden, and the expression is fixed at 'light'",
    "'Bring to light' means to make something known that was concealed, which is what an audit does to duplicated payments.",
    "'Brought to the light' adds an article the expression does not take; 'brought in light' and 'brought out light' swap the particle and lose the sense of disclosure.")

add("fb5-19",
    "It is late and nothing more will be decided today, so let us ____.",
    ["call it a day", "call it the day", "call a day", "call the day off"], 0,
    "stopping work because nothing more can be done is the expression's sense",
    "'Call it a day' means to stop working for the day, which follows directly from 'nothing more will be decided today'.",
    "'Call it the day' changes the article; 'call a day' drops 'it', which the idiom needs; 'call the day off' means something different, since you call off an event.")

add("fb5-20",
    "The witness was plainly hostile to the accused, so the jury was told to take her "
    "evidence with a ____.",
    ["grain of salt", "grain of sand", "pinch of salt", "grain of truth"], 0,
    "doubt about a witness's reliability is what the expression expresses",
    "'Take something with a grain of salt' means to receive it with scepticism, which is what a hostile witness's evidence warrants.",
    "'Grain of sand' and 'pinch of salt' alter the fixed noun or its measure; 'grain of truth' belongs to a different expression, about a small amount of accuracy in an otherwise false account.")

add("fb5-21",
    "The staff were kept completely ____ about the sale until the papers were signed.",
    ["in the dark", "in the darkness", "on the dark", "at the dark"], 0,
    "the expression for being deliberately uninformed takes 'in the dark'",
    "'Keep someone in the dark' means to withhold information from them, which is what happened until the signing.",
    "'In the darkness' is a literal phrase about light, not about information; 'on the dark' and 'at the dark' are not English.")

add("fb5-22",
    "The committee has still not decided whether to approve the plan; it remains ____.",
    ["on the fence", "on a fence", "over the fence", "at the fence"], 0,
    "undecided between two positions is the image the expression carries",
    "'Sit on the fence', and 'be on the fence', mean to remain undecided between two sides. The semicolon clause states exactly that.",
    "'On a fence' changes the article the expression fixes; 'over the fence' and 'at the fence' lose the sense of sitting between two options.")

add("fb5-23",
    "The manager ____ about the proposal, praising it in the morning and rejecting it "
    "after lunch.",
    ["blew hot and cold", "blew hot and warm", "blew cold and hot", "blowed hot and cold"], 0,
    "the two clauses give one reversal, and the expression's order is fixed",
    "To 'blow hot and cold' is to keep changing one's attitude, which the praising-then-rejecting in one day demonstrates. The order, hot then cold, is fixed.",
    "'Hot and warm' is not a contrast; 'cold and hot' reverses the fixed order; 'blowed' is not the past tense of 'blow'.")

add("fb5-24",
    "The publication of the private letters only ____: the quarrel that had been dying "
    "down became a public feud.",
    ["added fuel to the fire", "added fuel to the flame", "added fire to the fuel", "added fuel on the fire"], 0,
    "the colon shows the effect — a quarrel made worse",
    "'Add fuel to the fire' means to make a bad situation worse, which is what the letters did to a quarrel already dying down. The colon is the evidence.",
    "'The flame' changes the fixed noun; 'fire to the fuel' reverses the two; 'on the fire' changes the preposition -- each is one word away from the real expression.")

add("fb5-25",
    "The deal ____ at the last minute when the lender withdrew, and the factory was never "
    "built.",
    ["fell through", "fell down", "fell out", "fell off"], 0,
    "an agreement that never completes is what the expression describes",
    "'Fall through' is used of a plan or arrangement that fails to be completed, which is what happened when the lender withdrew.",
    "'Fall down' is used of buildings and arguments; 'fall out' means to quarrel, and here it is the deal rather than the parties; 'fall off' means to decrease or to drop from a surface.")

# --- Set 06: the idiom that fits a described situation ------------------------
add("fb6-01",
    "Both sides had been arguing for hours over the wording, and it was the junior clerk "
    "who finally ____ by proposing a phrase nobody had considered.",
    ["broke the deadlock", "broke the lock", "broke the ice", "broke the silence"], 0,
    "a stalled negotiation and a proposal that moves it is a deadlock being broken",
    "'Break the deadlock' is the fixed expression for ending a standstill in a negotiation, and the junior clerk's proposal is what ended it.",
    "'Break the lock' is literal; 'break the ice' is about a first meeting's awkwardness, not a long argument; 'break the silence' means to speak after quiet, which does not carry the sense of ending the standstill.")

add("fb6-02",
    "He was offered the post in a city he disliked, and after a week of hesitation he "
    "decided to ____ and accept it.",
    ["take the plunge", "take the dive", "take the jump", "take the fall"], 0,
    "a hesitation followed by a commitment is the situation the expression describes",
    "'Take the plunge' means to commit to something after hesitating, which is what a week of hesitation and then acceptance amounts to.",
    "'Take the dive' and 'take the jump' are not expressions; 'take the fall' means to accept blame for others, which is a different act altogether.")

add("fb6-03",
    "The two brothers ran the firm together for thirty years and never once ____ over "
    "money.",
    ["fell out", "fell off", "fell through", "fell down"], 0,
    "a quarrel between two people is what the expression means",
    "'Fall out with someone' means to quarrel, and the sentence's 'never once' attaches it to two people over thirty years.",
    "'Fall through' is used of plans, not people; 'fall off' and 'fall down' describe physical movement and cannot take 'over money' as their ground of dispute.")

add("fb6-04",
    "The plan looked sound on paper, but ____ when the costing came in at twice the "
    "estimate.",
    ["fell apart", "fell away", "fell in", "fell over"], 0,
    "the costing destroys the plan, so the expression must mean collapse",
    "'Fall apart' means to break into pieces or to collapse, which is what a plan does when its cost doubles.",
    "'Fall away' means to diminish gradually; 'fall in' means to form ranks, or of a roof, to collapse inward; 'fall over' means to topple and is used of people and objects, not of plans.")

add("fb6-05",
    "The lecturer ____ the point three times because the class had not understood it the "
    "first time.",
    ["went over", "went through", "went into", "went by"], 0,
    "explaining something again because it was missed is the expression's sense",
    "'Go over' means to explain or examine something again, which is what three repetitions amount to.",
    "'Go through' means to examine in order or to experience; 'go into' means to discuss in detail once; 'go by' means to pass or to be guided by -- none of them carries repetition.")

add("fb6-06",
    "She had been ____ the figures for an hour and still could not find the discrepancy.",
    ["looking over", "looking after", "looking up", "looking out"], 0,
    "examining a set of figures in search of an error is the sense required",
    "'Look over' means to examine, which is what an hour with the figures in search of a discrepancy is.",
    "'Look after' means to care for; 'look up' means to search for a word or a fact, or for conditions to improve; 'look out' means to be watchful for danger.")

add("fb6-07",
    "The company had to ____ the launch because the regulator had not yet given approval.",
    ["put off", "put out", "put on", "put by"], 0,
    "a launch delayed pending approval is a postponement",
    "'Put off' means to postpone, which is what a missing approval forces.",
    "'Put out' means to extinguish or to inconvenience; 'put on' means to stage or to wear; 'put by' means to save money -- the launch is delayed, not cancelled, saved or staged.")

add("fb6-08",
    "The investigation was ____ after the chief witness withdrew and no other evidence "
    "could be found.",
    ["called off", "called out", "called up", "called for"], 0,
    "an investigation ending without a result is a cancellation",
    "'Call off' means to cancel, which is what the loss of the only witness produces.",
    "'Call out' means to summon someone or to criticise publicly; 'call up' means to telephone or to summon to service; 'call for' means to require -- the investigation is ended, not required.")

add("fb6-09",
    "The firm had to ____ two hundred jobs when the export order was cancelled.",
    ["do away with", "do without", "do up", "do over completely"], 0,
    "abolishing posts is what the expression means",
    "'Do away with' means to abolish, which is what happens to jobs when an order is cancelled.",
    "'Do without' means to manage in the absence of something; 'do up' means to fasten or renovate; 'do over' means to repeat or redecorate.")

add("fb6-10",
    "The committee will ____ the complaint at its next sitting and report within a month.",
    ["look into", "look after", "look to", "look on"], 0,
    "examining a complaint in order to report on it is an investigation",
    "'Look into' means to investigate, which is what a committee does with a complaint before reporting.",
    "'Look after' means to care for; 'look to' means to rely on or to attend to; 'look on' means to watch without taking part -- none of them ends in a report.")

add("fb6-11",
    "He had agreed to speak at the conference but ____ at the last minute, pleading illness.",
    ["backed out", "backed up", "backed down", "backed off"], 0,
    "withdrawing from an agreement already made is the sense required",
    "'Back out' means to withdraw from an arrangement, which is what a late withdrawal from a speaking engagement is.",
    "'Back up' means to support or to reverse a vehicle; 'back down' means to concede a point in an argument; 'back off' means to retreat from confrontation -- none names withdrawing from a commitment.")

add("fb6-12",
    "She ____ the offer of a transfer because it would have meant moving her children "
    "mid-year.",
    ["turned down", "turned off", "turned out", "turned over"], 0,
    "refusing an offer for a stated reason is a rejection",
    "'Turn down' means to reject an offer, which is what she did for the sake of her children's schooling.",
    "'Turn off' means to switch off or to repel; 'turn out' means to prove to be or to attend; 'turn over' means to hand over or to rotate.")

add("fb6-13",
    "The two governments have finally ____ an agreement on sharing the river's water.",
    ["drawn up", "drawn on", "drawn in", "drawn out"], 0,
    "composing a document is the sense required",
    "'Draw up' means to prepare a document or agreement in writing, which is what the two governments have finally done.",
    "'Draw on' means to make use of a resource; 'draw in' means to involve someone, or of days, to grow shorter; 'draw out' means to prolong or to extract.")

add("fb6-14",
    "It took the teacher a term to ____ the idea to a class that had never met algebra.",
    ["get across", "get over", "get by", "get round"], 0,
    "making an idea understood by others is the sense the sentence needs",
    "'Get across' means to make something understood, which is what a whole term with a new class amounts to.",
    "'Get over' means to recover from, or to overcome; 'get by' means to manage with limited means; 'get round' means to avoid an obstacle -- only one of the four concerns being understood.")

add("fb6-15",
    "In this dialect the word ____ something quite different from what it means in the "
    "standard language.",
    ["stands for", "stands by", "stands in", "stands out"], 0,
    "what a word means is what the expression has to say",
    "'Stand for' is used of a word or symbol and means to represent or mean, which is exactly what the sentence is about.",
    "'Stand by' means to support or to wait ready; 'stand in' means to substitute for someone; 'stand out' means to be conspicuous -- none of them can be done by a word to a meaning.")

add("fb6-16",
    "The twins are not alike in temperament, though the younger ____ the father in "
    "appearance.",
    ["takes after", "takes to", "takes on", "takes up again"], 0,
    "resemblance to a parent is the sense required",
    "'Take after' means to resemble a parent or older relative, which is what the sentence says about appearance while denying similarity of temperament.",
    "'Take to' means to develop a liking for, and 'take up' means to begin a hobby or to occupy space; 'take on' means to assume or to employ. None of the three can be done to a parent in the sense of resembling one, which is what 'takes after' does.")

add("fb6-17",
    "The car ____ on the motorway and we spent two hours waiting for a recovery vehicle.",
    ["broke down", "broke up", "broke in", "broke right off"], 0,
    "a vehicle stopping through a fault is what the expression means",
    "'Break down' is used of machines and means to stop working, which is why a recovery vehicle was needed.",
    "'Break up' means to disperse or to end a relationship; 'break in' means to enter by force; 'break off' means to end abruptly, as talks -- a car does none of these.")

add("fb6-18",
    "Rising input costs ____ most of the increase in the price of bread.",
    ["account for", "account to", "account on", "account of it"], 0,
    "explaining a proportion of a change is what the expression means",
    "'Account for' means to constitute or to explain, which is what input costs do to the price of bread.",
    "'Account to' appears only in the phrase 'account to someone for something', which needs both a person and a second preposition, and 'account on' and 'account of it' are not expressions in English at all -- none of them can be what rising costs do to the price of bread.")

add("fb6-19",
    "The committee ____ with the proposal after the third review and sent it forward "
    "unchanged.",
    ["came up", "came across", "came by", "came round"], 3,
    "'with the proposal' fixes the particle, and the change of position is in the third review",
    "'Come round to' means to change one's mind and agree after resistance, which is what three reviews produced before the proposal went forward.",
    "'Come up with' would mean inventing a proposal, not accepting one; 'came across' means found by chance; 'came by' means obtained or visited -- all three would leave the third review with nothing to explain.")

add("fb6-20",
    "The scheme was ____ because the land it depended on had been sold to a developer.",
    ["abandoned", "postponed", "revised", "defended"], 0,
    "land sold to someone else removes the basis of the scheme entirely",
    "If the land is gone the scheme cannot be built at all, so the only outcome the sentence allows is that it was given up. 'Abandoned' states that.",
    "'Postponed' would imply the land might still be available; 'revised' would imply the scheme could be adapted around the loss, which selling the land prevents; 'defended' is what one does to a scheme under attack, and no attack is mentioned.")

add("fb6-21",
    "The two accounts of the meeting ____ on every important point, which is why the "
    "historian trusts neither.",
    ["contradict each other", "corroborate each other", "echo each other", "repeat each other"], 0,
    "distrust follows from disagreement, so the verb must name it",
    "A historian who trusts neither account is responding to accounts that cannot both be right. Only a verb of disagreement explains that distrust.",
    "'Corroborate', 'echo' and 'repeat' all describe agreement, which would give the historian a reason to trust them rather than a reason not to.")

add("fb6-22",
    "The report was ____ to the ministry, which then sat on it for eight months.",
    ["submitted", "withdrawn", "addressed to", "copied"], 0,
    "a document sitting in a ministry's hands must first have reached it",
    "For the ministry to sit on the report, it must have received it, and 'submitted' is the verb for sending a report to the body that commissioned it.",
    "'Withdrawn' would mean it never reached them; 'addressed to' is grammatically impossible before 'to the ministry', since 'to' is already in the option; 'copied' would mean the ministry had a copy rather than the report itself.")

add("fb6-23",
    "The lecturer ____ the same example three times, each time from a different angle.",
    ["returned to", "returned from", "returned with", "returned at"], 0,
    "coming back to a topic is what the sentence describes",
    "'Return to' means to come back to a subject, which is what three approaches to one example amount to.",
    "'Returned from' names a place one has left; 'returned with' names something brought back; 'returned at' is not a construction the verb takes.")

add("fb6-24",
    "The bank ____ the loan application because the collateral was worth less than the "
    "amount requested.",
    ["turned down", "turned up", "turned away", "turned over"], 0,
    "a reason of insufficient security explains a refusal",
    "Insufficient collateral is a reason for refusing a loan, and 'turn down' is the verb for refusing an application.",
    "'Turn up' means to arrive or to be found; 'turn away' means to refuse entry to a person, which is close but takes people rather than applications; 'turn over' means to hand over or to rotate.")

add("fb6-25",
    "The two firms had been ____ a merger for a year before either board would admit it.",
    ["discussing", "denying", "refusing", "cancelling"], 0,
    "a year of talks that neither board would admit to is what the sentence describes",
    "The boards' reluctance to admit it means talks were going on privately, so the blank needs a word for holding discussions. 'Discussing' supplies it and makes the year of secrecy the sentence's point.",
    "'Denying' and 'refusing' would make the boards' admission the opposite of the truth, and 'cancelling' would mean there was nothing left to admit; the sentence's 'before either board would admit it' requires an activity that was real but unacknowledged.")

# --- Set 07: vocabulary in context, one blank --------------------------------
add("fb7-01",
    "Ever since Girish won the prestigious prize, he has been behaving ____, as though "
    "his colleagues were now his subordinates.",
    ["ambitiously", "condescendingly", "cautiously", "controversially"], 1,
    "the clause after the comma defines the manner — treating equals as subordinates",
    "Treating colleagues as subordinates is behaving as if one were superior, which is what 'condescendingly' names. The sentence's second clause is a gloss on the first.",
    "'Ambitiously' concerns what he wants rather than how he treats people; 'cautiously' is the opposite of the described manner; 'controversially' describes how his behaviour was received, not what it was.")

add("fb7-02",
    "The judge's remarks were ____: he praised the witness's honesty and then doubted "
    "every fact she had given.",
    ["consistent", "contradictory", "generous", "technical"], 1,
    "the colon gives two halves that cannot both be held together",
    "Praising a witness's honesty and then doubting all her facts pulls in two directions at once, which is what 'contradictory' names. The colon is the evidence for it.",
    "'Consistent' would need the two halves to support each other, and they do not; 'generous' would describe only the praise; 'technical' would describe the vocabulary of the remarks, not their internal relation.")

add("fb7-03",
    "The scheme's benefits were ____: money was promised in the first year and has not "
    "yet arrived in the fourth.",
    ["substantial", "elusive", "immediate", "documented"], 1,
    "promised repeatedly and never delivered is the sense the colon gives",
    "A benefit promised in year one and still missing in year four is one that keeps escaping, which is what 'elusive' means. The colon supplies the evidence of a thing continually not arriving.",
    "'Substantial' concerns size, and nothing in the colon measures it; 'immediate' is contradicted by the years that have passed; 'documented' concerns paperwork, and the complaint is about delivery.")

add("fb7-04",
    "The novel's prose is ____ rather than ornate: the sentences are short, the verbs are "
    "active, and no image is used twice.",
    ["plain", "careless", "modern", "dense"], 0,
    "'rather than ornate' plus a colon listing bare, active writing",
    "Short sentences, active verbs and no repeated imagery describe the austere manner of writing, and the contrast with 'ornate' fixes the term the sentence wants.",
    "'Dense' is the opposite of what short active sentences produce; 'careless' is a fault, and the list describes a deliberate style; 'modern' names a period and the colon gives no date.")

add("fb7-05",
    "The witness's evidence was ____: she could not say who had been present, when the "
    "meeting began, or what was decided.",
    ["irrelevant", "vague", "hostile", "detailed"], 1,
    "three questions left unanswered are the marks of imprecision, not of irrelevance",
    "A witness unable to give any of the three particulars the sentence asks for is giving evidence without precision, which is what 'vague' means.",
    "'Irrelevant' would mean the questions did not matter, and they plainly do; 'hostile' names an attitude she is not shown to have; 'detailed' contradicts the three failures.")

add("fb7-06",
    "The government's response was ____: it announced a review and set no date for "
    "reporting.",
    ["decisive", "evasive", "generous", "prompt"], 1,
    "an announcement that commits to nothing is the pattern the colon shows",
    "A review with no reporting date is a way of appearing to act while avoiding a commitment, which is what 'evasive' names.",
    "'Decisive' would require a decision, and none is taken; 'generous' concerns what was given; 'prompt' concerns speed, and the sentence is about what the announcement withheld.")

add("fb7-07",
    "The two reports are ____: one puts the loss at forty lives and the other at four "
    "hundred.",
    ["compatible", "irreconcilable", "identical", "incomplete"], 1,
    "a factor of ten between two counts of the same event",
    "Two counts of the same loss that differ tenfold cannot both be right and cannot be combined, which is what 'irreconcilable' means.",
    "'Compatible' would mean both could stand together; 'identical' is contradicted by the figures; 'incomplete' concerns missing information rather than disagreement between accounts.")

add("fb7-08",
    "The instructions were ____ enough to be read in a minute and detailed enough to "
    "answer every question the class raised.",
    ["vague", "concise", "verbose", "technical"], 1,
    "'enough to be read in a minute' values brevity, and the second half conserves the content",
    "Something read in a minute that still answers every question is short without losing anything, which is what 'concise' means.",
    "'Vague' would fail the second half; 'verbose' would fail the first; 'technical' concerns vocabulary, not length.")

add("fb7-09",
    "The museum's account of the painting's history is ____: three previous owners are "
    "named and a fourth, documented in the sale catalogue, is left out.",
    ["exhaustive", "selective", "convoluted", "recent"], 1,
    "a documented owner omitted from an account is the mark of a choice about what to include",
    "An account that names three owners and drops a fourth that is in the record is one that has picked its material, which is what 'selective' means.",
    "'Exhaustive' is exactly what the omission denies; 'convoluted' concerns how the account is written; 'recent' concerns when it was written.")

add("fb7-10",
    "The economist's forecast was ____: she gave a single figure and refused to state a "
    "range.",
    ["tentative", "categorical", "hedged", "cautious"], 1,
    "one figure and a refusal to give a range is the mark of an unqualified claim",
    "A single figure with no range and no qualification is a claim stated without reservation, which is what 'categorical' means.",
    "'Tentative', 'hedged' and 'cautious' all describe a forecast that softens itself, which is the opposite of what the colon describes.")

add("fb7-11",
    "The committee's minutes are ____: they record the decisions and say nothing about "
    "how they were reached.",
    ["partial", "verbatim", "signed", "lengthy"], 0,
    "decisions kept and reasoning dropped is a record of part of the meeting",
    "A record that keeps the outcomes and drops the arguments covers only part of what happened, which is what 'partial' means in its sense of incomplete.",
    "'Verbatim' would mean every word was recorded, which the omissions deny; 'signed' and 'lengthy' are properties the colon neither states nor implies.")

add("fb7-12",
    "The village's decline was ____: the mill closed in 1974, the school in 1991 and the "
    "last shop in 2008.",
    ["sudden", "gradual", "reversible", "recent"], 1,
    "three closures spread over thirty-four years is the pace the colon establishes",
    "Losses at intervals of seventeen years over a generation are not sudden, and the sentence is measuring pace. 'Gradual' names it.",
    "'Sudden' is contradicted by the dates; 'reversible' is a claim about the future the sentence does not make; 'recent' would place the decline in the last few years, and the first closure is fifty years back.")

add("fb7-13",
    "The two theories are ____: every experiment that confirms one also confirms the "
    "other, and no test yet devised separates them.",
    ["incompatible", "equivalent", "contradictory", "incomplete"], 1,
    "identical predictions with no separating test is the relation the colon describes",
    "When no experiment can distinguish two theories, they stand in the same evidential position, which is what 'equivalent' names.",
    "'Incompatible' and 'contradictory' would mean the theories conflict, and the sentence says they agree on every test; 'incomplete' would describe each theory rather than their relation.")

add("fb7-14",
    "The clerk's error was ____: the same figure appears wrongly in eleven separate "
    "entries.",
    ["random", "systematic", "trivial", "deliberate"], 1,
    "eleven appearances of one mistake is a pattern, not a slip",
    "A mistake repeated in eleven entries is produced by something in the method rather than by chance, which is what 'systematic' means.",
    "'Random' would mean the errors fell differently each time; 'trivial' concerns importance rather than pattern; 'deliberate' would require intention, and nothing in the sentence shows it.")

add("fb7-15",
    "His apology was ____: he named the harm, the people affected and the date, and left "
    "out any expression of regret.",
    ["fulsome", "partial", "prompt", "sincere"], 1,
    "the details are all there and the regret is missing",
    "An apology that supplies every particular and withholds the regret covers some of what an apology is, which is what 'partial' means.",
    "'Fulsome' means excessive and insincere in flattery, which is not at issue; 'prompt' concerns timing; 'sincere' is what the missing regret rules out.")

add("fb7-16",
    "The evidence is ____: no witness saw the meeting, but three letters place both men "
    "in the same town that week.",
    ["direct", "circumstantial", "documentary", "conclusive"], 1,
    "facts from which the meeting is inferred are the definition the colon gives",
    "Letters establishing opportunity are facts from which the meeting is concluded rather than facts that show it, which is the definition of circumstantial evidence.",
    "'Direct' would require someone who saw it, and the sentence says nobody did; 'documentary' describes the material, not the kind of inference; 'conclusive' would mean the question was settled, and inference from opportunity does not settle it.")

add("fb7-17",
    "The young poet's style is ____: it borrows its imagery from Auden, its line breaks "
    "from Larkin and its tone from nobody at all.",
    ["derivative", "original", "mature", "spare"], 0,
    "two borrowed features and one that is nobody's is the balance the colon strikes",
    "A style assembled from two identifiable sources is derived from them, which is what 'derivative' means, and the third clause keeps the judgement from being absolute.",
    "'Original' is what the borrowings deny; 'mature' and 'spare' describe qualities of the writing, and the colon is about where its features come from.")

add("fb7-18",
    "The scheme is ____: it has run for three years and nobody has been able to say what "
    "it was for.",
    ["transparent", "pointless", "expensive", "ambitious"], 1,
    "three years without an answer to what it was for is the sentence's verdict",
    "A scheme that nobody can justify after three years has no discernible purpose, which is what 'pointless' means.",
    "'Transparent' would mean its purpose was obvious; 'expensive' concerns cost, which the sentence does not mention; 'ambitious' would imply a purpose too large rather than absent.")

add("fb7-19",
    "The minister's reply was ____: it answered a question she had not been asked and left "
    "the one she had been asked untouched.",
    ["forthright", "evasive", "concise", "technical"], 1,
    "answering something else is the standard shape of avoidance",
    "Substituting a question of one's own for the one asked is a way of not answering, which is what 'evasive' means.",
    "'Forthright' would describe a direct answer, which this is not; 'concise' concerns length; 'technical' concerns vocabulary.")

add("fb7-20",
    "The archive is ____: the letters are catalogued by date, the photographs by "
    "photographer, and the maps not at all.",
    ["complete", "uneven", "accessible", "organised"], 1,
    "two schemes of arrangement and one absence is a difference in treatment",
    "A collection sorted two ways and a third part left unsorted has been treated inconsistently, which is what 'uneven' means.",
    "'Complete' would mean everything was catalogued, and the maps are not; 'accessible' concerns who may use it; 'organised' is too favourable, given the third part.")

add("fb7-21",
    "The treaty's wording was ____: each side has read the disputed clause in a way that "
    "supports its own position.",
    ["precise", "ambiguous", "final", "lengthy"], 1,
    "a clause that supports two opposite readings is the definition of the term",
    "A clause both sides can read in their own favour admits more than one meaning, which is what 'ambiguous' means.",
    "'Precise' is what two rival readings deny; 'final' concerns whether it can still change; 'lengthy' concerns length.")

add("fb7-22",
    "The committee's questioning was ____: members returned to the same discrepancy five "
    "times and accepted no answer.",
    ["desultory", "persistent", "hostile", "brief"], 1,
    "five returns to one point is the behaviour the colon reports",
    "Coming back to the same discrepancy five times until an answer is given is dogged repetition, which is what 'persistent' means.",
    "'Desultory' means lacking method or skipping about, which is the opposite of returning five times; 'hostile' names a manner the sentence does not describe; 'brief' is contradicted by five rounds.")

add("fb7-23",
    "The data are ____: the survey covers only households with a telephone line.",
    ["representative", "skewed", "abundant", "recent"], 1,
    "one class of household only is a bias in who was counted",
    "A sample drawn only from households with a telephone line leaves out those without one, which distorts the picture: 'skewed' names that distortion.",
    "'Representative' is what the restriction rules out; 'abundant' concerns quantity; 'recent' concerns date, and the sentence is about who was included.")

add("fb7-24",
    "The novelist's later work is ____: the same three characters appear under new names "
    "in each of the last four books.",
    ["varied", "repetitive", "experimental", "autobiographical"], 1,
    "one set of characters returning four times is what the colon reports",
    "The same figures reappearing under different names book after book is a pattern that repeats itself, which is what 'repetitive' means.",
    "'Varied' is contradicted by the reappearance; 'experimental' would imply formal novelty; 'autobiographical' would require the characters to be the author's own, which the sentence does not say.")

add("fb7-25",
    "The judge's sentence was ____: the maximum available was seven years and he imposed "
    "seven.",
    ["lenient", "nominal", "maximal", "suspended"], 2,
    "the maximum imposed is the fact the colon gives",
    "A sentence equal to the maximum the law allows is the fullest sentence available, which is what 'maximal' means.",
    "'Lenient' would mean less than the offence deserved; 'nominal' means token or in name only, which is the opposite of seven years; 'suspended' means not served, and the sentence says nothing of the kind.")

# --- Set 08: vocabulary in context, the exam's own registers -----------------
add("fb8-01",
    "The manager's instructions were ____: he told the team what had to be achieved and "
    "left every decision about method to them.",
    ["prescriptive", "permissive", "vague", "detailed"], 1,
    "the outcome is fixed and the method is not — the blank names the second half",
    "An instruction that sets the aim and leaves the method open gives the team latitude, which is what 'permissive' names. The colon states what was given and what was withheld.",
    "'Prescriptive' would mean the method was laid down, which the colon denies; 'vague' would mean the aim was unclear, and it is stated; 'detailed' concerns how much was said, not what was left to the team.")

add("fb8-02",
    "His account of the meeting was ____: he described who spoke and in what order and "
    "never said what anyone meant.",
    ["annotated", "literal", "partisan", "speculative"], 1,
    "order of speaking kept and meaning omitted is the distinction the colon draws",
    "A record of who spoke and when, with no reading of intent, stays with the surface of what happened, which is what 'literal' means here.",
    "'Annotated' would mean he added commentary, which the colon denies; 'partisan' would mean he took a side; 'speculative' is the opposite of the plain record given.")

add("fb8-03",
    "The charity's accounts were ____: every rupee was recorded twice and an independent "
    "auditor checked the ledger each quarter.",
    ["opaque", "meticulous", "generous", "provisional"], 1,
    "double recording and quarterly audit is care taken over detail",
    "Two records of every rupee and a quarterly independent check is attention of the closest kind, which is what 'meticulous' means.",
    "'Opaque' is what the double entry and audit rule out; 'generous' concerns how much was given; 'provisional' would mean the accounts were not final, and they have been audited.")

add("fb8-04",
    "The two versions of the story are ____ in every particular that can be checked and "
    "differ only in what neither can prove.",
    ["identical", "irreconcilable", "divergent", "unverifiable"], 0,
    "agreement on everything checkable is the fact the sentence states",
    "Two accounts that agree wherever a check is possible and part only where neither can be tested are identical in the verifiable part. 'Identical' names that agreement.",
    "'Irreconcilable' and 'divergent' would mean the accounts conflict, and the sentence says they agree on everything checkable; 'unverifiable' describes the part that cannot be checked rather than the versions themselves.")

add("fb8-05",
    "The professor's objection was ____: she accepted the data, the method and the "
    "conclusion and disputed only the title of the paper.",
    ["fundamental", "peripheral", "hostile", "sustained"], 1,
    "everything substantive accepted and a title disputed is the measure of the objection's weight",
    "A dispute confined to a title, with data, method and conclusion all accepted, is an objection at the edge of the work, which is what 'peripheral' names.",
    "'Fundamental' would mean the objection struck at the foundations, which the colon denies; 'hostile' describes a manner; 'sustained' describes how long an objection is pressed, not how central it is.")

add("fb8-06",
    "The scheme was ____ from the outset: it required a technology that had not been "
    "demonstrated and a market that did not yet exist.",
    ["viable", "stillborn", "ambitious", "controversial"], 1,
    "two conditions that cannot be met make the scheme dead at birth",
    "A plan resting on two things that do not exist cannot begin, and 'stillborn' is the word for something that fails at the moment of starting, which 'from the outset' confirms.",
    "'Ambitious' would leave the outcome open; 'controversial' would mean people disagreed about it; 'viable' is the opposite of what the colon establishes.")

add("fb8-07",
    "The witness's testimony was ____: it was consistent with itself across three "
    "interviews and contradicted by two other witnesses.",
    ["reliable", "corroborated", "unimpeachable", "problematic"], 3,
    "self-consistency plus contradiction by others is the combination the colon gives",
    "Testimony that holds together internally but conflicts with everyone else cannot simply be accepted, which is what 'problematic' names. The sentence is careful to give one point in its favour and one against.",
    "'Reliable' and 'unimpeachable' would ignore the two contradicting witnesses; 'corroborated' is the opposite of what other witnesses did, since they contradicted it.")

add("fb8-08",
    "The book's argument is ____: each chapter is convincing and the chapters do not add "
    "up to the conclusion announced on the cover.",
    ["rigorous", "disjointed", "accessible", "polemical"], 1,
    "convincing parts that do not assemble into the whole is a failure of joining",
    "Chapters that persuade one by one and fail to support the advertised conclusion are pieces that do not connect, which is what 'disjointed' means.",
    "'Rigorous' would address the quality of each argument, and the complaint is about how they join; 'accessible' concerns difficulty; 'polemical' concerns the book's stance.")

add("fb8-09",
    "The old bridge is ____: it has carried traffic for a century and no engineer will now "
    "certify it.",
    ["sturdy", "historic", "unsafe", "protected"], 2,
    "'no engineer will now certify it' is the operative clause, and 'and' makes it the point",
    "Long service is offered against the refusal to certify, and the refusal is what the sentence has been building to. The blank must name the present condition, which is that it cannot be declared fit.",
    "'Sturdy' reads only the century of use and ignores the engineers; 'historic' is a status rather than a safety judgement; 'protected' would mean someone had listed it, which is not said.")

add("fb8-10",
    "The committee's report is ____: it was completed in March, submitted in June and "
    "released to the public in December.",
    ["prompt", "delayed", "confidential", "thorough"], 1,
    "three dates nine months apart is the lapse the colon measures",
    "A report finished in March and released in December has been held back, and the sequence of dates is what shows it. 'Delayed' names the lapse.",
    "'Prompt' is contradicted by the nine months; 'confidential' describes its status while it was held, not the fact that it was eventually released; 'thorough' concerns its content.")

add("fb8-11",
    "Her criticism of the paper was ____: she named the exact table that was wrong and "
    "showed the arithmetic that contradicted it.",
    ["diffuse", "devastating", "courteous", "tentative at first"], 1,
    "an identified error with the arithmetic to prove it is a criticism that cannot be answered",
    "A specific table, a demonstrated contradiction in the arithmetic: the objection is one the paper cannot survive, which is what 'devastating' means.",
    "'Diffuse' means spread out and unfocused, the opposite of an exact table; 'courteous' describes her manner, not the force of the objection; 'tentative' is contradicted by the arithmetic shown.")

add("fb8-12",
    "The museum's attribution is ____: the painting matches the artist's palette and the "
    "period, and the only documentary evidence for it is a dealer's note from 1952.",
    ["certain", "fraudulent", "provisional", "quite irrelevant"], 2,
    "strong physical evidence and one thin document is the balance the colon sets",
    "A match of palette and period supports the attribution, but a single dealer's note is too little documentary backing to close the question. 'Provisional' names a conclusion held pending more.",
    "'Certain' overstates what one note can establish; 'fraudulent' would require bad faith; 'irrelevant' describes the evidence's bearing rather than the attribution's standing.")

add("fb8-13",
    "The two companies' accounts of the negotiation are ____: each concedes the same "
    "three points and disputes the same one.",
    ["contradictory", "convergent", "self-serving", "incomplete"], 1,
    "the same concessions and the same single dispute on both sides is agreement about the shape",
    "Two accounts that agree on three points and contest one are moving towards each other, which is what 'convergent' names.",
    "'Contradictory' would mean the accounts conflict throughout, and the sentence says they agree on three of four; 'self-serving' would explain a bias, not a pattern of agreement.")

add("fb8-14",
    "The teacher's correction was ____: she wrote the rule beside the error and the page "
    "number of the rule's statement.",
    ["peremptory", "exemplary", "perfunctory", "harsh"], 1,
    "a rule, a page reference and the error together are a model of what a correction can be",
    "Naming the error, the rule it broke and where the rule is stated is a correction that could serve as a pattern for others, which is what 'exemplary' means.",
    "'Perfunctory' and 'peremptory' both describe a correction done without care, which the page reference contradicts; 'harsh' describes severity, and supplying the rule is the opposite.")

add("fb8-15",
    "The results are ____: the effect held in four of the five trials and disappeared "
    "entirely in the fifth.",
    ["inconclusive", "robust", "negligible", "conclusive in part"], 0,
    "four holds and one disappearance on the same protocol leaves the question open",
    "An effect that fails in one trial out of five under the same conditions has not been established, which is what 'inconclusive' means.",
    "'Robust' would mean the effect survived every trial; 'conclusive' is what the fifth trial prevents; 'negligible' concerns size, and the sentence concerns consistency.")

add("fb8-16",
    "The translator's preface is ____: it explains why she chose free verse and says "
    "nothing about her choice of words.",
    ["comprehensive", "one-sided", "hostile", "learned"], 1,
    "one choice explained and another left out is the account's coverage",
    "A preface that justifies one decision and passes over another presents only part of the translator's reasoning, which is what 'one-sided' means.",
    "'Comprehensive' is denied by the omission; 'hostile' names a tone; 'learned' concerns how much scholarship is on show, not what was covered.")

add("fb8-17",
    "The village's account of the flood is ____: it names eight houses that were lost and "
    "does not mention the two that were never rebuilt.",
    ["exhaustive", "selective", "confused", "recent"], 1,
    "a documented omission is a choice about what to include",
    "An account that lists some losses and leaves out others that are known has chosen its contents, which is what 'selective' means.",
    "'Exhaustive' is contradicted by the two omitted houses; 'confused' would mean the account contradicts itself, not that it omits; 'recent' concerns date.")

add("fb8-18",
    "The firm's explanation was ____: it blamed the weather for the delay and had "
    "purchased the components three months late.",
    ["coherent", "disingenuous", "technical", "belated"], 1,
    "a stated cause undercut by the firm's own conduct is a claim not to be trusted",
    "Weather is offered as the cause while the late purchase is the firm's own doing, which makes the explanation one that knows better, and 'disingenuous' names that.",
    "'Coherent' would mean the explanation held together, and the two clauses pull it apart; 'technical' concerns its vocabulary; 'belated' concerns when it was given.")

add("fb8-19",
    "The lecture was ____: two of the four case studies were drawn from the same firm "
    "under two different names.",
    ["representative", "flawed", "energetic", "advanced"], 1,
    "one firm counted twice in a small sample is a defect in the evidence",
    "Two of four cases turning out to be the same firm means the material is not what it appears, which is what 'flawed' names.",
    "'Representative' is what the duplication undermines; 'energetic' describes delivery; 'advanced' describes level.")

add("fb8-20",
    "The apology was ____: it was issued within the hour and named nobody who had been "
    "harmed.",
    ["belated", "incomplete", "grudging", "fulness of feeling"], 1,
    "promptness satisfied and the substance missing is the balance the sentence strikes",
    "An apology that arrives at once but names none of the people affected has done half its work, which is what 'incomplete' means.",
    "'Belated' is contradicted by the hour; 'grudging' would need evidence of reluctance, and speed suggests the opposite; 'fulsome' means excessive and flattering, which this apology is not.")

add("fb8-21",
    "The judge's reasoning is ____: it is careful and it rests on a statute that was "
    "repealed before the case began.",
    ["sound", "defective", "terse", "generous"], 1,
    "careful form on a repealed authority is a reasoning that fails in substance",
    "Care taken over an argument whose foundation has been repealed produces reasoning that cannot stand, which is what 'defective' names.",
    "'Sound' is denied by the repealed statute; 'terse' concerns length, and the reasoning is called careful; 'generous' describes a disposition, not an argument.")

add("fb8-22",
    "The data are ____: the sample is large, the collection was supervised, and the "
    "questionnaire changed halfway through.",
    ["uniform", "compromised", "abundant", "recent"], 1,
    "a mid-study change of instrument undermines comparability",
    "A questionnaire altered partway means the earlier and later responses were not gathered the same way, which damages the data's comparability: 'compromised' names that.",
    "'Abundant' is already established by the large sample and misses the problem; 'uniform' is exactly what the change destroys; 'recent' concerns date.")

add("fb8-23",
    "The witness's manner was ____: she answered every question in the same flat tone, "
    "whether it was about her own safety or the weather.",
    ["impassive", "agitated", "evasive", "courteous"], 0,
    "one tone for danger and trivia is the absence of visible feeling",
    "The same flat tone for a question about her safety and one about the weather is a manner that shows nothing, which is what 'impassive' means.",
    "'Agitated' is what the flatness denies; 'evasive' would mean she dodged questions, and the sentence says she answered them; 'courteous' concerns politeness.")

add("fb8-24",
    "The proposal is ____: it asks for the whole budget in the first year and promises "
    "results in the fifth.",
    ["prudent", "front-loaded", "modest", "reversible later"], 1,
    "spending at the start and reward at the end is the shape the colon describes",
    "A budget drawn down entirely in year one with returns only in year five is arranged with the cost at the front, which is what 'front-loaded' names.",
    "'Prudent' would imply a spreading of risk, and the shape described is the opposite; 'modest' is contradicted by the whole budget; 'reversible' concerns whether it can be undone.")

add("fb8-25",
    "The historian's use of sources is ____: she quotes the accounts that undermine her "
    "thesis at greater length than those that support it.",
    ["partisan", "scrupulous", "haphazard", "economical"], 1,
    "giving the opposing evidence more room than one's own is the mark of care",
    "Quoting hostile accounts at greater length than friendly ones is a discipline that works against the writer's own case, which is what 'scrupulous' means.",
    "'Partisan' is the opposite of what longer quotation of hostile sources shows; 'haphazard' would mean no principle governed the choice; 'economical' would mean she quoted less, and she quotes the opposition more.")

# The shelf's own set records. Titles and notes follow the first four sets, which
# this module's sets continue: "Single Blank 05" and so on, with a note saying what
# the twenty-five items in that set are testing.
# --- Set 21: one blank, the exam's three one-blank families mixed ------------
# 2019-2026 ask one blank 8-11 times a paper, in three registers: a fixed
# expression whose particle decides it, a vocabulary item the sentence defines,
# and a phrasal verb naming what a situation calls for. This set mixes all three
# so the shape is met in the order a paper presents it rather than in blocks.
add("fb21-01",
    "The clerk had been passed over twice, so when the promotion came he was in no ____ to "
    "argue about the terms.",
    ["mood", "mind", "temper", "spirit"], 0,
    "'in no ____ to' is a fixed frame, and only one noun of the four fills it",
    "The idiom is 'in no mood to do something', meaning disinclined. The promotion arriving after two snubs explains the disinclination exactly.",
    "'In no mind to' is not an idiom, 'temper' would need 'in a temper' without the negative frame, and 'spirit' belongs to 'in good spirits', which is a state rather than a willingness.")

add("fb21-02",
    "The minister's answer was so ____ that the committee could not tell whether he had "
    "accepted the recommendation or rejected it.",
    ["equivocal", "verbose", "deferential", "categorical"], 0,
    "'could not tell whether' is the definition the sentence supplies",
    "An answer that leaves the committee unable to say which way it went is equivocal, which is to say deliberately open to both readings.",
    "'Categorical' is the opposite, an answer with no doubt in it. 'Verbose' is about length and 'deferential' about manner, and neither explains why the committee could not tell.")

add("fb21-03",
    "For years the two departments had worked at ____ purposes, one trying to cut costs and "
    "the other to spend the budget before the year ended.",
    ["cross", "odd", "shared", "opposite"], 0,
    "the two aims named in the second half are opposed, and the frame is a fixed one",
    "'At cross purposes' means working towards ends that defeat each other, which is what cutting costs and spending down a budget do.",
    "'At odds' would fit the meaning but the noun here must take 'at ____ purposes', and 'shared' and 'opposite' would both need different prepositions to work.")

add("fb21-04",
    "The inspector's report was ____ about the cause of the fire, naming three possibilities "
    "and committing to none of them.",
    ["reticent", "circumspect", "definite", "scathing"], 0,
    "naming three and committing to none is the behaviour the word must describe",
    "An account that lists possibilities and settles on none is being reticent about the cause, holding back the judgement the reader wants.",
    "'Definite' is contradicted by the three possibilities, and 'scathing' is a tone the sentence never reports; 'circumspect' would describe care rather than the withholding the three unnamed possibilities show.")

add("fb21-05",
    "The two firms had been ____ horns over the contract for a year before either of them "
    "noticed that a third firm had won it.",
    ["locking", "butting", "crossing", "taking"], 0,
    "'____ horns' is the fixed expression, and 'over the contract' names the dispute",
    "'Lock horns' means to become locked in argument, which is what a year of contest over one contract is.",
    "'Butt' takes 'heads' rather than horns, 'cross swords' takes swords, and 'take horns' is not an expression at all; the distractors are the malformed variants the exam builds.")

add("fb21-06",
    "Her account of the meeting was ____ in every particular, and the two colleagues who had "
    "been present confirmed each detail without prompting.",
    ["accurate", "plausible", "partial", "vague"], 0,
    "independent confirmation of each detail is the test the sentence applies",
    "An account confirmed detail by detail by two people who were there is accurate in every particular.",
    "'Plausible' would be the word for an account that merely sounds right, which the confirmations make unnecessary. 'Partial' and 'vague' are contradicted by 'every particular'.")

add("fb21-07",
    "The old caretaker knew the building's ____ better than any plan did, and could say which "
    "wall was load-bearing without looking at it.",
    ["layout", "output", "outlay", "outlook"], 0,
    "which wall bears weight is a question about how the building is arranged",
    "The internal arrangement of a building is its layout, and knowing which wall carries the load is knowing the arrangement rather than the appearance.",
    "'Outlay' is money spent, 'outlook' is a view or a prospect, and 'output' is what a system produces; none of them is a property a building has.")

add("fb21-08",
    "The committee's language was deliberately ____, using words that each member could read "
    "as agreeing with the position that member already held.",
    ["studied", "slippery", "precise", "blunt"], 0,
    "words that each reader can take as agreement are words chosen to be elastic",
    "Language that lets every member hear their own view endorsed is slippery, and 'deliberately' says the slipperiness was chosen rather than accidental.",
    "'Precise' and 'blunt' close meanings down where the sentence needs them left open. 'Studied' describes care and deliberation, not the effect of the wording on the members.")

add("fb21-09",
    "He had a ____ escape when the ladder gave way, catching the gutter with one hand as he "
    "fell.",
    ["narrow", "close", "near", "tight"], 0,
    "'a ____ escape' is a fixed frame, and the catch by one hand is the margin",
    "'A narrow escape' means to come very close to harm and avoid it, which catching the gutter as he fell describes.",
    "'Close' overlaps in meaning but 'a close escape' is not the established form; 'near' belongs to 'a near miss', which is the opposite outcome, and 'tight' takes 'corner' rather than escape.")

add("fb21-10",
    "The lecturer's digressions were so ____ that the audience lost the thread within ten "
    "minutes and never recovered it.",
    ["frequent", "fertile", "relevant", "circuitous"], 0,
    "the thread is lost once and never picked up, which points at how far the talk wandered",
    "Digressions that carry a listener away from the argument and leave them unable to return are circuitous, which is a matter of route rather than of number.",
    "'Relevant' contradicts the loss of the thread, 'fertile' is a compliment the sentence does not pay, and 'frequent' counts the digressions rather than describing where they took the audience.")

add("fb21-11",
    "The two witnesses had been ____ at each other in the corridor, and the usher had to "
    "separate them before the hearing resumed.",
    ["hissing", "snapping", "barking", "glaring"], 0,
    "the usher's intervention shows an exchange rather than a look",
    "'Hissing at each other' names a low, hostile exchange of words, which is what requires an usher to step between two people.",
    "'Glaring' is silent and would not need separating, and 'snapping' and 'barking' take 'at' but describe a single utterance rather than a sustained exchange.")

add("fb21-12",
    "The scheme was ____ from the start: the funding arrived after the deadline it was meant "
    "to meet, and the staff were hired after the work had been done.",
    ["doomed", "delayed", "flawed", "ambitious"], 0,
    "funds after the deadline and staff after the work are failures the sentence treats as fatal",
    "A scheme whose money and its people arrive after the moment they were needed has no path to success, which is what 'doomed from the start' asserts.",
    "'Delayed' understates two failures that are sequential and terminal, and 'ambitious' and 'flawed' name a scale and a judgement the two clauses do not support.")

add("fb21-13",
    "The apprentice had been taken under the master's ____ and was expected to copy every "
    "joint before he was allowed to cut one himself.",
    ["wing", "arm", "hand", "care"], 0,
    "'taken under the ____' is a fixed frame for a person being mentored, and copying joints is what that mentorship looks like",
    "'Taken under someone's wing' means taken into their protection and guidance, which is what an apprentice copying joints before cutting one is.",
    "'Under someone's hand' means under their control rather than their teaching, 'arm' is not used in this frame at all, and 'care' would need 'in the care of' rather than 'under the care'.")

add("fb21-14",
    "The evidence was ____, resting on one receipt and the recollection of a single clerk.",
    ["thin", "sparse", "narrow", "slender"], 0,
    "one receipt and one recollection is the whole of it, which the word must measure",
    "Evidence that amounts to a single receipt and a single memory is thin, which is a statement about how much of it there is.",
    "'Slender' is close but collocates with 'hope' and 'majority' rather than evidence in this register, 'narrow' describes scope rather than quantity, and 'sparse' is used of distributions rather than of a case.")

add("fb21-15",
    "The two accounts had been ____ together so often that the error had become the version "
    "everyone repeated.",
    ["pieced", "cobbled", "patched", "strung"], 0,
    "an error surviving repetition means the accounts were joined into one narrative",
    "'Cobbled together' means assembled roughly from whatever was at hand, which is how an error gets built into a story before it becomes the received version.",
    "'Pieced together' implies care and would not explain the error, 'patched' takes 'up' and describes repair, and 'strung together' is used of words or excuses rather than accounts.")

add("fb21-16",
    "The report's recommendations were ____ enough to be adopted by a committee that had "
    "rejected three more radical proposals that year.",
    ["modest", "vague", "urgent", "expensive"], 0,
    "adoption by a committee that has already refused radical proposals points at scale",
    "Recommendations a cautious committee will accept after refusing radical ones are modest in scope, which is what made them adoptable rather than what made them good.",
    "'Urgent' and 'expensive' describe pressure and cost, neither of which the contrast with radical proposals supplies, and 'vague' would explain adoption for a different reason than the sentence's own.")

add("fb21-17",
    "The evidence was entirely ____, and the case rested on the order in which the events had "
    "been written down rather than on any of them.",
    ["circumstantial", "hearsay", "documentary", "direct"], 0,
    "'rested on the order in which the events had been written down' is the definition the sentence supplies",
    "A case built on the sequence of events rather than on the events themselves is circumstantial: it invites an inference instead of establishing a fact.",
    "'Documentary' would name the medium and the sentence is describing the kind of inference, 'direct' is what the sentence denies, and 'hearsay' is a rule about who said it rather than about what the order proves.")

add("fb21-18",
    "The village had been ____ by the flood for three days, and the first lorry of supplies "
    "reached it on the fourth.",
    ["cut off", "cut up", "cut in", "cut out"], 0,
    "'by the flood' plus three days without supplies is the effect the particle must produce",
    "'Cut off' means isolated from what surrounds it, which is what a flood does to a village before a lorry can reach it.",
    "'Cut up' means upset, 'cut in' means interrupt, and 'cut out' means remove; the exam builds exactly these one-particle distractors.")

add("fb21-19",
    "The argument was ____ enough to persuade the board and weak enough to fall apart the "
    "moment the auditors read it.",
    ["cogent", "plausible", "detailed", "confident"], 0,
    "the two halves pull against each other, so the word must name the strength that failed",
    "A case strong enough to carry a board and not strong enough to survive scrutiny is cogent on its surface, which is what makes the second half a surprise rather than a contradiction.",
    "'Plausible' is the weaker claim and would make the board's persuasion puzzling; 'detailed' and 'confident' describe the presentation rather than the reasoning.")

add("fb21-20",
    "The tenants had been ____ over the repairs for two years, and the landlord had answered "
    "none of the letters.",
    ["haggling", "quarrelling", "bargaining", "wrangling"], 0,
    "'over the repairs' with unanswered letters names a dispute rather than a negotiation",
    "'Wrangling over' means arguing at length and without resolution, which is what two years of unanswered letters describes.",
    "'Bargaining' and 'haggling' both imply a price being settled, which repairs are not, and 'quarrelling' would take 'about' rather than 'over the repairs' in this idiom.")

add("fb21-21",
    "The manuscript's marginal notes were ____ to the historian, since they recorded the "
    "reactions of a reader who had known the author.",
    ["invaluable", "valueless", "worthless", "negligible"], 0,
    "a reader who knew the author gives the notes a worth the sentence is measuring",
    "Notes by a reader who knew the author are invaluable, which means beyond price rather than without price.",
    "'Valueless' and 'worthless' are the trap, since they differ from 'invaluable' by one letter; 'negligible' is a quantity too small to matter, which the sentence's interest denies.")

add("fb21-22",
    "The department's figures had been ____ with the regional office's for a decade, and "
    "nobody had noticed that the two sets counted different things.",
    ["compared", "collated", "conflated", "contrasted"], 0,
    "two sets counting different things were treated as one, which the verb must name",
    "Numbers treated as though they measured the same thing when they did not have been conflated, which is exactly the error nobody noticed.",
    "'Compared' and 'contrasted' both keep the two sets apart, which is what would have exposed the difference. 'Collated' means gathered in order and does not carry the mistake.")

add("fb21-23",
    "The play's second act was ____ with incident and the third with none, and the audience "
    "left arguing about which half was worse.",
    ["teeming", "rife", "brimming", "thick"], 0,
    "'with incident' takes one of these and the framework is a fixed collocation",
    "'Teeming with' means full of, and it is the form used of a text or a place crowded with things, which is what the second act is.",
    "'Rife with' is used of something bad spreading, such as rumour or corruption, and would not be said of incident; 'brimming' takes 'with' but implies a container about to overflow, and 'thick with' is used of smoke or foliage.")

add("fb21-24",
    "The two theories make the same predictions and differ only in their ____, which is why "
    "no experiment has separated them.",
    ["assumptions", "methods", "authors", "funding"], 0,
    "'same predictions' and 'no experiment' locate the difference in what each begins from",
    "Theories that predict identically while starting from different premises differ in their assumptions, which is the only difference an experiment could not detect.",
    "'Methods' and 'authors' are not properties a theory's predictions could be identical across, and 'funding' is not a part of a theory at all.")

add("fb21-25",
    "The letter had been ____ so many times that the signature was the only thing on it that "
    "anyone could read.",
    ["photocopied", "transcribed", "drafted", "circulated"], 0,
    "a signature surviving while the text does not is the signature of repeated copying",
    "Text that fades while a signature remains is what repeated photocopying leaves behind, since each copy loses a little of the original.",
    "'Transcribed' would improve legibility rather than destroy it, 'drafted' is the first version and not a later one, and 'circulated' describes distribution without loss.")

SETS = [
    {'id': 'fill-blank-05', 'title': 'Single Blank 05',
     'subtitle': 'Fixed expressions: one preposition decides it',
     'note': 'Twenty-five one-blank items of the kind IPMAT Indore asks most often in this shape: idioms and phrasal verbs. The distractors are malformed variants of the same expression, differing by one preposition or one noun, so the item turns on knowing the expression rather than on guessing its meaning.',
     'durationMin': 20,
     'ids': ['fb5-%02d' % i for i in range(1, 26)]},
    {'id': 'fill-blank-06', 'title': 'Single Blank 06',
     'subtitle': 'Phrasal verbs: which situation calls for which',
     'note': 'Twenty-five more one-blank items on phrasal verbs, with the particle carrying the meaning. Each sentence describes a situation and one expression names it exactly.',
     'durationMin': 20,
     'ids': ['fb6-%02d' % i for i in range(1, 26)]},
    {'id': 'fill-blank-07', 'title': 'Single Blank 07',
     'subtitle': 'Vocabulary in context',
     'note': 'Twenty-five one-blank items in the exam\u2019s other one-blank register: a sentence that supplies its own definition in a colon, a list or a contrast, and four same-register words of which one satisfies it.',
     'durationMin': 20,
     'ids': ['fb7-%02d' % i for i in range(1, 26)]},
    {'id': 'fill-blank-08', 'title': 'Single Blank 08',
     'subtitle': 'Vocabulary in context: the harder half',
     'note': 'Twenty-five more, where every option belongs to the right register and the sentence decides between them on a distinction of degree, scope or direction rather than on meaning alone.',
     'durationMin': 20,
     'ids': ['fb8-%02d' % i for i in range(1, 26)]},

    {'id': 'fill-blank-21', 'title': 'Single Blank 21',
     'subtitle': 'The three one-blank registers, mixed',
     'note': 'Twenty-five one-blank items in the order a paper presents them rather than in blocks: a fixed expression whose particle decides it, a vocabulary item the sentence defines in its own words, and a phrasal verb naming what a situation calls for.',
     'durationMin': 20,
     'ids': ['fb21-%02d' % i for i in range(1, 26)]},
]

# Deal the keys round A-D once every set is written.
model.balance(ITEMS)
