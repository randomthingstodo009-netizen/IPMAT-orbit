"""Exam Mock 09 — the verbal half. Written set G, the seventh written set.

Why a new set rather than a deal
--------------------------------
Six papers already carry six written sets (A to F), and `mock_clone_gate.py`
measures what happens when a paper is dealt from the shared stock instead: most
of its standalone verbal MCQs turn out to be another paper's item with new
names. A seventh paper that reprints a passage a candidate has already read is
not a rehearsal, so this file writes 45 new items.

The block split is the 2026 paper's, enforced by `varc_engine.build_varc`:

    reading comprehension  12   two passages of six
    sentence completion     7   single-blank and two-blank fillers together
    phrasal verbs           3
    idioms                  3
    conversation analysis   6   six questions on one shared transcript
    error correction        5
    paragraph completion    4
    para jumbles            5   typed as a five-digit string

Where this set is harder than sets A to F
-----------------------------------------
Not in vocabulary. The four levers the real papers use, applied deliberately:

  * **The answer is stated conditionally.** Several RC keys depend on a
    concession clause rather than on the topic sentence, which is where the real
    paper's hardest reading questions live.
  * **Two passages argue against a position the reader is likely to hold**, so a
    candidate who reads for agreement picks the plausible wrong option.
  * **The distractors name true statements from the passage** that do not answer
    the question asked. This is the single commonest way the real paper separates
    candidates, and it is invisible to a length-based cue by construction.
  * **The error-correction items have two defensible repairs** and the key is the
    one the whole sentence requires.

Every distractor set is a grammatical match for its key, so the option-length
cue measured by `tools/mock_varc_audit.js` cannot select an answer. That is a
constraint on the writing, not a post-hoc repair.
"""
from __future__ import annotations

# --------------------------------------------------------------------------- #
# Passage 1 — standardisation, and the cost of a shared measure
# --------------------------------------------------------------------------- #

PASSAGE_G1 = (
    "The case for standardising a professional practice is usually put in the "
    "language of safety, and usually it is a real case. Checklists, protocols "
    "and audits exist because variation between practitioners is sometimes "
    "ignorance and sometimes carelessness, and because a written standard is the "
    "cheapest way to shrink both. The argument is strongest where the work is "
    "repetitive and the failure is visible.\n\n"
    "What the argument cannot do is tell you what to standardise. A protocol is a "
    "choice about which of the many things a competent practitioner does should "
    "become mandatory, and that choice is made by whoever writes the standard. "
    "The writing is not a neutral act of description. When a hospital measures "
    "handover by counting the items on a form, it has decided that handover is a "
    "transfer of items, and the nurse who spends four minutes establishing that "
    "the patient's daughter is the one who will be collecting her, rather than "
    "reciting a fourth item, is now doing something the form cannot see.\n\n"
    "This is not an argument against forms. It is an argument about what happens "
    "to them. A measure that is used to judge people will be optimised against, "
    "and the optimisation is not always dishonest: practitioners learn to do "
    "quickly what is counted and to do whatever the counted thing pushes out of "
    "the way more slowly, or not at all. The form does not have to be wrong to "
    "produce this. It only has to be incomplete and consequential at the same "
    "time, which is the ordinary condition of every form ever written.\n\n"
    "The usual remedy proposed is to measure more, and that has a cost the safety "
    "argument never mentions. Measurement competes for the same attention as the "
    "work. A ward that documents eight indicators has eight things to hold in "
    "mind at the bedside, and the ninth thing -- the one nobody thought to write "
    "down -- does not become less important because it went unmeasured. It only "
    "becomes less visible to the people who are grading the ward. The plausible "
    "conclusion is not that we should measure less. It is that whoever writes a "
    "standard should be required to say, in the standard, what it is choosing to "
    "ignore."
)

RC_G1 = [
    {"topic": "Reading Comprehension",
     "prompt": "In the first passage, the author's main purpose is to",
     "options": ["attack the use of checklists and protocols in professional work.",
                 "argue that a standard conceals a judgement about what matters.",
                 "show that measurement makes practitioners careless.",
                 "defend the view that variation between practitioners is harmless."],
     "answer": 1,
     "explanation": ("The passage concedes the safety case twice -- 'usually it is a real "
                     "case', 'This is not an argument against forms' -- so it is not an "
                     "attack on checklists, which rules out the first option. The argument "
                     "it does make is that writing a protocol is 'a choice about which of "
                     "the many things a competent practitioner does should become "
                     "mandatory' and 'not a neutral act of description', which is the "
                     "second. The third is a distortion: practitioners optimise, which the "
                     "author says 'is not always dishonest'. The fourth contradicts the "
                     "opening sentence."),
     "shortcut": "Two explicit concessions ('not an argument against forms') tell you which "
                 "options are the author's own position being ruled out.",
     "trap": "The passage spends its longest paragraph on the harm forms do, which makes an "
             "attack feel like the thesis."},

    {"topic": "Reading Comprehension",
     "prompt": "The nurse in the second paragraph is mentioned in order to",
     "options": ["show that some parts of good practice are invisible to the measure.",
                 "argue that nurses should be exempt from documentation.",
                 "prove that forms make practitioners less careful than they were.",
                 "illustrate the danger of leaving handover unmeasured."],
     "answer": 0,
     "explanation": ("The nurse is doing something the form 'cannot see' -- establishing who "
                     "will collect the patient -- and the sentence is offered as the "
                     "concrete instance of the general claim that a protocol decides what "
                     "counts. Nothing in the passage asks for an exemption, and the "
                     "author's point is about what the form misses, not about what happens "
                     "when handover goes unmeasured."),
     "shortcut": "Ask what the example is evidence for in the sentence that introduces it, "
                 "not what it would be nice to conclude from it.",
     "trap": "The nurse is described approvingly, which makes an option about what SHOULD "
             "be done feel like the author's point."},

    {"topic": "Reading Comprehension",
     "prompt": "The claim that optimisation 'is not always dishonest' does which of the "
               "following in the argument?",
     "options": ["It concedes that some practitioners falsify records, then sets that aside.",
                 "It limits the author's charge, so the point survives without bad faith.",
                 "It withdraws the criticism of measurement made in the previous paragraph.",
                 "It distinguishes between two kinds of professional, the honest and the rest."],
     "answer": 1,
     "explanation": ("The author's claim is that people adapt to what is measured. That claim "
                     "is stronger if it does not depend on anyone behaving badly, and the "
                     "qualification is there to make it survive without that dependence. It "
                     "does not concede falsification and then abandon the point; it narrows "
                     "the accusation so the argument does not need it."),
     "shortcut": "A qualification that makes an accusation narrower usually makes it harder "
                 "to answer, not weaker. Ask what the author gains by conceding it.",
     "trap": "Reading 'not always' as 'sometimes', and concluding the author has admitted "
             "falsification somewhere in the passage."},

    {"topic": "Reading Comprehension",
     "prompt": "The phrase 'the ordinary condition of every form ever written' implies that",
     "options": ["forms are usually designed by people who do not understand the work.",
                 "incompleteness alone is not what makes a measure distort practice.",
                 "no standard can ever be written well enough to be worth using.",
                 "older forms were less complete than the ones used now."],
     "answer": 1,
     "explanation": ("The preceding sentence gives the two conditions that produce the "
                     "problem: the form must be 'incomplete and consequential at the same "
                     "time'. Calling incompleteness ordinary says it is not the "
                     "distinguishing feature, so the consequence is what does the work. The "
                     "author explicitly refuses the third option elsewhere ('not an argument "
                     "against forms'), and nothing is said about designers or about the past."),
     "shortcut": "The sentence just before an emphatic summing-up phrase usually lists the "
                 "conditions being summed up. Compare the list with each option.",
     "trap": "The phrase sounds dismissive of forms, which makes the option that rejects all "
             "standards feel like its natural reading."},

    {"topic": "Reading Comprehension",
     "prompt": "The author's attitude to the proposal to 'measure more' is best described as",
     "options": ["dismissive, because the proposal has no evidence behind it.",
                 "sympathetic to its motive, but doubtful about its arithmetic.",
                 "hostile, because measurement is inherently a form of surveillance.",
                 "neutral, since the passage presents arguments on both sides."],
     "answer": 1,
     "explanation": ("The author grants that measurement competes for attention and computes "
                     "the cost in indicators -- 'a ward that documents eight indicators has "
                     "eight things to hold in mind' -- while allowing the motive ('the usual "
                     "remedy proposed'). The passage never says measurement is inherently "
                     "surveillance, and it is not neutral: it argues for a specific "
                     "requirement on whoever writes a standard."),
     "shortcut": "When an author describes a proposal as 'usual' and then costs it out, the "
                 "attitude is qualified, not dismissive.",
     "trap": "The word 'never mentions' in the passage's own voice invites an answer of "
             "straight dismissal."},

    {"topic": "Reading Comprehension",
     "prompt": "Which of the following propositions would the author of the first passage most likely accept?",
     "options": ["A protocol that states what it excludes is less likely to distort practice.",
                 "A protocol that measures more indicators produces better care.",
                 "A protocol is acceptable only where the work is repetitive.",
                 "A protocol should be written by practitioners rather than by managers."],
     "answer": 0,
     "explanation": ("The passage's closing recommendation is exactly that 'whoever writes a "
                     "standard should be required to say, in the standard, what it is "
                     "choosing to ignore'. The second option is the proposal the author has "
                     "just costed out. The third overstates a concession about where the "
                     "safety case is strongest. The fourth is a plausible-sounding remedy "
                     "the passage never proposes: it names the writer's obligation, not the "
                     "writer's profession."),
     "shortcut": "The last sentence of an argument passage usually states the conclusion. "
                 "Match it, not the sentence that merely sounds sensible.",
     "trap": "The option about practitioners reads as decentralising and therefore progressive, "
             "which is a different argument from the one the passage makes."},
]

# --------------------------------------------------------------------------- #
# Passage 2 — prediction, and the audit that made a forecast worse
# --------------------------------------------------------------------------- #

PASSAGE_G2 = (
    "Every forecasting failure produces the same demand: the forecast should have "
    "been audited. The demand is reasonable and, in an important sense, it is "
    "self-defeating. Auditing a forecast changes the forecast, and it does not "
    "always change it for the better.\n\n"
    "Consider what an audit rewards. A forecaster whose range is wide is rarely "
    "embarrassed; a forecaster whose point estimate is wrong is embarrassed "
    "publicly, on a specific date, in a document other people have read. The "
    "incentive is therefore to publish a single number that is defensible rather "
    "than an honest range, because a wide range protects the forecaster's "
    "reputation and a narrow one advances their career. The audit, installed to "
    "punish error, ends up rewarding the appearance of precision. This is well "
    "documented and it is not a story about dishonest people. It is a story about "
    "what the audit measures, which is the estimate, and what it cannot measure, "
    "which is whether the estimate was the forecaster's best judgement at the "
    "time.\n\n"
    "There is a second effect and it is less discussed. An audit needs a "
    "vocabulary, and the vocabulary arrives before the phenomenon does. Once an "
    "organisation has a category for 'supply disruption', the events that fit the "
    "category are noticed, recorded and reviewed, and the events that do not fit "
    "are recorded as something else or not at all. Ten years later the record "
    "shows a rise in supply disruptions and a fall in everything else, and the "
    "rise is partly a rise in the word. Forecasters trained on that record will "
    "predict the phenomenon the organisation can see.\n\n"
    "None of this is a case for leaving forecasts unaudited. An unaudited "
    "forecast is a number nobody has any reason to improve. The point is that an "
    "audit is not a neutral instrument laid over a practice: it is itself a "
    "practice, with its own incentives and its own categories, and it will "
    "produce the behaviour it rewards. The design question is therefore not "
    "whether to audit but what the audit makes visible -- and, in particular, "
    "whether it rewards the range or only the point."
)

RC_G2 = [
    {"topic": "Reading Comprehension",
     "prompt": "In the second passage, the author's central claim is that",
     "options": ["forecasts should not be audited, because audits cause distortion.",
                 "an audit shapes the practice it measures, for good and for ill.",
                 "forecasters are dishonest when their reputations are at stake.",
                 "wide ranges are always more useful than single point estimates."],
     "answer": 1,
     "explanation": ("The closing paragraph states it directly: an audit 'is itself a "
                     "practice, with its own incentives and its own categories, and it will "
                     "produce the behaviour it rewards'. The passage explicitly refuses the "
                     "first option -- 'None of this is a case for leaving forecasts "
                     "unaudited' -- and explicitly denies the third, 'not a story about "
                     "dishonest people'. The fourth is never claimed: the range is discussed "
                     "as what the audit fails to reward, not as a rule about usefulness."),
     "shortcut": "The last paragraph of an argument usually contains the thesis in its "
                 "strongest form. The concession sentence before it rules out the "
                 "all-or-nothing options.",
     "trap": "Two full paragraphs of criticism make the option that rejects audits outright "
             "feel like the author's conclusion."},

    {"topic": "Reading Comprehension",
     "prompt": "The 'second effect' differs from the first in that it",
     "options": ["operates on the record rather than on the forecaster's incentives.",
                 "affects only organisations large enough to keep records.",
                 "is easier to document than the incentive to appear precise.",
                 "can be corrected by widening the vocabulary of the audit."],
     "answer": 0,
     "explanation": ("The first effect is about what the audit rewards in a person -- a "
                     "defensible number rather than an honest range. The second is about "
                     "what the audit does to the organisation's record through its "
                     "categories: events that fit are counted, others are 'recorded as "
                     "something else or not at all'. The passage says the second is 'less "
                     "discussed', which rules out calling it easier to document, and it "
                     "identifies the vocabulary as the cause, not the cure."),
     "shortcut": "The paragraph opens by naming the subject: the audit's vocabulary. Follow "
                 "that noun, not the general theme of the passage.",
     "trap": "Both effects are called distortions, which makes an option about size or "
             "resources feel like the distinction being drawn."},

    {"topic": "Reading Comprehension",
     "prompt": "'The rise is partly a rise in the word' means that",
     "options": ["the vocabulary of disruption was invented to disguise a real increase.",
                 "part of the recorded increase reflects what came to be recorded.",
                 "organisations exaggerate disruption in order to justify their budgets.",
                 "the same events were recorded more carefully in later years."],
     "answer": 1,
     "explanation": ("The sentence follows the account of categories: events fitting the "
                     "category are noticed and recorded, others are 'recorded as something "
                     "else or not at all'. The rise in the record is therefore partly a "
                     "change in recording rather than in the world. Nothing is said about "
                     "disguise or budgets, and 'recorded more carefully' is not the same as "
                     "'recorded under a new heading'."),
     "shortcut": "Read the sentence as the summary of the mechanism just described: a "
                 "category arrives, then the counts change.",
     "trap": "'Partly' invites a conspiracy reading, but the passage has just said the "
             "process is not about dishonest people."},

    {"topic": "Reading Comprehension",
     "prompt": "The author would most likely agree that an audit which rewards only the "
               "point estimate",
     "options": ["is better than no audit at all, but rewards the wrong thing.",
                 "should be abandoned in favour of unaudited judgement.",
                 "is the only workable option when ranges are hard to define.",
                 "corrects itself once forecasters understand the incentives."],
     "answer": 0,
     "explanation": ("The passage says an unaudited forecast 'is a number nobody has any "
                     "reason to improve', which ranks auditing above none, and then says the "
                     "design question is 'whether it rewards the range or only the point', "
                     "which makes rewarding only the point the defect. The second option is "
                     "the position the passage refuses. The third and fourth are never "
                     "suggested."),
     "shortcut": "Find the sentence that ranks the alternatives explicitly. The concession "
                 "about unaudited forecasts settles the comparison.",
     "trap": "The audit is criticised for two paragraphs, so the option that keeps the audit "
             "while naming a fault is easy to skip over."},

    {"topic": "Reading Comprehension",
     "prompt": "Which statement about the forecaster is supported by the passage?",
     "options": ["Forecasters publish narrow estimates because narrowness is rewarded.",
                 "Forecasters prefer wide ranges because wide ranges are more accurate.",
                 "Forecasters are unaware of the incentives the audit creates.",
                 "Forecasters are trained to avoid the organisation's categories."],
     "answer": 0,
     "explanation": ("The passage says a wide range protects reputation while a narrow one "
                     "'advances their career', and the incentive is 'to publish a single "
                     "number that is defensible rather than an honest range'. It does not "
                     "say forecasters believe narrow ranges are accurate, does not claim "
                     "ignorance -- indeed it calls the effect 'well documented' -- and says "
                     "forecasters are trained ON the organisation's record, not away from "
                     "its categories."),
     "shortcut": "Match the direction of the incentive as stated: narrow protects the career, "
                 "wide protects the reputation.",
     "trap": "The sentence about wide ranges protecting reputation pulls attention to the "
             "wide range, and the answer is about the narrow one."},

    {"topic": "Reading Comprehension",
     "prompt": "The passage's tone towards forecasters is",
     "options": ["explanatory rather than accusatory.", "openly contemptuous.",
                 "defensive of the profession.", "detached to the point of irony."],
     "answer": 0,
     "explanation": ("The author twice refuses the accusation: 'it is not a story about "
                     "dishonest people', and the effect is 'well documented'. The interest "
                     "is in the mechanism -- what the audit measures and cannot measure -- "
                     "which is explanation rather than blame. Nothing is said in defence of "
                     "forecasters as a group, and the tone carries no irony."),
     "shortcut": "Two explicit disclaimers of bad faith set the tone. Find them before "
                 "choosing between the sharper labels.",
     "trap": "'Embarrassed publicly' and 'advances their career' sound like criticism, but the "
             "passage is describing an incentive, not a character."},
]

# --------------------------------------------------------------------------- #
# Conversation analysis — one transcript, six questions
# --------------------------------------------------------------------------- #

CONVERSATION_G = (
    "INTERVIEWER: Your book argues that the archive is not a record of the past. "
    "That sounds like the sort of claim a historian makes to annoy other "
    "historians.\n\n"
    "HISTORIAN: It is less dramatic than it sounds. Nobody believes an archive is "
    "complete. What I am objecting to is a subtler habit: treating the absence of "
    "a document as evidence about the world rather than evidence about the "
    "archive. When a clerk decides that a petition from a tenant is not worth "
    "copying into the register, the silence that follows is a decision, and we "
    "read it as a fact about tenants.\n\n"
    "INTERVIEWER: But historians have always known that records favour the "
    "powerful. Is this not just a warning to be careful?\n\n"
    "HISTORIAN: Being careful is what happens after the fact. The problem is "
    "upstream, in the finding aid. If the register is indexed by the names of "
    "property owners, then a researcher who works systematically will find "
    "property owners, and their methodology will look rigorous precisely because "
    "it is thorough within a boundary nobody wrote down. The thoroughness is not "
    "the fault. The fault is that thoroughness feels like completeness.\n\n"
    "INTERVIEWER: So the remedy is to index differently.\n\n"
    "HISTORIAN: The remedy is to index honestly, which means the index has to say "
    "what it excluded. That is administratively unpopular, because an index that "
    "admits its boundaries looks unfinished, and an unfinished index does not get "
    "funded. So we fund the confident one.\n\n"
    "INTERVIEWER: You are describing a problem with no solution.\n\n"
    "HISTORIAN: I am describing a problem with an unattractive solution. Those are "
    "different, and the difference matters for what a researcher does on Monday "
    "morning."
)

CONV_QUESTIONS_G = [
    {"topic": "Conversation Analysis",
     "prompt": "When the Historian says the objection is 'less dramatic than it "
               "sounds', she means that",
     "options": ["the claim is a modest one about how absences are read.",
                 "her book is not as controversial as the Interviewer believes.",
                 "historians already agree that archives are incomplete.",
                 "the interview has misrepresented her argument."],
     "answer": 0,
     "explanation": ("She immediately restates the claim at a lower temperature: not that "
                     "archives are incomplete, which nobody disputes, but that an absence is "
                     "evidence about the archive rather than about the world. The third "
                     "option is a true statement she makes -- 'Nobody believes an archive is "
                     "complete' -- but it is her ground for the modest claim, not what "
                     "'less dramatic' refers to."),
     "shortcut": "The sentence after the phrase does the work: she names the habit she is "
                 "objecting to.",
     "trap": "'Nobody believes an archive is complete' is a true statement from the "
             "transcript that does not answer what the phrase is doing."},

    {"topic": "Conversation Analysis",
     "prompt": "The example of the clerk and the tenant's petition is used to show that",
     "options": ["a silence in the record can be a decision rather than a fact.",
                 "clerks were hostile to tenants' claims in this period.",
                 "petitions were rarely copied into registers accurately.",
                 "tenants rarely made formal petitions at all."],
     "answer": 0,
     "explanation": ("The sentence ends 'the silence that follows is a decision, and we read "
                     "it as a fact about tenants'. The clerk's motive is not the subject, and "
                     "nothing is said about accuracy of copying or about how often tenants "
                     "petitioned."),
     "shortcut": "Read the clause after the example. It states what the example is evidence "
                 "for.",
     "trap": "The clerk's decision sounds like a judgement about clerks, which turns an "
             "epistemological point into a social one."},

    {"topic": "Conversation Analysis",
     "prompt": "The Historian's response to 'Is this not just a warning to be careful?' is "
               "that",
     "options": ["carefulness comes too late to correct the structure of the finding aid.",
                 "carefulness is sufficient if it is applied systematically.",
                 "the Interviewer has misunderstood what a finding aid is.",
                 "historians are not in fact careful enough in practice."],
     "answer": 0,
     "explanation": ("'Being careful is what happens after the fact' and 'the problem is "
                     "upstream, in the finding aid' say that caution operates after the "
                     "researcher has already been directed. She does not claim historians are "
                     "careless, and she does not say the Interviewer misunderstands the "
                     "finding aid."),
     "shortcut": "The first clause after a question is usually the direct answer. 'After the "
                 "fact' is that answer here.",
     "trap": "Praising thoroughness ('their methodology will look rigorous') makes the option "
             "about carelessness feel like her complaint."},

    {"topic": "Conversation Analysis",
     "prompt": "The claim that 'thoroughness feels like completeness' is doing which work in "
               "the argument?",
     "options": ["It explains why a bounded search is mistaken for an exhaustive one.",
                 "It shows that thorough researchers reach correct conclusions.",
                 "It argues that completeness is impossible to achieve in practice.",
                 "It criticises researchers who work unsystematically."],
     "answer": 0,
     "explanation": ("The preceding sentence says the researcher works 'thoroughly within a "
                     "boundary nobody wrote down'. The phrase explains how a search confined "
                     "to an unwritten boundary comes to be experienced as exhaustive. It is "
                     "not a claim that thoroughness produces correct results, and the "
                     "Historian says explicitly that 'the thoroughness is not the fault'."),
     "shortcut": "Locate the phrase inside the sentence that introduces the unwritten "
                 "boundary. The phrase is about a boundary, not about effort.",
     "trap": "The word 'thoroughness' invites an answer either praising or blaming "
             "researchers, and the Historian does neither."},

    {"topic": "Conversation Analysis",
     "prompt": "The Historian's account of why honest indexing is unpopular rests on",
     "options": ["a claim about how funders read the appearance of incompleteness.",
                 "evidence that tenants objected to being indexed by landlords.",
                 "the view that indexes are usually funded by property owners.",
                 "an assumption that researchers prefer confident indexes."],
     "answer": 0,
     "explanation": ("The chain is administrative: an index that admits boundaries 'looks "
                     "unfinished', and 'an unfinished index does not get funded', so 'we fund "
                     "the confident one'. The claim is about how funders respond to "
                     "appearance. Nothing is said about researchers' preferences, which is "
                     "the fourth option's error, and the second and third are not in the "
                     "transcript at all."),
     "shortcut": "Follow the causal chain to its last step. The funding decision is where the "
                 "argument lands.",
     "trap": "Researchers are discussed earlier in the transcript, so an option about their "
             "preferences feels continuous with the argument."},

    {"topic": "Conversation Analysis",
     "prompt": "The Historian's closing remark about 'Monday morning' is intended to",
     "options": ["insist that an impractical-sounding problem still guides practice.",
                 "concede that her analysis has no practical consequence.",
                 "propose a specific reform to archival practice.",
                 "end the interview on a lighter note than the argument deserved."],
     "answer": 0,
     "explanation": ("She has just distinguished a problem with no solution from one with an "
                     "unattractive solution, and the closing line says the difference "
                     "'matters for what a researcher does on Monday morning', which claims "
                     "practical bearing. It is the opposite of a concession of irrelevance, "
                     "and no specific reform has been proposed beyond honest indexing, which "
                     "is the interview's earlier subject."),
     "shortcut": "The last line of a defence usually refuses the criticism just made. The "
                 "Interviewer said 'no solution'.",
     "trap": "Conceding difficulty earlier makes a concessive closing feel consistent, when "
             "the line is actually a refusal to concede."},
]

# --------------------------------------------------------------------------- #
# Phrasal verbs — 3
# --------------------------------------------------------------------------- #

PHRASAL_G = [
    {"topic": "Phrasal Verbs",
     "prompt": "The committee was asked to ______ the proposal until the costings were "
               "independently checked.",
     "options": ["hold over", "hold out", "hold down", "hold off"],
     "answer": 0,
     "explanation": ("To hold something over is to postpone it to a later occasion, which is "
                     "what awaiting checked costings requires. To hold out is to resist or to "
                     "last; to hold down is to keep a job or to suppress; to hold off is to "
                     "delay an action oneself, not to defer a proposal before a body."),
     "shortcut": "The object is the proposal, and the reason is a future event. Find the "
                 "particle that means 'to a later time' with an object.",
     "trap": "Hold off also means delay, but it is intransitive: one holds off, one does not "
             "hold a proposal off in this construction."},

    {"topic": "Phrasal Verbs",
     "prompt": "The inspector's report ______ several safety failures that the plant had "
               "known about for years.",
     "options": ["brought out", "brought up", "brought about", "brought round"],
     "answer": 0,
     "explanation": ("To bring out is to make evident or to reveal, which is what a report "
                     "does to failures already known internally. To bring up is to raise a "
                     "subject in conversation or to rear a child; to bring about is to cause; "
                     "to bring round is to persuade or to restore to consciousness."),
     "shortcut": "The failures already existed and were hidden. The verb must mean 'reveal', "
                 "not 'cause'.",
     "trap": "Bring about is close in sound and is the commonest confusion, but it means to "
             "cause something, and the failures were not caused by the report."},

    {"topic": "Phrasal Verbs",
     "prompt": "Rather than settle the matter, the second study only ______ the disagreement "
               "among the researchers.",
     "options": ["drew out", "drew up", "drew on", "drew down"],
     "answer": 0,
     "explanation": ("To draw out is to prolong or cause to continue, and here it extends a "
                     "disagreement that the study might have settled. To draw up is to "
                     "compose a document or to arrive; to draw on is to use as a resource; to "
                     "draw down is to use up a reserve."),
     "shortcut": "The contrast is with 'settle'. The verb must mean 'prolong'.",
     "trap": "Draw up is the most familiar of the four in academic prose, and it means "
             "compose or come to a halt, neither of which fits a disagreement."},
]

# --------------------------------------------------------------------------- #
# Idioms — 3
# --------------------------------------------------------------------------- #

IDIOMS_G = [
    {"topic": "Idioms",
     "prompt": "The finance ministry's assurance that spending was under control was, in the "
               "committee's view, ______: the same figures had been revised twice that year.",
     "options": ["a leap in the dark", "cold comfort", "a shot across the bows",
                 "a finger in the pie"],
     "answer": 1,
     "explanation": ("Cold comfort is an assurance that gives little or no consolation, which "
                     "fits an assurance undercut by two revisions. A leap in the dark is an "
                     "action taken without knowing the outcome; a shot across the bows is a "
                     "warning to an opponent; a finger in the pie is an unwelcome "
                     "involvement."),
     "shortcut": "The colon supplies the reason, and the reason is that the figures kept "
                 "changing. Match the idiom to 'unconvincing consolation'.",
     "trap": "A shot across the bows is also a negative judgement and is used in political "
             "reporting, but it describes a warning issued, not a reassurance received."},

    {"topic": "Idioms",
     "prompt": "For the first year the scheme ran ______, and the second year's figures could "
               "not be compared with the first.",
     "options": ["against the grain", "by fits and starts", "in fits and starts",
                 "at a stretch"],
     "answer": 1,
     "explanation": ("By fits and starts means intermittently and unevenly, which explains why "
                     "the two years cannot be compared. Against the grain is against one's "
                     "inclination; at a stretch means continuously, the opposite of the "
                     "sentence's meaning."),
     "shortcut": "The consequence is that the years are not comparable, which requires an "
                 "idiom about unevenness, not about reluctance.",
     "trap": "In fits and starts is the same idiom written with the wrong preposition and is "
             "offered to catch a candidate who recognises the phrase but not its form."},

    {"topic": "Idioms",
     "prompt": "The chair allowed the discussion to run on, ______, until the room had "
               "emptied of everyone except the two speakers.",
     "options": ["at a stretch", "to no purpose", "in the long run", "on the cards"],
     "answer": 1,
     "explanation": ("To no purpose means with no useful result, and the clause after it "
                     "supplies the result: the discussion outlasted its audience. At a "
                     "stretch means continuously; in the long run means eventually; on the "
                     "cards means likely."),
     "shortcut": "The trailing clause states the outcome, and the outcome is futility. The "
                 "idiom must match that, not the duration.",
     "trap": "At a stretch is about duration and the sentence is about a long discussion, "
             "which is exactly the wrong match."},
]

# --------------------------------------------------------------------------- #
# Error correction — 5
# --------------------------------------------------------------------------- #

ERROR_G = [
    {"topic": "Error Correction",
     "prompt": "Neither the registrar nor the two deans was willing to sign the minutes, "
               "although both of them had approved the agenda.",
     "options": ["Neither the registrar nor the two deans were willing to sign the minutes",
                 "Neither the registrar nor the two deans was willing to sign the minute",
                 "Neither the registrar or the two deans was willing to sign the minutes",
                 "Neither the registrar nor the two deans were willing signing the minutes"],
     "answer": 0,
     "explanation": ("With 'neither ... nor', the verb agrees with the nearer subject, which is "
                     "'the two deans' and is plural, so 'were' is required. The second option "
                     "leaves the agreement error in place and introduces one in 'minute'. The "
                     "third breaks the 'neither ... nor' pair. The fourth keeps 'willing "
                     "signing', which is not an English construction."),
     "shortcut": "Find the nearer subject to the verb. With neither ... nor, that is the one "
                 "that governs.",
     "trap": "The sentence's original 'was' sounds formal and careful, which many candidates "
             "read as correct."},

    {"topic": "Error Correction",
     "prompt": "Having been asked to review the manuscript twice, the editor's decision to "
               "return it was, the author felt, unjustified.",
     "options": ["the editor's decision to return it was, the author felt, unjustified",
                 "the author felt that the editor's decision to return it was unjustified",
                 "the editor decided to return it, the author felt, unjustifiably",
                 "it was the editor's decision to return it that the author felt unjustified"],
     "answer": 1,
     "explanation": ("The opening participle has no subject of its own: the sentence says the "
                     "editor's decision had been asked to review the manuscript. The second "
                     "option makes the author, who was asked, the subject of the main clause. "
                     "The third leaves the participle dangling and changes the meaning to "
                     "unjustifiable conduct. The fourth leaves the participle dangling and "
                     "produces an incomplete comparison."),
     "shortcut": "A fronted participle must be performed by the subject of the main clause. "
                 "Ask who was asked to review.",
     "trap": "The original sentence is grammatical in appearance and long, which makes the "
             "dangling participle easy to miss."},

    {"topic": "Error Correction",
     "prompt": "The committee recommended that the report is circulated before the next "
               "meeting and that the members are given a week to respond.",
     "options": ["that the report be circulated before the next meeting and that the members "
                 "be given a week",
                 "that the report is circulated before the next meeting and the members be "
                 "given a week",
                 "that the report was circulated before the next meeting and the members "
                 "are given a week",
                 "that the report should be circulated before the next meeting and the "
                 "members are given a week"],
     "answer": 0,
     "explanation": ("After 'recommended that', English takes the subjunctive: 'be circulated' "
                     "and 'be given'. The second option drops 'that' before the second clause "
                     "and mixes moods. The third shifts to past tense for a future action. "
                     "The fourth mixes 'should be' with 'are given' in the same construction."),
     "shortcut": "Verbs of recommendation, demand and proposal take the base form in the "
                 "that-clause. Look for the pair of clauses and make both match.",
     "trap": "'Should be circulated' is acceptable British usage, so the fourth option looks "
             "right until you reach its second clause."},

    {"topic": "Error Correction",
     "prompt": "The number of applications received this year are more than twice the number "
               "that was received in the year before the fee was introduced.",
     "options": ["The number of applications received this year is more than twice the number",
                 "The number of applications received this year are more than double the "
                 "number",
                 "A number of applications received this year are more than twice the number",
                 "The number of applications received this year is more than twice as many "
                 "as the number"],
     "answer": 0,
     "explanation": ("'The number' is singular and takes a singular verb, so 'is'. The second "
                     "option repeats the agreement error. The third changes the subject to 'a "
                     "number', which is plural but means several rather than a quantity, "
                     "altering the sense. The fourth mixes the 'twice the number' and 'twice "
                     "as many as' constructions."),
     "shortcut": "'The number' is one figure, so it is singular. 'A number of' means several "
                 "and is plural; the article decides the verb.",
     "trap": "The intervening phrase 'of applications received this year' makes a plural verb "
             "feel natural."},

    {"topic": "Error Correction",
     "prompt": "Although the two studies were conducted independently, each of them reached "
               "conclusions that were more pessimistic than the other.",
     "options": ["conclusions that were more pessimistic than the other's",
                 "conclusions that were more pessimistic than each other",
                 "conclusions more pessimistic than one another were",
                 "conclusions that were more pessimistic than the other had concluded"],
     "answer": 0,
     "explanation": ("Two things are compared, so the comparison needs a possessive to stand "
                     "for the other study's conclusions: 'than the other's'. The second option "
                     "compares a set of conclusions with each other, which is not a comparison "
                     "between the studies. The third is ungrammatical in its closing words. "
                     "The fourth adds a verb that has no object."),
     "shortcut": "When a comparison is elliptical, check that the missing noun can be "
                 "recovered. Here it is 'conclusions', so the pronoun must be possessive.",
     "trap": "'Than the other' sounds complete, and the missing possessive is one character."},
]

# --------------------------------------------------------------------------- #
# Paragraph completion — 4
# --------------------------------------------------------------------------- #

COMPLETION_G = [
    {"topic": "Paragraph Completion",
     "prompt": "The firm had published a quality metric for eleven years, and for eleven years "
               "it improved. In the twelfth year the metric was redefined to exclude rework, "
               "and it improved faster than the manufacturing had. The improvement was real "
               "as a number and empty as a claim: ______",
     "options": ["the measure had been allowed to drift away from the thing it measured.",
                 "the firm's manufacturing had genuinely become more reliable.",
                 "the metric had never been published to begin with.",
                 "rework had always been excluded from the published figure."],
     "answer": 0,
     "explanation": ("The evidence is a number improving faster than the work, which happens "
                     "when the measure and the thing measured come apart. The second option "
                     "contradicts the paragraph's point that the improvement was empty. The "
                     "third contradicts the first clause. The fourth contradicts the twelfth "
                     "year's redefinition."),
     "shortcut": "The blank must explain why the improvement was empty. Match it to the "
                 "redefinition, not to manufacturing.",
     "trap": "The first sentence's long record of improvement pulls towards an answer that "
             "credits the manufacturing."},

    {"topic": "Paragraph Completion",
     "prompt": "Every archive is a series of decisions about what to keep, and every decision "
               "about what to keep is also a decision about what to lose. This is not a "
               "scandal. It is simply what it means to keep anything at all. The scandal "
               "begins when ______",
     "options": ["the decisions are forgotten and the archive is read as a complete record.",
                 "archives keep too much material to be catalogued properly.",
                 "historians prefer written records to oral testimony.",
                 "the decisions are documented and the archive is read as partial."],
     "answer": 0,
     "explanation": ("The paragraph distinguishes the ordinary condition from the scandal, and "
                     "the ordinary condition is that loss is inherent and known. The scandal "
                     "must therefore be the loss becoming invisible: the archive read as "
                     "complete. The fourth option describes the opposite case, which the "
                     "paragraph treats as the remedy rather than the problem."),
     "shortcut": "The paragraph sets up a contrast between 'not a scandal' and 'the scandal'. "
                 "The blank must invert the first half.",
     "trap": "The fourth option describes good practice, so it reads as a sensible ending to "
             "a paragraph about archives."},

    {"topic": "Paragraph Completion",
     "prompt": "The lecture was advertised as an introduction, and it was one, in the sense "
               "that it introduced every question in the field and answered none of them. "
               "Two hours later the audience had a map and no territory. ______",
     "options": ["An introduction can be complete without being useful.",
                 "The field is too large to be introduced in two hours.",
                 "The audience had expected a longer lecture.",
                 "The lecturer had answered more questions than advertised."],
     "answer": 0,
     "explanation": ("The paragraph's evidence is a map without territory: coverage without "
                     "substance. The conclusion must be about that gap rather than about the "
                     "field's size or the audience's expectations, and the fourth option "
                     "contradicts the sentence before it."),
     "shortcut": "The metaphor does the work: a map is complete and useless for crossing "
                 "ground. Match the abstraction to the metaphor.",
     "trap": "The size of the field is a plausible reason and it is not what the metaphor "
             "claims."},

    {"topic": "Paragraph Completion",
     "prompt": "The new procedure was faster, cheaper and less accurate, and it was adopted "
               "anyway. The committee that adopted it was not careless; it had been asked to "
               "report on speed and cost. ______",
     "options": ["It had been asked the question its procedure was built to answer.",
                 "It had failed to consider accuracy at all.",
                 "It had been instructed to improve accuracy as well.",
                 "It had no authority over the procedure it adopted."],
     "answer": 0,
     "explanation": ("The paragraph's point is that the committee measured what it was asked "
                     "to measure, so the procedure answered the question put to it. Saying it "
                     "'failed to consider' accuracy reintroduces the charge of carelessness "
                     "the previous sentence denies, and the third and fourth options are "
                     "contradicted by the sentence before the blank."),
     "shortcut": "The previous sentence says the committee was not careless and names what it "
                 "was asked for. The blank must complete that, not reverse it.",
     "trap": "'Less accurate' in the first sentence pulls towards blaming the committee for "
             "ignoring accuracy."},
]

# --------------------------------------------------------------------------- #
# Sentence completion — 7 (one blank and two blank together)
# --------------------------------------------------------------------------- #

MULTI_G = [
    {"topic": "Sentence Completion",
     "prompt": "The report was ______ in its conclusions and ______ in its evidence: it "
               "asserted a great deal and demonstrated almost nothing.",
     "options": ["emphatic ... thin", "cautious ... abundant", "vague ... copious",
                 "tentative ... sparse"],
     "answer": 0,
     "explanation": ("The colon supplies the test: much assertion, little demonstration. That "
                     "requires a strong first word and a weak second. The second option "
                     "reverses it; the third pairs vagueness with abundance, which removes "
                     "the contrast; the fourth makes both halves weak, so there is no "
                     "assertion to speak of."),
     "shortcut": "The colon after the second blank restates the pair. 'Asserted a great deal' "
                 "fixes the first word and 'demonstrated almost nothing' the second.",
     "trap": "The fourth option sounds suitably critical and loses the contrast the sentence "
             "is built on."},

    {"topic": "Sentence Completion",
     "prompt": "Far from being ______, the new evidence was so ______ that the original "
               "hypothesis had to be abandoned altogether.",
     "options": ["decisive ... equivocal", "equivocal ... decisive", "ambiguous ... vague",
                 "conclusive ... unequivocal"],
     "answer": 0,
     "explanation": ("'Far from being X' sets X against what follows. The hypothesis had to "
                     "be abandoned, which requires decisive evidence, so the evidence cannot "
                     "have been decisive in the first blank; the second blank must then say "
                     "the evidence settled the matter. Only the first option keeps that "
                     "contrast: not decisive, but unambiguous enough to force abandonment."),
     "shortcut": "'Far from being' inverts. Whatever the first blank is, the sentence is "
                 "about its absence.",
     "trap": "The second option is the pair reversed, and it reads smoothly if the inversion "
             "is missed."},

    {"topic": "Sentence Completion",
     "prompt": "The council's ______ response to the flooding was criticised not for its "
               "speed but for its ______: help arrived within hours and then stopped.",
     "options": ["prompt ... brevity", "sluggish ... haste", "prompt ... generosity",
                 "delayed ... duration"],
     "answer": 0,
     "explanation": ("'Not for its speed' concedes that the response was fast, and 'help "
                     "arrived within hours and then stopped' explains the complaint, which is "
                     "that it did not last. The second option contradicts the concession; the "
                     "third contradicts the second clause; the fourth contradicts both."),
     "shortcut": "'Not for X but for Y' tells you the first blank must be the good quality "
                 "being conceded. Speed was conceded, so the first word must mean fast.",
     "trap": "The response is being criticised, which makes a negative first word feel "
             "consistent with the sentence."},

    {"topic": "Sentence Completion",
     "prompt": "Although the two explanations are ______, they are not ______: one accounts "
               "for the pattern and the other accounts for the timing.",
     "options": ["compatible ... interchangeable", "identical ... compatible",
                 "contradictory ... coherent", "similar ... distinct"],
     "answer": 0,
     "explanation": ("The clause after the colon says each explanation answers a different "
                     "question, so they can both be right without being substitutes for one "
                     "another. The second option reverses the relation; the third says they "
                     "cannot both be held, which the second clause denies; the fourth ends on "
                     "'distinct' while the clause is about a shared role."),
     "shortcut": "Two explanations covering different questions are compatible but not "
                 "swappable. 'Not Y' after 'although X' names the lesser relation.",
     "trap": "The second option reads as a tidy contrast and inverts which of the two terms "
             "the sentence denies."},

    {"topic": "Sentence Completion",
     "prompt": "The committee's findings were ______ rather than ______: they described the "
               "pattern in the data without saying what had caused it.",
     "options": ["descriptive ... explanatory", "explanatory ... descriptive",
                 "speculative ... cautious", "detailed ... thorough"],
     "answer": 0,
     "explanation": ("The clause after the colon defines the pair: a pattern described, no "
                     "cause named. That is descriptive without being explanatory. The second "
                     "option reverses it; the third and fourth do not correspond to the "
                     "contrast at all."),
     "shortcut": "The colon defines both blanks. 'Described without saying what caused' is "
                 "the definition of descriptive rather than explanatory.",
     "trap": "The reversed pair reads naturally to anyone who expects 'rather than' to rank "
             "the second term lower."},

    {"topic": "Sentence Completion",
     "prompt": "The scheme was ______ in design and ______ in execution, which is why it has "
               "been studied and never copied.",
     "options": ["elegant ... clumsy", "clumsy ... elegant", "simple ... plain",
                 "complex ... intricate"],
     "answer": 0,
     "explanation": ("Being studied and never copied requires a good design and a poor "
                     "record of delivery. The second option reverses the pair; the third "
                     "gives two neutral words with no contrast; the fourth gives two words "
                     "of the same kind."),
     "shortcut": "'Studied and never copied' is the verdict, and it needs one good half and "
                 "one bad. Match the order to design first.",
     "trap": "The reversed pair is grammatical and removes the reason the scheme was studied."},

    {"topic": "Sentence Completion",
     "prompt": "The lecture was ______ enough to hold the room and ______ enough to be worth "
               "holding: it raised the question it could not answer.",
     "options": ["provocative ... unresolved", "tedious ... settled", "provocative ... "
                 "conclusive", "settled ... provocative"],
     "answer": 0,
     "explanation": ("'Raised the question it could not answer' supplies both halves: it "
                     "provoked interest and it stayed open. The second option contradicts "
                     "holding a room; the third contradicts the unanswered question; the "
                     "fourth reverses the order."),
     "shortcut": "The final clause defines both blanks at once. Interest plus openness is the "
                 "pair, in that order.",
     "trap": "'Conclusive' sounds like praise and is the opposite of the last clause."},
]

# --------------------------------------------------------------------------- #
# Para jumbles — 5, typed as a five-digit order
# --------------------------------------------------------------------------- #

JUMBLES_G = [
    {"topic": "Para Jumbles",
     "prompt": "The sentences below belong to one paragraph. Type the order as a five-digit "
               "number.\n"
               "1. Objectivity, in this setting, means that the number reads the same for "
               "everyone who sees it.\n"
               "2. Organisations adopt a number because a number settles an argument.\n"
               "3. What it does not mean is that the number measured the right thing.\n"
               "4. The measure is then defended on the ground that it is objective.\n"
               "5. That is a real virtue, and it is a narrower one than it sounds.",
     "answerText": "24513",
     "explanation": ("Sentence 2 gives the reason a number is adopted and 4 gives the further "
                     "defence offered for it, so 2 leads into 4. Sentence 5 comments on that "
                     "virtue and 1 defines the term 5 depends on, so 5 leads into 1. Sentence "
                     "3 completes the definition with what objectivity does not mean and "
                     "closes. The order is 2-4-5-1-3."),
     "shortcut": "Reason, defence, comment on the defence, the definition the comment needs, "
                 "the limit of that definition.",
     "trap": "Opening with the definition, because definitions read like openings; this one "
             "defines a term the paragraph has not yet used."},

    {"topic": "Para Jumbles",
     "prompt": "The sentences below belong to one paragraph. Type the order as a five-digit "
               "number.\n"
               "1. The result is a town that is cheap to govern and expensive to live in.\n"
               "2. The cheapness is collected every year; the expense is paid by whoever "
               "lives there.\n"
               "3. Every decision about a street fixes some future cost.\n"
               "4. A drainage channel dug in one decade sets the flood risk for the next "
               "three.\n"
               "5. So the incentives at the planning stage point towards exactly the wrong "
               "things.",
     "answerText": "34125",
     "explanation": ("Sentence 3 states the general claim and 4 is its concrete instance, so 3 "
                     "leads into 4. Sentence 1 names the outcome and 2 explains it by "
                     "contrasting who bears each cost, so 1 leads into 2. Sentence 5 draws "
                     "the inference and closes. The order is 3-4-1-2-5."),
     "shortcut": "General claim, instance, outcome, explanation of the outcome, inference.",
     "trap": "Opening with the outcome, which is self-contained; it cannot come before the "
             "claim it is an outcome of."},

    {"topic": "Para Jumbles",
     "prompt": "The sentences below belong to one paragraph. Type the order as a five-digit "
               "number.\n"
               "1. A forecast that is never checked is a guess with a date on it.\n"
               "2. This is not an argument for leaving forecasts unchecked.\n"
               "3. Checking it, however, changes what gets forecast.\n"
               "4. It is an argument for checking the process rather than the number.\n"
               "5. The forecaster learns which errors are visible and avoids those.",
     "answerText": "13524",
     "explanation": ("Sentence 1 makes the case for checking and 3 concedes the complication, so "
                     "1 leads into 3. Sentence 5 explains the mechanism of that complication "
                     "and therefore follows 3. Sentence 2 marks the turn away from the "
                     "concession and 4 completes it, so 2 leads into 4 and the pair closes. "
                     "The order is 1-3-5-2-4."),
     "shortcut": "Claim, concession, mechanism of the concession, pivot, conclusion. The pivot "
                 "announces a conclusion that has to follow it.",
     "trap": "Putting the pivot immediately after the concession, because both begin with a "
             "turn; the mechanism sentence belongs between them."},

    {"topic": "Para Jumbles",
     "prompt": "The sentences below belong to one paragraph. Type the order as a five-digit "
               "number.\n"
               "1. An archive is described by its finding aid rather than by its holdings.\n"
               "2. What is listed becomes researchable, and what is not listed becomes a "
               "footnote in someone else's book.\n"
               "3. The index is the argument.\n"
               "4. They are carried in a document nobody thinks of as political.\n"
               "5. That is why the politics of an archive are usually invisible.",
     "answerText": "13254",
     "explanation": ("Sentence 1 states the claim and 3 compresses it, so 1 leads into 3. "
                     "Sentence 2 gives the consequence of the index being the argument and "
                     "follows 3. Sentence 5 draws the inference about invisibility and 4 names "
                     "where the politics are carried instead, so 5 leads into 4 and the "
                     "paragraph closes on the explanation. The order is 1-3-2-5-4."),
     "shortcut": "Claim, compressed claim, consequence, inference, where the thing actually "
                 "sits.",
     "trap": "Closing on the inference, because it reads like a summary; the explanation of it "
             "is what the paragraph ends on."},

    {"topic": "Para Jumbles",
     "prompt": "The sentences below belong to one paragraph. Type the order as a five-digit "
               "number.\n"
               "1. A protocol selects some of the things a competent practitioner does and "
               "makes them mandatory.\n"
               "2. So the interesting question is not whether to standardise but who writes "
               "the standard.\n"
               "3. That selection is a judgement, and it is made before any patient is "
               "seen.\n"
               "4. Standardisation is usually defended on grounds of safety.\n"
               "5. The defence is sound, and it is silent about what gets standardised.",
     "answerText": "45132",
     "explanation": ("Sentence 4 introduces the defence and 5 concedes and qualifies it, so 4 "
                     "leads into 5. Sentence 1 states what a protocol is, which 5's silence "
                     "anticipates, and 3 comments on the selection 1 describes, so 1 leads "
                     "into 3. Sentence 2 draws the inference and closes. The order is "
                     "4-5-1-3-2."),
     "shortcut": "The defence, its limit, the mechanism, the judgement inside the mechanism, "
                 "the consequence. The concluding inference is announced by 'So'.",
     "trap": "Closing on the judgement about selection, because it is a strong sentence; it "
             "comments on the mechanism and cannot follow the conclusion."},
]

# --------------------------------------------------------------------------- #
# Filler (the seventh sentence completion) and the two reading passages
# --------------------------------------------------------------------------- #

FILLER_G = {
    "topic": "Sentence Completion",
    "prompt": "The evidence was ______ enough to convict and ______ enough to leave the "
              "jury uneasy, which is why the verdict was unanimous and the sentence was not.",
    "options": ["firm ... thin", "thin ... firm", "strong ... firm", "weak ... faint"],
    "answer": 0,
    "explanation": ("A unanimous verdict needs firm evidence and an uneasy jury needs a thin "
                    "case, so the pair must be strong then weak. The second option reverses "
                    "it; the third gives two strong words; the fourth gives two weak words "
                    "and could not convict anyone."),
    "shortcut": "Two outcomes, two blanks: the verdict fixes the first word and the unease "
                "fixes the second.",
    "trap": "The reversed pair is grammatical and produces a sentence that contradicts "
            "itself only on a second reading.",
}

# Every reading question carries its passage. Set F shipped without this loop and
# its twelve reading questions printed as bare questions with nothing above them,
# which no gate caught until a rebuild was read by hand -- `indore_meta_gate` only
# asks whether a CASELET carries a shared passage, and the reading block has no
# caselet. Doing it here, at the foot of the file, is what sets E and F now do, so
# the three cannot drift apart again.
for _q in RC_G1:
    _q["passage"] = PASSAGE_G1
for _q in RC_G2:
    _q["passage"] = PASSAGE_G2

RC_G = RC_G1 + RC_G2
