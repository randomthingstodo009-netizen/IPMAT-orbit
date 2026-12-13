"""Exam Mock 08 — the verbal half, written whole for the sixth paper.

The five shipped mocks draw on written sets A-E, and `mock_clone_gate.py` holds
the verbal section to zero shared templates between papers: reusing a passage
would put the same reading in front of a candidate twice, and reusing a stem
would make the section a reprint. So this file carries a complete set F.

Layout, from the 2026 paper's block split -- the same split `varc_engine`
assembles and asserts for every paper:

    reading comprehension   12   two passages of six
    phrasal verbs            3
    idioms                   3
    paragraph completion     4
    error correction         5
    sentence completion      7   six multi-blank plus one single blank
    paragraph jumbles        5   typed as a five-digit order
    conversation analysis    6   six questions on one transcript

What the 2019-2026 survey changed here
--------------------------------------
The older papers (2019-2021) put 45-60% of the verbal section on vocabulary and
idioms. From 2025 the block moved: vocabulary is 13-16% and the space went to
paragraph completion, sentence completion and the conversation block, which has
appeared in every paper since 2025. This set follows the newer shape, because it
is the paper a candidate now sits.

Every jumble's key moves at least four of its five sentences, so
`exam_standard.pre_solved` finds nothing already solved.
"""
from __future__ import annotations


# --------------------------------------------------------------------------- #
# reading comprehension — two passages of six
# --------------------------------------------------------------------------- #

PASSAGE_F1 = (
    "Every large organisation now produces an annual statement of its "
    "environmental footprint, and almost every one of those statements begins "
    "from the same assumption: that the numbers are the hard part and the "
    "commitment follows from them. The audit is commissioned, the boundaries "
    "are argued over, the figure is published. What is rarely examined is "
    "whether the act of measuring changes what the organisation does, or merely "
    "changes what it can say about itself.\n\n"
    "The evidence from a decade of mandatory disclosure is less encouraging "
    "than the machinery suggests. Where reporting has been compulsory, the "
    "measured quantity of emissions falls reliably in the first few years and "
    "then flattens, while the number of pages devoted to the subject climbs. "
    "The pattern is consistent with an organisation learning to account for "
    "what it already does, rather than learning to do something different. "
    "Measurement makes a thing visible; visibility is not the same as "
    "incentive, and it is incentive that moves a figure.\n\n"
    "This is not an argument against measurement. A firm that cannot describe "
    "its footprint cannot begin to reduce it, and the first years of disclosure "
    "produce genuine reductions, because the cheapest savings are simply "
    "unclaimed. The error is to treat the later plateau as a failure of effort. "
    "It is a failure of design: the audit stops at the boundary the firm draws "
    "around itself, and most of what a firm could change lies outside that "
    "boundary, in suppliers and in customers who are counted only when a "
    "purchase crosses the line.\n\n"
    "The reforms worth arguing about are therefore dull ones about scope. Does "
    "the figure include the emissions of the things the firm buys, or only the "
    "ones it makes? Is a supplier's number audited, or merely asserted? These "
    "questions decide whether the statement describes an organisation or a "
    "supply chain, and the difference between the two is most of the answer."
)

RC_F1 = [
    {"topic": "Reading Comprehension",
     "prompt": "The author's central argument is that",
     "options": ["measurement is too expensive to justify.",
                 "disclosure changes what firms report more surely than what they do.",
                 "emissions always fall once they are audited.",
                 "supply chains cannot be measured at all."],
     "answer": 1,
     "explanation": ("The passage's third paragraph says the first years produce genuine "
                     "reductions and the plateau is 'a failure of design' -- so it is not "
                     "arguing measurement is worthless (which rules out the first and third "
                     "options, since it does claim early falls) but that measurement makes "
                     "things visible rather than changing incentives. 'Cannot be measured "
                     "at all' overstates the last paragraph, which asks whether a number is "
                     "audited or merely asserted."),
     "shortcut": "The author states the thesis directly: 'visibility is not the same as incentive'.",
     "trap": "The passage spends a paragraph on the early reductions, which makes a claim that disclosure works feel like the point."},

    {"topic": "Reading Comprehension",
     "prompt": "According to the passage, why does the measured quantity of emissions fall in the first years of compulsory reporting?",
     "options": ["because the cheapest savings have not yet been claimed",
                 "because auditing standards improve year on year",
                 "because firms move production to other countries",
                 "because the reported figure includes fewer activities"],
     "answer": 0,
     "explanation": ("The passage says the first years produce 'genuine reductions, because the "
                     "cheapest savings are simply unclaimed'. It does not mention standards "
                     "improving, relocation is never discussed, and nothing says the boundary "
                     "narrows -- the last paragraph's worry is the opposite, that the boundary "
                     "is too narrow from the start."),
     "shortcut": "The reason is given with 'because' in the third paragraph.",
     "trap": "The plateau is described later, and it is easy to answer the question about the plateau instead of the question asked."},

    {"topic": "Reading Comprehension",
     "prompt": "The comparison of falling figures with rising page counts is used to suggest that",
     "options": ["reports have become too technical for the public.",
                 "the machinery of reporting has outgrown its effect.",
                 "shareholders demand longer documents.",
                 "emissions data is unreliable."],
     "answer": 1,
     "explanation": ("The two observations are placed in one sentence to point at a widening gap "
                     "between the effort of reporting and its result: 'the number of pages "
                     "climbs' while the figure flattens. Nothing is said about public "
                     "comprehension, shareholder demand or data quality."),
     "shortcut": "Two clauses joined by 'while' are a contrast, and the contrast is the claim.",
     "trap": "Reading the sentence as a complaint about length, when length is the evidence and not the subject."},

    {"topic": "Reading Comprehension",
     "prompt": "The word 'dull' in the final paragraph is used to",
     "options": ["criticise the quality of the reforms proposed so far.",
                 "signal that the important questions are procedural rather than dramatic.",
                 "dismiss the scope questions as unimportant.",
                 "suggest that the reforms would be easy to pass."],
     "answer": 1,
     "explanation": ("The sentence is 'the reforms worth arguing about are therefore dull ones "
                     "about scope', followed by an explanation of why scope decides the "
                     "answer. 'Dull' concedes that the questions lack drama while insisting "
                     "they carry the argument -- it is not a criticism of the reforms and not "
                     "a dismissal, and ease of passing is never raised."),
     "shortcut": "The word is chosen against 'worth arguing about': the contrast is the point.",
     "trap": "Reading 'dull' as disapproval, which reverses the sentence it appears in."},

    {"topic": "Reading Comprehension",
     "prompt": "Which of the following would the author most likely regard as a genuine improvement in disclosure?",
     "options": ["a shorter report with a lower headline figure",
                 "a report that includes audited figures for what the firm buys",
                 "a report that covers more years of the firm's own emissions",
                 "a report that explains why the plateau occurred"],
     "answer": 1,
     "explanation": ("The reforms the author endorses are about scope: whether purchases are "
                     "included and whether a supplier's number is 'audited, or merely "
                     "asserted'. The second option is exactly that pair. A lower headline "
                     "figure is the outcome, not the reform; more years of the firm's own "
                     "figures widens the boundary in time but not in scope; explaining the "
                     "plateau does not change what is counted."),
     "shortcut": "The last paragraph names two questions, and the right option answers both.",
     "trap": "The first option sounds like success, but the passage treats the headline figure as precisely what is inadequate."},

    {"topic": "Reading Comprehension",
     "prompt": "The passage's attitude to compulsory reporting is best described as",
     "options": ["hostile, because it has produced no reductions.",
                 "supportive but concerned about its scope.",
                 "indifferent, because it changes nothing.",
                 "enthusiastic, because emissions fall reliably."],
     "answer": 1,
     "explanation": ("The author twice defends measurement -- 'not an argument against "
                     "measurement', and the genuine early reductions -- while arguing that the "
                     "design stops short. That is support with a specific criticism. "
                     "'Hostile' and 'indifferent' contradict the defence, and 'enthusiastic' "
                     "ignores the plateau and the fourth paragraph."),
     "shortcut": "The concessive sentence 'this is not an argument against measurement' does the work.",
     "trap": "The critical middle paragraph is longer than the concessive one, which makes a hostile reading feel right."},
]

PASSAGE_F2 = (
    "The argument for open access to scholarly literature has been made almost "
    "entirely in the language of fairness: the public pays for research through "
    "taxes, so the public should be able to read it. That argument is sound, and "
    "it has persuaded a great many institutions. It has not, however, persuaded "
    "the publishers, and the reason is that fairness addresses the wrong "
    "constraint.\n\n"
    "Consider what a publisher of a subscription journal actually sells. It does "
    "not sell the articles; the articles are given to it, usually without "
    "payment, by authors who want them read. What it sells is the absence of "
    "chaos -- selection, copy-editing, the arranging of a corpus into issues a "
    "library can buy in one transaction, and the standing of a place to publish "
    "that tenure committees will recognise. Any of those can be provided "
    "elsewhere, and all of them have been, but not yet at the same time and not "
    "yet with the same name on the cover.\n\n"
    "This is why the fight over access has been so strangely partial. Where a "
    "discipline has a preprint culture, access is largely settled and the "
    "publisher's role shrinks to certification. Where it does not, the same "
    "arguments that persuade a physicist leave a historian untouched, because "
    "what the historian's field buys from the publisher is reputation, and "
    "reputation is not a thing that a mandate can distribute.\n\n"
    "None of this means the fairness argument is wrong, only that it is "
    "incomplete. A mandate that requires deposit in a repository changes what a "
    "library can cancel. It does not change what a hiring committee reads. The "
    "second is the harder problem, and it is the one the open-access movement "
    "has spent least time on."
)

RC_F2 = [
    {"topic": "Reading Comprehension",
     "prompt": "The passage is primarily concerned with",
     "options": ["the history of scholarly publishing.",
                 "why an argument that convinces many people fails to convince publishers.",
                 "the technical requirements of open repositories.",
                 "the cost of journal subscriptions to libraries."],
     "answer": 1,
     "explanation": ("The first paragraph sets the problem exactly: the fairness argument is "
                     "sound and has persuaded institutions but not publishers, and the reason "
                     "is that it addresses the wrong constraint. The rest of the passage "
                     "unpacks that. There is no history, no repository engineering and no "
                     "pricing discussion."),
     "shortcut": "The first paragraph states the puzzle the passage exists to explain.",
     "trap": "The second paragraph's description of what a publisher sells reads like history, and invites a descriptive answer."},

    {"topic": "Reading Comprehension",
     "prompt": "According to the passage, what does a subscription publisher principally provide?",
     "options": ["payment to authors for their work",
                 "ownership of the copyright in articles",
                 "selection, editing and recognised standing",
                 "free access for the reading public"],
     "answer": 2,
     "explanation": ("The passage lists exactly these: 'selection, copy-editing, the arranging "
                     "of a corpus into issues' and 'the standing of a place to publish'. It "
                     "says authors are usually unpaid, says nothing about copyright ownership, "
                     "and the entire complaint of the piece is that public access is not "
                     "provided."),
     "shortcut": "The middle paragraph answers 'what does it actually sell' in a list.",
     "trap": "The word 'copy-editing' looks like production, which invites an answer about printing rather than selection."},

    {"topic": "Reading Comprehension",
     "prompt": "The reference to physics and history is intended to show that",
     "options": ["science research is more valuable than historical research.",
                 "the access problem yields to different remedies in different fields.",
                 "historians are less interested in being read.",
                 "preprint servers are technically superior."],
     "answer": 1,
     "explanation": ("The pairing illustrates that the same argument leaves one discipline "
                     "settled and another untouched, because what each buys from the "
                     "publisher differs. Nothing in the passage ranks the disciplines' value, "
                     "claims historians care less about readers, or compares the software of "
                     "repositories."),
     "shortcut": "The sentence is introduced by 'this is why the fight has been so strangely partial'.",
     "trap": "The contrast between the two fields invites a value judgement the passage never makes."},

    {"topic": "Reading Comprehension",
     "prompt": "It can be inferred that the author considers a deposit mandate",
     "options": ["sufficient to settle the question of access.",
                 "useful but insufficient, because it does not alter prestige.",
                 "harmful, because it weakens peer review.",
                 "irrelevant to what libraries can cancel."],
     "answer": 1,
     "explanation": ("The last paragraph says a mandate 'changes what a library can cancel' -- "
                     "so it is useful -- and then that 'it does not change what a hiring "
                     "committee reads', which is 'the harder problem'. Peer review is never "
                     "said to be weakened, and calling the mandate irrelevant contradicts the "
                     "sentence that grants it an effect."),
     "shortcut": "The last two sentences set the mandate's effect against its limit.",
     "trap": "'Least time on' reads as dismissal, which makes 'harmful' or 'irrelevant' feel supported."},

    {"topic": "Reading Comprehension",
     "prompt": "Which best captures the author's view of the fairness argument?",
     "options": ["It is decisive and needs no supplement.",
                 "It is correct but addresses only part of the problem.",
                 "It is mistaken about who funds research.",
                 "It is persuasive to publishers but not to institutions."],
     "answer": 1,
     "explanation": ("The piece opens by calling it sound and closes by saying it is 'not "
                     "wrong, only incomplete'. It never disputes who funds research, and it "
                     "says the opposite of the last option: institutions are persuaded and "
                     "publishers are not."),
     "shortcut": "The closing sentence names the verdict: not wrong, only incomplete.",
     "trap": "Three paragraphs of criticism precede the concession, which makes 'mistaken' feel like the conclusion."},

    {"topic": "Reading Comprehension",
     "prompt": "The phrase 'the absence of chaos' suggests that the publisher's product is",
     "options": ["a physical object rather than a service.",
                 "order imposed on material it did not create.",
                 "a guarantee of factual accuracy.",
                 "a legal right to distribute."],
     "answer": 1,
     "explanation": ("The phrase introduces a list -- selection, copy-editing, arranging a "
                     "corpus -- all of which are organisational work done on articles given "
                     "to the publisher. The passage does not discuss physical production, "
                     "never promises accuracy, and separates copyright from what is sold by "
                     "describing the articles as given."),
     "shortcut": "The dash after the phrase lists what the absence of chaos consists of.",
     "trap": "'Absence of chaos' sounds like a quality guarantee, which would make accuracy the answer."},
]

# --------------------------------------------------------------------------- #
# conversation analysis — one transcript, six questions
# --------------------------------------------------------------------------- #

CONVERSATION_F = (
    "HOST: You have spent thirty years arguing that cities should stop planning "
    "for cars. Last month your own city opened a four-lane flyover. What "
    "happened?\n\n"
    "PLANNER: What happened is that I lost an argument, and the loss is "
    "instructive. The flyover is not a transport project. It is a queue "
    "management device, and it will do exactly what queue management does: it "
    "will move the bottleneck half a kilometre further out and make the first "
    "two years feel like a triumph.\n\n"
    "HOST: That is a strong claim. Anecdotally, people do seem to get to work "
    "faster after these things open.\n\n"
    "PLANNER: They do, briefly, and that is the trap. If you widen a road, the "
    "journey becomes cheaper, so more people make it, and within a few years the "
    "new capacity is full of trips that were not being made before. The road did "
    "not fail; it succeeded at the thing it was built to do, which was to "
    "increase the number of trips. It only looks like failure if you assumed the "
    "goal was fewer cars.\n\n"
    "HOST: So the engineers are not wrong, they are answering a different "
    "question.\n\n"
    "PLANNER: Precisely. And that is why I lost. The question 'how do we make "
    "this junction flow' has a technical answer and a budget line. The question "
    "'should this junction exist' has no owner in the municipal office. Nobody "
    "is paid to ask it, so nobody does, and the flyover is what you get when "
    "everyone is competent at the wrong level.\n\n"
    "HOST: Some would say the answer is simply to stop building roads.\n\n"
    "PLANNER: That is a slogan, not a policy. A city that stops building and "
    "does not build anything else has just frozen its transport at whatever it "
    "was doing, and if what it was doing was sprawling, it will keep sprawling "
    "more cheaply. The alternative is not fewer projects, it is projects of a "
    "different kind, and those are harder to buy because their benefits arrive "
    "as a thousand small changes rather than one ribbon-cutting."
)

CONVERSATION_QUESTIONS_F = [
    {"topic": "Conversation Analysis",
     "prompt": "The Planner calls the flyover a 'queue management device' in order to",
     "options": ["praise the engineering that built it.",
                 "redefine what the project is for, away from transport policy.",
                 "argue that queues cannot be managed.",
                 "explain the flyover's cost."],
     "answer": 1,
     "explanation": ("He follows the phrase by saying it is 'not a transport project', which is "
                     "a redefinition, and goes on to describe what it manages. He is not "
                     "praising it, does not claim queues are unmanageable, and never mentions "
                     "cost."),
     "shortcut": "The sentence after the label does the labelling work: 'not a transport project'.",
     "trap": "'Queue management' sounds like technical approval, which points at praise."},

    {"topic": "Conversation Analysis",
     "prompt": "The Planner says the road 'did not fail'. What does he mean?",
     "options": ["the project was never completed as designed",
                 "the project achieved its actual goal, which was more trips",
                 "the congestion was caused by bad driving",
                 "the engineers mismeasured the traffic"],
     "answer": 1,
     "explanation": ("He says it 'succeeded at the thing it was built to do, which was to "
                     "increase the number of trips', and that it only looks like failure "
                     "against a goal nobody set. He is not claiming incompleteness, blaming "
                     "drivers or alleging measurement error."),
     "shortcut": "The clause beginning 'which was to increase the number of trips' defines the goal.",
     "trap": "The Host's framing of failure is left in place for a paragraph, which makes an engineering-error answer feel available."},

    {"topic": "Conversation Analysis",
     "prompt": "The phrase 'competent at the wrong level' is used to criticise",
     "options": ["the engineers' technical skill.",
                 "the absence of anyone responsible for the larger question.",
                 "the Host's understanding of the problem.",
                 "the speed of municipal decision-making."],
     "answer": 1,
     "explanation": ("The Planner has just said that 'should this junction exist' has 'no "
                     "owner in the municipal office' and that 'nobody is paid to ask it'. The "
                     "criticism is of the missing role, not of anyone's competence -- he "
                     "explicitly says the question has a technical answer and a budget line. "
                     "The Host is not being criticised, and speed is never discussed."),
     "shortcut": "The clause immediately before the phrase names what is missing: an owner for the larger question.",
     "trap": "'Competent' in a criticism invites a reading that the engineers are the target."},

    {"topic": "Conversation Analysis",
     "prompt": "The Planner describes the road's benefits as 'a thousand small changes rather than one ribbon-cutting'. He means that projects of the kind he prefers",
     "options": ["are cheaper than roads.",
                 "produce visible publicity.",
                 "deliver benefits that are hard to attribute and so hard to fund.",
                 "require fewer public consultations."],
     "answer": 2,
     "explanation": ("The clause explains why the better projects are 'harder to buy': their "
                     "benefits arrive dispersed, without a single ceremony to point at. He "
                     "does not claim they are cheaper -- the sentence is about difficulty of "
                     "funding -- and visibility is what he says they lack."),
     "shortcut": "'Because' gives the reason: benefits arrive dispersed rather than in one ceremony.",
     "trap": "The contrast with ribbon-cutting reads as a complaint about publicity, when the point is about attribution and funding."},

    {"topic": "Conversation Analysis",
     "prompt": "How does the Planner respond to the suggestion that cities should stop building roads?",
     "options": ["He agrees, but says it is politically impossible.",
                 "He calls it a slogan and explains what it would fail to achieve.",
                 "He denies that the suggestion was made.",
                 "He argues that roads should be built more cheaply."],
     "answer": 1,
     "explanation": ("His reply is 'that is a slogan, not a policy', followed by the reason: a "
                     "city that stops building and builds nothing else 'has just frozen its "
                     "transport'. He neither agrees nor denies the suggestion, and cost per "
                     "road is not his subject."),
     "shortcut": "The first clause of the reply is the verdict.",
     "trap": "The agreement in the first half of the reply ('the alternative is not fewer projects') can be mistaken for assent to the slogan."},

    {"topic": "Conversation Analysis",
     "prompt": "The Host's contributions in the transcript mainly",
     "options": ["supply data that corrects the Planner.",
                 "state the opposing case so that it can be answered.",
                 "agree with everything the Planner says.",
                 "change the subject repeatedly."],
     "answer": 1,
     "explanation": ("Each Host turn voices the strongest counter-position -- 'people do seem "
                     "to get to work faster', 'the engineers are not wrong', 'stop building "
                     "roads' -- and each is then answered. He supplies no data of his own "
                     "beyond 'anecdotally', does not simply agree, and stays on the same "
                     "subject throughout."),
     "shortcut": "Ask what the Host turns do to the argument: they set up each reply.",
     "trap": "'Anecdotally' looks like evidence, which makes the data-supplying option attractive."},
]

# --------------------------------------------------------------------------- #
# word items
# --------------------------------------------------------------------------- #

PHRASAL_F = [
    {"topic": "Phrasal Verbs",
     "prompt": "The committee was asked to ______ the proposal line by line before any money was released.",
     "options": ["go through", "go off", "go under", "go along"],
     "answer": 0,
     "explanation": ("'Go through' means to examine in detail. 'Go off' means to explode or to "
                     "leave, 'go under' means to fail or sink, and 'go along' means to "
                     "cooperate -- none of which describes an examination of a document."),
     "shortcut": "The phrase 'line by line' marks a detailed reading.",
     "trap": "'Go along' shares the sense of proceeding, which is not the sense needed."},
    {"topic": "Phrasal Verbs",
     "prompt": "They had to ______ the launch twice because the safety tests were incomplete.",
     "options": ["put off", "put up", "put in", "put by"],
     "answer": 0,
     "explanation": ("'Put off' means to postpone, which is what incomplete tests force. 'Put "
                     "up' means to accommodate or to raise, 'put in' means to submit or "
                     "install, and 'put by' means to save."),
     "shortcut": "'Twice' plus a missing precondition is the signature of a postponement.",
     "trap": "'Put in' looks idiomatic with 'launch', but it takes an object of effort, not a date."},
    {"topic": "Phrasal Verbs",
     "prompt": "The minister's statement ______ badly with the union, which had expected a concession.",
     "options": ["went down", "went over", "went through", "went up"],
     "answer": 0,
     "explanation": ("'Went down' with a group means was received in a stated way. 'Went over' "
                     "means reviewed or examined, 'went through' means experienced or "
                     "examined, and 'went up' means rose or exploded."),
     "shortcut": "The adverb 'badly' after the verb signals reception, not motion.",
     "trap": "'Went over' also collocates with a statement, but in the sense of reviewing it, not receiving it."},
]

IDIOMS_F = [
    {"topic": "Idioms",
     "prompt": "When the funding was withdrawn a week before the event, the organisers had to ______.",
     "options": ["throw in the towel", "bite the bullet", "sit on the fence", "break the ice"],
     "answer": 0,
     "explanation": ("'Throw in the towel' means to admit defeat and stop. 'Bite the bullet' "
                     "means to endure something painful that must be done, 'sit on the fence' "
                     "means to avoid choosing, and 'break the ice' means to start a "
                     "conversation."),
     "shortcut": "Losing your means a week out is defeat, not endurance.",
     "trap": "'Bite the bullet' fits the idea of a painful necessity, but the sentence describes giving up, not carrying on."},
    {"topic": "Idioms",
     "prompt": "The two reports describe the same meeting, but they are ______.",
     "options": ["at sixes and sevens", "chalk and cheese", "in the same boat", "on the same page"],
     "answer": 1,
     "explanation": ("'Chalk and cheese' means two things that are completely unlike each "
                     "other, which is the contrast the sentence draws. 'At sixes and sevens' "
                     "means in disorder, 'in the same boat' and 'on the same page' both mean "
                     "in agreement -- the opposite of the sentence."),
     "shortcut": "The 'but' sets up a contrast between the two reports.",
     "trap": "'At sixes and sevens' also suggests a pair that does not match, but it describes confusion, not difference."},
    {"topic": "Idioms",
     "prompt": "The auditor was told to ______ and check the last two quarters again.",
     "options": ["go back to the drawing board", "leave no stone unturned",
                 "cut corners", "call it a day"],
     "answer": 1,
     "explanation": ("'Leave no stone unturned' means to examine everything, which is what a "
                     "re-check demands. 'Go back to the drawing board' means to start over "
                     "with a new plan, 'cut corners' means to do something cheaply and badly, "
                     "and 'call it a day' means to stop working."),
     "shortcut": "The instruction is to check again thoroughly, not to redesign.",
     "trap": "'Go back to the drawing board' also starts with 'go back', which matches the surface of the sentence."},
]

MULTI_F = [
    {"topic": "Sentence Completion",
     "prompt": "The report was ______ in its conclusions but ______ in its evidence, so the "
               "committee accepted the finding while doubting that it had been ______.",
     "options": ["cautious ... thin ... earned", "strident ... ample ... printed",
                 "vague ... generous ... funded", "decisive ... slight ... drafted"],
     "answer": 0,
     "explanation": ("The committee's split reaction -- accepting the finding, doubting the "
                     "support -- requires the first blank to be temperate and the second weak. "
                     "'Cautious ... thin ... earned' fits, since 'earned' names what thin "
                     "evidence fails to do. 'Strident ... ample' contradicts the doubt; "
                     "'vague ... generous' leaves nothing to doubt about the evidence; "
                     "'decisive ... slight' puts the weakness in the second blank but "
                     "'drafted' does not follow from it."),
     "shortcut": "Two reactions in one sentence: the first blank must carry the strength, the second the weakness.",
     "trap": "'Decisive ... slight' looks close, but the third blank has to follow from the second."},
    {"topic": "Sentence Completion",
     "prompt": "Far from being a ______ technology, the printing press was for its first fifty "
               "years a ______ one, priced beyond most readers and used mainly for material "
               "that already existed in manuscript.",
     "options": ["popular ... marginal", "marginal ... popular", "novel ... cheap",
                 "costly ... subsidised"],
     "answer": 0,
     "explanation": ("'Far from being' sets the first blank against the second, and the "
                     "evidence that follows -- priced beyond most readers, used for existing "
                     "material -- describes a technology with a small reach. So the press was "
                     "not popular but marginal. Reversing the two gives a sentence whose "
                     "evidence contradicts it; 'novel ... cheap' fails on price, and 'costly "
                     "... subsidised' fails because nothing in the sentence mentions subsidy."),
     "shortcut": "'Far from being X ... was Y' puts the two blanks in opposition; the evidence then tells you which is which.",
     "trap": "Both words are plausible for a press, so only the evidence after the comma settles the order."},
    {"topic": "Sentence Completion",
     "prompt": "Because the two accounts were written by ______ observers with no contact "
               "between them, their agreement on the timing is ______ evidence that the "
               "conversation occurred when it is said to have.",
     "options": ["independent ... strong", "hostile ... weak", "careless ... poor",
                 "biased ... compelling"],
     "answer": 0,
     "explanation": ("Agreement between observers who could not have coordinated is the classic "
                     "case for treating a report as reliable, so 'independent ... strong' "
                     "carries the sentence's logic. Hostile observers would still agree, but "
                     "the sentence gives no reason to think them hostile; careless observers "
                     "would weaken the inference; biased observers would too, so 'compelling' "
                     "would contradict the blank before it."),
     "shortcut": "The causal 'because' requires the first blank to explain the force of the second.",
     "trap": "'Hostile' is tempting because hostility sounds like scrutiny, but the sentence is about independence, not suspicion."},
    {"topic": "Sentence Completion",
     "prompt": "The novelist's late work is admired rather than ______: critics praise its "
               "______ construction while admitting that few readers finish it.",
     "options": ["enjoyed ... intricate", "read ... awkward", "bought ... simple",
                 "finished ... shoddy"],
     "answer": 0,
     "explanation": ("The colon explains the contrast in the first clause: admiration without "
                     "enjoyment. 'Admired rather than enjoyed' supplies it, and 'intricate' "
                     "is the quality critics would praise in work that few finish. 'Read ... "
                     "awkward' makes the construction a fault the critics would not praise; "
                     "'bought ... simple' is not a contrast of the same kind; 'finished ... "
                     "shoddy' repeats the last clause instead of contrasting with it."),
     "shortcut": "The colon means the second clause defines the contrast in the first.",
     "trap": "The last clause mentions finishing, which pulls attention towards 'finished' as the missing word."},
    {"topic": "Sentence Completion",
     "prompt": "A tariff is easy to ______ and hard to ______: the announcement takes a "
               "morning, the effects on supply chains take a decade to work through.",
     "options": ["announce ... reverse", "oppose ... defend", "calculate ... publish",
                 "enforce ... legislate"],
     "answer": 0,
     "explanation": ("The colon supplies the pair: a morning against a decade, which is the "
                     "difference between announcing and undoing. 'Oppose ... defend' has "
                     "nothing to do with the timescale given; 'calculate ... publish' is the "
                     "wrong order of difficulty; 'enforce ... legislate' puts the slower "
                     "process first, contradicting the decade."),
     "shortcut": "The colon after the pair explains it: short time first, long time second.",
     "trap": "'Enforce' sounds like the difficult half of a policy, but the sentence's own evidence is about reversal."},
    {"topic": "Sentence Completion",
     "prompt": "The archive is ______ rather than complete: what survives was kept because "
               "someone found it useful, so it ______ the interests of the literate and the "
               "official.",
     "options": ["selective ... reflects", "damaged ... conceals", "ordered ... ignores",
                 "private ... protects"],
     "answer": 0,
     "explanation": ("'Rather than complete' needs a word that means partial by design, and the "
                     "clause after the colon says why things were kept -- usefulness to "
                     "someone. 'Selective ... reflects' is that argument. 'Damaged' is "
                     "accidental loss, not design; 'ordered ... ignores' contradicts the "
                     "reason given for keeping things; 'private ... protects' does not follow "
                     "from literacy or office."),
     "shortcut": "The colon gives the mechanism, and the second blank must state its consequence.",
     "trap": "'Damaged' is a common thing to say about archives, but 'rather than complete' plus a reason points at selection."},
]

# The single-blank item the engine takes from the `vocab` slot.
FILLER_F = {
    "topic": "Sentence Completion",
    "prompt": "The lecture was so ______ that half the audience had left before the "
              "speaker reached her conclusion.",
    "options": ["tedious", "concise", "contentious", "lucid"],
    "answer": 0,
    "explanation": ("People leave when they are bored, so the missing word must describe "
                    "dullness. 'Concise' and 'lucid' are compliments that would keep an "
                    "audience, and 'contentious' would produce argument rather than an exit."),
    "shortcut": "The consequence -- half the audience gone -- dates the word, not the speaker's skill.",
    "trap": "'Contentious' explains strong reactions, which is not the same as an audience leaving.",
}

ERROR_F = [
    {"topic": "Error Correction",
     "prompt": "The manager, along with two of his assistants, were asked to prepare the "
               "estimate before Friday.",
     "options": ["was asked to prepare the estimate before Friday",
                 "were asked for preparing the estimate before Friday",
                 "was asked to preparing the estimate before Friday",
                 "were asked to prepare the estimate until Friday"],
     "answer": 0,
     "explanation": ("The subject is 'the manager'; 'along with two of his assistants' is a "
                     "parenthetical phrase and does not make the subject plural, so the verb "
                     "must be 'was'. 'Asked for preparing' and 'asked to preparing' both "
                     "misform the complement, and 'until Friday' changes the deadline to a "
                     "continuous period."),
     "shortcut": "Delete the phrase between the commas and read the sentence again: 'the manager were asked' is wrong.",
     "trap": "'Two of his assistants' sits next to the verb, which makes the plural feel correct."},
    {"topic": "Error Correction",
     "prompt": "Hardly had the train left the platform when the announcement was made that "
               "the service had been cancelled.",
     "options": ["when the announcement was made that the service had been cancelled",
                 "than the announcement was made that the service had been cancelled",
                 "when the announcement made that the service had been cancelled",
                 "when the announcement was made that the service has been cancelled"],
     "answer": 0,
     "explanation": ("'Hardly ... when' is the fixed pairing, and the past perfect 'had been "
                     "cancelled' is required because the cancellation precedes the "
                     "announcement. 'Than' belongs with 'no sooner'; 'the announcement made' "
                     "drops the auxiliary; 'has been cancelled' breaks the sequence of "
                     "tenses."),
     "shortcut": "Check the fixed frame first: hardly ... when, no sooner ... than.",
     "trap": "'Than' is correct with 'no sooner', and the two frames are easy to swap."},
    {"topic": "Error Correction",
     "prompt": "Neither the students nor the teacher were aware that the syllabus had been "
               "revised.",
     "options": ["nor the teacher was aware", "or the teacher were aware",
                 "nor the teacher were aware", "nor the teachers was aware"],
     "answer": 0,
     "explanation": ("With 'neither ... nor' the verb agrees with the nearer subject, which is "
                     "'the teacher' -- singular -- so 'was' is right. 'Or' cannot follow "
                     "'neither'; the third option keeps the plural verb; the fourth changes "
                     "the subject to the plural 'teachers' and then uses the singular verb."),
     "shortcut": "Find the subject nearest the verb; that is the one that agrees.",
     "trap": "The plural 'students' comes first and pulls the verb with it."},
    {"topic": "Error Correction",
     "prompt": "The committee has decided to postpone the decision until such time that the "
               "auditors submit their final report.",
     "options": ["until such time as the auditors submit",
                 "until such time that the auditors submits",
                 "until such time when the auditors submit",
                 "until such time as the auditors submits"],
     "answer": 0,
     "explanation": ("The fixed form is 'such time as', and 'the auditors' takes the plural "
                     "'submit'. The second and fourth options keep the singular verb; the "
                     "third substitutes 'when' for 'as'."),
     "shortcut": "'Such time as' is the set phrase; then agree the verb with 'auditors'.",
     "trap": "'That' reads naturally after 'time', which is exactly what makes the error easy to miss."},
    {"topic": "Error Correction",
     "prompt": "One of the reasons the proposal was rejected were that it had not been "
               "circulated to the members in time.",
     "options": ["was that it had not been circulated", "were that it was not circulated",
                 "was that it has not been circulated", "were that it had not circulated"],
     "answer": 0,
     "explanation": ("The subject is 'one', which is singular, so the verb is 'was' -- the "
                     "plural 'reasons' is inside a prepositional phrase. The tense must be "
                     "past perfect because the failure to circulate came before the "
                     "rejection, which rules out the third option; the fourth removes 'been' "
                     "and makes the proposal the thing that circulated."),
     "shortcut": "The head of the subject is 'one', not 'reasons'.",
     "trap": "'Reasons' is the nearest noun before the verb, so the plural reads as correct."},
]

COMPLETION_F = [
    {"topic": "Paragraph Completion",
     "prompt": "Most organisations treat a mistake as a failure of the person who made it, "
               "and therefore respond with training or with blame. ______. What such "
               "organisations miss is that the same error keeps recurring in different "
               "hands, which is evidence about the process rather than about the people.",
     "options": ["Both responses leave the process unchanged, so the conditions that produced the error remain in place.",
                 "Training is expensive, and few organisations can afford it at scale.",
                 "Blame is nevertheless necessary if standards are to be maintained.",
                 "People who make mistakes usually know that they have done so."],
     "answer": 0,
     "explanation": ("The next sentence says the error recurs 'in different hands' and that "
                     "this is evidence about the process. The missing sentence must therefore "
                     "connect person-level responses to an unchanged process, which is exactly "
                     "the first option. Cost, the necessity of blame and self-awareness do not "
                     "lead into the point that the process is untouched."),
     "shortcut": "The sentence after the gap names what is missed: the process. The gap must set that up.",
     "trap": "The third option is a familiar argument and sounds like a fair qualification, but it does not connect to the following sentence."},
    {"topic": "Paragraph Completion",
     "prompt": "For two centuries the novel was the form in which a society explained itself "
               "to itself, and the novelist could assume that a serious reader would give a "
               "long book a long stretch of attention. That assumption no longer holds. "
               "______. The form has not lost its power; it has lost its conditions.",
     "options": ["What has changed is not the appetite for narrative but the circumstances in which it is exercised.",
                 "Novels are now written more quickly than they were in the nineteenth century.",
                 "Readers today prefer non-fiction, which sells more copies.",
                 "The great novels of the past were serialised in magazines."],
     "answer": 0,
     "explanation": ("The closing sentence distinguishes the form's power from its conditions "
                     "of exercise, so the gap must name a change in circumstances while leaving "
                     "the appetite for narrative intact -- which the first option does "
                     "explicitly. Writing speed, a preference for non-fiction and serial "
                     "publication do not support the statement that follows."),
     "shortcut": "The last sentence is a summary of the gap: power kept, conditions lost.",
     "trap": "The non-fiction option sounds like evidence of changed reading habits, but it contradicts 'the form has not lost its power'."},
    {"topic": "Paragraph Completion",
     "prompt": "A city's bus network is judged by its average speed, and the average is the "
               "wrong measure. A network of fast arterial routes and a network of slow "
               "frequent ones can post the same figure while serving very different "
               "journeys. ______. The number that matters is how long a passenger waits, "
               "and that number is invisible in an average.",
     "options": ["Averages conceal exactly the variation that passengers experience.",
                 "Bus lanes are the cheapest way to raise average speed.",
                 "Passengers prefer faster journeys to more frequent ones.",
                 "Arterial routes are more expensive to operate than local ones."],
     "answer": 0,
     "explanation": ("The gap sits between two sentences about what an average hides and what "
                     "the passenger actually experiences, so it must be the statement that the "
                     "average conceals variation. Bus lanes, passenger preference and "
                     "operating cost are all plausible transport arguments but none of them "
                     "leads to the sentence about waiting time."),
     "shortcut": "Both neighbours are about what an average cannot show; the gap says so plainly.",
     "trap": "The bus-lane option is true-sounding policy, and policy is what the passage seems to be about."},
    {"topic": "Paragraph Completion",
     "prompt": "Translation is often described as a choice between fidelity and fluency, as "
               "though a translator must pick one. ______. A translation that is faithful to "
               "every word and unreadable in the target language has failed at the only task "
               "it had, which was to be read.",
     "options": ["But the description mistakes a tension for a fork: the two are obligations to be met together.",
                 "Most translators in practice choose fluency, because it sells more copies.",
                 "Fidelity is the older of the two ideals and the harder to define.",
                 "Readers rarely know the source language, so they cannot judge fidelity."],
     "answer": 0,
     "explanation": ("The passage rejects the either/or framing, and the sentence after the gap "
                     "argues that an unreadable translation has failed outright -- so the gap "
                     "must deny that these are alternatives. Describing what translators "
                     "usually choose, the age of the ideal, or readers' ignorance all accept "
                     "the fork rather than dissolve it."),
     "shortcut": "'As though' introduces a description the author is about to dispute.",
     "trap": "The option about what translators usually choose accepts the fork, which the last sentence rejects."},
]

JUMBLES_F = [
    {"topic": "Para Jumbles",
     "prompt": "The sentences below belong to one paragraph. Type the order as a five-digit number.\n"
               "1. The result is a building that is cheap to run and expensive to change.\n"
               "2. Every decision about a large building fixes some future cost.\n"
               "3. The cheapness is measured every month; the expense is discovered every decade.\n"
               "4. An air-conditioning system chosen in the design year sets the electricity bill for thirty years.\n"
               "5. So the incentives at the design stage point towards exactly the wrong things.",
     "answerText": "24135",
     "explanation": ("Sentence 2 gives the general claim about decisions fixing future costs, and "
                     "sentence 4 is its concrete instance, so 2 leads into 4. Sentence 1 names "
                     "the outcome (cheap to run, expensive to change) and sentence 3 explains "
                     "that outcome by contrasting how often each cost is measured, so 1 leads "
                     "into 3. Sentence 5 draws the inference and must close. The order is "
                     "2-4-1-3-5."),
     "shortcut": "Find the general statement (2), its instance (4), the outcome (1), its explanation (3), then the conclusion (5).",
     "trap": "Starting from 1 or 4, because both are self-contained sentences; neither can open a paragraph whose claim is in 2."},
    {"topic": "Para Jumbles",
     "prompt": "The sentences below belong to one paragraph. Type the order as a five-digit number.\n"
               "1. Yet the same committees that commission the research rarely fund the replication.\n"
               "2. A finding that has never been repeated is a hypothesis with a good reputation.\n"
               "3. The asymmetry is not a failure of understanding; it is a failure of incentives.\n"
               "4. Nobody in the room doubts that replication matters.\n"
               "5. Publishing a new result is a career; confirming an old one is a chore.",
     "answerText": "42153",
     "explanation": ("Sentence 4 states the shared belief and sentence 1 turns on it with 'yet', "
                     "so 4 precedes 1. Sentence 2 generalises what the previous pair implies "
                     "about unreplicated findings, and sentence 5 explains the asymmetry, "
                     "which sentence 3 then names outright as a failure of incentives. The "
                     "order is 4-2-1-5-3: belief, the consequence, the anomaly, the mechanism, "
                     "the diagnosis."),
     "shortcut": "'Yet' in 1 must follow a positive statement, and 'the asymmetry' in 3 must follow the pair that creates it.",
     "trap": "Putting 3 early because it reads like a topic sentence; 'the asymmetry' has no antecedent until 1 and 5 exist."},
    {"topic": "Para Jumbles",
     "prompt": "The sentences below belong to one paragraph. Type the order as a five-digit number.\n"
               "1. In the eighteenth century, ice was harvested from New England ponds and sold in the Caribbean.\n"
               "2. Cold was a commodity long before it was a utility.\n"
               "3. Refrigeration did not create the trade in cold; it destroyed it, by making cold local and cheap.\n"
               "4. The trade depended on a natural monopoly: somewhere was always colder than somewhere else.\n"
               "5. That is the usual pattern with a technology that replaces a geography.",
     "answerText": "21435",
     "explanation": ("Sentence 2 is the topic claim and sentence 1 the historical instance, so 2 "
                     "comes first. Sentence 4 explains why the trade was possible, and its "
                     "phrase 'natural monopoly' sets up sentence 3, which says what "
                     "refrigeration did to it. Sentence 5 generalises from the case and must "
                     "close. The order is 2-1-4-3-5."),
     "shortcut": "The claim (2) introduces the example (1); 'that is the usual pattern' can only finish.",
     "trap": "Opening with 1, which is vivid and self-contained, but leaves the paragraph without a claim."},
    {"topic": "Para Jumbles",
     "prompt": "The sentences below belong to one paragraph. Type the order as a five-digit number.\n"
               "1. That promise is only as good as the balance sheet behind it.\n"
               "2. An index of a thousand companies is not a thing anyone can buy.\n"
               "3. Because of this, the risk of a fund is not the risk of its holdings.\n"
               "4. What is bought is a promise to deliver the index's return, minus a fee.\n"
               "5. The distance between the index and the product is where most of the interesting questions live.",
     "answerText": "24513",
     "explanation": ("Sentence 2 makes the observation that the index itself cannot be bought, "
                     "and sentence 4 says what is bought instead, so 2 precedes 4. Sentence 1 "
                     "turns on 'that promise', which only sentence 4 introduces. Sentence 5 "
                     "names the gap between index and product, and sentence 3 states the "
                     "consequence. The order is 2-4-1-5-3, which moves four of the five "
                     "sentences out of their printed positions."),
     "shortcut": "Follow the noun phrases: the index (2), a promise (4), that promise (1), then the commentary (5) and the consequence (3).",
     "trap": "Reading 1 before 4, because 'that promise' looks like an opening; it has nothing to refer to until 4 has been read."},
    {"topic": "Para Jumbles",
     "prompt": "The sentences below belong to one paragraph. Type the order as a five-digit number.\n"
               "1. Most cities price parking below what the space costs to provide.\n"
               "2. The resulting shortage is then read as evidence of demand, and more spaces are built.\n"
               "3. Drivers circle for minutes looking for a space, burning fuel and patience.\n"
               "4. Each of those steps is individually reasonable and jointly absurd.\n"
               "5. The new spaces are priced below cost as well, so the shortage returns.",
     "answerText": "13254",
     "explanation": ("Sentence 1 gives the pricing fact, sentence 3 the immediate consequence for "
                     "drivers, and sentence 2 the response to that consequence. Sentence 5 says "
                     "the response reproduces the original condition, and sentence 4 comments on "
                     "the whole loop. The order is 1-3-2-5-4, and 4 can only close because "
                     "'those steps' needs the loop to be complete."),
     "shortcut": "Follow the loop: priced too low, shortage, more spaces, priced too low again, then the verdict.",
     "trap": "Putting 4 after 2, because 'those steps' seems to refer to the first two; it needs the loop closed in 5."},
]

# Every reading question carries its passage. Set E does this at the foot of its
# own file, and set F shipped without it: the twelve reading questions printed
# as bare questions with nothing above them, which is the exact fault the note
# at the end of varc_set_e.py describes. `indore_meta_gate` cannot see it,
# because that gate only asks whether a *caselet* carries a shared passage, and
# the reading block has no caselet. Two passages of six, attached here so the
# two questions sets cannot drift apart again.
for _q in RC_F1:
    _q["passage"] = PASSAGE_F1
for _q in RC_F2:
    _q["passage"] = PASSAGE_F2

RC_F = RC_F1 + RC_F2
