"""Paper 02 — Verbal Ability & Reading Comprehension.

Two passages, then vocabulary, correction, paragraph completion, multi-blank,
conversation analysis on a shared caselet, and five typed jumbles at the end.
"""

P1 = (
    "Most arguments for open access to research assume that the obstacle to understanding is the paywall. "
    "Remove the wall, the reasoning goes, and understanding follows. The experience of the last two decades "
    "suggests something less tidy. Access has widened enormously and comprehension has not widened with it, "
    "because a published result is written for readers who already share the author's training, conventions "
    "and silent assumptions. A paper is not a container of facts that anyone can open; it is a message "
    "addressed to a particular community, and its meaning depends on the reader belonging to that "
    "community.\n\n"
    "This is not an argument against open access. It is an argument about what open access delivers. "
    "Publication without translation enlarges the set of people who can technically see a result while "
    "leaving the set of people who can use it almost unchanged. The gap is filled, where it is filled at "
    "all, by intermediaries: journalists, teachers, clinicians, and increasingly software. The difficulty "
    "is that each intermediary compresses, and compression is a judgement about what matters. A summary is "
    "never neutral; it is a selection.\n\n"
    "Critics of science communication sometimes read this as a complaint about simplification, as though the "
    "remedy were to make every reader a specialist. That misreads the point. The point is that the demand "
    "for public access to knowledge carries a second, less visible demand: for public access to "
    "interpretation. A society that can read every paper and understand none of them has not achieved "
    "anything that deserves the name openness. It has achieved a particular kind of transparency, the kind "
    "that shows everything and explains nothing.\n\n"
    "The practical consequence is uncomfortable for institutions that measure openness by counting "
    "downloads. Downloads measure the removal of a barrier, not the creation of an ability. A library that "
    "buys access to ten thousand journals has enlarged the barrier it removed and done very little to the "
    "thing that determines whether the journals will be read usefully. The uncomfortable question is "
    "therefore not whether access should be free but what is being funded alongside it."
)

P2 = (
    "The history of the printing press is usually told as a history of ideas, and the press appears in it as "
    "an amplifier. Before it, argument travelled slowly and in few copies; after it, argument travelled "
    "quickly and in many. That account is true and it hides the more interesting mechanism, which is "
    "mechanical. The press did not merely multiply texts; it made copies identical, and identity is a "
    "different property from multiplicity.\n\n"
    "In a manuscript culture, two copies of the same work were always two different objects. A scribe "
    "omitted a line, a later hand corrected what it took to be an error, a marginal note migrated into the "
    "body of the text. Disagreement about what an author had said could therefore be settled, at least in "
    "principle, by comparing manuscripts, and it could also be created by the same comparison. When the "
    "press made a thousand copies from one setting of type, it removed a whole class of dispute. Readers in "
    "different cities now held the same words, and an argument about the author's meaning could no longer "
    "be deflected into an argument about which version the other party happened to possess.\n\n"
    "What the press therefore changed was not the volume of argument but the cost of a particular kind of "
    "excuse. It became harder to claim that one's opponent had read a corrupted text. This is a narrower "
    "claim than the usual one, which credits the press with forming public opinion. But it is more "
    "defensible, because it explains something the broader claim cannot: why the press mattered most in "
    "fields where precision mattered, such as law, cartography and anatomy, and least in fields where the "
    "text was already fixed by tradition."
)

CONV = (
    "A conversation between two members of a university committee that has been asked to decide whether "
    "student evaluations of teaching should be published.\n\n"
    "RAVI: If we publish them, students get information they currently lack, and staff get an incentive to "
    "improve. I do not see the objection.\n\n"
    "MEERA: The objection is not to information. It is to what a number does when it becomes public. "
    "Evaluations are already collected and already read, by people who know how to read them. Publishing "
    "changes the audience, and a change of audience changes what the number is measuring. A lecturer who "
    "knows that a low score will be visible to prospective students will teach to the score. That is not "
    "cynicism; it is what any measured system does.\n\n"
    "RAVI: You are describing a risk, not a reason to keep the information hidden. Every published metric "
    "is gamed a little. We publish hospital waiting times and hospitals respond by managing waiting times.\n\n"
    "MEERA: And in some of those cases they managed the waiting time rather than the care, which is exactly "
    "my point. But notice what your example concedes. Waiting times are published because patients need "
    "them to choose. Do students choose lectures the way patients choose hospitals? They choose a course, "
    "often a compulsory one, once, before they have any basis for interpreting a score.\n\n"
    "RAVI: Then publish with context. Show the response rate, the course size, the distribution.\n\n"
    "MEERA: Context is a good answer to a different problem. It helps a careful reader, and the careful "
    "reader was never the person the publication was for. The student who will act on the number is the one "
    "who will read it alone, out of context, on a website that ranks courses. I am not asking you to "
    "suppress anything. I am asking you to notice that publication is itself an intervention, and that we "
    "should decide whether we want that intervention before we decide that more information is better."
)

ITEMS = [
    # ---------------------------------------------------------------- RC passage 1
    dict(
        id="fl2-va-01", section="varc", qtype="mcq", topic="Reading Comprehension — Main Idea",
        difficulty="Medium", passage="p1",
        prompt="The central argument of the passage is that",
        options=[
            "open access removes a paywall without supplying the interpretation that makes a result usable.",
            "research articles are deliberately written to exclude non-specialists.",
            "open access has failed and should be abandoned in favour of translation.",
            "intermediaries should be replaced by specialists who can read papers directly.",
        ],
        answer=0,
        explanation=(
            "The passage distinguishes access from comprehension and argues that widening one does not widen "
            "the other, so the claim is about what open access delivers rather than whether it is good.\n"
            "Option 2 intensifies 'written for a community' into deliberate exclusion, which the passage never "
            "says. Option 3 contradicts the explicit statement that this is not an argument against open "
            "access. Option 4 invents a proposal that the passage does not make; it defends intermediaries "
            "while noting their limits.\nAnswer: open access removes a paywall without supplying the "
            "interpretation that makes a result usable."
        ),
        shortcut="Track the two nouns the passage keeps contrasting: access and interpretation.",
        trap="Option 3, which sounds like the passage's scepticism but reverses its stated position.",
    ),
    dict(
        id="fl2-va-02", section="varc", qtype="mcq", topic="Reading Comprehension — Inference",
        difficulty="Hard", passage="p1",
        prompt="The author's remark that a summary is 'never neutral' is meant to show that",
        options=[
            "the intermediaries who make research usable necessarily make choices on the reader's behalf.",
            "journalists are unreliable and should not report on scientific work.",
            "compression can be avoided if summaries are written by the original authors.",
            "readers should distrust every summary they encounter.",
        ],
        answer=0,
        explanation=(
            "The sentence sits inside a paragraph that accepts intermediaries as the thing that fills the gap, "
            "then notes that each one selects. The claim is structural: selection is what compression is.\n"
            "Option 2 converts a structural point into an accusation against a profession. Option 3 "
            "contradicts 'compression is a judgement', since authorship does not remove the judgement. Option "
            "4 overstates a caution into a rule of distrust.\nAnswer: the intermediaries who make research "
            "usable necessarily make choices on the reader's behalf."
        ),
        shortcut="Ask what the phrase is doing in its paragraph: it qualifies a defence, it does not withdraw it.",
        trap="Option 4, which turns an observation about selection into advice about trust.",
    ),
    dict(
        id="fl2-va-03", section="varc", qtype="mcq", topic="Reading Comprehension — Tone",
        difficulty="Medium", passage="p1",
        prompt="The author's attitude towards institutions that count downloads is best described as",
        options=[
            "critical of the measure while remaining sympathetic to the institutions' aims.",
            "contemptuous of the institutions and their staff.",
            "approving, since downloads are the only available measure.",
            "indifferent, since measurement is a technical matter.",
        ],
        answer=0,
        explanation=(
            "The final paragraph calls the consequence 'uncomfortable' and the question 'uncomfortable', and "
            "says downloads measure the removal of a barrier rather than the creation of an ability. That is "
            "criticism of a metric, not of a mission.\n"
            "Option 2 is too strong: nothing in the passage attacks the institutions' motives. Option 3 "
            "reverses the criticism. Option 4 ignores the evaluative language.\nAnswer: critical of the "
            "measure while remaining sympathetic to the institutions' aims."
        ),
        shortcut="Distinguish criticism of a metric from criticism of the people who use it.",
        trap="Option 2, which mistakes firm argument for hostility.",
    ),
    dict(
        id="fl2-va-04", section="varc", qtype="mcq", topic="Reading Comprehension — Detail",
        difficulty="Easy", passage="p1",
        prompt="According to the passage, the group that benefits least from wider access is",
        options=[
            "readers outside the author's own community of training.",
            "the authors of the papers themselves.",
            "the intermediaries who write summaries.",
            "specialists who already have institutional access.",
        ],
        answer=0,
        explanation=(
            "The passage says access has widened while comprehension has not, because a paper addresses "
            "readers who share the author's training; those outside that community can see results without "
            "being able to use them.\n"
            "Option 2 is not discussed. Option 3 names the group the passage says fills the gap. Option 4 "
            "describes readers who were never the target of the argument.\nAnswer: readers outside the "
            "author's own community of training."
        ),
        shortcut="The answer is stated almost directly; do not look for an inference where a sentence will do.",
        trap="Option 3, which is prominent in the passage but is named as a solution, not a loser.",
    ),
    dict(
        id="fl2-va-05", section="varc", qtype="mcq", topic="Reading Comprehension — Analogy",
        difficulty="Hard", passage="p1",
        prompt=(
            "Which situation most closely parallels the passage's point about a library that buys access to "
            "ten thousand journals?"
        ),
        options=[
            "A school equips every classroom with a laboratory it has not trained any teacher to use.",
            "A school replaces its library with an online subscription.",
            "A publisher raises prices so that fewer libraries can subscribe.",
            "A government funds scholarships but not the universities that would teach the scholars.",
        ],
        answer=0,
        explanation=(
            "The library example makes a specific point: supplying the means without supplying the ability. "
            "The laboratory case has the same shape, equipment without trained users.\n"
            "Option 2 is a change of medium, not a gap between means and ability. Option 3 is about cost "
            "rather than capability. Option 4 is close but concerns students and teaching institutions rather "
            "than a tool nobody is trained to operate; it shifts the missing element from skill to capacity.\n"
            "Answer: a school equips every classroom with a laboratory it has not trained any teacher to use."
        ),
        shortcut="Reduce the example to a formula, means without ability, then match the formula.",
        trap="Option 4, which shares the word 'fund' with the passage's closing line but changes what is missing.",
    ),
    dict(
        id="fl2-va-08", section="varc", qtype="mcq", topic="Reading Comprehension — Weakener",
        difficulty="Hard", passage="p1",
        prompt=(
            "Which finding, if true, would most weaken the passage's argument?"
        ),
        options=[
            "Readers outside a field who read a paper alongside a plain-language summary use the result more "
            "accurately than specialists who read the paper alone.",
            "Most papers are downloaded fewer than ten times.",
            "Journalists rarely read the papers they report on.",
            "Open access has increased the number of papers published each year.",
        ],
        answer=0,
        explanation=(
            "The argument holds that access without interpretation does not produce usable understanding. If "
            "outsiders with interpretation outperform insiders without it, the missing ingredient is not "
            "membership in the community, which is the passage's explanation.\n"
            "Option 2 concerns readership volume. Option 3 would strengthen the point about intermediaries. "
            "Option 4 is irrelevant to comprehension.\nAnswer: readers outside a field who read a paper "
            "alongside a plain-language summary use the result more accurately than specialists who read the "
            "paper alone."
        ),
        shortcut="For a weaken question, find the sentence that carries the causal claim and attack its cause.",
        trap="Option 3, which sounds damaging to the passage but in fact supports its scepticism about summarisers.",
    ),
    dict(
        id="fl2-va-13", section="varc", qtype="mcq", topic="Reading Comprehension — Main Idea",
        difficulty="Medium", passage="p2",
        prompt="The passage's main claim about the printing press is that it",
        options=[
            "made copies identical, which removed a class of dispute rather than creating opinion.",
            "created public opinion by multiplying the number of texts in circulation.",
            "preserved the errors that scribes had introduced.",
            "had little effect outside law, cartography and anatomy.",
        ],
        answer=0,
        explanation=(
            "The passage sets its mechanical claim, identity of copies, against the usual amplifier story, and "
            "calls the resulting claim 'narrower' but 'more defensible'.\n"
            "Option 2 is the account the passage is qualified against. Option 3 inverts the point about "
            "corrupted texts. Option 4 exaggerates a claim about where the effect was greatest into the only "
            "places it existed.\nAnswer: made copies identical, which removed a class of dispute rather than "
            "creating opinion."
        ),
        shortcut="The word 'narrower' in the last paragraph tells you the passage is choosing a smaller claim over a larger one.",
        trap="Option 2, which is stated in the passage as the usual, insufficient account.",
    ),
    dict(
        id="fl2-va-14", section="varc", qtype="mcq", topic="Reading Comprehension — Inference",
        difficulty="Hard", passage="p2",
        prompt="The passage suggests that in a manuscript culture disagreement about an author's meaning",
        options=[
            "could be redirected into a dispute about which copy the other party held.",
            "was impossible because no two copies matched.",
            "was settled quickly by comparing manuscripts.",
            "hardly ever occurred.",
        ],
        answer=0,
        explanation=(
            "The second paragraph says comparison could create disagreement as well as settle it, and that "
            "with identical copies an argument 'could no longer be deflected into an argument about which "
            "version the other party happened to possess'. The deflection is what the press removed.\n"
            "Option 2 is too strong: comparison is described as possible in principle. Option 3 ignores the "
            "sentence about creating dispute. Option 4 is not implied.\nAnswer: could be redirected into a "
            "dispute about which copy the other party held."
        ),
        shortcut="Read what a change removed; the previous state is the inverse of that removal.",
        trap="Option 3, which picks up 'settled' and drops the passage's 'and could also be created'.",
    ),
    dict(
        id="fl2-va-15", section="varc", qtype="mcq", topic="Reading Comprehension — Tone",
        difficulty="Medium", passage="p2",
        prompt="How does the author regard the standard account of the printing press?",
        options=[
            "accepting of its truth but dismissive of its explanatory power.",
            "hostile to the historians who wrote it.",
            "entirely approving.",
            "uncertain whether it is true at all.",
        ],
        answer=0,
        explanation=(
            "The passage says the usual account 'is true and it hides the more interesting mechanism'. Truth is "
            "conceded; sufficiency is denied.\n"
            "Option 2 attributes personal hostility that the text does not express. Option 3 ignores the "
            "qualification. Option 4 contradicts 'is true'.\nAnswer: accepting of its truth but dismissive of "
            "its explanatory power."
        ),
        shortcut="Look for the conjunction: 'is true and it hides' is a concession followed by a demotion.",
        trap="Option 2, which reads a scholarly disagreement as an attack.",
    ),
    dict(
        id="fl2-va-16", section="varc", qtype="mcq", topic="Reading Comprehension — Detail",
        difficulty="Easy", passage="p2",
        prompt="According to the passage, the press mattered least in fields where",
        options=[
            "the text was already fixed by tradition.",
            "precision was most important.",
            "copies were hardest to produce.",
            "legal authority was contested.",
        ],
        answer=0,
        explanation=(
            "The final sentence says the press mattered most where precision mattered, such as law, cartography "
            "and anatomy, and least where the text was already fixed by tradition.\n"
            "Option 2 inverts the stated ranking. Option 3 is not discussed. Option 4 describes one of the "
            "high-precision fields.\nAnswer: the text was already fixed by tradition."
        ),
        shortcut="The last sentence of the passage carries the comparison; read it before the options.",
        trap="Option 2, which names a field type where the press mattered most.",
    ),
    dict(
        id="fl2-va-19", section="varc", qtype="mcq", topic="Reading Comprehension — Application",
        difficulty="Medium", passage="p2",
        prompt=(
            "Which development would the passage treat as the closest modern analogue of its argument?"
        ),
        options=[
            "Standardised digital formats that let researchers in different countries cite the same dataset "
            "without arguing about which version they used.",
            "Social media, which allows opinions to circulate faster than before.",
            "Cheaper printing, which lowers the cost of a book.",
            "Translation services, which widen the audience for a text.",
        ],
        answer=0,
        explanation=(
            "The passage's mechanism is standardisation of the object, which removes disputes about which copy "
            "is in hand. Standardised formats do exactly that for data.\n"
            "Option 2 is the amplifier story the passage sets aside. Option 3 is about cost, not identity. "
            "Option 4 widens audience, which is the volume claim again.\nAnswer: standardised digital formats "
            "that let researchers in different countries cite the same dataset without arguing about which "
            "version they used."
        ),
        shortcut="Match the mechanism, identity of copies, not the scale of circulation.",
        trap="Option 2, which is the most intuitive parallel and the one the passage explicitly rejects.",
    ),
    dict(
        id="fl2-va-20", section="varc", qtype="mcq", topic="Reading Comprehension — Weakener",
        difficulty="Hard", passage="p2",
        prompt="Which finding would most weaken the passage's claim?",
        options=[
            "Fields with fixed traditional texts saw sharp disputes over wording once printed editions appeared.",
            "Scribes sometimes introduced errors into the manuscripts they copied.",
            "Printing made books cheaper in most of Europe.",
            "Legal texts were among the first to be printed.",
        ],
        answer=0,
        explanation=(
            "The passage predicts that the press mattered least where tradition fixed the text. New disputes "
            "over wording in exactly those fields undercuts the explanation.\n"
            "Option 2 supports the premise about scribal variation. Option 3 concerns cost and does not touch "
            "the mechanism. Option 4 is consistent with the passage's own example.\nAnswer: fields with fixed "
            "traditional texts saw sharp disputes over wording once printed editions appeared."
        ),
        shortcut="Find the sentence the passage uses to explain a pattern, then attack the pattern itself.",
        trap="Option 2, which looks like a counterexample but is the background the passage already assumes.",
    ),
    dict(
        id="fl2-va-25", section="varc", qtype="mcq", topic="Vocabulary — Word in Context",
        difficulty="Easy",
        prompt=(
            "The committee's report was ________: it praised the scheme in one paragraph and warned against it "
            "in the next. Choose the word that best fills the blank."
        ),
        options=["equivocal", "unanimous", "cursory", "redundant"],
        answer=0,
        explanation=(
            "The colon explains the blank: praise followed by a warning is a refusal to commit, which is what "
            "equivocal means.\nUnanimous means of one mind, which contradicts the two opposed paragraphs. "
            "Cursory means hasty. Redundant means repetitive.\nAnswer: equivocal."
        ),
        shortcut="Read the clause after the colon as the definition of the missing word.",
        trap="Unanimous, which fits the idea of a committee report but not the two opposed paragraphs.",
    ),
    dict(
        id="fl2-va-26", section="varc", qtype="mcq", topic="Vocabulary — Word in Context",
        difficulty="Medium",
        prompt=(
            "Far from being ________, the objection turned out to rest on documents that no one had "
            "independently checked."
        ),
        options=["unassailable", "tenuous", "tedious", "partisan"],
        answer=0,
        explanation=(
            "'Far from being' reverses the adjective: the objection looked strong but rested on unchecked "
            "documents, so the missing word must mean impossible to attack.\nTenuous is the opposite and would "
            "make the sentence contradict itself. Tedious concerns length. Partisan concerns allegiance, not "
            "strength.\nAnswer: unassailable."
        ),
        shortcut="'Far from' is a reversal marker; the blank must be the opposite of the clause that follows.",
        trap="Tenuous, which describes unchecked evidence but reverses the sentence's logic.",
    ),
    dict(
        id="fl2-va-27", section="varc", qtype="mcq", topic="Vocabulary — Word in Context",
        difficulty="Medium",
        prompt=(
            "The minister's answer was so ________ that the chair asked her twice whether she had in fact said "
            "anything."
        ),
        options=["evasive", "verbose", "candid", "abrupt"],
        answer=0,
        explanation=(
            "An answer that leaves the chair unsure whether anything was said is one that avoids the "
            "question, which is evasive.\nVerbose concerns length rather than avoidance. Candid means frank, "
            "the opposite. Abrupt concerns manner, not content.\nAnswer: evasive."
        ),
        shortcut="Ask what the second half of the sentence accuses the answer of doing.",
        trap="Verbose, since long answers often evade, but length is not what the chair is questioning.",
    ),
    dict(
        id="fl2-va-28", section="varc", qtype="mcq", topic="Vocabulary — Idiom",
        difficulty="Medium",
        prompt="The phrase 'to bury the hatchet' means to",
        options=["end a quarrel", "conceal a weapon", "abandon a plan", "avoid a subject"],
        answer=0,
        explanation=(
            "The idiom refers to ending hostilities and making peace.\nConcealing a weapon is a literal "
            "reading. Abandoning a plan and avoiding a subject describe different idioms, to drop a plan and "
            "to bury one's head in the sand.\nAnswer: end a quarrel."
        ),
        shortcut="Idioms about hatchets and tomahawks concern conflict, not concealment.",
        trap="Avoid a subject, because 'bury' suggests concealment of something unpleasant.",
    ),
    dict(
        id="fl2-va-29", section="varc", qtype="mcq", topic="Vocabulary — Word in Context",
        difficulty="Hard",
        prompt=(
            "The historian is careful to distinguish what the record ________ from what it merely permits us "
            "to suspect."
        ),
        options=["establishes", "implies", "suggests", "concedes"],
        answer=0,
        explanation=(
            "The contrast is between what is proved and what is only suspected, so the blank needs the word "
            "for proof.\nImplies and suggests both sit on the suspicion side of the contrast and would collapse "
            "it. Concedes concerns admission, not proof.\nAnswer: establishes."
        ),
        shortcut="A contrast needs two words from opposite sides; three of these options are on the same side.",
        trap="Suggests, which reads naturally but removes the very distinction the sentence is drawing.",
    ),
    dict(
        id="fl2-va-30", section="varc", qtype="mcq", topic="Vocabulary — Precision",
        difficulty="Hard",
        prompt=(
            "A claim that has been repeated so often that people accept it without evidence is best described "
            "as"
        ),
        options=["received", "warranted", "contentious", "provisional"],
        answer=0,
        explanation=(
            "A received idea is one accepted because it has been handed down and repeated, not because it has "
            "been tested.\nWarranted means supported by evidence, the opposite. Contentious means disputed. "
            "Provisional means temporary pending evidence.\nAnswer: received."
        ),
        shortcut="Look for the word whose meaning includes acceptance without proof.",
        trap="Provisional, which also concerns the absence of final proof but implies an open question.",
    ),
    dict(
        id="fl2-va-31", section="varc", qtype="mcq", topic="Vocabulary — Antonym in Context",
        difficulty="Medium",
        prompt="In the sentence 'the reforms were piecemeal and therefore easy to reverse', the opposite of 'piecemeal' is",
        options=["comprehensive", "gradual", "cautious", "fragmented"],
        answer=0,
        explanation=(
            "Piecemeal means done in scattered parts; its opposite is done as a whole.\nGradual concerns pace. "
            "Cautious concerns risk. Fragmented is a synonym, not an antonym.\nAnswer: comprehensive."
        ),
        shortcut="Opposites of 'in parts' are words meaning 'as a whole'.",
        trap="Fragmented, which shares the sense of scattering and is therefore the closest synonym.",
    ),
    # ---------------------------------------------------------------- correction 5
    dict(
        id="fl2-va-32", section="varc", qtype="mcq", topic="Grammar — Subject-Verb Agreement",
        difficulty="Medium",
        prompt="Of the four options, identify the sentence that correctly handles agreement between the verb and its nearer subject after \"neither ... nor\".",
        options=[
            "Neither the chair nor the members were willing to fund the study.",
            "Neither the chair nor the members was willing to fund the study.",
            "Neither the chair or the members were willing to fund the study.",
            "Neither the chair nor the members has been willing to fund the study.",
        ],
        answer=0,
        explanation=(
            "With 'neither ... nor' the verb agrees with the nearer subject, which is the plural 'members', so "
            "'were' is correct.\nThe second option uses a singular verb with a plural nearer subject. The "
            "third replaces 'nor' with 'or'. The fourth uses a singular auxiliary with a plural subject.\n"
            "Answer: Neither the chair nor the members were willing to fund the study."
        ),
        shortcut="Find the subject nearest the verb and agree with that one.",
        trap="The second option, which follows the first subject rather than the nearer one.",
    ),
    dict(
        id="fl2-va-33", section="varc", qtype="mcq", topic="Grammar — Tense Sequence",
        difficulty="Hard",
        prompt="Of the four options, identify the sentence that correctly handles the inversion required after \"no sooner\" and the conjunction that follows it.",
        options=[
            "No sooner had the auditor left the building than the files were moved to the basement.",
            "No sooner the auditor had left the building than the files were moved to the basement.",
            "No sooner had the auditor left the building when the files were moved to the basement.",
            "No sooner did the auditor left the building than the files were moved to the basement.",
        ],
        answer=0,
        explanation=(
            "'No sooner' requires inversion of the auxiliary and the subject, and pairs with 'than'.\n"
            "The second option omits the inversion. The third pairs 'no sooner' with 'when'. The fourth "
            "inverts but then uses the past participle after 'did'.\nAnswer: No sooner had the auditor left the "
            "building than the files were moved to the basement."
        ),
        shortcut="Two things must both be right: inversion after 'no sooner', and 'than' rather than 'when'.",
        trap="The third option, which gets the inversion right and the conjunction wrong.",
    ),
    dict(
        id="fl2-va-34", section="varc", qtype="mcq", topic="Grammar — Modifiers",
        difficulty="Medium",
        prompt="Of the four options, identify the sentence that correctly handles a participial phrase that must describe the subject of the main clause.",
        options=[
            "Having been circulated to members, the report was discussed at length.",
            "Having circulated to members, the report was discussed at length.",
            "Having been circulated to members, the members discussed the report at length.",
            "Being circulated to members, the report discussed at length.",
        ],
        answer=0,
        explanation=(
            "The introductory participle must describe the subject of the main clause, the report, and the "
            "report is the thing that was circulated.\nThe second option drops the passive. The third makes "
            "the members the subject of a participle about circulation, a dangling modifier. The fourth has no "
            "main verb.\nAnswer: Having been circulated to members, the report was discussed at length."
        ),
        shortcut="Ask who or what performed the action in the opening phrase; that must be the main subject.",
        trap="The third option, which reads smoothly and leaves the modifier dangling.",
    ),
    dict(
        id="fl2-va-35", section="varc", qtype="mcq", topic="Grammar — Parallelism",
        difficulty="Medium",
        prompt="Of the four options, identify the sentence that correctly handles another sentence, faulty parallelism in a list.",
        options=[
            "The role requires judgement, patience and the ability to write clearly.",
            "The role requires judgement, patience and writing clearly.",
            "The role requires judgement, patience and to write clearly.",
            "The role requires that one has judgement, patience and can write clearly.",
        ],
        answer=0,
        explanation=(
            "A list must be parallel, so the third item should be a noun phrase like the first two.\n"
            "The second mixes two nouns with a gerund phrase. The third mixes nouns with an infinitive. The "
            "fourth mixes a noun list with a clause.\nAnswer: The role requires judgement, patience and the "
            "ability to write clearly."
        ),
        shortcut="Check the last item's grammatical shape against the first two.",
        trap="The second option, which is shorter and louder but breaks the list's shape.",
    ),
    dict(
        id="fl2-va-36", section="varc", qtype="mcq", topic="Grammar — Countability",
        difficulty="Hard",
        prompt="Of the four options, identify the sentence that correctly handles another sentence, the verb that follows \"one of the\".",
        options=[
            "One of the reasons cited for the delay was a shortage of inspectors.",
            "One of the reasons cited for the delay were a shortage of inspectors.",
            "One of the reason cited for the delay was a shortage of inspectors.",
            "One of the reasons cited for the delays were a shortage of inspectors.",
        ],
        answer=0,
        explanation=(
            "The subject is 'one', which is singular, so the verb is 'was', and 'reasons' must be plural after "
            "'one of the'.\nThe second uses a plural verb. The third uses the singular 'reason'. The fourth "
            "repeats the plural verb.\nAnswer: One of the reasons cited for the delay was a shortage of "
            "inspectors."
        ),
        shortcut="Ignore the plural noun after 'one of the' and agree with 'one'.",
        trap="The second option, where the nearby plural pulls the verb.",
    ),
    # ---------------------------------------------------------------- paragraph completion 4
    dict(
        id="fl2-va-37", section="varc", qtype="mcq", topic="Paragraph Completion",
        difficulty="Hard",
        prompt=(
            "The strongest objection to the proposal was not that it was wrong but that it was untestable. "
            "Its supporters could point to no observation that would count against it. ________"
        ),
        options=[
            "A claim that cannot fail is not a claim about the world but a way of describing one's confidence in it.",
            "The proposal was therefore rejected by a large majority.",
            "Supporters argued that the proposal was supported by many experts.",
            "In time, the objection was forgotten.",
        ],
        answer=0,
        explanation=(
            "The paragraph is about unfalsifiability, so the completion should draw the consequence for what "
            "kind of claim it is.\nOption 2 shifts to an outcome the paragraph has not described. Option 3 "
            "introduces a reply that does not address testability. Option 4 changes the subject to the "
            "objection's fate.\nAnswer: a claim that cannot fail is not a claim about the world but a way of "
            "describing one's confidence in it."
        ),
        shortcut="Match the abstraction level: a paragraph about what a claim is should not end on a vote count.",
        trap="Option 2, which feels like a natural ending but abandons the paragraph's idea for an event.",
    ),
    dict(
        id="fl2-va-38", section="varc", qtype="mcq", topic="Paragraph Completion",
        difficulty="Medium",
        prompt=(
            "Cities rarely build new roads to reduce congestion; they build them to accommodate growth that is "
            "already under way. By the time a road opens, the traffic it carries has usually been created by "
            "the access it provides. ________"
        ),
        options=[
            "The road does not relieve the queue; it relocates it and lengthens the journey it makes possible.",
            "New roads are therefore always a mistake.",
            "Many cities have excellent public transport.",
            "Congestion is caused by too many cars.",
        ],
        answer=0,
        explanation=(
            "The point is that capacity generates the demand it was meant to absorb, so the completion should "
            "state the consequence for congestion.\nOption 2 is an overreach the paragraph does not license. "
            "Option 3 changes topic. Option 4 restates a commonplace and ignores the argument.\nAnswer: the "
            "road does not relieve the queue; it relocates it and lengthens the journey it makes possible."
        ),
        shortcut="The paragraph is ironic about a stated purpose; keep the irony in the completion.",
        trap="Option 2, which turns an argument into a blanket prohibition.",
    ),
    dict(
        id="fl2-va-39", section="varc", qtype="mcq", topic="Paragraph Completion",
        difficulty="Medium",
        prompt=(
            "A museum that labels nothing trusts the visitor to arrive already knowing what to look for. It is "
            "often praised as respectful. ________"
        ),
        options=[
            "But respect that requires prior knowledge is a way of admitting only those who already have it.",
            "Museums should always label every object in several languages.",
            "Visitors usually prefer unlabelled exhibitions.",
            "Labels are expensive to produce and maintain.",
        ],
        answer=0,
        explanation=(
            "The first two sentences set up an apparent virtue, and the paragraph needs the turn that exposes "
            "its cost.\nOption 2 prescribes without arguing. Option 3 is a claim about preference that the "
            "paragraph does not support. Option 4 raises cost, which is not the issue.\nAnswer: but respect "
            "that requires prior knowledge is a way of admitting only those who already have it."
        ),
        shortcut="A paragraph that praises something in two sentences is usually about to qualify it.",
        trap="Option 2, which draws a conclusion before the paragraph has made its argument.",
    ),
    dict(
        id="fl2-va-40", section="varc", qtype="mcq", topic="Paragraph Completion",
        difficulty="Hard",
        prompt=(
            "Every map is an argument about what matters. To show a road at a usable width, a cartographer "
            "must exaggerate it; to keep the sheet legible, they must omit most of what is there. ________"
        ),
        options=[
            "The question is never whether a map distorts but which distortions it has chosen and whether they suit the journey.",
            "Maps are therefore unreliable and should be used with caution.",
            "Modern digital maps solve this problem by storing more detail.",
            "Cartography is a branch of mathematics.",
        ],
        answer=0,
        explanation=(
            "The paragraph has established that distortion is unavoidable, so the completion must redirect the "
            "question from whether to which.\nOption 2 draws a general warning the argument has already "
            "outgrown. Option 3 misunderstands the point, since storing more detail does not remove selection. "
            "Option 4 is off topic.\nAnswer: the question is never whether a map distorts but which distortions "
            "it has chosen and whether they suit the journey."
        ),
        shortcut="If the paragraph makes a choice unavoidable, the conclusion usually asks about the criteria for choosing.",
        trap="Option 2, which treats an inevitability as a defect.",
    ),
    # ---------------------------------------------------------------- multi-blank 6
    dict(
        id="fl2-va-41", section="varc", qtype="mcq", topic="Multi-Blank — Contrast",
        difficulty="Hard",
        prompt=(
            "The evidence is ________ but not ________: it points towards a cause without excluding the "
            "alternatives."
        ),
        options=[
            "suggestive / conclusive",
            "conclusive / suggestive",
            "abundant / relevant",
            "scanty / irrelevant",
        ],
        answer=0,
        explanation=(
            "The colon tells us the evidence points at a cause without ruling out others, so the first blank "
            "must be weaker than the second.\nOption 2 reverses the order. Option 3 names quantity and "
            "relevance, neither of which is at issue. Option 4 makes the evidence both weak and irrelevant, "
            "which contradicts 'points towards'.\nAnswer: suggestive / conclusive."
        ),
        shortcut="Let the clause after the colon assign the two meanings, then match the order.",
        trap="Option 2, which uses the right two words in the wrong order.",
    ),
    dict(
        id="fl2-va-42", section="varc", qtype="mcq", topic="Multi-Blank — Cause",
        difficulty="Medium",
        prompt=(
            "The reform was ________ in design and ________ in effect: it changed the paperwork and left the "
            "incentives untouched."
        ),
        options=[
            "ambitious / modest",
            "modest / ambitious",
            "flawed / flawless",
            "recent / ancient",
        ],
        answer=0,
        explanation=(
            "The clause after the colon shows a large intention producing a small result, so the first word "
            "must be strong and the second weak.\nOption 2 reverses them. Option 3 sets up a different contrast "
            "and is contradicted by 'left the incentives untouched'. Option 4 is absurd.\nAnswer: ambitious / "
            "modest."
        ),
        shortcut="Map the colon clause onto the two blanks before reading any option.",
        trap="Option 2, which sounds balanced but inverts the sentence's complaint.",
    ),
    dict(
        id="fl2-va-43", section="varc", qtype="mcq", topic="Multi-Blank — Definition",
        difficulty="Medium",
        prompt=(
            "A ________ is not a ________: it is a judgement that a particular study was well done, offered by "
            "people who may disagree about everything else."
        ),
        options=[
            "peer review / popularity contest",
            "popularity contest / peer review",
            "conclusion / premise",
            "recommendation / decision",
        ],
        answer=0,
        explanation=(
            "The colon defines the first term, so the first blank must name the thing being defined, which is "
            "peer review.\nOption 2 inverts the definition. Option 3 is a logical pair, not a process. Option 4 "
            "gives two terms the definition does not fit.\nAnswer: peer review / popularity contest."
        ),
        shortcut="The thing being defined comes first; the negation supplies the second blank.",
        trap="Option 2, which fits the syntax and reverses the meaning.",
    ),
    dict(
        id="fl2-va-44", section="varc", qtype="mcq", topic="Multi-Blank — Concession",
        difficulty="Hard",
        prompt=(
            "________ as the data are, they are too ________ to settle a question of this size."
        ),
        options=[
            "Suggestive / thin",
            "Thin / suggestive",
            "Recent / numerous",
            "Numerous / recent",
        ],
        answer=0,
        explanation=(
            "The concessive structure ('as ... as they are, they are too ...') concedes one strength before "
            "naming a weakness, so the first word must be a virtue.\nOption 2 opens with the weakness, which "
            "makes the concession incoherent. Option 3 pairs two neutral descriptors with a claim about "
            "sufficiency that neither supports. Option 4 does the same.\nAnswer: suggestive / thin."
        ),
        shortcut="In 'as X as they are, they are too Y', X is conceded and Y is the deficiency.",
        trap="Option 4, where both words are positive and the sentence's complaint has nothing to attach to.",
    ),
    dict(
        id="fl2-va-45", section="varc", qtype="mcq", topic="Multi-Blank — Precision",
        difficulty="Medium",
        prompt=(
            "The committee treated the finding as ________, though the authors themselves had been careful to "
            "call it ________."
        ),
        options=[
            "settled / provisional",
            "provisional / settled",
            "novel / traditional",
            "obscure / well known",
        ],
        answer=0,
        explanation=(
            "'Though' sets up a contrast, and 'treating as settled what the authors called provisional' is that "
            "contrast.\nOption 2 reverses it, so the two halves would agree. Option 3 contrasts novelty with "
            "tradition, which is not a matter of confidence. Option 4 is about fame.\nAnswer: settled / "
            "provisional."
        ),
        shortcut="The concessive 'though' demands that the two blanks be opposites.",
        trap="Option 2, which removes the very tension the sentence is built on.",
    ),
    dict(
        id="fl2-va-46", section="varc", qtype="mcq", topic="Multi-Blank — Logic",
        difficulty="Medium",
        prompt=(
            "The proposal is ________ to the extent that it is ________: where the assumptions hold, the "
            "arithmetic is sound."
        ),
        options=[
            "sound / conditional",
            "conditional / sound",
            "risky / hedged",
            "elegant / unreadable",
        ],
        answer=0,
        explanation=(
            "'To the extent that' makes the first blank depend on the second, and the clause that follows "
            "explains the condition. Soundness holds where the assumptions hold.\nOption 2 reverses cause and "
            "effect. Option 3 pairs two words of criticism with a clause that is positive. Option 4 pairs "
            "unrelated qualities.\nAnswer: sound / conditional."
        ),
        shortcut="Decide which blank is the claim and which is the condition, then respect that order.",
        trap="Option 2, which uses the same two words and inverts the logic.",
    ),
    # ---------------------------------------------------------------- conversation analysis 5
    dict(
        id="fl2-va-47", section="varc", qtype="mcq", topic="Conversation Analysis — Disagreement",
        difficulty="Medium", passage="conv",
        prompt="Meera's central objection to publishing the evaluations is that",
        options=[
            "publication changes what the score measures by changing who reads it.",
            "the evaluations are not currently collected properly.",
            "students cannot understand numerical data.",
            "the committee has no authority to publish anything.",
        ],
        answer=0,
        explanation=(
            "Her first speech says publication changes the audience, and a change of audience changes what the "
            "number measures; her later speeches elaborate that lecturers will teach to the score.\n"
            "Option 2 contradicts 'already collected and already read'. Option 3 is a stronger claim than she "
            "makes about interpretation. Option 4 is never raised.\nAnswer: publication changes what the score "
            "measures by changing who reads it."
        ),
        shortcut="Track her repeated word: audience, then who will act on the number.",
        trap="Option 3, which turns her point about context into a claim about incapacity.",
    ),
    dict(
        id="fl2-va-48", section="varc", qtype="mcq", topic="Conversation Analysis — Function",
        difficulty="Hard", passage="conv",
        prompt="Meera's use of Ravi's hospital example functions to",
        options=[
            "turn his own analogy against him by showing it supports her mechanism.",
            "refute the claim that hospitals publish waiting times.",
            "agree that publication always improves services.",
            "change the subject to healthcare policy.",
        ],
        answer=0,
        explanation=(
            "She accepts the example and then reads it her way: hospitals managed the waiting time rather than "
            "the care, which is the gaming she predicts. She then uses the rest of his example to show that "
            "patients choose, while students often cannot.\nOption 2 denies a fact she accepts. Option 3 "
            "ignores the qualification. Option 4 misreads a borrowed example as a new topic.\nAnswer: turn his "
            "own analogy against him by showing it supports her mechanism."
        ),
        shortcut="Watch for a speaker who says 'notice what your example concedes'; that is a reversal.",
        trap="Option 3, which reads her acknowledgement as agreement.",
    ),
    dict(
        id="fl2-va-49", section="varc", qtype="mcq", topic="Conversation Analysis — Assumption",
        difficulty="Hard", passage="conv",
        prompt="Ravi's proposal to publish with context assumes that",
        options=[
            "readers who are given context will use it in the way the committee intends.",
            "students read every part of a course website.",
            "response rates are always reported accurately.",
            "evaluations are currently unpublished everywhere.",
        ],
        answer=0,
        explanation=(
            "His remedy is to add response rate, course size and distribution, which only answers Meera if "
            "readers actually weigh them. Her reply that the careless reader was never the audience attacks "
            "exactly that assumption.\nOption 2 is not required by his proposal. Option 3 concerns accuracy of "
            "one field, not the remedy's logic. Option 4 is false within the conversation, where evaluations "
            "are collected and read internally.\nAnswer: readers who are given context will use it in the way "
            "the committee intends."
        ),
        shortcut="Find the assumption Meera's next turn attacks; it is usually the one the proposal rests on.",
        trap="Option 3, which is a plausible worry about data but not what her reply challenges.",
    ),
    dict(
        id="fl2-va-50", section="varc", qtype="mcq", topic="Conversation Analysis — Characterisation",
        difficulty="Medium", passage="conv",
        prompt="The position Meera finally states is best described as",
        options=[
            "opposed to publishing now, but on grounds of consequences rather than of secrecy.",
            "in favour of publishing once the data are more accurate.",
            "committed to suppressing the evaluations permanently.",
            "indifferent, since the committee will decide anyway.",
        ],
        answer=0,
        explanation=(
            "She ends by saying she is not asking for suppression but asking the committee to treat publication "
            "as an intervention and decide whether it wants that intervention.\nOption 2 invents a condition "
            "about accuracy. Option 3 is explicitly denied. Option 4 contradicts her sustained argument.\n"
            "Answer: opposed to publishing now, but on grounds of consequences rather than of secrecy."
        ),
        shortcut="Her last speech contains its own self-description; read it before the options.",
        trap="Option 3, which is what Ravi's framing would predict and what she explicitly disowns.",
    ),
    dict(
        id="fl2-va-51", section="varc", qtype="mcq", topic="Conversation Analysis — Weak Point",
        difficulty="Hard", passage="conv",
        prompt="The weakest link in Meera's argument is that she",
        options=[
            "assumes students will not seek out the context that Ravi proposes to publish.",
            "denies that evaluations are currently read by anyone.",
            "claims that lecturers never respond to incentives.",
            "refuses to accept that waiting times are published.",
        ],
        answer=0,
        explanation=(
            "Her reply to the context proposal is that it helps careful readers, who were not the audience. "
            "That is an empirical assumption about how students behave, and it carries much of her case.\n"
            "Option 2 contradicts her own first speech. Option 3 is the reverse of her claim about teaching to "
            "the score. Option 4 is not in dispute, since she accepts the hospital example.\nAnswer: assumes "
            "students will not seek out the context that Ravi proposes to publish."
        ),
        shortcut="The weakest link is usually the sentence that predicts behaviour without evidence.",
        trap="Option 3, which states the opposite of what she argues.",
    ),
    dict(
        id="fl2-va-57", section="varc", qtype="mcq", topic="Conversation Analysis — Role of Evidence",
        difficulty="Medium", passage="conv",
        prompt=(
            "Which of the following, if true, would most strengthen Ravi's position?"
        ),
        options=[
            "Students who consulted published evaluations chose courses in which they performed better than "
            "students with similar prior grades who did not consult them.",
            "Teaching evaluations are collected from every course without exception.",
            "Some lecturers already ask colleagues to read their evaluations.",
            "Waiting times in hospitals did not fall after they were published.",
        ],
        answer=0,
        explanation=(
            "Ravi needs publication to help students make better choices, not merely to expose information. "
            "Evidence that consultation improves outcomes supplies exactly that link.\n"
            "Option 2 establishes coverage, which answers neither of Meera's objections. Option 3 concerns "
            "internal use, which she already concedes. Option 4 strengthens Meera by weakening his analogy.\n"
            "Answer: students who consulted published evaluations chose courses in which they performed better "
            "than students with similar prior grades who did not consult them."
        ),
        shortcut="Ravi's claim is causal, so the strengthening evidence must be causal rather than descriptive.",
        trap="Option 2, which sounds like a precondition for his proposal but does not address whether it helps.",
    ),
    # ---------------------------------------------------------------- typed jumbles 5
    dict(
        id="fl2-va-52", section="varc", qtype="sa", topic="Para Jumble",
        difficulty="Medium",
        prompt=(
            "The five sentences below form a paragraph when arranged in the correct order. Type the order as a "
            "string of digits, for example 21435.\n"
            "(1) That is why the earliest printed maps were valued less for their accuracy than for their "
            "consistency.\n"
            "(2) A merchant in one city could compare his copy with a merchant in another and find the same "
            "coastline.\n"
            "(3) Print did not improve the map; it froze one version of it.\n"
            "(4) Every manuscript map was a fresh act of interpretation, and no two agreed.\n"
            "(5) The frozen version could be corrected later, but only by someone who could show that the "
            "correction was worth the cost of a new edition."
        ),
        answerText="43125",
        explanation=(
            "Sentence 4 states the manuscript situation, and sentence 3 gives the contrast: print froze one "
            "version rather than improving it.\n"
            "Sentence 1 follows as the consequence, introduced by 'That is why', and sentence 2 illustrates the "
            "consistency just named.\n"
            "Sentence 5 comes last because 'the frozen version' can only refer back to sentence 3.\n"
            "The order is 4, 3, 1, 2, 5.\nAnswer: 43125."
        ),
        shortcut="Find the sentence that a later sentence must point back to; 'the frozen version' forces 3 before 5.",
        trap="Putting 1 first, which reads well until 'That is why' is found to have no antecedent.",
    ),
    dict(
        id="fl2-va-53", section="varc", qtype="sa", topic="Para Jumble",
        difficulty="Hard",
        prompt=(
            "The five sentences below form a paragraph when arranged in the correct order. Type the order as a "
            "string of digits, for example 21435.\n"
            "(1) An institution that publishes everything and explains nothing has removed a barrier and "
            "called it a mission.\n"
            "(2) Transparency is a property of the wall, not of the room behind it.\n"
            "(3) The distinction matters because the two are so easily confused in public argument.\n"
            "(4) A room can be visible through glass and still be uninhabitable to anyone without a key.\n"
            "(5) Access and understanding are therefore separate achievements, and only one of them is "
            "currently measured."
        ),
        answerText="24351",
        explanation=(
            "Sentence 2 gives the governing image. Sentence 4 develops it with the glass and the key, and "
            "sentence 3 explains why the distinction matters.\n"
            "Sentence 5 draws the separation asserted by 3, and sentence 1 applies it to an institution. "
            "Sentence 5 must precede 1 because 1 concludes from the separation.\nThe order is 2, 4, 3, 5, 1.\n"
            "Answer: 24351."
        ),
        shortcut="Locate the metaphor first, then its development, then the reason it matters, then the applications.",
        trap="Ending on 5, which reads like a conclusion, but 1 is the application that 5 introduces.",
    ),
    dict(
        id="fl2-va-54", section="varc", qtype="sa", topic="Para Jumble",
        difficulty="Medium",
        prompt=(
            "The five sentences below form a paragraph when arranged in the correct order. Type the order as a "
            "string of digits, for example 21435.\n"
            "(1) The committee therefore recommended a pilot rather than a policy.\n"
            "(2) Nobody on the committee doubted that the scheme would help some students.\n"
            "(3) The pilot was designed so that the doubt, if it existed, would show up as a number.\n"
            "(4) What they doubted was whether the help would reach the students who needed it most.\n"
            "(5) That distinction, between helping and helping the right people, ran through every meeting."
        ),
        answerText="24513",
        explanation=(
            "Sentence 2 sets the agreement, and sentence 4 supplies the contrast introduced by 'What they "
            "doubted'.\n"
            "Sentence 5 names the distinction just drawn and says it recurred, and sentence 1 reports the "
            "consequence. Sentence 3 then describes the pilot that 1 has introduced.\n"
            "The order is 2, 4, 5, 1, 3.\nAnswer: 24513."
        ),
        shortcut="Follow the pronouns: 'they' in 4 needs 2, 'that distinction' in 5 needs 4, 'the pilot' in 3 needs 1.",
        trap="Putting 3 before 1, which leaves 'the pilot' without an introduction.",
    ),
    dict(
        id="fl2-va-55", section="varc", qtype="sa", topic="Para Jumble",
        difficulty="Hard",
        prompt=(
            "The five sentences below form a paragraph when arranged in the correct order. Type the order as a "
            "string of digits, for example 21435.\n"
            "(1) Yet the same study found that the summary, not the paper, was what most readers remembered.\n"
            "(2) A study of science reporting began from a reasonable expectation.\n"
            "(3) If readers were given the original paper alongside the report, they would trust the report "
            "more.\n"
            "(4) The result suggests that trust attaches to the intermediary rather than to the source.\n"
            "(5) It did not happen: readers given both trusted the report no more than readers given the report "
            "alone."
        ),
        answerText="23514",
        explanation=(
            "Sentence 2 opens the study, and sentence 3 states its expectation. Sentence 5 reports the result "
            "against that expectation, which is what 'It did not happen' refers to.\n"
            "Sentence 1 adds the second finding, introduced by 'Yet', and sentence 4 draws the conclusion from "
            "both findings.\nThe order is 2, 3, 5, 1, 4.\nAnswer: 23514."
        ),
        shortcut="An expectation, a failure of the expectation, a second finding, then the conclusion.",
        trap="Putting 5 immediately after 3, which is tempting, but 'Yet' in 1 must attach to a finding about "
              "memory that 5 does not supply.",
    ),
    dict(
        id="fl2-va-56", section="varc", qtype="sa", topic="Para Jumble",
        difficulty="Medium",
        prompt=(
            "The five sentences below form a paragraph when arranged in the correct order. Type the order as a "
            "string of digits, for example 21435.\n"
            "(1) A measurement that everyone can see is a measurement that everyone will try to move.\n"
            "(2) This is not dishonesty; it is what happens when a number becomes a target.\n"
            "(3) Waiting times fell after publication, as the reformers had hoped.\n"
            "(4) They fell partly because more staff were hired and partly because the clock started later.\n"
            "(5) The second reason is the one the reformers had not anticipated."
        ),
        answerText="34512",
        explanation=(
            "Sentence 3 reports the reform's effect and sentence 4 explains it with two reasons.\n"
            "Sentence 5 must follow 4, because 'the second reason' points back to the pair just given.\n"
            "Sentence 1 then generalises the lesson, and sentence 2 defends that generalisation against a charge "
            "of dishonesty.\nThe order is 3, 4, 5, 1, 2.\nAnswer: 34512."
        ),
        shortcut="A concrete sequence first, then the generalisation, with the defence of the generalisation last.",
        trap="Putting 1 first as a topic sentence, which strands the historical example at the end.",
    ),
]

WITHDRAWN = set()
