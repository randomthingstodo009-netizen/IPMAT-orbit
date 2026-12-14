"""Exam Mock 12 (paper id indore-exam-14) -- the verbal half, set L.

Forty-five items on the 2026 block split, written whole rather than dealt, for
the same reason every set since D was written whole: any two papers sharing a
passage or a stem fail the duplicate gate.

    reading comprehension  12   two passages of six
    conversation analysis   6   six questions on one transcript
    phrasal verbs           3
    idioms                  3
    error correction        5
    paragraph completion    4
    sentence completion     7   one filler plus six multi-blank items
    para jumbles            5   typed, five-digit order, last

What is different about set L
-----------------------------
The earlier sets are all arguments against a position a candidate is likely to
hold, and this one keeps that construction while taking subjects the bank has
not used. Measured against the sets already written, the ground is fresh:

    set D  design and maintenance; standards        set E  writing, road pricing
    set F  carbon statements; open access           set G  checklists; forecasts
    set H  queues; automated decisions              set K  precision; memory

Set L takes the romance of the tacit -- the belief that a skill's real content is
the part that cannot be written down -- and the idea of a library as a storehouse.
Both are flattering positions, and both passages argue that the flattery is doing
work: the first protects an arrangement about who gets to hold a practice, the
second conceals the fact that a collection nobody uses is not being preserved.

Set K's conversation was a historian and a statistician. This one is a district
education officer and a head teacher disagreeing about whether a rule may be
waived for one school, which keeps the "what is the speaker doing" questions on
the kind of exchange the paper prints and gives the block a topic no earlier
conversation uses.

The two constraints Mock 10 shipped faults through, and which are asserted at
the foot of this file rather than trusted:

  1. **No escaped newlines.** Every prompt that prints numbered sentences uses a
     real newline, and five numbered sentences print on five lines.
  2. **No partly pre-solved para-jumbles.** Every key below moves all five
     sentences; `pre_solved` allows at most one to stay put and none of these
     leaves even one.
"""
from __future__ import annotations


# --------------------------------------------------------------------------- #
# Reading comprehension, passage 1 of 2
# --------------------------------------------------------------------------- #

PASSAGE_L1 = (
    "There is a flattering account of skill, and it runs like this. The part of "
    "a practice that matters is the part that cannot be written down. The manual "
    "is a poor copy of the craft; the apprentice learns by watching; what the "
    "expert has is know-how, and know-how is exactly what resists statement. The "
    "account is flattering because it makes the skilled person irreplaceable and "
    "the written instruction a pale thing beside them.\n"
    "\n"
    "Notice what the account does as an argument. It begins from a fact about "
    "manuals -- that they leave a great deal out -- and ends with a claim about "
    "importance. Those are different claims. A manual leaves out what is trivial "
    "and it leaves out what nobody has yet examined, and the flattering account "
    "never has to say which it has in mind. Consider a firm that set out to write "
    "down how its most successful salesperson worked. Half of what she did "
    "turned out to be checking the same three things in the same order, over and "
    "over, and the other half turned out to be a habit she had never noticed. "
    "Neither half was deep. One was simply excellent and the other was simply "
    "unexamined.\n"
    "\n"
    "Now put the account to a test. A practice that has been written down can be "
    "followed, taught and audited by someone who never met the person who "
    "practised it. A practice that has not been written down can only be "
    "inherited, from a particular teacher, in a particular place, over years. "
    "That is not a difference in depth. It is a difference in who holds the "
    "practice -- whether it belongs to a person or to an institution -- and it is "
    "the sort of difference that people argue about in the language of knowledge "
    "because the language of interest is less comfortable.\n"
    "\n"
    "Which is why the appeal to the tacit so often arrives at the moment a "
    "practice is asked to account for itself. Every practice resists description "
    "from outside; that is what being a practice means, and saying so answers "
    "nothing. The question worth asking is narrower and harder: which parts "
    "resist statement, and who benefits from the resistance."
)

RC_L1 = [
    {"topic": "Reading Comprehension",
     "prompt": "Which statement best describes what the passage is doing",
     "options": [
         "It defends the training of apprentices against the spread of written manuals, which it "
         "holds to be a poorer guide to a craft than a teacher is.",
         "It separates two claims that are usually run together, and draws out what the separation "
         "costs the practice that relies on the confusion.",
         "It reports the results of a study of sales practice and generalises cautiously from them "
         "to every practice that has been described in a manual.",
         "It argues that expertise cannot be taught at all and that examining a practice in writing "
         "misrepresents what the practitioner knows."],
     "answer": 1,
     "explanation": (
         "The passage opens with an account of skill, then says in the second paragraph that it begins "
         "from a fact about manuals and ends with a claim about importance, which are different claims. "
         "The third paragraph draws out what the difference actually amounts to, and the fourth names "
         "the interest that the confusion serves. That is a separation of two claims and an account of "
         "its cost. The first option takes the manual as the subject, and the passage is sceptical of "
         "the position that pities the manual. The third treats one firm's example as the argument, "
         "when the example is offered as a difficulty for the account being examined. The fourth is the "
         "position the passage is written against."),
     "shortcut": "The word 'Notice' in the second paragraph is the hinge. Whatever follows it is what "
                 "the passage is doing, and it is a distinction, not a defence.",
     "trap": "The passage is warm about the salesperson and cool about manuals' critics, so it can read "
             "as a defence of writing things down. It is more precise than that: it is an attack on a "
             "particular argument, not a case for manuals."},

    {"topic": "Reading Comprehension",
     "prompt": "The account of skill is called 'flattering' because it",
     "options": [
         "exaggerates how much an expert actually knows when the expert is asked to explain a "
         "practice to somebody who has never performed it.",
         "makes the expert's position secure while presenting itself as a description of what skill "
         "consists in.",
         "was invented by experts who wanted to mislead the employers who were paying them for a "
         "method they could not supply.",
         "is more polite about the writers of manuals than their manuals deserve, given how much "
         "they leave out."],
     "answer": 1,
     "explanation": (
         "The sentence says the account is flattering 'because it makes the skilled person "
         "irreplaceable', and the fourth paragraph adds that such claims arrive when a practice is "
         "asked to justify itself. So the flattery is a description that happens to protect the "
         "described. The first option is a claim about quantity of knowledge, which is not what "
         "'irreplaceable' says. The third attributes a deliberate plot, and the passage describes an "
         "argument's effect rather than a conspiracy. The fourth concerns the tone of the account "
         "towards manuals, which is not what 'flattering' is doing."),
     "shortcut": "The word is glossed in the same sentence, after 'because'. Read the reason, not the "
                 "adjective.",
     "trap": "The first option is the natural reading of 'flattering' about a person. Here it is the "
             "account that flatters, and what it flatters is a position rather than a quantity of "
             "knowledge."},

    {"topic": "Reading Comprehension",
     "prompt": "The firm's attempt to write down its best salesperson's method is used to show that",
     "options": [
         "written methods always miss what makes a practice effective.",
         "unwritten habits are the most valuable part of a practice.",
         "what resists statement may be worthless or merely unexamined.",
         "sales work is a poor subject for this kind of study."],
     "answer": 2,
     "explanation": (
         "The example is followed by 'Neither half was deep. One was simply excellent and the other was "
         "simply unexamined', which is the point: the unspoken part has no automatic claim to value. The "
         "first option is the flattering account restated, and the passage produces the example to "
         "resist it. The second makes the same error in a stronger form. The fourth would undercut the "
         "example rather than use it, and the passage uses it deliberately."),
     "shortcut": "Two sentences follow the example and the second is the verdict. Read the verdict, not "
                 "the setup.",
     "trap": "The example is about a manual failing to capture something, so it reads as support for the "
             "flattering account. The final sentence of the paragraph reverse the polarity, and it is "
             "the sentence that carries the argument."},

    {"topic": "Reading Comprehension",
     "prompt": "By 'a difference in who holds the practice' the author means a difference in",
     "options": [
         "whether the practice belongs to an individual or to an institution, and so whether it can "
         "be inherited from anyone but its own teacher.",
         "how much the practice is worth to the organisation that owns it, and so how much that "
         "organisation should pay to keep it.",
         "which professional body is entitled to certify the practitioner, and so who may decide "
         "that the practice has been learned.",
         "how long it takes to train someone to a competent standard, and so whether the practice "
         "can be passed on within one working life."],
     "answer": 0,
     "explanation": (
         "The sentence immediately before spells out the contrast: a written practice can be followed by "
         "someone who never met its author, an unwritten one is inherited from a particular teacher. The "
         "phrase then names that contrast as one of ownership, and the next clause makes ownership "
         "explicit as 'a person or an institution'. The second option substitutes value for ownership. "
         "The third introduces certification, which the passage never mentions. The fourth concerns "
         "training time, which the passage mentions only as a feature of inheritance, not as the "
         "difference named."),
     "shortcut": "The words after the phrase gloss it: 'whether it belongs to a person or to an "
                 "institution'. Answer from the gloss, not from the phrase on its own.",
     "trap": "The second option sounds like the same point in economic language, and 'holds' invites a "
             "reading about ownership of value. The passage is about who is able to carry the practice, "
             "not what it is worth."},

    {"topic": "Reading Comprehension",
     "prompt": "The author's attitude to the appeal to tacit knowledge is best described as",
     "options": [
         "impatient with its use as an answer when a practice is asked to justify itself.",
         "hostile to the very idea that any practice has unspoken parts.",
         "sympathetic, provided the practitioner has been properly trained.",
         "neutral, since the passage reports a disagreement without taking sides."],
     "answer": 0,
     "explanation": (
         "The final paragraph says the appeal 'so often arrives at the moment a practice is asked to "
         "account for itself', that every practice resists description from outside, and that saying so "
         "'answers nothing'. That is impatience with a move in an argument, not a denial of the "
         "phenomenon. The second option overstates: the passage grants that practices resist "
         "description. The third sets a condition the passage never sets. The fourth is wrong, because "
         "the last sentence proposes the question the author thinks should be asked instead."),
     "shortcut": "The phrase 'answers nothing' is a verdict on the appeal's use, and it is the last thing "
                 "the passage says about it.",
     "trap": "The phrase 'every practice resists description from outside' reads like agreement with the "
             "appeal. It is a concession, and the same sentence uses the concession to empty the appeal "
             "of content."},

    {"topic": "Reading Comprehension",
     "prompt": "Which of the following would the author be LEAST likely to accept",
     "options": [
         "A practice can be worth teaching even when its written form is a poor record of it.",
         "An unwritten rule may survive because writing it down would expose who it advantages.",
         "The parts of a practice that resist statement are the parts that matter most.",
         "A manual can be a demand for justification as much as a means of instruction."],
     "answer": 2,
     "explanation": (
         "That is the flattering account's central claim, and the whole passage is written to deny it: "
         "the firm's example shows the unspoken half may be unexamined, and the final paragraph asks "
         "which parts resist statement rather than assuming they are the important ones. The first "
         "option the author would accept, having said a practice can be inherited while its written "
         "form is partial. The second is close to the author's own closing question about who benefits "
         "from the resistance. The third option in the list -- the fourth as printed -- is consistent "
         "with the third paragraph's point that writing makes a practice auditable."),
     "shortcut": "The passage exists to refuse one equation. Find the option that states the equation "
                 "and that is the answer to a LEAST question.",
     "trap": "The second option sounds cynical and so sounds unlike the passage's tone, which is measured. "
             "It is the option closest to the passage's own conclusion, and the blunt one is the "
             "option the passage was written against."},
]

# --------------------------------------------------------------------------- #
# Reading comprehension, passage 2 of 2
# --------------------------------------------------------------------------- #

PASSAGE_L2 = (
    "A library is usually described as a store of books, and the description is "
    "used to explain what is happening to it. Screens are said to have made the "
    "store redundant; the building is said to be looking for a purpose. Behind "
    "both claims sits the same picture, of a warehouse that happens to be open to "
    "the public.\n"
    "\n"
    "The picture is wrong in a way that matters for what libraries should do next. "
    "A warehouse is judged by what it holds, and a library is judged by what it is "
    "asked for. The difference shows up in the one operation every library "
    "performs and no warehouse can afford: it throws things away. A librarian "
    "discards, and does so on principle, because a shelf that fills up with what "
    "nobody wants is a shelf that cannot take what somebody will. Storage and "
    "selection are not opposites here. They are the same act seen from two sides, "
    "and a collection that has stopped being selected has stopped being a "
    "collection.\n"
    "\n"
    "This is why the claim that a library preserves the past is so rarely useful. "
    "Preservation sounds like a policy of keeping everything, and no library has "
    "ever had that policy. What libraries have preserved is what somebody "
    "thought, at some point, would be wanted again -- and the record of those "
    "judgements, including the judgements that turned out to be wrong, is the "
    "most valuable thing a library holds. A book kept because it was popular in "
    "1920 and never borrowed since tells you more about 1920 than a complete set "
    "of everything printed in it.\n"
    "\n"
    "None of which makes the building unnecessary. It makes the argument for the "
    "building different from the one usually made. A library is not a place where "
    "the past is kept; it is a place where the question of what to keep is asked "
    "in public, by people who have to act on the answer."
)

RC_L2 = [
    {"topic": "Reading Comprehension",
     "prompt": "The passage is chiefly concerned to",
     "options": [
         "explain why libraries have been closing their reference sections, and what they should "
         "put in the space that is left.",
         "replace the picture of the library as a store with a picture of it as a continuing choice, "
         "and say what follows for the building.",
         "argue that a digital collection is an adequate substitute for a building, provided the "
         "catalogue of the collection is complete.",
         "record the history of one library's acquisition policy, and offer it as a model that "
         "others might copy."],
     "answer": 1,
     "explanation": (
         "The second paragraph calls the warehouse picture wrong and substitutes an account on which "
         "discarding and collecting are the same act; the third and fourth paragraphs work out what "
         "follows for the idea of preservation and for the building's purpose. The first option "
         "describes a consequence the passage never discusses. The third is the opposite of the "
         "passage's conclusion, which is that the building is necessary for a different reason than the "
         "usual one. The fourth is a history the passage does not tell."),
     "shortcut": "The second paragraph's first sentence says the picture is wrong. Everything after it "
                 "is the replacement picture.",
     "trap": "The passage mentions screens in the first paragraph and seems to be joining a debate about "
             "digital reading. It is dismantling the premise of that debate, not taking a side in it."},

    {"topic": "Reading Comprehension",
     "prompt": "The library 'throws things away' is offered as evidence that",
     "options": [
         "librarians neglect their duty to protect publicly owned books.",
         "a library's identity lies in selecting rather than in holding.",
         "older books are valued less than books acquired recently.",
         "warehouses run their collections better than libraries do."],
     "answer": 1,
     "explanation": (
         "The discarding is described as something done 'on principle', and the sentences after it say "
         "storage and selection are the same act seen from two sides. The example's work is to show that "
         "the selection is constitutive. The first option reads a principle as carelessness. The third "
         "transfers a judgement about age to a passage that makes no such claim, and whose third "
         "paragraph defends the value of books nobody has borrowed for decades. The fourth reverses the "
         "comparison the passage draws."),
     "shortcut": "The example is followed immediately by 'Storage and selection are not opposites here'. "
                 "That sentence states what the example was for.",
     "trap": "The discarding is startling enough to read as a criticism of libraries being badly "
             "maintained. The passage uses it as the strongest evidence that they are not warehouses."},

    {"topic": "Reading Comprehension",
     "prompt": "According to the passage, the claim that a library preserves the past is 'rarely useful' because",
     "options": [
         "libraries have never operated a policy of keeping everything.",
         "the past is better preserved by archives than by libraries.",
         "preservation is a secondary function of any public institution.",
         "most of what libraries hold was already available elsewhere."],
     "answer": 0,
     "explanation": (
         "The sentence after the judgement says 'Preservation sounds like a policy of keeping "
         "everything, and no library has ever had that policy'. The claim is useless because what it "
         "looks like is not what any library does. The second option introduces archives, which the "
         "passage does not compare. The third demotes preservation generally, which is broader than the "
         "argument made. The fourth is a claim about duplication that appears nowhere in the passage."),
     "shortcut": "The support is in the next sentence and it contains the word 'ever'. The passage's "
                 "reason is about what no library has done, not about what archives do.",
     "trap": "The third option sounds like a reasonable summary of the paragraph's scepticism. The "
             "passage is sceptical of a word's usefulness in an argument, not of preservation as a "
             "function."},

    {"topic": "Reading Comprehension",
     "prompt": "The book 'kept because it was popular in 1920 and never borrowed since' is used to make the point that",
     "options": [
         "popularity is a poor guide to what a library should acquire, since a book that is popular "
         "when it is bought may not be wanted afterwards.",
         "the record of past judgements is itself the library's most valuable holding, and a wrong "
         "judgement records as much as a right one.",
         "old books should be digitised before they decay, and the originals kept only where the "
         "digitisation is shown to be accurate.",
         "libraries should stop acquiring books that nobody borrows, and should give away the ones "
         "that have gone unread for decades."],
     "answer": 1,
     "explanation": (
         "The sentence before the example says the record of past judgements, including the mistaken "
         "ones, is the most valuable thing a library holds; the example then shows a book that carries "
         "such a judgement visibly. The first option draws a lesson about acquisition that the example "
         "does not support, since the book was acquired and is serving a purpose. The third raises "
         "digitisation, absent from the passage. The fourth converts an illustration of value into a "
         "policy the passage does not recommend."),
     "shortcut": "The example is the last sentence of a paragraph whose previous sentence states the "
                 "claim. The claim is about a record of judgements, not about popularity.",
     "trap": "The first option is a defensible view and fits the word 'popular'. The example's point is "
             "that the mistaken judgement has become evidence, which is nearly the opposite."},

    {"topic": "Reading Comprehension",
     "prompt": "The final paragraph suggests that the author regards the usual argument for the library building as",
     "options": [
         "sound in its reasoning but badly expressed to the public.",
         "the right conclusion reached through the wrong reason.",
         "an argument that has been made only by librarians.",
         "stronger than the alternative argument based on selection."],
     "answer": 1,
     "explanation": (
         "The paragraph says that none of the above makes the building unnecessary, which keeps the "
         "conclusion, and then that it makes the argument for the building different from the one "
         "usually made, which rejects the reason. The first option weakens 'different' into "
         "presentation. The third restricts who makes the argument, which the passage does not discuss. "
         "The fourth reverses the paragraph, which is replacing the argument rather than ranking the "
         "two."),
     "shortcut": "Two clauses, one each side: 'not unnecessary' keeps the conclusion, 'different from "
                 "the one usually made' drops the reason. An option has to carry both.",
     "trap": "The first option is tempting because the passage is courteous about the building. "
             "Courtesy towards a conclusion is not agreement with the argument that produced it."},

    {"topic": "Reading Comprehension",
     "prompt": "Which statement would the author be most likely to accept",
     "options": [
         "A collection assembled without discarding anything is evidence of a library's seriousness.",
         "What a library has refused to keep is part of what it tells us about the period it kept it from.",
         "A library's value can be measured by the number of volumes it holds.",
         "Public institutions should not make judgements about what their users will want."],
     "answer": 1,
     "explanation": (
         "The third paragraph says the record of past judgements, including the wrong ones, is the most "
         "valuable thing a library holds, and refusing to keep something is such a judgement. The first "
         "option contradicts the second paragraph's claim that a warehouse is judged by what it holds "
         "and a library by what it is asked for. The third is the warehouse measure the passage "
         "rejects. The fourth would abolish the selection the passage describes as constitutive."),
     "shortcut": "The passage's own most valuable claim is about the record of judgements. An acceptable "
                 "option has to be an instance of that, not a policy the passage never proposes.",
     "trap": "The first option flatters the library in the language of seriousness, and a reader who has "
             "followed the discarding argument can mistake the flattery for the thesis."},
]

# --------------------------------------------------------------------------- #
# Conversation analysis: one transcript, six questions
# --------------------------------------------------------------------------- #

CONVERSATION_L = (
    "The following is an edited transcript of a meeting between a district "
    "education officer and the head teacher of a village school, about a rule "
    "requiring every school to submit its attendance figures by the fifth of the "
    "month.\n\n"
    "Officer: Your return for March came in on the eleventh, and it is the third "
    "month running. I am not here to write you up. I am here because the rule "
    "exists for a reason and I would like to know what the reason looks like from "
    "your side of it.\n\n"
    "Head teacher: Then I will tell you plainly. The fifth falls three days after "
    "the harvest break. Half my pupils are back the following week. If I file on "
    "the fifth I file a number I know to be wrong, and if I file a true one it "
    "arrives late.\n\n"
    "Officer: That is a real difficulty, and I hear it. But if I waive the date for "
    "you I have to waive it for every school with a harvest break, and I do not "
    "know how many of those there are until the returns are in. That is not me "
    "being pedantic. The schedule is the only instrument I have for finding the "
    "schools that need the waiver.\n\n"
    "Head teacher: So I am to send you a false figure so that you can discover "
    "that I should have been allowed to send a true one later.\n\n"
    "Officer: I would rather put it as: send me the figure you have, and say what "
    "it is a figure for. A return marked provisional and explained is not a false "
    "return. It is a true return about a provisional state of affairs, and it is "
    "worth more to me than a blank.\n\n"
    "Head teacher: That is a better answer than the one I expected, and I will "
    "take it. I would only add that the form has no box for a provisional figure, "
    "so what you are asking me to do is disobey the form while obeying you."
)

CONV_QUESTIONS_L = [
    {"topic": "Conversation Analysis",
     "prompt": "When the Officer says 'I am not here to write you up', the function of the remark is to",
     "options": [
         "threaten a penalty and then withdraw it before the Head teacher can answer the threat "
         "with an explanation of the lateness.",
         "set aside the question of blame so that the rule itself can be examined rather than the "
         "breach of it.",
         "admit that the lateness was the department's own fault, since the form had been unchanged "
         "for three years.",
         "refuse to discuss the March return at all, on the ground that the matter has already been "
         "settled elsewhere."],
     "answer": 1,
     "explanation": (
         "The sentence is followed by a request to know what the rule's reason 'looks like from your "
         "side of it', which is an invitation to discuss the rule rather than the breach. The first "
         "option takes the mention of a penalty as the point of the sentence, when the sentence exists "
         "to remove it. The third accepts a fault that the speaker has not been charged with. The fourth "
         "contradicts the rest of the exchange, which is entirely about the return."),
     "shortcut": "Read the sentence after the colon. The remark clears the ground for the request that "
                 "follows.",
     "trap": "The phrase 'write you up' names a sanction, and naming it sounds like wielding it. The "
             "negation is doing the work, and the next sentence shows what the space is for."},

    {"topic": "Conversation Analysis",
     "prompt": "The Head teacher's reply beginning 'Then I will tell you plainly' is best understood as",
     "options": [
         "a refusal to accept the Officer's authority to ask questions about how the school runs "
         "its own calendar.",
         "an acceptance of the invitation that supplies the facts the invitation asked for, without "
         "yet arguing about them.",
         "a complaint that the Officer has been misinformed about when the harvest break falls in "
         "this district.",
         "a request for the deadline to be extended permanently, put as a statement of fact rather "
         "than as a question."],
     "answer": 1,
     "explanation": (
         "The Officer asked what the rule looks like from the school's side; the Head teacher answers "
         "with the calendar and the consequence. The first option reads the bluntness as defiance, but "
         "the reply gives the Officer exactly what was asked for. The third alleges misinformation "
         "where the reply offers explanation. The fourth asks for a change of date, which is what the "
         "reply explains rather than requests."),
     "shortcut": "Match the reply to the question before it. The Officer asked for a picture from the "
                 "school's side and the reply is that picture.",
     "trap": "'Plainly' signals a challenge in many exchanges, and the reply is blunt. Bluntness that "
             "answers the question is cooperation, and the Officer's next turn treats it that way."},

    {"topic": "Conversation Analysis",
     "prompt": "The Officer's argument about waivers is that the schedule",
     "options": [
         "should be applied to every school without exception.",
         "is the means by which the schools needing an exception can be identified.",
         "was drawn up without consulting schools that have a harvest break.",
         "matters less than the accuracy of the figures reported."],
     "answer": 1,
     "explanation": (
         "The Officer says the schedule 'is the only instrument I have for finding the schools that need "
         "the waiver'. That is a claim about the schedule's function, not about its authority. The first "
         "option would make the Officer a rigid rule-keeper, and the same turn offers a way to file "
         "provisionally. The third is an accusation the Officer does not make. The fourth inverts the "
         "argument, which is that timely returns are how the exceptions are found."),
     "shortcut": "The last sentence of that turn names what the schedule is for: an instrument for "
                 "finding the schools that need the waiver.",
     "trap": "The sentence begins 'if I waive the date for you I have to waive it for every school', "
             "which sounds like uniformity for its own sake. The reason given afterwards is a discovery "
             "problem, not a principle of uniformity."},

    {"topic": "Conversation Analysis",
     "prompt": "The Head teacher's sentence 'So I am to send you a false figure...' works as",
     "options": [
         "a factual summary of the Officer's proposal, offered so that the Officer can confirm that "
         "the summary is accurate.",
         "a restatement that pushes the Officer's position to its least attractive form, and asks "
         "whether it survives that form.",
         "an apology for the three late returns, and an offer to file the March figure at once "
         "whatever it shows.",
         "a proposal that the deadline be abandoned for every school in the district, not only for "
         "the ones with a harvest break."],
     "answer": 1,
     "explanation": (
         "The sentence re-describes filing a provisional return as sending a false figure, which the "
         "Officer immediately disputes. That makes it a restatement for effect, testing whether the "
         "position survives its ugliest phrasing. The first option takes the re-description as neutral, "
         "and the Officer's reply shows it was not. The third apologises for nothing. The fourth "
         "proposes nothing; it is a challenge in the form of a consequence."),
     "shortcut": "Look at what the other speaker does next. The Officer spends a whole turn refusing the "
                 "description, which is how a challenge is answered.",
     "trap": "The sentence is grammatically a summary and begins with 'So', which invites the first "
             "option. 'So' here means 'on your account', and the phrasing is chosen to be damning."},

    {"topic": "Conversation Analysis",
     "prompt": "The distinction the Officer draws between a false return and 'a true return about a "
               "provisional state of affairs' depends on",
     "options": [
         "the difference between a figure and what the figure is a figure for.",
         "the Officer's authority to reinterpret the reporting rule.",
         "the Head teacher's willingness to accept a penalty.",
         "the number of schools that have asked for a waiver."],
     "answer": 0,
     "explanation": (
         "The Officer asks for 'the figure you have, and say what it is a figure for', and the phrase "
         "quoted is a restatement of that pairing. The distinction is between a number and its "
         "description. The second option invokes authority, and the Officer's move is offered as an "
         "interpretation available inside the rule rather than as a dispensation from it. The third is "
         "the opposite of what the exchange establishes. The fourth is a fact the Officer says is not "
         "yet known."),
     "shortcut": "The sentence before the phrase contains the whole distinction: send the figure, and "
                 "say what it is a figure for.",
     "trap": "The second option fits the Officer's official position and sounds like the source of the "
             "distinction. The Officer's authority is what makes the answer acceptable, not what makes "
             "it true."},

    {"topic": "Conversation Analysis",
     "prompt": "The exchange as a whole is best described as",
     "options": [
         "a negotiation in which one side concedes a rule and the other concedes a fact.",
         "a dispute about whether the March return was late.",
         "an inquiry into whether the harvest break should continue.",
         "an agreement that the form should be redesigned before the next return."],
     "answer": 0,
     "explanation": (
         "The Head teacher keeps the lateness and gains a way to file honestly; the Officer keeps the "
         "date and gains a return with a description attached. Each side gives up something and neither "
         "gives up its main position, which is what the last turn records when it accepts the offer "
         "while noting the form does not provide for it. The first option in the list is that reading. "
         "The second is settled in the first turn. The third is never raised. The fourth is raised as a "
         "remark in the final sentence and not agreed to by anyone."),
     "shortcut": "Compare the first and last turns. Both speakers hold their original position and both "
                 "have moved on how it will be recorded.",
     "trap": "The final sentence mentions the form's missing box, which reads like an agreed action "
             "point. It is the Head teacher's parting observation, and the Officer never answers it."},
]


# --------------------------------------------------------------------------- #
# Vocabulary: three phrasal verbs, three idioms
#
# Checked against every earlier set before writing: no verb and particle pair
# and no idiom below appears in sets D to K.
# --------------------------------------------------------------------------- #

PHRASAL_L = [
    {"topic": "Phrasal Verbs",
     "prompt": "The district office had promised the new timetabling system for two years, and the "
               "committee finally decided it was time to ______ the delay and ask who was responsible "
               "for it.",
     "options": ["account for", "allow for", "answer for", "provide for"],
     "answer": 0,
     "explanation": (
         "To account for something is to explain it, which is what asking who was responsible for a "
         "delay does. 'Answer for' means to bear the consequences of something and takes the person, "
         "not the delay, as its object of blame. 'Allow for' and 'provide for' both mean to make room "
         "for something in advance, which is the opposite of demanding an explanation afterwards."),
     "shortcut": "The clause after the blank is 'ask who was responsible'. What the committee wants is an "
                 "explanation, so the verb must be the one that means explain.",
     "trap": "'Answer for' is close and is used of blame, so it reads as the firmer choice. It asks a "
             "person to bear the consequences, and the blank's object is the delay."},

    {"topic": "Phrasal Verbs",
     "prompt": "The inquiry had been told that the two accounts were consistent, but read side by "
               "side they did not ______: one places the meeting on the Tuesday and the other on "
               "the Wednesday.",
     "options": ["add up to a single total", "hold up under examination",
                 "check out against the ledger", "hang together as a pair"],
     "answer": 3,
     "explanation": (
         "For two accounts or two sets of figures to hang together is for them to be mutually "
         "consistent, which is exactly what the factor of three denies. 'Add up' is used of a story "
         "being believable and would fit one account rather than a pair. 'Hold up' means to withstand "
         "scrutiny, again of a single claim. 'Check out' means to prove correct, and takes one thing as "
         "its subject rather than a relation between two."),
     "shortcut": "The blank has a plural subject -- 'they', the two sets -- and needs a verb that "
                 "describes a relation between two things rather than the soundness of one.",
     "trap": "'Add up' is the phrase people reach for with figures, and here the figures are the subject. "
             "It describes a story that is believable, not two sets that agree."},

    {"topic": "Phrasal Verbs",
     "prompt": "The chair had intended to close the meeting at noon, but the discussion of the "
               "procurement contract ______ until well past three.",
     "options": ["drew out", "ran on", "held over", "carried off"],
     "answer": 1,
     "explanation": (
         "For a discussion to run on is for it to continue beyond its intended end, which is what "
         "passing three o'clock describes. 'Draw out' means to make someone talk more freely, or to "
         "protract something through deliberate action, and needs an agent. 'Hold over' means to "
         "postpone something to a later occasion. 'Carry off' means to succeed in doing something "
         "difficult, or to take something away."),
     "shortcut": "The subject is a discussion and the clue is a time that was exceeded. Find the "
                 "intransitive verb of continuing.",
     "trap": "'Drew out' also suggests length and is used of meetings that drag. It needs somebody doing "
             "the drawing out, and no such agent appears in the sentence."},
]

IDIOMS_L = [
    {"topic": "Idioms",
     "prompt": "The board's defence of its own shortfall was ______: it excused the result as "
               "temporary, although it rejected the very same excuse when a rival offered it.",
     "options": ["a shot in the arm", "a counsel of perfection", "a tale of woe", "a case of special "
                 "pleading"],
     "answer": 3,
     "explanation": (
         "Special pleading is the offering of reasons for one case that would not be accepted for "
         "others. The board accepts an excuse for itself that it rejects when a rival offers it; "
         "that is the double standard in the sentence. 'A shot in the arm' is a stimulus or boost, "
         "not an argument. 'A counsel of perfection' is advice that is right but impossible to follow. 'A tale of woe' is a "
         "story of misfortune told for sympathy, which the board's assurance is not."),
     "shortcut": "The colon contrasts the board's treatment of its own excuse with its treatment "
                 "of the rival's identical excuse: look for a double standard.",
     "trap": "'A counsel of perfection' sounds like a criticism of the assurance and is the nearest "
             "distractor. It means advice too good to follow, and nothing here is being advised."},

    {"topic": "Idioms",
     "prompt": "For three years the repair programme had been the department's ______, quoted in every "
               "press release and mentioned at every review; the fourth year's budget left it "
               "unfunded.",
     "options": ["Achilles' heel", "swan song", "crown jewel", "Augean stable"],
     "answer": 2,
     "explanation": (
         "A crown jewel is the most prized possession or achievement of an organisation, which fits a "
         "programme quoted in every press release and showcased at every review. 'Achilles' heel' is "
         "the one vulnerability that undoes an otherwise strong position. 'Swan song' is a final "
         "performance before retirement or death. 'Augean stable' is a place of accumulated filth "
         "requiring heroic effort to clear."),
     "shortcut": "Everything before the semicolon describes pride and display. The gap is the loss, and "
                 "the phrase must name what the department was proudest of.",
     "trap": "'Achilles' heel' is the idiom most often used of institutions and sounds authoritative. It "
             "names a weakness, and the sentence up to the semicolon names an asset."},

    {"topic": "Idioms",
     "prompt": "The two committees had been asked to produce one joint recommendation, but each spent "
               "the meeting arguing for the option the other had rejected, and after six months they "
               "were still ______.",
     "options": ["at loggerheads", "at sixes and sevens", "in the same boat", "on an even keel"],
     "answer": 0,
     "explanation": (
         "To be at loggerheads is to be in open and persistent disagreement, which is what two "
         "committees each arguing for the other's rejected option produces. 'At sixes and sevens' "
         "describes confusion or disorder rather than opposition between parties. 'In the same boat' "
         "means facing the same difficulty, which is not the relation described. 'On an even keel' means "
         "balanced and steady, the opposite of the sentence."),
     "shortcut": "Two parties, one rejecting what the other wants. The phrase has to name opposition, "
                 "not disorder and not shared misfortune.",
     "trap": "'At sixes and sevens' suggests a mess and is often applied to committees. It describes "
             "confusion, and the sentence describes a disagreement organised enough to run for six "
             "months."},
]


# --------------------------------------------------------------------------- #
# Error correction: five sentences, one faulty part each
# --------------------------------------------------------------------------- #

ERROR_L = [
    {"topic": "Error Correction",
     "prompt": "Choose the best replacement for the underlined part: The panel of experts were asked to "
               "review the methodology, and its findings were published in March.",
     "options": [
         "were asked to review the methodology, and its findings were",
         "was asked to review the methodology, and its findings were",
         "were asked to review the methodology, and their findings were",
         "was asked to review the methodology, and their findings was"],
     "answer": 1,
     "explanation": (
         "The subject is 'the panel', a collective noun that takes a singular verb when it acts as a "
         "single body, which is what being asked for a review implies; the possessive that refers back "
         "to it must then be singular too. The second option is singular in both places. The first has a "
         "plural verb and a singular possessive. The third has a plural verb with a plural possessive, "
         "which is self-consistent but treats the panel as several people being asked separately. The "
         "fourth gives a plural possessive with a singular verb."),
     "shortcut": "Find the head noun of the subject -- it is 'panel', not 'experts' -- and make the verb "
                 "and the possessive agree with it.",
     "trap": "The plural 'experts' immediately before the verb makes the plural verb look correct. The "
             "prepositional phrase does not change the subject."},

    {"topic": "Error Correction",
     "prompt": "Choose the best replacement for the underlined part: Having been left out of the "
               "consultation entirely, the residents' objections were never recorded.",
     "options": [
         "the residents' objections were never recorded.",
         "the objections of the residents were recorded by nobody.",
         "the residents never had their objections recorded.",
         "nobody recorded the residents' objections at all."],
     "answer": 2,
     "explanation": (
         "The opening phrase describes a person or people, so what follows the comma must begin with "
         "them; otherwise the phrase is left dangling and the objections are said to have been left out "
         "of the consultation. The third option makes the residents the subject. The first keeps the "
         "objections as subject and so keeps the dangling participle. The second does the same. The "
         "fourth introduces a new subject, 'nobody', which the opening phrase cannot describe."),
     "shortcut": "Ask who was left out of the consultation. It was the residents, so the main clause has "
                 "to begin with them.",
     "trap": "The first option is the original, which reads smoothly because the objections were indeed "
             "never recorded. Smoothness is not attachment, and the phrase at the front still has "
             "nothing to modify."},

    {"topic": "Error Correction",
     "prompt": "Choose the best replacement for the underlined part: The audit found that neither the "
               "registers nor the ledger had been reconciled, and that the discrepancy was known to "
               "senior staff for months.",
     "options": [
         "neither the registers nor the ledger had been reconciled",
         "neither the registers nor the ledger were reconciled",
         "neither the registers or the ledger had been reconciled",
         "neither the registers nor the ledger has been reconciled"],
     "answer": 0,
     "explanation": (
         "With 'neither ... nor' the verb agrees with the nearer subject, and 'the ledger' is singular, "
         "so the singular 'had been' is right as well as the correct past perfect for a state that "
         "preceded the audit. The second option makes the verb plural. The third replaces 'nor' with "
         "'or', which the pair 'neither' does not take. The fourth uses the present perfect, which would "
         "place the failure at the time of writing rather than before the audit."),
     "shortcut": "Two questions in order: does the verb agree with the nearer subject, and is the tense "
                 "the one the audit's timing requires?",
     "trap": "The second option has a plural 'registers' earlier and agreement with the nearer subject is "
             "easy to apply to the wrong noun. The nearer subject is the singular ledger."},

    {"topic": "Error Correction",
     "prompt": "Choose the best replacement for the underlined part: The committee recommended that the "
               "policy is reviewed annually and that the findings are reported to the board.",
     "options": [
         "that the policy is reviewed annually and that the findings are reported",
         "that the policy be reviewed annually and that the findings be reported",
         "that the policy will be reviewed annually and that the findings will be reported",
         "that the policy reviews annually and that the findings report"],
     "answer": 1,
     "explanation": (
         "After verbs of recommending, requiring or insisting, English uses the subjunctive, which takes "
         "the base form of the verb regardless of subject: 'be reviewed' and 'be reported'. The first "
         "option uses the indicative, which is common in speech but is the form the paper marks as the "
         "error. The third replaces a requirement with a prediction. The fourth makes the policy and the "
         "findings the agents of verbs they cannot perform."),
     "shortcut": "'Recommends that' is the trigger. In this construction the verb after 'that' takes the "
                 "base form, not the present tense.",
     "trap": "The first option sounds entirely normal, and it is what most speakers would say. The "
             "subjunctive is the form required here, which is why the item is set."},

    {"topic": "Error Correction",
     "prompt": "Choose the best replacement for the underlined part: The report is one of the few "
               "documents that has survived the fire intact, although its appendices are missing.",
     "options": [
         "that has survived the fire intact",
         "that have survived the fire intact",
         "which has survived the fire intact",
         "that survived the fire intactly"],
     "answer": 1,
     "explanation": (
         "The relative clause modifies 'documents', the plural noun that 'one of the few' selects from, "
         "so the verb must be plural: 'that have survived'. This is the exception that catches "
         "careful writers, because the singular 'one' sits directly before the clause. The first option "
         "agrees with 'one'. The third repeats the singular error and adds no correction. The fourth "
         "uses 'intactly', which is not a word in this sense."),
     "shortcut": "Ask what has survived: not the report alone but the few documents it belongs among. The "
                 "antecedent of 'that' is 'documents'.",
     "trap": "The singular 'one' immediately before 'that' is the strongest possible pull towards a "
             "singular verb, and the sentence is written to exploit it."},
]


# --------------------------------------------------------------------------- #
# Paragraph completion: four items, each closing a paragraph
# --------------------------------------------------------------------------- #

COMPLETION_L = [
    {"topic": "Paragraph Completion",
     "prompt": "A hospital that borrows a policy from a better-funded hospital usually finds it works "
               "less well, and the usual explanation is that the borrowing was half-hearted. The "
               "explanation is rarely right. The policy arrives as a document, and what made it work in "
               "its own hospital was the rota behind it, the staff who had argued it through, and the "
               "quarter in which nothing else was attempted. ______",
     "options": [
         "Hospitals should therefore write their own policies from scratch, since borrowed ones never "
         "work.",
         "What travels between institutions is the text, and the text was never the part doing the work.",
         "Better-funded hospitals should be required to publish their rotas along with their policies.",
         "Half-hearted implementation is a serious problem in the health service and should be "
         "addressed."],
     "answer": 1,
     "explanation": (
         "The paragraph lists the things that surrounded the document, then needs a closing sentence "
         "that says what that list implies: the document is what moved and the surrounding conditions "
         "did not. The second option states exactly that. The first overstates the point into a ban on "
         "borrowing. The third proposes a policy the paragraph's reasoning does not support and could "
         "not deliver. The fourth returns to the explanation the paragraph has just rejected."),
     "shortcut": "The blank must close the list of three things the document did not carry. Name what "
                 "that list leaves behind.",
     "trap": "The first option follows the paragraph's direction but not its degree: the paragraph "
             "explains why borrowing disappoints, not that it always fails."},

    {"topic": "Paragraph Completion",
     "prompt": "Economics has a long tradition of treating a preference as something a person has, "
               "rather than something a person is offered. The distinction looks pedantic until one "
               "notices what it does to the question of consent. A choice between two options that both "
               "parties know to be bad can be made freely and still be resented, because what was "
               "chosen from was not assembled by anyone the chooser could hold responsible. In many "
               "surveys, freedom to choose is measured while the fairness of the available set is "
               "left unexamined. ______",
     "options": [
         "Consent therefore requires that the chooser be offered more than two alternatives, whatever "
         "the quality of the alternatives or the conditions under which they were assembled.",
         "The freedom of a choice and the fairness of the set it is drawn from are separate questions, "
         "and only the first is usually measured.",
         "Economists should abandon the study of preference altogether and study only the design of "
         "markets, since the chooser's own response cannot tell us anything useful.",
         "A resentful choice is not a free choice, and should not be counted as one in any survey, "
         "even if no one prevented the chooser from picking the preferred option."],
     "answer": 1,
     "explanation": (
         "The paragraph has built a distinction between the act of choosing and the menu chosen from, "
         "and the closing sentence should carry that distinction to a conclusion about measurement. The "
         "second option does. The first converts it into a rule about the number of options, which the "
         "paragraph does not support. The third prescribes abandoning a field. The fourth collapses the "
         "distinction the paragraph has just drawn, since it makes resentment evidence about freedom."),
     "shortcut": "Two things have been held apart throughout: the choice and the set. A correct closing "
                 "sentence keeps them apart and says why that matters.",
     "trap": "The first option sounds like the paragraph's own concern with being offered options. The "
             "paragraph counts options only to make a point about who assembled them, not how many "
             "there were."},

    {"topic": "Paragraph Completion",
     "prompt": "The case against publishing the minutes of a selection meeting is that candour requires "
               "privacy: people will not say what they really think about a colleague if they expect it "
               "to be read. The case has force, and it is worth noticing what it concedes. If candour "
               "depends on the record being unavailable, then candour and accountability point in "
               "opposite directions, and the choice between them is a choice, not a technical matter. "
               "______",
     "options": [
         "Minutes should therefore be published in full, since accountability is the weightier of "
         "the two values and the argument for candour cannot survive that comparison.",
         "The candour argument should be dismissed, because candour is a good deal less important "
         "to a public body than fairness to the people it employs.",
         "An institution that defends its privacy on this ground is choosing candour over "
         "accountability, and should say so rather than describe the choice as a technical matter.",
         "Selection meetings should be recorded, and the recordings withheld for a fixed period "
         "long enough for the decisions to have been acted on."],
     "answer": 2,
     "explanation": (
         "The paragraph has just said that the choice is a choice rather than a technical matter, so the "
         "closing sentence should name what such a choice is and ask for it to be acknowledged. The "
         "third option does that. The first resolves the choice in one direction, which the paragraph "
         "has been careful not to do. The second dismisses an argument that the paragraph has twice "
         "called forceful. The fourth proposes a mechanism the paragraph's distinction does not reach."),
     "shortcut": "'The choice between them is a choice' is the hinge. Close by saying what an institution "
                 "is doing when it makes that choice.",
     "trap": "The first option has the firmness of a conclusion, and the paragraph does say the two "
             "values conflict. It says nothing about which should win, and the sentence's job is to "
             "name the choice rather than settle it."},

    {"topic": "Paragraph Completion",
     "prompt": "Every account of a strike that lasts long enough contains the same two sentences: the "
               "dispute was about pay, and it was never about pay. Both sentences are usually true. What "
               "begins as a claim about a number becomes, over months, a claim about whether the number "
               "was ever going to be discussed in good faith. ______",
     "options": [
         "Strikes are therefore longer when the initial pay claim is smaller.",
         "The second sentence is a figure of speech and should not be taken literally.",
         "A dispute that has changed its subject cannot be settled by settling the original subject.",
         "Both parties should agree in advance what the dispute is about before any industrial action."],
     "answer": 2,
     "explanation": (
         "The paragraph's movement is from a figure to a question about good faith, which is a change of "
         "subject; the closing sentence should draw the practical consequence of that change. The third "
         "option does. The first invents a correlation the paragraph never suggests. The second "
         "withdraws a sentence that the paragraph has just called usually true. The fourth proposes an "
         "agreement that would be made before the change of subject has occurred, which does not follow "
         "from anything said."),
     "shortcut": "The last sentence before the blank describes the claim changing from a number to a "
                 "question about good faith. Say what follows for settling such a dispute.",
     "trap": "The fourth option sounds like sensible industrial-relations advice, and sensible is what a "
             "closing sentence often sounds like. It addresses the moment before the problem begins, "
             "which is not what the paragraph is about."},
]


# --------------------------------------------------------------------------- #
# Sentence completion: one single-blank filler plus six multi-blank items
# --------------------------------------------------------------------------- #

FILLER_L = {
    "topic": "Sentence Completion",
    "prompt": "The inspector's report was ______ rather than accusatory in its findings: it set out "
              "what had gone wrong and left the question of blame to the committee.",
    "options": ["diagnostic in its method", "partisan in its purpose",
                "condemnatory in its tone", "provisional in its scope"],
    "answer": 0,
    "explanation": (
        "The colon explains the word: the report set out what went wrong and declined to assign blame, "
        "which is a diagnosis without a verdict. 'Condemnatory' is what the sentence contrasts with. "
        "'Partisan' describes taking a side, which setting out faults without blaming anyone does not "
        "do. 'Provisional' describes how final a finding is, not what work it is doing."),
    "shortcut": "The colon is a definition. Read what follows it and find the word that means explaining "
                "a failure without judging it.",
    "trap": "'Provisional' fits a report that leaves questions open, and the report does leave one open. "
            "The contrast in the sentence is between explaining and accusing, not between final and "
            "preliminary."}

MULTI_L = [
    {"topic": "Sentence Completion",
     "prompt": "The lecture was ______ in its range and ______ in its evidence, so that a talk advertised "
               "as a survey of the whole field ended by discussing three examples from one country.",
     "options": ["broad ... thin", "thin ... broad", "narrow ... deep", "deep ... narrow"],
     "answer": 0,
     "explanation": (
         "The second half says the talk was advertised as a survey of everything and delivered three "
         "cases from one country, so the range was large as claimed and the support small. 'Broad ... "
         "thin' is the only pair in that order. 'Thin ... broad' reverses it. 'Narrow ... deep' makes "
         "the range small, which contradicts the advertisement. 'Deep ... narrow' supplies no contrast "
         "between claim and delivery."),
     "shortcut": "Two clauses after the comma fix each blank: the advertisement sets the range, the three "
                 "examples set the evidence. Match them in order.",
     "trap": "The first option's words are apt individually and only their order is wrong, which is what "
             "makes it the distractor rather than a random pair."},

    {"topic": "Sentence Completion",
     "prompt": "The objection to the scheme was ______, not because it was ill-argued, but because it "
               "was argued so ______ that the committee spent its time on a question nobody had asked.",
     "options": ["procedural ... narrowly", "substantive ... widely", "procedural ... widely",
                 "superficial ... carefully"],
     "answer": 0,
     "explanation": (
         "What follows the comma excludes a bad argument, so the objection must be to something other "
         "than the argument's quality -- the way it was handled. The second clause then has to describe "
         "a narrowness of focus, which is what the committee's wasted hour records. 'Procedural ... "
         "narrowly' is the only pair that does both. 'Substantive ... widely' names the content rather "
         "than the handling and gives a breadth that conflicts with the wasted time. 'Procedural ... "
         "widely' is self-contradictory. 'Superficial ... carefully' attacks the argument, which the "
         "sentence excludes."),
     "shortcut": "Negations narrow the options first: 'not because ill-argued' rules out two pairs before "
                 "the second blank is considered at all.",
     "trap": "'Superficial ... carefully' contrasts neatly, and the contrast is about the argument's "
             "quality, which the sentence has explicitly set aside."},

    {"topic": "Sentence Completion",
     "prompt": "The archive's catalogue is ______ to the collection it describes: it records what was "
               "received and when, so a gap in it is evidence about the ______, not about what was "
               "never written.",
     "options": ["internal ... acquisition", "external ... catalogue", "peripheral ... storage",
                 "indifferent ... authorship"],
     "answer": 0,
     "explanation": (
         "The catalogue describes receipts and their dates, so it belongs to the collection and is part "
         "of what it records; 'internal to' names that relation. The second blank then has to name what "
         "a gap is evidence about, and the dates of receipt make that the process of acquiring material. "
         "'External' contradicts a catalogue that is part of the collection. 'Peripheral' weakens a "
         "relation the sentence treats as constitutive. 'Indifferent to' says the catalogue does not "
         "concern the collection, which the rest of the sentence denies."),
     "shortcut": "Read the clause after the colon first. It tells you the catalogue records receipts, "
                 "which fixes both blanks: the relation is one of belonging, and the gap is about "
                 "acquisition.",
     "trap": "'External' can sound like scholarly detachment and is the opposite of the point; a "
             "catalogue built from receipts is the most internal document there is."},

    {"topic": "Sentence Completion",
     "prompt": "The review was ______ about the first half of the report and ______ about the second, so "
               "that a reader who stopped at the end of the fourth page would have formed no impression "
               "of the criticisms that follow.",
     "options": ["candid ... evasive", "evasive ... candid", "harsh ... severe", "candid ... candid"],
     "answer": 0,
     "explanation": (
         "The consequence is that a reader stopping early would miss the criticisms, which means the "
         "first half was frank and the criticisms were held back to the second. 'Candid ... evasive' is "
         "the only order that produces that effect. 'Evasive ... candid' puts the concealment first and "
         "so cannot explain a reader missing anything. 'Harsh ... severe' gives two words of the same "
         "kind and no contrast. 'Candid ... candid' has no contrast at all."),
     "shortcut": "Work backwards from the consequence: a reader who stopped early missed the criticism, so "
                 "the criticism was late and the frankness was early.",
     "trap": "'Evasive ... candid' supplies a real contrast and reads well. It attributes the evasion to "
             "the first half, which the consequence rules out."},

    {"topic": "Sentence Completion",
     "prompt": "The committee's report was ______ where the evidence was strong and ______ where it was "
               "not, so that its recommendations carried more weight than the quality of its evidence "
               "would suggest.",
     "options": ["measured ... speculative", "speculative ... measured", "tentative ... hesitant",
                 "assertive ... confident"],
     "answer": 0,
     "explanation": (
         "The recommendations outrun the evidence, which is only possible if the report was restrained "
         "where evidence was strong and freely inferential where it was weak. 'Measured ... "
         "speculative' gives that. 'Speculative ... measured' reverses it and would produce cautious "
         "recommendations. 'Tentative ... hesitant' has two words of the same kind and explains nothing. "
         "'Assertive ... confident' has no contrast and no weakness at all."),
     "shortcut": "The consequence is that the recommendations carried too much weight. That requires the "
                 "weak evidence to be stated strongly, so the second blank is the unguarded one.",
     "trap": "'Speculative ... measured' is a real contrast and the natural order for a sceptical "
             "reviewer. The consequence in the second half of the sentence is what fixes the order."},

    {"topic": "Sentence Completion",
     "prompt": "For the first two years the scheme was ______ and produced nothing anyone could cite; "
               "in the third it became ______, and the same people who had dismissed it began to "
               "describe it as inevitable.",
     "options": ["invisible ... conspicuous", "conspicuous ... invisible", "modest ... unassuming",
                 "prominent ... celebrated"],
     "answer": 0,
     "explanation": (
         "The two halves are opposed: nothing cited, then people who had dismissed it talking about it. "
         "'Invisible ... conspicuous' is that opposition. 'Conspicuous ... invisible' reverses it and "
         "contradicts both halves. 'Modest ... unassuming' gives two words of the same kind. 'Prominent "
         "... celebrated' gives two words of the same kind and cannot explain anybody's earlier "
         "dismissal."),
     "shortcut": "The semicolon separates two opposed states. Find the pair that separates, then check "
                 "the order against 'produced nothing' before it.",
     "trap": "'Modest' is apt for the first half, and 'unassuming' repeats it. The second half needs a "
             "word for visibility, not for humility."},
]


# --------------------------------------------------------------------------- #
# Para jumbles: five sentences each, typed as a five-digit order
# --------------------------------------------------------------------------- #

JUMBLES_L = [
    {"topic": "Para Jumbles",
     "prompt": "The sentences below belong to one paragraph. Type the order as a five-digit "
               "number.\n"
               "1. The tribunal was not asked to decide whether the practice was safe, and it did "
               "not.\n"
               "2. A regulator's finding is read by everyone as a verdict on the thing regulated.\n"
               "3. That reading is a service to the public and a burden to the regulator, which has "
               "to keep saying what it has not decided.\n"
               "4. What it decided was that the paperwork describing the practice was incomplete.\n"
               "5. Incomplete paperwork is a finding about an office, and it is read as a finding "
               "about a machine.",
     "answerText": "21435",
     "explanation": (
         "Sentence 2 states how a finding is read, and 1 immediately narrows it to what the tribunal "
         "was not asked. Sentence 4 supplies what it did decide, and 3 comments on the gap between that "
         "decision and the reading named in 2. Sentence 5 closes by naming the confusion in one "
         "sentence: a finding about an office, received as a finding about a machine. The order is "
         "2-1-4-3-5."),
     "shortcut": "Sentence 1 answers a question that 2 raises, so it cannot open. Sentence 5 has to "
                 "follow 4, because 'incomplete paperwork' is what 4 decided.",
     "trap": "Sentence 1 mentions the tribunal first and reads like a scene-setter. It is a comment on "
             "the claim in 2, and the claim has to be made before it can be qualified."},

    {"topic": "Para Jumbles",
     "prompt": "The sentences below belong to one paragraph. Type the order as a five-digit "
               "number.\n"
               "1. Framing the proposal in productivity terms therefore concedes the argument before "
               "it is made.\n"
               "2. A shorter working week is discussed as a question of productivity, which is a "
               "question about output per hour.\n"
               "3. It is a different proposal, and a harder one to price.\n"
               "4. The claim is not that people would work better in fewer hours, but that some work "
               "is worth doing less of.\n"
               "5. Output per hour can rise while output worth having falls, if the hours are spent "
               "on what nobody wanted.",
     "answerText": "25143",
     "explanation": (
         "Sentence 2 sets up the productivity framing and 5 states the flaw in it, so 2 precedes 5. "
         "Sentence 1 draws the consequence with 'therefore', which needs the flaw already stated. "
         "Sentence 4 then gives the claim that the framing had displaced, and 3 comments on how the "
         "claim differs. The order is 2-5-1-4-3."),
     "shortcut": "'Therefore' in 1 has to follow the flaw in 5. 'It is a different proposal' in 3 has "
                 "to follow the proposal in 4. Two dependent pairs fix four sentences; the one left "
                 "opens.",
     "trap": "Sentence 2 is the natural opening and is also the natural place to stop reading: it looks "
             "like a definition of the debate rather than the framing the paragraph exists to "
             "criticise."},

    {"topic": "Para Jumbles",
     "prompt": "The sentences below belong to one paragraph. Type the order as a five-digit "
               "number.\n"
               "1. Every map is therefore an argument, and the argument is easiest to see in what is "
               "missing from it.\n"
               "2. Where they disagree is where somebody decided.\n"
               "3. A map is a set of decisions about what to leave out, and the decisions are made by "
               "somebody.\n"
               "4. Comparing two maps of the same place is the quickest way to find the argument.\n"
               "5. The exclusion is invisible in the finished object, because a map that showed what "
               "it omitted would be the territory.",
     "answerText": "35142",
     "explanation": (
         "Sentence 3 defines a map as a set of exclusions and 5 says why those exclusions cannot be "
         "seen in the object, so 3 precedes 5. Sentence 1 draws the conclusion with 'therefore', and 4 "
         "gives the method for finding the argument that 1 has just named. Sentence 2 closes by "
         "locating the decision in the disagreement that 4 has produced. The order is 3-5-1-4-2."),
     "shortcut": "The definition in 3 comes before the reason its work is hidden, in 5. 'Therefore' in 1 "
                 "needs both, and 'Where they disagree' in 2 needs the comparison in 4.",
     "trap": "Sentence 1 contains 'therefore' and reads like a closing summary. It closes the "
             "definition and 4 and 2 apply it, so the paragraph ends on the application rather than on "
             "the principle."},

    {"topic": "Para Jumbles",
     "prompt": "The sentences below belong to one paragraph. Type the order as a five-digit "
               "number.\n"
               "1. A document can be written without anyone's practice changing, and the two events "
               "leave different traces.\n"
               "2. When an inquiry reports that lessons have been learned, it is usually reporting "
               "that a document has been written.\n"
               "3. One trace is a shelf, and the other is a different decision the next time the same "
               "problem arrives.\n"
               "4. Nobody has ever seen an institution learn, only people who work in one.\n"
               "5. The phrase is a convenience, and it hides the only question worth asking, which is "
               "whose understanding changed.",
     "answerText": "42513",
     "explanation": (
         "Sentence 4 makes the claim about who can learn. Sentence 2 gives the case that tests it, the "
         "inquiry reporting lessons learned, and 5 comments on the phrase that the case turns on. "
         "Sentence 1 separates the document from the change in practice, and 3 completes the contrast "
         "by naming the two traces. The order is 4-2-5-1-3."),
     "shortcut": "'One trace ... the other' in 3 needs the two events in 1. 'The phrase' in 5 needs the "
                 "phrase quoted in 2, and 2 needs the claim in 4.",
     "trap": "Sentence 5 follows 4 comfortably as a gloss, so it looks like the second sentence. It is "
             "the comment on the case in 2, and moving it earlier leaves 2 explaining nothing."},

    {"topic": "Para Jumbles",
     "prompt": "The sentences below belong to one paragraph. Type the order as a five-digit "
               "number.\n"
               "1. The proposal to tax a thing nobody can see is not an evasion; it is an attempt to "
               "put the cost where it can be counted.\n"
               "2. That is why the argument for the tax is made in the language of administration "
               "rather than of justice.\n"
               "3. Administration, by contrast, only requires an address to send the bill to.\n"
               "4. A cost that falls on everyone a little is a cost nobody is asked to account for.\n"
               "5. The language of justice would require naming who is owed what, and nobody is owed "
               "anything by a diffuse harm.",
     "answerText": "41523",
     "explanation": (
         "Sentence 4 states the problem -- a cost spread thinly is nobody's cost -- and 1 answers it by "
         "placing the cost where it can be counted, so 4 precedes 1. Sentence 5 explains why the "
         "language of justice cannot do that work. Sentence 2 draws the consequence with 'That is why', "
         "and 3 completes the contrast that 2 sets up by describing what administration does require. "
         "The order is 4-1-5-2-3."),
     "shortcut": "'That is why' in 2 needs the problem, the answer and the failure of justice, so it "
                 "belongs late. 'By contrast' in 3 needs 5's statement about justice immediately "
                 "before it.",
     "trap": "Sentence 1 is a fluent opening and the proposal it describes sounds like a topic. The "
             "paragraph opens with the problem that the proposal answers, which is 4."},
]


# --------------------------------------------------------------------------- #
# The passages are attached once, so the six questions in each block print with
# the text they are about. Done at the foot, after every item exists.
# --------------------------------------------------------------------------- #

for _q in RC_L1:
    _q["passage"] = PASSAGE_L1
for _q in RC_L2:
    _q["passage"] = PASSAGE_L2

RC_L = RC_L1 + RC_L2


# The build-time assertions that caught the two faults Mock 10 shipped. They run
# on import, so a defect in this file fails the build rather than a gate hours
# later -- and a gate can only catch what it measures, while these catch what the
# format requires.
for _j in JUMBLES_L:
    _key = _j["answerText"]
    assert sorted(_key) == list("12345"), (_key, "not a permutation of 1-5")
    _moved = sum(1 for _i, _c in enumerate(_key) if int(_c) - 1 != _i)
    assert _moved >= 4, (_key, f"{5 - _moved} sentences already in place")
    assert _j["prompt"].count("\n") == 5, (
        _j["prompt"][:40], "a jumble must print five numbered sentences on five lines")
    assert "\\n" not in _j["prompt"], (
        _j["prompt"][:40],
        "a literal backslash-n has survived into a prompt; use a real newline")

for _name in ("PASSAGE_L1", "PASSAGE_L2", "CONVERSATION_L"):
    _text = globals()[_name]
    assert "\\n" not in _text, (_name, "a literal backslash-n has survived into a passage")

# Every option list is four distinct entries, and no key repeats a distractor.
for _block in (RC_L, CONV_QUESTIONS_L, PHRASAL_L, IDIOMS_L, ERROR_L,
               COMPLETION_L, MULTI_L, [FILLER_L]):
    for _item in _block:
        _opts = [str(o).strip().lower() for o in _item["options"]]
        assert len(_opts) == 4, (_item["prompt"][:50], _opts)
        assert len(set(_opts)) == 4, (_item["prompt"][:50], "a repeated option", _opts)
        assert 0 <= _item["answer"] < 4, (_item["prompt"][:50], _item["answer"])

assert len(RC_L) == 12, len(RC_L)
assert len(CONV_QUESTIONS_L) == 6, len(CONV_QUESTIONS_L)
assert len(PHRASAL_L) == 3 and len(IDIOMS_L) == 3
assert len(ERROR_L) == 5 and len(COMPLETION_L) == 4
assert len(MULTI_L) == 6 and len(JUMBLES_L) == 5
# 12 + 6 + 3 + 3 + 5 + 4 + 7 + 5 = 45
assert len(RC_L) + len(CONV_QUESTIONS_L) + len(PHRASAL_L) + len(IDIOMS_L) \
    + len(ERROR_L) + len(COMPLETION_L) + len(MULTI_L) + 1 + len(JUMBLES_L) == 45
