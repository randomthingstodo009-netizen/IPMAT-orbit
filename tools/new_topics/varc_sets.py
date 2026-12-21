"""VARC topic sets: reading comprehension, grammar, vocabulary and verbal logic.

Verbal items cannot be computed the way a QA key can, so the guard here is
different and stricter in one respect: every reading-comprehension answer is
tied to a sentence of its own passage by a quote that must actually appear in
that passage. `check_rc` enforces that at build time, so a paraphrase that
drifts away from the text fails the build rather than shipping as an
unanswerable question.

Standalone grammar, vocabulary and logic items carry the same four explanation
tiers as the rest of the app: key concept, step-by-step, shortcut and the
specific trap the wrong options are built on.
"""

from lib import mcq, slot_for

TOPIC = "Verbal Ability & Reading Comprehension"


def _mk(topic=TOPIC):
    state = {"n": 0}

    def q(qid, prompt, correct, distractors, concept, steps, shortcut, trap,
          passage=None, evidence=None):
        item = mcq(qid, topic, prompt, correct, list(distractors),
                   concept, steps, shortcut, trap, slot=slot_for(state["n"]))
        if passage:
            item["passage"] = passage
        if evidence:
            item["evidence"] = evidence
        state["n"] += 1
        return item

    return q


def check_rc(passage, items):
    """Every RC answer must be evidenced by a quote that is really in the passage.

    The quote is stored on the item in `evidence`; this refuses to build if the
    quote is absent, or if an item marked as passage-based has no evidence at
    all. That is the mechanical substitute for "the answer is defensible".
    """
    flat = " ".join(passage.split()).lower()
    for it in items:
        if it.get("passage") != passage:
            continue
        ev = it.get("evidence")
        if not ev:
            raise SystemExit(f"{it['id']}: reading-comprehension item without evidence")
        if " ".join(ev.split()).lower() not in flat:
            raise SystemExit(f"{it['id']}: evidence not found in the passage: {ev!r}")


# --------------------------------------------------------------------------- #
# Set 1 - Reading comprehension: argumentative prose
# --------------------------------------------------------------------------- #

RC1 = (
    "Economists have long treated the household as a black box: money goes in, "
    "consumption comes out, and whatever happens in between is left to "
    "sociologists. The assumption was never that the household was simple, only "
    "that its internal workings cancelled out in aggregate. Recent work has "
    "begun to unsettle that convenience.\n\n"
    "Consider what happens inside a household when one member loses a job. The "
    "standard model predicts a fall in consumption proportional to the lost "
    "income. In practice the fall is smaller and slower than the model predicts, "
    "and the household's internal accounting shifts: the unemployed member "
    "performs more unpaid work, and the earning members transfer more within the "
    "household. The household is not a pool that simply shrinks; it reallocates.\n\n"
    "This reallocation has a consequence the black-box model cannot express. "
    "Because unpaid work produces no market transaction, the adjustment leaves no "
    "trace in the national accounts. A downturn that makes households more "
    "productive at home can therefore look, in the statistics, exactly like a "
    "downturn that made them less productive overall. The measurement does not "
    "merely lag reality; it systematically understates the economy's capacity to "
    "absorb shocks.\n\n"
    "None of this makes the household model useless. Aggregates are built for "
    "comparison, and comparison requires that internal differences be suppressed. "
    "The point is narrower and harder to act on: a model that suppresses internal "
    "structure cannot, in principle, predict when that structure will do the "
    "absorbing."
)


def reading_comprehension_1():
    q = _mk("Reading Comprehension")
    out = []

    out.append(q("varc-rc-m1-q01",
        "The 'convenience' the author refers to is the convenience of:",
        "treating the household as a unit whose internal workings cancel out",
        ["ignoring sociologists when writing about money",
         "assuming households are simple organisations",
         "measuring consumption rather than income"],
        "Locate the word in the text and identify what it is a convenience *for*.",
        "'The assumption was never that the household was simple, only that its internal workings cancelled out in aggregate' - the convenience is that cancellation, which lets economists ignore internal structure.",
        "The sentence after a noun like 'convenience' usually defines it; read on before choosing.",
        "Assuming households are *simple* is explicitly denied in the same sentence, so it cannot be the convenience.",
        RC1,
        "only that its internal workings cancelled out in aggregate"))

    out.append(q("varc-rc-m1-q02",
        "According to the passage, after a job loss the household's consumption falls less than predicted because:",
        "the household reallocates work and income internally rather than simply shrinking",
        ["unemployed workers receive benefits the model ignores",
         "the model overstates the income that was lost",
         "households borrow to maintain their previous consumption"],
        "Find the paragraph that reports the empirical departure from the model, then the mechanism offered for it.",
        "The second paragraph says the fall is smaller and slower and then names the reason: more unpaid work by the unemployed member and more transfers from earners. The household 'reallocates'.",
        "When a passage reports a deviation and then explains it, the explanation is usually in the same paragraph.",
        "Benefits, borrowing and mis-stated income are all plausible real-world reasons, but none appears in the passage - the classic out-of-scope distractor.",
        RC1,
        "it reallocates"))

    out.append(q("varc-rc-m1-q03",
        "The author's attitude to the household model is best described as:",
        "critical of its limits while accepting its purpose",
        ["dismissive of its usefulness",
         "wholly endorsing of its assumptions",
         "neutral, offering no assessment"],
        "Separate what the author says about the model's *limits* from what they say about its *value*.",
        "The final paragraph opens 'None of this makes the household model useless' and calls aggregates necessary for comparison, then narrows the criticism to what the model cannot in principle predict.",
        "A 'to be sure' or 'none of this makes X useless' paragraph almost always signals qualified criticism.",
        "'Dismissive' contradicts the explicit defence; 'wholly endorsing' ignores the stated limitation.",
        RC1,
        "None of this makes the household model useless"))

    out.append(q("varc-rc-m1-q04",
        "'It systematically understates the economy's capacity to absorb shocks' means the statistics:",
        "make households look less able to cope than they are",
        ["overstate how much households produce at home",
         "record unpaid work twice in the national accounts",
         "are accurate but published later than they should be"],
        "Unpack 'understate' and 'capacity to absorb shocks' separately, then read them together.",
        "The passage has just said unpaid work leaves no trace in the accounts, so a home-production response is invisible. Invisible coping means the recorded economy looks less resilient than the real one.",
        "'Understate X' means the recorded value is lower than the true one.",
        "Overstating home production is the reverse error - the passage says that production is *not* recorded.",
        RC1,
        "it systematically understates the economy"))

    out.append(q("varc-rc-m1-q05",
        "Which of the following, if true, would most weaken the author's argument?",
        "National accounts already impute a value for unpaid household work",
        ["Households in richer countries reallocate less than those in poorer ones",
         "The standard model predicts aggregate consumption well in most years",
         "Sociologists have studied household accounting for decades"],
        "Identify the author's load-bearing claim, then find the option that removes its support.",
        "The argument needs unpaid work to be invisible to the accounts. If unpaid work were already imputed, that invisibility would vanish and the 'systematic understatement' claim would lose its basis.",
        "Weaken by attacking the mechanism, not the surrounding commentary.",
        "Predicting aggregates well is compatible with everything the author says - they concede aggregates are useful.",
        RC1,
        "the adjustment leaves no trace in the national accounts"))

    out.append(q("varc-rc-m1-q06",
        "The example of the unemployed member performing more unpaid work serves to:",
        "illustrate a mechanism that the aggregate model cannot register",
        ["prove that unemployment reduces national output",
         "show that households are generous to their members",
         "question whether unpaid work has any economic value"],
        "Ask what the example is evidence *for* in the argument's structure.",
        "It sits in the paragraph establishing reallocation, which the next paragraph uses to explain why unpaid work leaves no trace in the accounts. Its purpose is to make the invisibility concrete.",
        "Function questions: name the paragraph's job, then check the example serves it.",
        "Questioning the value of unpaid work is the opposite of the author's point, which is that it is valuable but unmeasured.",
        RC1,
        "the unemployed member performs more unpaid work"))

    check_rc(RC1, out)
    return out


# --------------------------------------------------------------------------- #
# Set 2 - Reading comprehension: analytical and scientific prose
# --------------------------------------------------------------------------- #

RC2 = (
    "The folk theory of scientific progress is that theories are replaced when "
    "better evidence arrives. Historians of science have spent half a century "
    "showing this to be false in almost every interesting case. What replaces a "
    "theory is usually another theory, and the choice between them is settled by "
    "a mixture of evidence, convention and the accidents of who was in the room.\n\n"
    "It does not follow that the process is arbitrary. The point is structural: "
    "evidence is always evidence *for* a framework, and a framework determines "
    "which observations count as anomalies and which as noise. A result that "
    "refutes theory A may be exactly what theory B predicts, and no observation "
    "arrives labelled with the framework it favours. So the transition from A to B "
    "cannot be driven by evidence alone, because the evidence itself changes "
    "meaning across the transition.\n\n"
    "Critics reply that this makes scientific change a matter of taste. That "
    "overreads the argument. To say that evidence underdetermines the choice is "
    "not to say that anything goes: most candidate theories fail on ordinary "
    "grounds of coherence, predictive reach and tractability, and they fail "
    "before taste is consulted. What remains is a narrower claim - at the moment "
    "of transition, the decisive considerations are often not the ones the "
    "textbook will later cite."
)


def reading_comprehension_2():
    q = _mk("Reading Comprehension")
    out = []

    out.append(q("varc-rc-m2-q01",
        "The 'folk theory' in the first paragraph holds that:",
        "theories are replaced when better evidence becomes available",
        ["scientific progress is driven by accidents of circumstance",
         "theories are never truly replaced, only renamed",
         "evidence is meaningful only inside a framework"],
        "Identify the view being attributed to the folk, distinct from the historians' view.",
        "The first sentence states the folk theory directly: 'theories are replaced when better evidence arrives'. Everything after is the historians' rejoinder.",
        "The first sentence of an argumentative passage usually names the view the author will complicate.",
        "Framework-dependent evidence is the historians' position, which the passage adopts - not the folk theory.",
        RC2,
        "theories are replaced when better evidence arrives"))

    out.append(q("varc-rc-m2-q02",
        "The author's central claim is that:",
        "evidence cannot by itself decide between frameworks because its meaning depends on the framework",
        ["scientific change is arbitrary and driven by taste",
         "better evidence never has any effect on theory choice",
         "textbook accounts of transitions are deliberately misleading"],
        "Distinguish the claim the author makes from the claim they explicitly reject.",
        "The second paragraph states the structural point: evidence is evidence for a framework, and 'the evidence itself changes meaning across the transition'. The author then rejects the arbitrariness reading.",
        "Where an author says 'it does not follow', the sentence before it is a claim they will not endorse.",
        "'Arbitrary and driven by taste' is the critics' caricature, which the passage explicitly calls an overreading.",
        RC2,
        "the evidence itself changes meaning across the transition"))

    out.append(q("varc-rc-m2-q03",
        "'Evidence underdetermines the choice' means that evidence:",
        "does not narrow the options to a single theory",
        ["is irrelevant to which theory is chosen",
         "is weaker than the theories it tests",
         "is deliberately withheld during transitions"],
        "Unpack the technical verb rather than substituting a familiar word.",
        "To underdetermine is to leave the choice not fully fixed. The passage immediately guards against reading this as 'anything goes', so it cannot mean irrelevance.",
        "Underdetermines sits between 'determines' and 'is irrelevant' - it means insufficient, not nil.",
        "'Is irrelevant' is precisely the overreading the author rejects in the third paragraph.",
        RC2,
        "To say that evidence underdetermines the choice"))

    out.append(q("varc-rc-m2-q04",
        "The critics' objection, as the author describes it, is that the historians' view:",
        "reduces scientific change to a matter of taste",
        ["ignores the role of anomalies in theory choice",
         "overstates the coherence of competing theories",
         "applies only to the physical sciences"],
        "Attribute the objection correctly: what do the critics say the *argument* implies?",
        "The third paragraph opens 'Critics reply that this makes scientific change a matter of taste' - the objection is that implication.",
        "Keep the critics' claim separate from the author's reply to it.",
        "Ignoring anomalies is the reverse: anomalies are central to the author's account of frameworks.",
        RC2,
        "makes scientific change a matter of taste"))

    out.append(q("varc-rc-m2-q05",
        "Which of the following best captures the author's final position?",
        "evidence narrows the field, but the decisive considerations at a transition are often not evidential",
        ["taste is the only real arbiter between theories",
         "textbooks should cite convention rather than evidence",
         "evidence determines theory choice except in rare cases"],
        "Read the last paragraph's concession and its remainder side by side.",
        "The author concedes theories fail on ordinary grounds 'before taste is consulted' and then narrows the claim: at the moment of transition the decisive considerations are often not the evidential ones the textbook will cite.",
        "Final paragraphs that distinguish 'narrower claim' from 'overreading' usually contain the thesis in that form.",
        "'Taste is the only arbiter' is the position the author is at pains to reject.",
        RC2,
        "the decisive considerations are often not the ones the textbook will later cite"))

    out.append(q("varc-rc-m2-q06",
        "The analogy of an observation arriving 'labelled with the framework it favours' is used to show that:",
        "no observation comes with its theoretical interpretation attached",
        ["frameworks are chosen before any observation is made",
         "anomalies are more informative than confirmations",
         "scientists disagree about what counts as data"],
        "Ask what the image rules out, not what it pictures.",
        "The sentence argues that evidence is always evidence for a framework and that no observation carries its own label - so the label must come from the framework, which is the author's reason evidence cannot arbitrate alone.",
        "A negated image ('no observation arrives labelled') is making an absence claim; state what is absent.",
        "The passage does not claim observations precede frameworks in time, only that their meaning is framework-dependent.",
        RC2,
        "no observation arrives labelled with the framework it favours"))

    check_rc(RC2, out)
    return out


# --------------------------------------------------------------------------- #
# Set 3 - Grammar and usage
# --------------------------------------------------------------------------- #

def grammar():
    q = _mk("Grammar & Usage")
    out = []

    out.append(q("varc-gram-m1-q01",
        "Choose the grammatically correct sentence.",
        "Neither the manager nor the analysts were aware of the discrepancy.",
        ["Neither the manager nor the analysts was aware of the discrepancy.",
         "Neither the manager or the analysts were aware of the discrepancy.",
         "Neither the manager nor the analysts is aware of the discrepancy."],
        "With 'neither ... nor', the verb agrees with the nearer subject.",
        "The nearer subject is 'analysts', which is plural, so the verb must be 'were'. 'Neither ... or' is not a valid pairing in standard English.",
        "Find the subject closest to the verb and make the verb agree with that one.",
        "'Was' is tempting because the first subject is singular, but proximity decides, not order of mention.",
        ))

    out.append(q("varc-gram-m1-q02",
        "Identify the error, if any, in: 'The committee have decided to postpone the meeting, which was scheduled for Monday.'",
        "No error - a collective noun may take a plural verb when its members act individually",
        ["'have decided' should be 'has decided' in all varieties of English",
         "'which was' should be 'that was'",
         "'postpone' should be 'postponing'"],
        "Collective nouns take a singular or plural verb depending on whether the group acts as one body or as individuals.",
        "British usage freely allows 'the committee have decided' where the members are understood to have deliberated individually. Nothing else in the sentence is faulty.",
        "If the group is doing something its members could each do, a plural verb is defensible.",
        "Treating 'has' as the only correct form ignores a well-established variety distinction rather than a rule. 'Has decided' is not wrong in American usage, but the other three options contain real errors, which is what makes this item answerable.",
        ))

    out.append(q("varc-gram-m1-q03",
        "Choose the sentence with no error.",
        "The data suggest that the trend has reversed.",
        ["The data suggests that the trend has reversed.",
         "The data suggest that the trend have reversed.",
         "The data is suggesting that the trend reversed itself."],
        "'Data' is the plural of 'datum' in formal usage, so it takes a plural verb; 'trend', not 'data', governs the second verb.",
        "'Data suggest' is the careful form. The second clause's subject is 'the trend', singular, so 'has reversed' is right. The other options either make 'data' singular or force a plural verb onto 'trend'.",
        "Check each clause for its own subject; a sentence can be half right.",
        "Mixing 'data suggests' with 'trend have' is the commonest version of this error - one clause correct, the other not.",
        ))

    out.append(q("varc-gram-m1-q04",
        "Which sentence uses the modifier correctly?",
        "Having finished the report, she submitted it before the deadline.",
        ["Having finished the report, the deadline was met by her.",
         "Having finished the report, the submission happened before the deadline.",
         "Having finished the report, it was submitted before the deadline."],
        "A participial phrase must describe the subject of the main clause.",
        "In the correct option 'she' is the one who finished the report and submitted it. In the others the deadline or the submission appears to have finished the report - a dangling modifier.",
        "Ask who performed the action in the opening phrase, then check that person is the main subject.",
        "The passive versions read smoothly, which is exactly why dangling modifiers survive proofreading.",
        ))

    out.append(q("varc-gram-m1-q05",
        "Choose the correct form: 'She is one of those managers who ______ their teams closely.'",
        "monitor",
        ["monitors", "monitoring", "has monitored"],
        "In 'one of those X who ...', the relative pronoun refers to X, not to 'one'.",
        "'Those managers' is plural, so the relative clause takes the plural verb 'monitor'. The 'one of' does not make it singular.",
        "Delete 'one of' and read the sentence again: 'managers who monitor their teams'.",
        "'Monitors' feels right because the sentence begins with 'she is one', but the relative clause attaches to 'managers'.",
        ))

    out.append(q("varc-gram-m1-q06",
        "Identify the sentence that is punctuated correctly.",
        "The report - which ran to forty pages - was circulated on Friday.",
        ["The report, which ran to forty pages - was circulated on Friday.",
         "The report which ran to forty pages, was circulated on Friday.",
         "The report; which ran to forty pages; was circulated on Friday."],
        "Parenthetical material is enclosed by a matched pair of marks; a single dash or comma on one side is unbalanced.",
        "The dashes must pair, as in the correct option. The others leave a comma or dash unpaired, or replace the pair with semicolons, which mark clause boundaries rather than parentheticals.",
        "Count the marks: parentheses come in twos, and so do the dashes that replace them.",
        "One comma plus one dash looks deliberate but is unbalanced - a standard editing defect.",
        ))

    out.append(q("varc-gram-m1-q07",
        "Choose the sentence that avoids a faulty comparison.",
        "The new policy is more effective than the old one.",
        ["The new policy is more effective than the old policy was effective.",
         "The new policy is more effective than last year.",
         "The new policy is more effective than any policy."],
        "Compare like with like: a policy with a policy, not with a year or with an unspecified set.",
        "'Than the old one' compares policy with policy. 'Than last year' compares a policy with a time period, and 'than any policy' compares it with a set that includes itself.",
        "Look at the word after 'than' and ask whether it is the same kind of thing as the word before it.",
        "'Than any policy' is subtly impossible: the new policy is itself a policy, so it cannot be more effective than itself.",
        ))

    out.append(q("varc-gram-m1-q08",
        "Identify the correct use of the subjunctive.",
        "The board recommended that he resign immediately.",
        ["The board recommended that he resigns immediately.",
         "The board recommended that he resigned immediately.",
         "The board recommended that he is resigning immediately."],
        "Verbs of demand, recommendation and request take 'that' plus the base form of the verb.",
        "After 'recommended that', standard formal English uses 'resign' - the base form with no tense marking, even though the subject is third person singular.",
        "Trigger words to watch: recommend, insist, demand, suggest, request, require.",
        "'Resigns' is what the ear expects from subject-verb agreement, but the subjunctive overrides it.",
        ))

    return out


# --------------------------------------------------------------------------- #
# Set 4 - Vocabulary and idioms
# --------------------------------------------------------------------------- #

def vocabulary():
    q = _mk("Vocabulary & Idioms")
    out = []

    out.append(q("varc-vocab-m1-q01",
        "The committee’s support was ____ rather than wholehearted: it backed the plan only to avoid delaying the grant, while leaving its reservations on record. Choose the best word.",
        "qualified",
        ["unqualified", "unequivocal", "unanimous"],
        "The contrast introduced by 'rather than' and the retained reservations signal limited support.",
        "'Qualified' means limited or conditional. The committee supports the plan for a practical reason but explicitly retains reservations; the other choices suggest complete or unanimous support.",
        "Read the whole sentence after the blank: the contrast tells you to reject words meaning total agreement.",
        "'Unanimous' can describe a vote, but it does not express the reservations that qualify the committee’s support.",
        ))

    out.append(q("varc-vocab-m1-q02",
        "'The committee's report was studiously vague.' The word 'studiously' suggests the vagueness was:",
        "deliberate",
        ["accidental", "academic", "thorough"],
        "'Studiously' means with deliberate care and effort, not 'in a scholarly way'.",
        "Modifying 'vague' with 'studiously' implies the vagueness was achieved on purpose - the opposite of carelessness.",
        "When an adverb of effort modifies a negative quality, it signals intent.",
        "'Academic' is the trap: the word looks like 'student', but the sense here is effort, not scholarship.",
        ))

    out.append(q("varc-vocab-m1-q03",
        "Complete the sentence: 'His argument was ______: every premise he offered presupposed the conclusion he wanted.'",
        "circular",
        ["tenuous", "verbose", "candid"],
        "The colon explains what follows; the description must match premises that assume the conclusion.",
        "An argument whose premises presuppose its conclusion is circular - it goes round in a loop rather than establishing anything.",
        "Read the colon clause first and let it select the word, rather than letting the word predict the clause.",
        "'Tenuous' means weak, which describes this argument but does not name its defect: a weak argument can still have independent premises, while a circular one cannot. 'Verbose' confuses length with circularity.",
        ))

    out.append(q("varc-vocab-m1-q04",
        "Every director noticed the safety defect, but none wanted to challenge the chair. When Mira finally raised it at the review, she agreed to ____.",
        "bell the cat",
        ["throw in the towel", "beat around the bush", "take umbrage"],
        "The context shows that Mira undertakes a risky action others are unwilling to take.",
        "'Bell the cat' means to undertake a risky action that others are unwilling to attempt. Mira accepts the risk of confronting the chair; the other idioms mean surrender, avoid direct speech, and take offence.",
        "Match the idiom to the action, not to a literal detail such as an actual bell or cat.",
        "'Take umbrage' means to take offence, not to raise an unpopular safety concern.",
        ))

    out.append(q("varc-vocab-m1-q05",
        "Choose the word that best fits: 'The evidence was ______, so the tribunal refused to rely on it.'",
        "inconclusive",
        ["irrefutable", "copious", "meticulous"],
        "The second clause gives the consequence; the blank must explain a refusal to rely.",
        "A tribunal refuses to rely on evidence that does not settle the question. 'Irrefutable' means the opposite, and 'copious' and 'meticulous' describe quantity and care, not sufficiency.",
        "Let the consequence clause pick the word.",
        "'Copious' is tempting because more evidence sounds better, but abundance and conclusiveness are different properties: a thousand inconclusive results still settle nothing.",
        ))

    out.append(q("varc-vocab-m1-q06",
        "A reviewer called the report “serviceable” but listed six major omissions and praised no specific finding. The reviewer’s response is best described as:",
        "damning with faint praise",
        ["unreserved praise", "a ringing endorsement", "an impartial summary"],
        "The mild word “serviceable” is outweighed by the catalogue of omissions.",
        "The muted compliment is being used to criticize: the reviewer offers faint praise while drawing attention to serious omissions.",
        "Weigh the apparent compliment against the rest of the review before choosing.",
        "Calling the review an endorsement ignores the omissions that dominate its evaluation.",
        ))

    out.append(q("varc-vocab-m1-q07",
        "Unlike his predecessor, who spent freely on projects with little evidence of benefit, the new treasurer was ____ and required a clear case for every expense.",
        "frugal",
        ["prodigal", "ostentatious", "volatile"],
        "The contrast with the predecessor’s free spending points to careful use of money.",
        "'Frugal' means careful about spending and fits the contrast. 'Prodigal' describes the predecessor, while the other choices do not concern economy.",
        "Use both clauses: the second describes the opposite of the predecessor’s behaviour.",
        "'Ostentatious' concerns showiness, not whether expenses are carefully controlled.",
        ))

    return out


# --------------------------------------------------------------------------- #
# Set 5 - Para-jumbles and sentence ordering
# --------------------------------------------------------------------------- #

def paragraph_order():
    q = _mk("Para-jumbles & Critical Reasoning")
    out = []

    def jumble(qid, sentences, correct, wrongs, concept, steps, shortcut, trap):
        """Build a jumble question where the passage is the sentences, lettered.

        The correct order is asserted to be a permutation of the lettered
        sentences, so a typo in an option cannot masquerade as an answer.
        """
        letters = "ABCD"
        shown = "\n".join(f"{letters[i]}. {s}" for i, s in enumerate(sentences))
        fixed = " → ".join(correct.split())
        assert sorted(correct.split()) == list(letters), f"{qid}: bad key {correct}"
        for w in wrongs:
            assert sorted(w.split()) == list(letters), f"{qid}: bad option {w}"
        return q(qid,
                 "Arrange the sentences into a coherent paragraph.\n" + shown,
                 fixed, wrongs, concept, steps, shortcut, trap)

    out.append(jumble(
        "varc-pj-m1-q01",
        ["It also leaves the question of who pays entirely unanswered.",
         "Proposals for a universal basic income attract support across the political spectrum.",
         "That breadth is usually a sign of an unexamined premise rather than genuine agreement.",
         "But the coalition dissolves the moment the funding is discussed."],
        "B C D A",
        ["B D C A", "C B D A", "B C A D"],
        "Find the sentence that introduces the topic, then the one that names what the others illustrate.",
        "B introduces the topic. C comments on the breadth of that support, and 'That breadth' refers back to it. D names the tension and A extends it with 'It also'. So the order is B, C, D, A.",
        "'That breadth' and 'It also' are reference words - any sentence containing them must follow the sentence they point at.",
        "Starting from D reads well because it is the interesting claim, but it leaves 'That breadth' in C with nothing to refer to."))

    out.append(jumble(
        "varc-pj-m1-q02",
        ["The result was a landscape of extraordinary diversity.",
         "For most of its history, the subcontinent's political geography was fragmented.",
         "Small kingdoms competed, and each developed its own administrative idiom.",
         "Centralised rule arrived late and, in most places, briefly."],
        "B C A D",
        ["B C D A", "C B A D", "B A C D"],
        "A paragraph that moves from general history to consequence should keep cause and effect adjacent.",
        "B states the fragmentation, C describes what that fragmentation consisted of, A reports its result, and D adds the counterweight about centralisation. 'The result' in A must follow C, not precede it.",
        "Sentences beginning 'The result' need their cause immediately before them.",
        "Putting A last looks natural because it sounds like a conclusion, but 'The result' refers to the competition in C, not to centralised rule."))

    out.append(jumble(
        "varc-pj-m1-q03",
        ["Yet the same tools that make this possible also make it precarious.",
         "Digital archives have transformed how historians work.",
         "A document that once required a journey is now available in seconds.",
         "Formats decay, links rot, and the institutions maintaining them lose funding."],
        "B C A D",
        ["B C D A", "C B A D", "B A C D"],
        "Locate the pivot word 'Yet' and put it at the transition from benefit to risk.",
        "B introduces digital archives, C gives the concrete benefit, A pivots with 'Yet', and D supplies the specific precariousness. So B, C, A, D.",
        "Contrast words like 'yet', 'however' and 'but' mark a hinge, so their sentence cannot come first.",
        "Placing D before A leaves the general claim after its own evidence, which reads backwards."))

    out.append(jumble(
        "varc-pj-m1-q04",
        ["Cities that grew around a single industry face this problem most acutely.",
         "Economic resilience depends less on the size of an economy than on its variety.",
         "A diverse city can lose a sector and still function.",
         "A specialised one can lose everything at once."],
        "B C D A",
        ["B D C A", "A B C D", "B A C D"],
        "Keep the opposed pair together; the general claim sets them up.",
        "B states the general principle. C and D form the contrast that makes it concrete, with 'A diverse' and 'A specialised' as matched subjects. A then applies the principle to a particular kind of city.",
        "Antithetical pairs ('a diverse city ... a specialised one') belong adjacent.",
        "Opening with A attaches the application to nothing, since the principle it applies has not yet been stated."))

    out.append(jumble(
        "varc-pj-m1-q05",
        ["This is not because reviewers are lazy.",
         "Peer review is often described as the gatekeeper of scientific quality.",
         "It is because the task they are asked to perform is genuinely hard at the margins.",
         "In practice it detects gross error far more reliably than subtle error."],
        "B D A C",
        ["B D C A", "B A D C", "D B A C"],
        "Find the pair 'This is not because ... It is because' and keep them in that order.",
        "B defines peer review, D states the practical limitation. A and C form a single construction: 'This is not because reviewers are lazy. It is because ...'. So B, D, A, C.",
        "'This is not because X. It is because Y' is a two-sentence unit; treat it as one block.",
        "Splitting the because-pair breaks the cross-reference: 'This' in A has nothing to point at if D precedes it in the wrong slot."))

    out.append(jumble(
        "varc-pj-m1-q06",
        ["Measured over a decade, however, the picture reverses.",
         "Short-term studies suggest that remote work reduces commuting stress.",
         "Long-run evidence shows that it can erode the informal networks people rely on.",
         "Both findings can be true at once."],
        "B A C D",
        ["B C A D", "A B C D", "B A D C"],
        "Separate the two time horizons, then find the sentence that reconciles them.",
        "B gives the short-term finding, A pivots to the long-run reversal with 'however', C states that finding, and D resolves the apparent conflict. So B, A, C, D.",
        "A reconciling sentence ('Both findings can be true') closes the paragraph; nothing should follow it.",
        "Putting D before C leaves 'it' in C pointing at the reconciliation rather than at remote work."))

    return out


# --------------------------------------------------------------------------- #
# Set 6 - Critical reasoning and assumption
# --------------------------------------------------------------------------- #

def critical_reasoning():
    q = _mk("Critical Reasoning")
    out = []

    out.append(q("varc-cr-m1-q01",
        "A library reports that borrowing rose 20% in the year it extended opening hours. It concludes that longer hours caused the increase.\n\nWhich of the following, if true, most weakens the conclusion?",
        "The same year, the library added 5,000 new titles to its catalogue",
        ["Attendance at the library's evening events also rose",
         "The library's budget increased modestly that year",
         "Several nearby libraries closed earlier in the evening"],
        "A causal claim from a single before-and-after comparison is weakened by a second change in the same period.",
        "If the catalogue grew at the same time, the rise in borrowing may owe to new titles rather than to longer hours. Naming that rival cause removes the inference's support.",
        "Look for what else changed in the same window; that is almost always the weakener.",
        "Nearby libraries closing would *strengthen* the conclusion by sending more borrowers to this one.",
        ))

    out.append(q("varc-cr-m1-q02",
        "A firm finds that employees who take part in its mentoring scheme are promoted twice as often as those who do not. It concludes that mentoring causes promotion.\n\nThe conclusion most depends on which assumption?",
        "Employees are not selected for the scheme on traits that already make promotion likely",
        ["The scheme is popular with senior staff",
         "Mentees report higher job satisfaction",
         "Promotion rates are similar across departments"],
        "For a comparison to license a causal claim, the two groups must not differ in the trait the outcome measures.",
        "If ambitious employees opt into mentoring, the correlation reflects selection rather than causation. The argument needs that selection to be absent.",
        "Ask what would have happened to the mentees without mentoring - self-selection is the usual answer.",
        "Satisfaction may be a consequence of mentoring rather than an assumption behind the claim.",
        ))

    out.append(q("varc-cr-m1-q03",
        "A city bans cars from its centre and finds that air quality improves by 15%. A critic notes that the measurement period coincided with an unusually windy month.\n\nThe critic's point is that:",
        "the improvement may have an alternative explanation",
        ["the ban cannot have caused any improvement",
         "air quality measurements are unreliable in general",
         "the ban should not have been introduced"],
        "Distinguish 'this cause is not proved' from 'this cause had no effect'.",
        "Wind disperses pollutants, so the observed improvement could owe partly or wholly to weather. That undermines the inference without asserting that the ban did nothing.",
        "A weakener offers a rival cause; it does not need to rule the original cause out entirely.",
        "'Cannot have caused any improvement' overstates the point - that would be a stronger claim than the evidence supports.",
        ))

    out.append(q("varc-cr-m1-q04",
        "A study finds that students who eat breakfast score higher on tests. It concludes that schools should provide breakfast to raise scores.\n\nThe strongest objection to the recommendation is that:",
        "students who eat breakfast may already differ in ways that affect test performance",
        ["breakfast is expensive to provide",
         "some students dislike breakfast foods",
         "test scores are an imperfect measure of learning"],
        "The recommendation inherits the study's causal assumption; attack that first.",
        "If breakfast-eaters come from more structured households, the association may reflect that structure rather than breakfast. Providing breakfast would then not reproduce the effect.",
        "Ask whether the treatment group resembles the comparison group before accepting a policy recommendation.",
        "Cost and preference bear on feasibility, not on whether the intervention would work.",
        ))

    out.append(q("varc-cr-m1-q05",
        "A newspaper argues: 'Our readership has grown 30% since we introduced the paywall. Clearly the paywall attracted readers.'\n\nWhich of the following is the most useful question to ask?",
        "Whether readership was already growing at a similar rate before the paywall",
        ["How much revenue the paywall generated",
         "Whether other newspapers also added paywalls",
         "How many readers cancelled their subscriptions"],
        "For a before-and-after claim, the pre-existing trend is the decisive comparison.",
        "If readership was rising 30% a year beforehand, the paywall added nothing. Without that baseline the claim has no support.",
        "Whenever someone claims 'X changed after Y', ask what X was doing before Y.",
        "Revenue matters to the business but says nothing about whether the paywall attracted readers.",
        ))

    out.append(q("varc-cr-m1-q06",
        "All the paintings in the gallery's east wing are pre-1900. This painting is not in the east wing.\n\nWhat follows?",
        "Nothing follows about whether the painting is pre-1900",
        ["The painting is not pre-1900",
         "The painting is post-1900",
         "The painting is pre-1900"],
        "Affirming the antecedent licenses a conclusion; denying it does not.",
        "'All east-wing paintings are pre-1900' tells you about paintings inside the wing. A painting outside it may be of any date - the conditional runs one way only.",
        "Draw the set diagram: east wing sits inside pre-1900, so anything outside the wing can still be inside the larger circle.",
        "'Not in the east wing' is easily read as 'not pre-1900', which inverts the conditional.",
        ))

    out.append(q("varc-cr-m1-q07",
        "A company claims its new shift pattern raised productivity, citing a 12% rise in output per worker. An analyst notes that the company also replaced a third of its workforce with more experienced hires at the same time.\n\nThe analyst's observation suggests that:",
        "the productivity rise may reflect workforce composition rather than the shift pattern",
        ["the shift pattern reduced productivity",
         "output per worker is a meaningless measure",
         "the company should reverse the hiring decision"],
        "A change in who is being measured can masquerade as a change in how they work.",
        "Replacing staff with experienced hires raises output per worker even if the shift pattern does nothing. The measured improvement is then compositional.",
        "Ask whether the population being measured changed as well as the treatment.",
        "The analyst's point qualifies the claim; it does not assert that the shift pattern was harmful.",
        ))

    out.append(q("varc-cr-m1-q08",
        "Some economists argue that because countries with independent central banks have lower inflation, independence causes low inflation.\n\nWhich consideration most weakens this argument?",
        "Countries tend to grant independence to their central banks after they have already achieved low inflation",
        ["Independent central banks are common in wealthy countries",
         "Inflation is measured differently across countries",
         "Some independent central banks have missed their targets"],
        "Check the direction of causation, not just the strength of the correlation.",
        "If independence is granted as a reward for or consequence of low inflation, the causal arrow points the other way and the correlation supports no such conclusion.",
        "Ask which came first; reverse causation is the standard weakener for a policy correlation.",
        "Missing targets shows independence is imperfect, but does not address whether independence causes low inflation.",
        ))

    return out
