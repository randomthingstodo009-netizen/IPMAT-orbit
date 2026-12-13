"""Exam Mock 11 (paper id indore-exam-13) -- the verbal half, set K.

Forty-five items on the 2026 block split, written whole rather than dealt, for
the same reason every set since D was written whole: any two papers sharing a
passage or a stem fail the duplicate gate, and reusing stems is the defect the
Notion checklist names first.

    reading comprehension  12   two passages of six
    conversation analysis   6   six questions on one transcript
    phrasal verbs           3
    idioms                  3
    error correction        5
    paragraph completion    4
    sentence completion     7   one filler plus six multi-blank items
    para jumbles            5   typed, five-digit order, last

Two constraints that caught Mock 10 and are built in from the start here:

  1. **No escaped newlines.** Every prompt that prints numbered sentences uses a
     real newline. Mock 10's jumble block wrote them as a literal backslash-n,
     which printed all five sentences on one line and -- because the escaped
     text made the prompt not byte-identical to anything else -- hid a verbatim
     reprint of Mock 09's jumble from both duplicate gates. `assert` at the foot
     of this file fails the build if a backslash-n survives in any prompt.

  2. **No partly pre-solved para-jumbles.** `exam_standard.pre_solved` fails any
     five-sentence jumble whose key leaves more than one sentence in its printed
     position. All five keys below move four or five of the five sentences.

The passages argue against a position a candidate is likely to hold, which is
what makes a reading question cost more than locating a sentence: the first
passage is against the idea that a measurement becomes more honest as it becomes
more precise, the second against the idea that an organisation remembers what it
chooses to remember.
"""
from __future__ import annotations


# --------------------------------------------------------------------------- #
# Reading comprehension, passage 1 of 2
# --------------------------------------------------------------------------- #

PASSAGE_K1 = (
    "Precision is the cheapest form of rigour, and the most easily mistaken for "
    "it. A measurement reported to four decimal places looks more considered "
    "than the same measurement reported as \"about seven\". The extra digits "
    "cost nothing to supply and nothing to check, which is exactly why they "
    "carry so little information. What they carry is an appearance, and the "
    "appearance is persuasive in proportion to how little the reader knows "
    "about the instrument that produced it.\n"
    "\n"
    "Consider a hospital that reports average waiting times to the nearest "
    "minute. The figure is computed from admission and discharge timestamps, "
    "and every one of those timestamps records a decision: when a patient is "
    "judged to have arrived, when a bed is judged to have become free. Two "
    "hospitals with identical processes can differ by twenty minutes in their "
    "reported averages because one of them logs arrival at triage and the other "
    "at registration. The minutes are real in the arithmetic and arbitrary in "
    "the world, and no number of decimal places tells the reader which is which.\n"
    "\n"
    "The usual remedy offered for this is a confidence interval. It is a real "
    "improvement and it is not an answer, because the interval is computed from "
    "the same timestamps. It will faithfully report that the mean lies between "
    "such and such a figure, and it will be silent about the four minutes of "
    "definitional slack that sit inside the mean. A reader who trusts the "
    "interval has been given a more honest account of the sampling error and no "
    "account at all of the error that mattered.\n"
    "\n"
    "What would actually help is duller. Report the definition alongside the "
    "number, in the same font and the same sentence, so that the two cannot be "
    "separated by a reader in a hurry. Say \"the median wait from triage to bed "
    "assignment was 42 minutes\" rather than \"the average wait was 41.8 "
    "minutes\", and the reader now knows what was measured, by whom, and from "
    "which end. The figure is less precise and it is more true, and the reason "
    "is that it has stopped pretending to contain information it never had."
)

RC_K1 = [
    {"topic": "Reading Comprehension",
     "prompt": "Which statement best captures what the passage is for",
     "options": [
         "a rule for how hospitals should report their waiting times.",
         "a distinction between precision and rigour, and what follows from it.",
         "an account of how a confidence interval is calculated.",
         "a case for replacing figures with verbal description."],
     "answer": 1,
     "explanation": (
         "The passage opens by separating precision from rigour and returns to the distinction in every "
         "paragraph: extra digits cost nothing and carry little, the minute-level figure hides a "
         "definitional choice, and the recommended remedy is a less precise, more explicit statement. The "
         "first option overstates a hospital example into a rule about hospitals. The third is a detail "
         "from the second paragraph. The fourth is stronger than the passage: the recommendation is to "
         "report the definition, not to abandon figures."),
     "shortcut": "The first sentence states the thesis: precision is mistaken for rigour. Everything after "
                 "it is that thesis applied.",
     "trap": "The hospital is discussed at length, so an answer about hospitals reads as the main idea. "
             "The hospital is an example, and the passage says so."},

    {"topic": "Reading Comprehension",
     "prompt": "The claim that the extra digits 'cost nothing to supply and nothing to check' is used to explain why",
     "options": [
         "four-decimal figures are usually wrong.",
         "a cheap signal cannot separate care from carelessness.",
         "readers do not understand the extra digits.",
         "instruments are calibrated too seldom."],
     "answer": 1,
     "explanation": (
         "The sentence immediately before says the extra digits 'look more considered', and the one after "
         "says what they carry is 'an appearance'. The argument is that a signal which is free to produce "
         "cannot discriminate between careful and careless work. Nothing in the passage says the figures "
         "are wrong, only that they are uninformative. The third and fourth options raise reader "
         "competence and instrument calibration, neither of which appears."),
     "shortcut": "Read the sentence before and the sentence after. The claim sits between 'looks more "
                 "considered' and 'what they carry is an appearance'.",
     "trap": "The first option is tempting because the passage is critical of the figures, but criticism "
             "of what a number conveys is not a claim that it is incorrect."},

    {"topic": "Reading Comprehension",
     "prompt": "The twenty-minute difference between two hospitals with identical processes is offered as evidence that",
     "options": [
         "hospital waiting times are impossible to measure.",
         "two hospitals can never be compared.",
         "a reported figure can encode a choice of definition.",
         "triage is the more reliable point to measure from."],
     "answer": 2,
     "explanation": (
         "The passage says the two hospitals 'can differ by twenty minutes' because one logs arrival at "
         "triage and the other at registration, and then that the minutes are 'real in the arithmetic and "
         "arbitrary in the world'. That is a claim about what the figure encodes. The first option "
         "overstates: the passage measures waiting times and criticises the reporting, not the "
         "possibility. The second is a conclusion about comparison that the passage does not draw. The "
         "fourth would require a judgement about which point is better, and the passage explicitly does "
         "not make one."),
     "shortcut": "The sentence that follows the example tells you what it is an example of: 'real in the "
                 "arithmetic and arbitrary in the world'.",
     "trap": "Triage appears first in the example, so an option preferring triage looks supported. The "
             "passage offers the two points as equally defensible."},

    {"topic": "Reading Comprehension",
     "prompt": "The passage's attitude to confidence intervals is best described as",
     "options": [
         "approving in part, because it answers only one of the two errors.",
         "dismissive, because the timestamps behind it are unreliable.",
         "enthusiastic, because it is the best remedy available.",
         "indifferent, because it is not offered as a remedy."],
     "answer": 0,
     "explanation": (
         "The third paragraph calls the interval 'a real improvement and it is not an answer', which is "
         "approval plus a limit, and then names the limit: it is silent about 'the four minutes of "
         "definitional slack'. The \u201cdismissive, because the timestamps behind it are unreliable\u201d option reads 'not an answer' as dismissal and misses 'a real improvement'. The \u201centhusiastic, because it is the best remedy available\u201d option drops the limit. The \u201cindifferent, because it is not offered as a remedy\u201d option is factually wrong about the text."),
     "shortcut": "Look for the concession. 'A real improvement and it is not an answer' is a two-part "
                 "judgement, and the right option has to carry both parts.",
     "trap": "The paragraph ends on the interval's failure, so the closing tone is negative. The opening "
             "clause is a concession, and the question asks about the whole attitude."},

    {"topic": "Reading Comprehension",
     "prompt": "Which of the following would the author most likely regard as the strongest reporting practice?",
     "options": [
         "The average wait to four decimal places, with a confidence interval.",
         "The median wait, with the two points it was measured between.",
         "That the waiting times have improved since last year.",
         "The mean wait to the nearest minute, with the sample size."],
     "answer": 1,
     "explanation": (
         "The last paragraph recommends exactly this shape: name the measure and name the interval over "
         "which it was taken, in the same sentence. The first option is the practice the whole passage "
         "criticises. The third gives no definition and no figure. The fourth improves on the first but "
         "still omits the definitional endpoints, which the passage identifies as the error that matters."),
     "shortcut": "The recommendation is in the last paragraph and it has two parts: the statistic and the "
                 "definition. The right option has both.",
     "trap": "The fourth option sounds careful because it adds the sample size, but the passage never "
             "mentions sample size as the missing information."},

    {"topic": "Reading Comprehension",
     "prompt": "The phrase 'the error that mattered' in the third paragraph refers to",
     "options": [
         "the sampling error that the confidence interval quantifies.",
         "the gap between the reported mean and the true mean.",
         "the slack that a choice of start and end point opens up.",
         "the error that rounding to one decimal place introduces."],
     "answer": 2,
     "explanation": (
         "The sentence contrasts the interval's silence about 'the four minutes of definitional slack' "
         "with what it does report, and the phrase closes that contrast. The first and second options name "
         "the error the interval does quantify, which is the opposite of the contrast. The fourth is a "
         "rounding artefact and is never mentioned."),
     "shortcut": "The referent is the thing the interval is said to be silent about, named earlier in the "
                 "same sentence.",
     "trap": "Both first options are types of error and both appear in the passage. The question asks which "
             "one the interval does NOT address."},
]


# --------------------------------------------------------------------------- #
# Reading comprehension, passage 2 of 2
# --------------------------------------------------------------------------- #

PASSAGE_K2 = (
    "An organisation is often said to have a memory. The phrase is generous. "
    "What most organisations have is a filing system and a set of habits about "
    "what is worth filing, and the second is doing most of the work. A minute "
    "is kept of a meeting that reached a decision and not of the meeting that "
    "postponed one; a project is documented while it is funded and abandoned "
    "quietly when it is not. The archive that results is not a record of what "
    "happened. It is a record of what was concluded, which is a much smaller "
    "and much tidier thing.\n"
    "\n"
    "The consequence is not merely that the record is incomplete, which "
    "everyone expects. It is that the incompleteness has a shape, and the shape "
    "points the same way every time. Failures that were resolved leave "
    "paperwork; failures that were absorbed leave nothing, because absorbing a "
    "failure means continuing to work around it. Ten years later the first "
    "kind is a lesson and the second kind is a mystery, and the organisation "
    "will confidently attribute the mystery to bad luck, to a predecessor, or "
    "to a change in circumstances. All three explanations are available "
    "precisely because the evidence for the real one was never written down.\n"
    "\n"
    "There is a temptation here to recommend better record-keeping, and it "
    "should be resisted, at least in the form it usually takes. An organisation "
    "that files everything is an organisation that has moved the selection "
    "problem from the person who decides what matters to the person who decides "
    "what to search for, and it has added a large cost on the way. The failure "
    "records that would matter most are the ones nobody knew to create.\n"
    "\n"
    "A cheaper intervention is to record the workarounds. When a process is "
    "being routed around, the route is the finding, and it is almost never "
    "written down because the people using it do not think of it as a decision. "
    "They think of it as the way things are done. Asking why a form is filled "
    "in twice will get an answer that nobody has written anywhere, and that "
    "answer is the closest thing to a memory of the failure the organisation "
    "has."
)

RC_K2 = [
    {"topic": "Reading Comprehension",
     "prompt": "The passage's main purpose is to",
     "options": [
         "a case for minuting every meeting an organisation holds.",
         "an account of what records keep, what they lose, and what to do.",
         "an explanation of why archives fill up slowly.",
         "a criticism of employees who document nothing."],
     "answer": 1,
     "explanation": (
         "The passage sets out what gets recorded and what does not, names the consequence -- a shaped "
         "incompleteness that produces three wrong explanations -- rejects the obvious remedy, and offers "
         "recording workarounds instead. The \u201can account of what records keep, what they lose, and what to do\u201d option carries the "
         "diagnosis and the proposal. The \u201ca case for minuting every meeting an organisation holds\u201d option is rejected in the "
         "third paragraph. The \u201can explanation of why archives fill up slowly\u201d option is a partial statement of the "
         "second paragraph. The \u201ca criticism of employees who document nothing\u201d option blames individuals, which "
         "the passage pointedly does not do: it says people do not think of a workaround as a "
         "decision."),
     "shortcut": "The first paragraph diagnoses, the second states the consequence, the third rejects a "
                 "remedy, the fourth offers one. A main-purpose option has to account for the last "
                 "paragraph.",
     "trap": "The first option names a practice the passage discusses, and the passage does open on what is "
             "minuted. But the third paragraph calls total record-keeping the wrong remedy."},

    {"topic": "Reading Comprehension",
     "prompt": "The claim that the record 'is a record of what was concluded' rather than of what happened implies that",
     "options": [
         "the records are deliberately falsified.",
         "undecided meetings leave no trace, though they happened.",
         "conclusions matter more than the events behind them.",
         "organisations should record more of their decisions."],
     "answer": 1,
     "explanation": (
         "The preceding sentence gives the two examples -- a decision is minuted and a postponement is "
         "not -- so 'what was concluded' means the subset of events that produced a resolution. The first "
         "option converts a structural omission into a dishonest act, which the passage never suggests. "
         "The third restates the phrase without the implication. The fourth takes a description as advice."),
     "shortcut": "The sentence before supplies the contrast the phrase compresses: a decision is minuted, a "
                 "postponement is not.",
     "trap": "The phrase sounds like an accusation, and 'falsified' is the accusatory reading. The passage "
             "describes a selection effect, not an intention."},

    {"topic": "Reading Comprehension",
     "prompt": "Why does the passage say that the three explanations for the mystery are 'available precisely because' the evidence was never written down?",
     "options": [
         "Because people prefer a simple explanation to a complex one.",
         "Because nothing in the record rules a candidate cause out.",
         "Because bad luck and predecessor failures are the usual causes.",
         "Because the organisation has concealed the evidence."],
     "answer": 1,
     "explanation": (
         "'Available' is the operative word: the explanations are available, not true. With no record, "
         "nothing excludes a candidate, and the passage lists three that cost nothing to believe. The "
         "first is a general claim about cognition the passage does not make. The third asserts "
         "frequencies the passage never gives. The fourth again imports intention."),
     "shortcut": "The word 'available' is doing the work. Ask what makes an explanation available rather "
                 "than true: the absence of anything that would rule it out.",
     "trap": "The first option is a familiar idea and reads like the kind of thing such a passage would "
             "say. The passage's claim is about missing evidence, not about cognitive preference."},

    {"topic": "Reading Comprehension",
     "prompt": "The objection to an organisation that 'files everything' is that it",
     "options": [
         "costs more than the organisation can afford.",
         "moves the selection problem into the search instead of removing it.",
         "produces records that nobody ever reads.",
         "makes employees less willing to document their work."],
     "answer": 1,
     "explanation": (
         "The third paragraph makes two distinct objections: the selection problem is moved from filing to "
         "searching, and 'the failure records that would matter most are the ones nobody knew to create'. "
         "The first option picks up 'a large cost' but misses that the cost is secondary to the two "
         "structural objections. The third and fourth are plausible-sounding consequences that the "
         "passage does not state."),
     "shortcut": "Two objections are joined by 'and' in the paragraph. The right option has to carry both; "
                 "the others carry at most a fragment.",
     "trap": "'Large cost' is explicit in the text, so an option about cost looks directly supported. The "
             "passage calls it a cost 'on the way', not the objection."},

    {"topic": "Reading Comprehension",
     "prompt": "The recommendation to ask why a form is filled in twice works because",
     "options": [
         "the answer is recorded somewhere in the files already.",
         "its users know something they do not count as knowing.",
         "duplicated forms are the commonest workaround.",
         "asking the question writes the record by itself."],
     "answer": 1,
     "explanation": (
         "The passage says the route 'is almost never written down because the people using it do not "
         "think of it as a decision. They think of it as the way things are done.' The question works "
         "because the knowledge exists and is not treated as knowledge. The first option contradicts the "
         "paragraph. The third adds a frequency claim. The fourth confuses the interview with the filing."),
     "shortcut": "The clause after 'because' in the text gives the reason, and it is about how the users "
                 "classify their own knowledge.",
     "trap": "The recommendation is practical, so an option about process -- creating a record -- looks "
             "like the point. The point is what the question surfaces, not what it files."},

    {"topic": "Reading Comprehension",
     "prompt": "Which statement would the author be least likely to accept?",
     "options": [
         "An archive reflects an organisation's priorities.",
         "A worked-around failure is the harder one to learn from.",
         "Total documentation is the surest route to memory.",
         "A habit can be evidence of what went wrong."],
     "answer": 2,
     "explanation": (
         "The third paragraph rejects exactly this: filing everything moves the selection problem and "
         "cannot capture the records nobody knew to create, and the fourth paragraph calls recording "
         "workarounds the cheaper intervention. The other three are all positions the passage advances or "
         "assumes."),
     "shortcut": "The 'least likely to accept' question is answered by the one option that reverses a "
                 "rejected remedy. The third paragraph is the rejection.",
     "trap": "The option is stated in the passage's own vocabulary -- documentation, institutional memory "
             "-- so it reads as a summary of the author's view."},
]


# --------------------------------------------------------------------------- #
# Conversation analysis: six questions on one transcript
# --------------------------------------------------------------------------- #

CONVERSATION_K = (
    "The following is an edited transcript of a seminar discussion between a "
    "historian of science and a working statistician.\n\n"
    "Historian: You publish a result with a margin of error, and the margin "
    "does a great deal of work in your argument. I am not sure it would survive "
    "the use it gets.\n\n"
    "Statistician: That is a fair suspicion, but I would put the problem "
    "somewhere else. The margin describes how much the estimate would move if "
    "you drew the sample again. It says nothing about whether you measured the "
    "right thing.\n\n"
    "Historian: Then why publish it at all?\n\n"
    "Statistician: Because the alternative is not a number without a margin. "
    "The alternative is a number with an unstated margin, which is worse. I am "
    "not defending the margin as sufficient. I am defending it as the only part "
    "of the uncertainty we can currently put a figure on.\n\n"
    "Historian: That sounds like a defence of a practice by comparison with a "
    "worse one.\n\n"
    "Statistician: It is exactly that, and I do not think it is a weak form of "
    "argument. Most methodological choices are defended that way. The question "
    "is whether there is a better practice available now, not whether the "
    "current one is ideal.\n\n"
    "Historian: I would accept that if the margin were not so often read as a "
    "statement about the measurement rather than about the sampling.\n\n"
    "Statistician: On that we agree, and I would go further. The misreading is "
    "not a failure of the reader. It is a failure of the presentation, and it "
    "will not be fixed by asking readers to be more careful. A figure that "
    "invites a misreading will be misread at scale."
)

CONV_QUESTIONS_K = [
    {"topic": "Conversation Analysis",
     "prompt": "When the Statistician says 'I would put the problem somewhere else', she is",
     "options": [
         "denying that a problem has been identified at all.",
         "granting the worry while moving what it is a worry about.",
         "changing the subject rather than answering.",
         "agreeing that margins should never be published."],
     "answer": 1,
     "explanation": (
         "She concedes the suspicion is 'fair' and then says the problem sits elsewhere: the margin "
         "describes resampling, not whether the right thing was measured. That is a relocation, and it "
         "keeps the concern. The first option drops the concession. The third misreads a redirection as an "
         "evasion, but she answers the point directly. The fourth is the opposite of her later position."),
     "shortcut": "Two moves in one sentence: 'a fair suspicion' concedes, 'somewhere else' relocates. The "
                 "right option has to carry both.",
     "trap": "The first option sounds like disagreement and she does disagree about the location -- but the "
             "sentence opens with a concession the option throws away."},

    {"topic": "Conversation Analysis",
     "prompt": "The Historian's question 'Then why publish it at all?' functions as",
     "options": [
         "a real request for information about publication.",
         "a challenge that drives the concession to its limit.",
         "an accusation of dishonesty, plainly made.",
         "an attempt to change the subject."],
     "answer": 1,
     "explanation": (
         "'At all' is doing the work: it takes the Statistician's admission that the margin has a limit and "
         "drives it towards abandoning the margin. The reply confirms this reading, because it is shaped "
         "as a defence against exactly that extreme. The first option underreads the 'at all'. The third "
         "charges bad faith that the Historian never expresses. The fourth has no basis in the exchange."),
     "shortcut": "The words 'at all' mark an extreme case. The reply is a defence, so the question was a "
                 "challenge rather than an enquiry.",
     "trap": "It is grammatically a question, and the first option takes the grammar at face value. In a "
             "seminar exchange the function is what the reply treats it as."},

    {"topic": "Conversation Analysis",
     "prompt": "The Statistician's argument that 'the alternative is a number with an unstated margin' is best characterised as",
     "options": [
         "an appeal to authority.",
         "a defence by comparison with the alternatives.",
         "a claim that margins are always reported correctly.",
         "a concession that margins are of no use."],
     "answer": 1,
     "explanation": (
         "She says she is not defending the margin as sufficient but as the only part of the uncertainty "
         "that can currently carry a figure, and later calls the argument 'exactly' a defence by "
         "comparison and says she does not consider that weak. The first option names a move she does not "
         "make. The third overstates into infallibility. The fourth reverses her position."),
     "shortcut": "She names the structure herself two turns later: 'It is exactly that'. Read that turn as "
                 "the label for this argument.",
     "trap": "The Historian calls it a defence by comparison with a worse one, which sounds like a criticism. "
             "The Statistician accepts the description and disputes only that it is weak."},

    {"topic": "Conversation Analysis",
     "prompt": "When the Statistician says the misreading is 'a failure of the presentation', she is",
     "options": [
         "blaming readers for not taking more care.",
         "moving the fault from the reader to the figure.",
         "retracting her earlier defence of publication.",
         "arguing that the Historian has misread her."],
     "answer": 1,
     "explanation": (
         "The sentence explicitly denies the reader-blaming reading: 'it will not be fixed by asking "
         "readers to be more careful'. A figure that invites a misreading will be misread at scale, which "
         "locates the fault in the design. The first option is the reading she rejects in the same "
         "sentence. The third would require her to abandon the comparative defence, which she does not. The "
         "fourth is not at issue: they have just agreed."),
     "shortcut": "The next sentence says what she is NOT claiming -- 'not a failure of the reader'. The "
                 "right option is the one left after removing it.",
     "trap": "'Failure' sounds like blame, so the first option follows the word rather than the sentence "
             "that qualifies it."},

    {"topic": "Conversation Analysis",
     "prompt": "The Historian's final turn ('I would accept that if...') does which of the following?",
     "options": [
         "Withdraws the objection entirely.",
         "Accepts the argument, but only on a stated condition.",
         "Concedes that the Statistician was right throughout.",
         "Introduces a topic unrelated to the exchange."],
     "answer": 1,
     "explanation": (
         "'I would accept that if' grants the argument subject to a condition, and the condition is that the "
         "margin not be read as a claim about measurement. The first and third options drop the condition. "
         "The fourth ignores that the condition is the same issue raised in the opening turn, which is why "
         "the Statistician can agree with it."),
     "shortcut": "Conditional acceptance is a two-part move: the grant and the 'if'. An option with only the "
                 "grant has lost half the sentence.",
     "trap": "'I would accept' sounds like agreement, and the first option stops there. The sentence turns "
             "on the condition that follows."},

    {"topic": "Conversation Analysis",
     "prompt": "Which best describes how the exchange ends?",
     "options": [
         "In unresolved disagreement over whether margins should be published.",
         "In agreement on the diagnosis, and a continuing difference over blame.",
         "In the Historian conceding that the argument held in every respect.",
         "In the Statistician withdrawing her comparative defence."],
     "answer": 1,
     "explanation": (
         "The Statistician says 'On that we agree, and I would go further', so the diagnosis is shared. "
         "But the Historian's condition was about how the margin is read, and the Statistician moves the "
         "cause from the reader to the presentation -- a difference of emphasis that is not resolved. The "
         "first option is too strong: publication is not back in dispute. The third overstates a "
         "conditional acceptance. The fourth never happens."),
     "shortcut": "The last two turns: agreement is announced on the diagnosis, then the Statistician "
                 "'goes further'. The difference is in the 'further', not in the diagnosis.",
     "trap": "'On that we agree' invites an answer of full agreement. The following clause moves the "
             "explanation somewhere the Historian had not put it."},
]


# --------------------------------------------------------------------------- #
# Phrasal verbs (3) and idioms (3)
# --------------------------------------------------------------------------- #

PHRASAL_K = [
    {"topic": "Phrasal Verbs",
     "prompt": "The inquiry was asked to ______ the complaints it had received, on the ground that a "
               "pattern across forty complaints would be more useful than forty separate findings.",
     "options": ["boil down", "roll up", "tally up", "sum up"],
     "answer": 2,
     "explanation": (
         "To tally up is to count or add up a set of items, which is what collating forty complaints into a "
         "pattern requires. 'Boil down' means to reduce to essentials and takes an argument or a text, not "
         "a count. 'Roll up' means to arrive, often casually. 'Sum up' means to summarise a case, which is "
         "the next step rather than the counting one."),
     "shortcut": "The clause after 'on the ground that' tells you the operation is counting. Match the "
                 "particle to counting rather than to summarising.",
     "trap": "'Sum up' is close in meaning and is the word an inquiry does use -- but it summarises. The "
             "stem asks for the collation that comes before the summary."},

    {"topic": "Phrasal Verbs",
     "prompt": "The two departments had been told to coordinate, but the arrangement ______ within a month "
               "and each went back to its own system.",
     "options": ["fell out", "fell off", "fell through", "fell in"],
     "answer": 2,
     "explanation": (
         "For an arrangement or plan to fall through is for it to fail to be carried out, which is what "
         "returning to separate systems describes. 'Fall off' means to decline in quantity. 'Fall out' "
         "means to quarrel, which needs people as its subject. 'Fall in' means to take one's place in "
         "formation, a military usage that takes people as its subject too."),
     "shortcut": "The subject is an arrangement, not people. Only one of the four particles makes a "
                 "phrasal verb that fails when its subject is a plan.",
     "trap": "'Fell out' is common and would explain the split, but it describes people quarrelling and "
             "the stem's subject is the arrangement."},

    {"topic": "Phrasal Verbs",
     "prompt": "The auditor was unwilling to sign the accounts until every unexplained entry had been "
               "______ to a source document.",
     "options": ["traced back", "put back", "set back", "held back"],
     "answer": 0,
     "explanation": (
         "To trace something back to a source is to follow it to its origin, which is what evidencing an "
         "entry requires. 'Put back' means to return to a place; 'set back' means to delay or to cost; "
         "'held back' means to withhold. None of the last three expresses following a line of provenance."),
     "shortcut": "The stem supplies the destination -- 'to a source document'. Find the particle that means "
                 "following a line to an origin.",
     "trap": "'Held back' has an auditing flavour and is close to withholding, but an entry that is held "
             "back is not evidenced at all."},
]

IDIOMS_K = [
    {"topic": "Idioms",
     "prompt": "The committee's promise of a review was ______: the same review had been promised in each "
               "of the previous four reports.",
     "options": ["a rod in pickle", "a broken reed", "a mare's nest", "a wild goose chase"],
     "answer": 1,
     "explanation": (
         "A broken reed is a person or promise that proves unreliable when relied upon, which fits a "
         "promise repeated four times without a review. 'A mare's nest' is a discovery that turns out to "
         "be false or nonexistent. 'A wild goose chase' is a futile search. 'A rod in pickle' is a "
         "punishment held in readiness, an archaic form."),
     "shortcut": "The colon gives the evidence. A promise repeated without being kept is a promise that "
                 "cannot bear weight.",
     "trap": "'A wild goose chase' is familiar and negative, so it reads as the right tone. It describes a "
             "search, and nothing here is being searched for."},

    {"topic": "Idioms",
     "prompt": "His objection was ______: he had argued the opposite position in the same meeting an hour "
               "earlier.",
     "options": ["neither here nor there", "hoist with his own petard", "beside the point",
                 "cutting both ways"],
     "answer": 1,
     "explanation": (
         "To be hoist with one's own petard is to be caught by one's own argument or device, which is "
         "precisely the position of a speaker who is contradicted by what he said an hour before. "
         "'Neither here nor there' means irrelevant. 'Beside the point' also means irrelevant. 'Cutting "
         "both ways' means having two possible effects, which is not what the colon explains."),
     "shortcut": "The colon shows the man being undone by his own earlier words. Find the idiom about "
                 "being caught by your own device.",
     "trap": "Two options mean 'irrelevant', and the objection is not irrelevant -- it is self-defeating. "
             "The colon is evidence against him, not a reason to ignore him."},

    {"topic": "Idioms",
     "prompt": "The reform was intended to simplify the tax code, but the drafting was so intricate that it "
               "merely ______.",
     "options": ["made confusion worse confounded", "set the cat among the pigeons", "gilded the lily",
                 "left well alone"],
     "answer": 0,
     "explanation": (
         "'Confusion worse confounded' describes a state made more confused by an attempt to improve it, "
         "which is what an intricate simplification produces. 'Gild the lily' means to adorn something "
         "already beautiful. 'Set the cat among the pigeons' means to cause an uproar. 'Leave well alone' "
         "recommends inaction, which is not a result."),
     "shortcut": "'Merely' signals that the effect is the opposite of the intent. Find the idiom for an "
                 "attempt that worsens what it meant to improve.",
     "trap": "'Gilding the lily' also describes superfluous effort, so it looks close. It adds ornament to "
             "something fine, and a confused tax code is not fine."},
]


# --------------------------------------------------------------------------- #
# Sentence correction (5)
#
# Printed the way the papers print it: a faulty sentence, then four rewritten
# alternatives, exactly one of which is grammatical. Four options, never five --
# the block used to be squeezed from a five-label form and lost a part.
# --------------------------------------------------------------------------- #

ERROR_K = [
    {"topic": "Error Correction",
     "prompt": "Choose the best replacement for the underlined part: The committee, having considered the "
               "report for three months, their conclusions were published in June.",
     "options": [
         "report for three months, their conclusions were published in June.",
         "report for three months, published its conclusions in June.",
         "report for three months, conclusions publishing in June.",
         "report for three months, and its conclusions publishing in June."],
     "answer": 1,
     "explanation": (
         "The sentence opens with a participial phrase modifying 'the committee', so the committee must be "
         "the subject of the main clause. The original switches to 'their conclusions', which leaves the "
         "phrase dangling and also gives a singular body a plural pronoun. The second option supplies the "
         "committee as subject and the singular 'its'. The third has no subject for 'publishing'. The "
         "fourth still leaves the conclusions as the subject of a clause with no verb."),
     "shortcut": "Find the subject the opening phrase describes -- the committee -- and check that the main "
                 "clause starts with it.",
     "trap": "The original reads smoothly because 'their conclusions were published' is a well-formed "
             "clause. Smoothness is not agreement, and the phrase at the front has nothing to attach to."},

    {"topic": "Error Correction",
     "prompt": "Choose the best replacement for the underlined part: Neither the manager nor the "
               "supervisors was aware of the change in procedure.",
     "options": [
         "nor the supervisors was aware",
         "nor the supervisors were aware",
         "nor the supervisors is aware",
         "nor the supervisors being aware"],
     "answer": 1,
     "explanation": (
         "With 'neither ... nor' the verb agrees with the nearer subject, which here is 'the supervisors', "
         "a plural, so the verb must be 'were'. The first option keeps the singular 'was'. The third is "
         "singular again and present tense. The fourth has no finite verb at all, so the sentence has no "
         "main verb."),
     "shortcut": "Cover the first half of the pair. The verb agrees with whatever follows 'nor'.",
     "trap": "Many writers apply a rule that the whole subject is singular because 'neither' is singular. "
             "That applies when there is no 'nor' clause with its own subject."},

    {"topic": "Error Correction",
     "prompt": "Choose the best replacement for the underlined part: The report recommends that the "
               "department reviews its staffing levels every quarter.",
     "options": [
         "that the department reviews its staffing levels",
         "that the department review its staffing levels",
         "that the department will review its staffing levels",
         "that the department is reviewing its staffing levels"],
     "answer": 1,
     "explanation": (
         "Verbs of recommendation, insistence and demand take the subjunctive in a 'that' clause: 'recommends "
         "that the department review'. The first option uses the ordinary indicative, which is common in "
         "speech but is the error being tested. The third and fourth replace the subjunctive with a future "
         "and a progressive, neither of which expresses the recommendation."),
     "shortcut": "'Recommends that' plus a subject is the frame for the mandative subjunctive. The verb in "
                 "the clause appears in its base form.",
     "trap": "The first option is what most speakers would say, and it is closer to the original. The "
             "original is the faulty version."},

    {"topic": "Error Correction",
     "prompt": "Choose the best replacement for the underlined part: The number of applications have risen "
               "sharply since the fee was reduced.",
     "options": [
         "The number of applications have risen",
         "The number of applications has risen",
         "The numbers of applications has risen",
         "A number of applications has risen"],
     "answer": 1,
     "explanation": (
         "The subject is 'the number', which is singular, so the verb is 'has'. 'Applications' is inside a "
         "prepositional phrase and does not govern the verb. The first option follows the plural noun. The "
         "third changes the subject to a plural while keeping a singular verb. The fourth means 'several "
         "applications', which is a different claim and would take a plural verb anyway."),
     "shortcut": "Strike out the prepositional phrase and read the sentence: 'The number ... has risen'.",
     "trap": "'A number of' does take a plural verb, so the first option can look defensible. The stem uses "
             "'the number of', which is singular."},

    {"topic": "Error Correction",
     "prompt": "Choose the best replacement for the underlined part: Walking through the archive, the "
               "catalogue's omissions became obvious to the researcher.",
     "options": [
         "the catalogue's omissions became obvious to the researcher.",
         "the researcher found the catalogue's omissions obvious.",
         "the catalogue's omissions were becoming obvious.",
         "obvious to the researcher were the catalogue's omissions."],
     "answer": 1,
     "explanation": (
         "The opening phrase 'walking through the archive' must modify the person doing the walking, so the "
         "main clause has to begin with the researcher. The second option does that. The first leaves the "
         "omissions walking. The third has no researcher in the clause that the phrase modifies. The fourth "
         "inverts the sentence but still makes the omissions the subject."),
     "shortcut": "An opening participle needs its subject immediately after the comma. Ask who was walking.",
     "trap": "The fourth option is a legitimate inversion and sounds formal, so it looks like a repair. It "
             "still attributes the walking to the omissions."},
]


# --------------------------------------------------------------------------- #
# Paragraph completion (4)
#
# A blank closes a short paragraph. The right option has to follow from the
# paragraph and end it; the wrong ones are true-sounding sentences that belong
# earlier or answer a question the paragraph did not raise.
# --------------------------------------------------------------------------- #

COMPLETION_K = [
    {"topic": "Paragraph Completion",
     "prompt": "A city that widens a road to relieve congestion reliably finds the congestion returns within "
               "a few years. Drivers who had avoided the route now use it, and journeys that were previously "
               "made by other means are now made by car. The capacity was real; what the planners had "
               "assumed was that the number of journeys was fixed. ______",
     "options": [
         "Widening a road is therefore always a mistake, because the congestion it relieves returns.",
         "Until travel demand is treated as a variable, extra capacity will be absorbed by the traffic it "
         "relieves.",
         "Public transport is a better use of the same money in every case, so cities should stop building.",
         "The solution is to build the road and then ration access to it, so the space cannot be filled."],
     "answer": 1,
     "explanation": (
         "The paragraph has set up exactly one distinction: capacity was real, but the number of journeys "
         "was not fixed. The second option draws that conclusion and names the assumption that failed. The "
         "first overstates into a universal rule the paragraph does not support. The third introduces a "
         "comparison with public transport that the paragraph never makes. The fourth proposes a policy the "
         "paragraph's reasoning does not reach."),
     "shortcut": "The last sentence before the blank names the broken assumption. Complete the paragraph by "
                 "saying what follows from that assumption being wrong.",
     "trap": "The first option follows from the paragraph's logic in direction but not in degree: 'reliably "
             "returns' does not make widening 'always a mistake'."},

    {"topic": "Paragraph Completion",
     "prompt": "Peer review is often defended as a filter, and as a filter it works reasonably well: it "
               "removes work with obvious errors and work that no reader could use. What it does not do is "
               "certify that what survives is correct, and the two claims are constantly confused. A paper "
               "that passes review has cleared a low bar, not a high one. ______",
     "options": [
         "Reviewers should therefore be paid for their time, since the filtering is skilled work.",
         "The confusion matters because a cleared bar says nothing about how far above it the work sits.",
         "Peer review should be abolished in favour of post-publication comment, which filters better.",
         "Most published papers contain no errors at all, which is what a working filter should produce."],
     "answer": 1,
     "explanation": (
         "The paragraph's argument is that a filter and a certificate are different things, and the second "
         "option states why the difference matters: passing a low bar carries no information about "
         "clearance. The first raises a related but separate question about payment. The third proposes a "
         "remedy the paragraph does not argue for. The fourth contradicts the paragraph's own concession "
         "that a filter removes only obvious errors."),
     "shortcut": "The paragraph is about a confusion between two claims. The completion should say what "
                 "follows from the distinction, not propose a reform.",
     "trap": "The third option sounds decisive and the paragraph is critical of peer review, so abolition "
             "reads as the natural conclusion. The paragraph criticises a defence, not the practice."},

    {"topic": "Paragraph Completion",
     "prompt": "When a language loses its last speakers, what is lost is not simply a set of words for "
               "things. Every language carries a way of dividing the world that its speakers never had to "
               "state, because everyone around them already knew it. A grammar encodes which distinctions "
               "are obligatory. ______",
     "options": [
         "Linguists should therefore learn these languages before it is too late, and record what they can.",
         "The loss is therefore better described as a way of attending than as a set of words.",
         "Most languages have fewer than ten thousand speakers, and that number is still falling fast.",
         "Translation between languages is impossible in principle, since no language maps onto another."],
     "answer": 1,
     "explanation": (
         "The paragraph has moved from vocabulary to grammar and to what a grammar makes obligatory. The "
         "second option completes that movement by reframing the loss in terms of attention rather than "
         "words, which is the paragraph's own distinction. The first is a recommendation the paragraph "
         "does not make. The third introduces a statistic of a different kind. The fourth overstates the "
         "paragraph into a claim about translatability that it never approaches."),
     "shortcut": "The paragraph contrasts words with something else twice. The completion has to name that "
                 "something else.",
     "trap": "The first option is the practical response everyone has to this argument, which makes it feel "
             "like the conclusion. The paragraph is doing analysis, not advocacy."},

    {"topic": "Paragraph Completion",
     "prompt": "A forecast that is never scored is a guess with a date attached. The discipline is not in "
               "making the forecast but in writing down what would count as having been wrong and then "
               "checking. Organisations that forecast continuously and never audit their forecasts are not "
               "learning; they are producing a record of their confidence. ______",
     "options": [
         "Forecasting is therefore a waste of time for any body with no appetite for being shown wrong.",
         "A forecast differs from an opinion in being open to correction afterwards.",
         "Accurate forecasting requires better data, and a body that forecasts badly should collect it.",
         "Confidence is usually well calibrated in practice, so the record of it can be trusted."],
     "answer": 1,
     "explanation": (
         "The paragraph's whole weight is on the audit rather than the prediction, and the second option "
         "states that distinction as a definition. The first negates the paragraph, which is arguing for "
         "scoring, not against forecasting. The third substitutes data quality for the auditing the "
         "paragraph is about. The fourth contradicts the paragraph's implication that confidence is recorded "
         "without being tested."),
     "shortcut": "The paragraph defines a forecast against an opinion in its first sentence. The completion "
                 "restates that definition after the argument has earned it.",
     "trap": "The third option is a familiar claim in this area and sounds supportive. It answers a "
             "question about accuracy, while the paragraph is about accountability."},
]


# --------------------------------------------------------------------------- #
# Sentence completion: one single-blank filler plus six multi-blank items
# --------------------------------------------------------------------------- #

FILLER_K = {
    "topic": "Sentence Completion",
    "prompt": "The tribunal's findings were ______ rather than punitive: it recommended that the practice "
              "cease, and said nothing about penalties.",
    "options": ["exemplary", "remedial", "vindictive", "speculative"],
    "answer": 1,
    "explanation": (
        "The colon explains the word: the tribunal asked for the practice to stop and imposed nothing. That "
        "is remedial, meaning aimed at correction. 'Exemplary' would suggest the findings were meant as a "
        "warning to others, which the silence on penalties argues against. 'Vindictive' is what the "
        "sentence contrasts with. 'Speculative' describes the basis of a claim, not the aim of a finding."),
    "shortcut": "The colon is a definition. Read what follows it and find the single word that means 'aimed "
                "at putting something right without punishing'.",
    "trap": "'Exemplary' is close because it is a word tribunals use, but it describes a function as a "
            "deterrent, and a deterrent needs a penalty to be credible."}

MULTI_K = [
    {"topic": "Sentence Completion",
     "prompt": "The scheme was ______ in its ambition and ______ in its execution, so that a proposal "
               "designed to reorganise the whole service ended as two pilot projects and a committee.",
     "options": ["narrow ... cautious", "sweeping ... modest", "modest ... sweeping", "ambitious ... ambitious"],
     "answer": 1,
     "explanation": (
         "The second half says the proposal was designed to reorganise everything and ended as two pilots, "
         "so the ambition was large and the execution small. 'Sweeping ... modest' is the only pair in that "
         "order. The \u201cmodest ... sweeping\u201d option reverses it. The \u201cnarrow ... "
         "cautious\u201d option makes both small, which contradicts the claim that it was "
         "designed to reorganise the whole service. The \u201cambitious ... ambitious\u201d "
         "option makes both large, which contradicts the ending."),
     "shortcut": "The two clauses after the comma assign the size of each. Match them in order: designed to "
                 "reorganise everything is the ambition; two pilots is the execution.",
     "trap": "The first option's words are individually apt, and only the order is wrong. Read the order of "
             "the blanks against the order of the evidence."},

    {"topic": "Sentence Completion",
     "prompt": "Far from being ______, the criticism was ______: it named the specific clause that would "
               "fail and the reading of it that would fail first.",
     "options": ["precise ... vague", "harsh ... gentle", "vague ... precise", "general ... general"],
     "answer": 2,
     "explanation": (
         "'Far from being' sets up a contrast, so the two words must oppose each other, and the clause after "
         "the colon describes specificity. The criticism was not vague but precise, which is the "
         "\u201cvague ... precise\u201d option. The \u201cprecise ... vague\u201d option reverses "
         "that order. The \u201charsh ... gentle\u201d option contrasts severity rather than "
         "specificity, which the colon does not support. The \u201cgeneral ... general\u201d "
         "option repeats one adjective and has no contrast at all."),
     "shortcut": "'Far from being X, it was Y' requires X and Y to be opposed. Then check which "
                 "opposition the colon supports: it describes how specific the criticism was.",
     "trap": "The \u201charsh ... gentle\u201d option is opposed and reads naturally. The colon, "
             "however, describes how specific "
             "the criticism was, not how kind."},

    {"topic": "Sentence Completion",
     "prompt": "The evidence was ______ enough to establish that the substance was present and ______ "
               "enough to establish how it had got there, which is why the inquiry ordered a second round "
               "of testing.",
     "options": ["firm ... thin", "thin ... firm", "ample ... abundant", "clear ... stronger"],
     "answer": 0,
     "explanation": (
         "The second testing round is ordered because something was missing, so one blank must be strong "
         "and the other weak. Presence was established, so that blank is firm; provenance was not, so "
         "that blank is thin. The \u201cthin ... firm\u201d option "
         "reverses the assignment. The \u201cample ... abundant\u201d option gives two strong words "
         "and cannot explain the second round. The \u201cclear ... stronger\u201d option is not a "
         "contrast at all."),
     "shortcut": "Ask what the second round of testing is for. It fills the gap, so the blank that precedes "
                 "the gap must be weak and the other strong.",
     "trap": "The second option supplies an opposition and sounds balanced. It attributes the weakness to "
             "presence, which the passage says was established."},

    {"topic": "Sentence Completion",
     "prompt": "The minister's statement was calculated to be ______: it conceded the fact while denying "
               "the inference, so that both the critics and the department could read it as agreement.",
     "options": ["conciliatory", "definitive", "ambiguous", "unequivocal"],
     "answer": 2,
     "explanation": (
         "A statement that can be read as agreement by two opposed audiences is ambiguous, and 'calculated "
         "to be' says the ambiguity was deliberate. 'Unequivocal' and 'definitive' both mean unambiguous "
         "and are the opposite. 'Conciliatory' names an intention to soothe, which does not explain why "
         "both sides could claim it."),
     "shortcut": "'Both ... could read it as agreement' is the definition of the word wanted. Two readings, "
                 "one text.",
     "trap": "'Conciliatory' follows from the two audiences being satisfied, so it reads like the effect. "
             "The sentence is about the two readings, not the tone."},

    {"topic": "Sentence Completion",
     "prompt": "The archive is ______ precisely because it is ______: a collection that had been assembled "
               "with care would have excluded the very receipts that now make it possible to reconstruct "
               "the accounts.",
     "options": ["valuable ... indiscriminate", "worthless ... partial", "useful ... selective",
                 "famous ... catalogued"],
     "answer": 0,
     "explanation": (
         "The colon explains a paradox: what makes the archive useful is that it was not curated, so the receipts survived. The \u201cvaluable ... indiscriminate\u201d option gives value as the effect and lack of selection as the cause. The \u201cworthless ... partial\u201d option calls it worthless, which the colon contradicts. The \u201cuseful ... selective\u201d option makes selection the cause of usefulness, reversing the colon's claim. The \u201cfamous ... catalogued\u201d option substitutes fame and cataloguing for the contrast entirely."),
     "shortcut": "'Precisely because' signals a non-obvious cause. The colon then tells you the cause is "
                 "the absence of curation.",
     "trap": "The \u201cuseful ... selective\u201d option is the intuitive pairing -- a selective collection "
             "is a useful one -- and the colon denies exactly that."},

    {"topic": "Sentence Completion",
     "prompt": "The two accounts are ______, not ______: they disagree about why the bridge failed while "
               "agreeing on every fact about how it was built.",
     "options": ["complementary ... contradictory", "incompatible ... compatible", "identical ... similar", "detailed ... vague"],
     "answer": 0,
     "explanation": (
         "The colon describes agreement on facts and disagreement on explanation, which is what "
         "complementary rather than contradictory means: the accounts fit together on the facts and "
         "differ on the interpretation. The \u201cincompatible ... compatible\u201d option makes them "
         "unable to coexist, which the shared facts contradict. The \u201cidentical ... similar\u201d "
         "option makes them the same. The \u201cdetailed ... vague\u201d option contrasts level of "
         "detail, which the colon does not mention."),
     "shortcut": "The colon gives you two relations: agreement on facts, disagreement on cause. Only one "
                 "pair names a difference that is not a conflict.",
     "trap": "The second option also contains an opposition and reads as a strong claim about two "
             "incompatible views. The colon says the accounts agree where it matters for the facts."},
]


# --------------------------------------------------------------------------- #
# Para jumbles (5), typed as a five-digit order
#
# Every key below moves at least four of the five sentences, which is the
# threshold `exam_standard.pre_solved` enforces. The keys were checked before the
# file was written, not after a gate complained.
#
# The newlines are REAL newlines in the Python string. Mock 10's block had them
# written as a literal backslash-n, which printed all five sentences on one line
# and, worse, made the prompt not byte-identical to Mock 09's -- so a verbatim
# reprint passed both duplicate gates. The assertion at the foot of this file
# fails the build if that happens here.
# --------------------------------------------------------------------------- #

JUMBLES_K = [
    {"topic": "Para Jumbles",
     "prompt": "The sentences below belong to one paragraph. Type the order as a five-digit "
               "number.\n"
               "1. The repair was carried out at night, in three stages, and the road was never "
               "fully closed.\n"
               "2. A bridge carries more than traffic; it carries the expectation that a journey "
               "will be possible.\n"
               "3. That expectation is what makes an inspection report readable as good news, "
               "however qualified its language.\n"
               "4. When the report finally arrived it found twelve defects and recommended that "
               "the bridge be repainted.\n"
               "5. Nobody read the repainting as a warning, and the twelve defects were read as "
               "routine.",
     "answerText": "23451",
     "explanation": (
         "Sentence 2 states the general claim and 3 draws out what follows from it, so 2 precedes 3. "
         "Sentence 4 gives the report that tests the claim, and 5 records how it was read, so 4 precedes "
         "5. Sentence 1 supplies the detail about the repair and closes. The order is 2-3-4-5-1."),
     "shortcut": "Start from the abstraction in 2 and follow the chain of reference: the expectation in 3 "
                 "needs 2, the report in 4 needs the inspection implied by 3, and 5 reads the report.",
     "trap": "Sentence 1 mentions work on the road and reads like a scene-setter, so it looks like an "
             "opening. It is a detail about a repair that the paragraph has not yet introduced."},

    {"topic": "Para Jumbles",
     "prompt": "The sentences below belong to one paragraph. Type the order as a five-digit "
               "number.\n"
               "1. Within a decade the compilers had become the arbiters of which data was worth "
               "supplying.\n"
               "2. A ranking of universities is not a measurement of universities.\n"
               "3. The index was cheap to compile and impossible to check.\n"
               "4. What it measures is the willingness of institutions to supply the data its "
               "compilers asked for.\n"
               "5. That is a real quantity, and it is not the one the ranking is used for.",
     "answerText": "24135",
     "explanation": (
         "Sentence 2 makes the claim and 4 says what is measured instead, so 2 precedes 4. Sentence 5 "
         "comments on that substitute quantity and must follow it. Sentence 1 states the consequence, and "
         "3 gives the detail that explains why the consequence was possible. The order is 2-4-5-1-3."),
     "shortcut": "The argument runs claim, substitute measure, comment on the substitute, then the "
                 "consequence and the detail behind it.",
     "trap": "Sentence 3 mentions compiling and reads like the mechanism that should come first. The "
             "mechanism follows the consequence, not the claim."},

    {"topic": "Para Jumbles",
     "prompt": "The sentences below belong to one paragraph. Type the order as a five-digit "
               "number.\n"
               "1. A protocol selects some of the things a competent practitioner does and treats "
               "them as the things a competent practitioner does.\n"
               "2. The rest is not forbidden; it simply stops being visible in the record.\n"
               "3. That is how a checklist can raise consistency and lower skill at the same time.\n"
               "4. The practitioners trained on the protocol learn the selected part thoroughly.\n"
               "5. They have no reason to learn the part that the record no longer shows.",
     "answerText": "14523",
     "explanation": (
         "Sentence 1 defines what a protocol does and 4 gives its effect on the people trained on it, so 1 "
         "precedes 4. Sentence 5 explains what that effect leaves out, and 2 generalises it beyond the "
         "practitioners. Sentence 3 draws the conclusion and closes. The order is 1-4-5-2-3."),
     "shortcut": "The pronouns and definite articles chain it: 'the protocol' in 4 needs 1, 'they' in 5 "
                 "needs 4, and 'the rest' in 2 needs what 5 says was not learned.",
     "trap": "Sentence 3 names the paradox and feels like a summary that belongs at the end. It belongs "
             "there, but only once 2 has said what the practice loses."},

    {"topic": "Para Jumbles",
     "prompt": "The sentences below belong to one paragraph. Type the order as a five-digit "
               "number.\n"
               "1. An agenda is therefore a statement of what has already been settled and what "
               "has not.\n"
               "2. That is why the hard items sit where the room is fullest and the easy ones "
               "where it is thinning.\n"
               "3. Most of what a committee decides is decided before it meets.\n"
               "4. Reading an agenda backwards, from the last item to the first, tells you which "
               "of the two the chair expects to be difficult.\n"
               "5. The meeting is where a decision is recorded, not where it is made.",
     "answerText": "35124",
     "explanation": (
         "Sentence 3 makes the claim and 5 restates it as a distinction between recording and making, so 3 "
         "precedes 5. Sentence 1 draws the inference about agendas with 'therefore'. Sentence 2 explains "
         "the placement that follows from it, and 4 closes with the technique that makes the placement "
         "readable. The order is 3-5-1-2-4."),
     "shortcut": "'Therefore' in 1 needs the claim in 3 and 5 first. 'That is why' in 2 then explains the "
                 "placement, and 4 gives the technique that reads it.",
     "trap": "Sentence 1 sounds like a definition that should open the paragraph, because it is the "
             "sentence that names the topic. The 'therefore' makes it a conclusion, not a premise."},

    {"topic": "Para Jumbles",
     "prompt": "The sentences below belong to one paragraph. Type the order as a five-digit "
               "number.\n"
               "1. Nothing in the report was false and the conclusion did not follow.\n"
               "2. What had gone wrong was the arrangement: the sentences that supported the "
               "conclusion were the ones marked as exceptions.\n"
               "3. A report can be accurate in every particular and wrong in its argument.\n"
               "4. Accuracy is a property of sentences, and an argument is not a sentence.\n"
               "5. Each of its sentences had been checked against a source and each source had "
               "been read correctly.",
     "answerText": "31524",
     "explanation": (
         "Sentence 3 states the claim and 1 gives the instance, so 3 leads. Sentence 5 supplies the "
         "checking that makes the instance striking, and 2 identifies what actually failed. Sentence 4 "
         "generalises the distinction and closes. Read in order the labels are 3, 1, 5, 2, 4."),
     "shortcut": "The claim comes first, then the case, then the reason the case is possible: accuracy in "
                 "parts, error in arrangement.",
     "trap": "Sentence 1 sounds like an opening, because it states the puzzle in plain words. The puzzle "
             "needs the general claim in 3 to be a puzzle at all."},
]


# --------------------------------------------------------------------------- #
# Reading comprehension, passage 2 of 2
# --------------------------------------------------------------------------- #

for _q in RC_K1:
    _q["passage"] = PASSAGE_K1
for _q in RC_K2:
    _q["passage"] = PASSAGE_K2

RC_K = RC_K1 + RC_K2

# The build-time assertions that caught the two faults Mock 10 shipped. They run
# on import, so a defect in this file fails the build rather than a gate hours
# later -- and a gate can only catch what it measures, while these catch what
# the format requires.
for _j in JUMBLES_K:
    _key = _j["answerText"]
    assert sorted(_key) == list("12345"), (_key, "not a permutation of 1-5")
    _settled = sum(1 for _i, _c in enumerate(_key) if int(_c) - 1 == _i)
    assert _settled <= 1, (
        _key, f"{_settled} sentences already in place: the jumble is partly pre-solved")
    assert _j["prompt"].count("\n") == 5, (
        _j["prompt"][:40], "a jumble must print five numbered sentences on five lines")
    assert "\\n" not in _j["prompt"], (
        _j["prompt"][:40],
        "a literal backslash-n has survived into a prompt; use a real newline")

for _name in ("PASSAGE_K1", "PASSAGE_K2", "CONVERSATION_K"):
    _text = globals()[_name]
    assert "\\n" not in _text, (_name, "a literal backslash-n has survived into a passage")

assert len(RC_K) == 12, len(RC_K)
assert len(CONV_QUESTIONS_K) == 6, len(CONV_QUESTIONS_K)
assert len(PHRASAL_K) == 3 and len(IDIOMS_K) == 3
assert len(ERROR_K) == 5 and len(COMPLETION_K) == 4
assert len(MULTI_K) == 6 and len(JUMBLES_K) == 5
# 12 + 6 + 3 + 3 + 5 + 4 + 7 + 5 = 45
assert len(RC_K) + len(CONV_QUESTIONS_K) + len(PHRASAL_K) + len(IDIOMS_K) \
    + len(ERROR_K) + len(COMPLETION_K) + len(MULTI_K) + 1 + len(JUMBLES_K) == 45
