"""Paper 03 — Verbal Ability & Reading Comprehension (45).

Block structure copied from the 2025 and 2026 papers: two passages of six
questions, vocabulary and idiom seven, error correction five, paragraph
completion four, multi-blank completion six, a conversation-analysis set of six
on one shared exchange, and five typed paragraph jumbles last.

The verbal questions here are built to be argumentative rather than
definitional: several depend on tracking who a pronoun refers to, or on noticing
that an option has changed the scope of the passage's claim.
"""
from __future__ import annotations

P1 = (
    "Every organisation that wishes to be taken seriously eventually builds a wall of numbers. The "
    "numbers are not lies. That is what makes them so difficult to argue with. A hospital that reports "
    "its waiting times, a school that publishes its results, a police force that counts its stop-and-"
    "search incidents: each has chosen something real to measure, and each has thereby chosen "
    "everything else to ignore. The wall is not built to deceive the public. It is built because a "
    "claim without a number sounds like an opinion, and an opinion cannot be defended in a meeting.\n\n"
    "The trouble begins when the number stops being a description and becomes a target. A figure that "
    "everyone can see is a figure that everyone will try to move, and the cheapest way to move it is "
    "rarely the way that improves the thing being measured. Waiting times can be shortened by hiring "
    "more staff; they can also be shortened by starting the clock later, when the patient has already "
    "been seen by a triage nurse. The second method is faster, cheaper, and leaves every patient in "
    "exactly the same condition as before. This is not fraud. Nobody has written down a false entry. "
    "The number has been improved and the world has not.\n\n"
    "Critics of measurement often conclude from this that we should measure less. That conclusion does "
    "not follow. The choice is not between counting and not counting; it is between counting something "
    "and counting nothing, and the alternatives to a published number are not innocence but a private "
    "number held by whoever has the power to keep it private. The honest response to a corrupted measure "
    "is a second measure, chosen because it is hard to move in the same direction as the first. A "
    "hospital that publishes waiting times and also publishes the proportion of patients who return "
    "within a month has made gaming expensive, because the two numbers cannot be improved together by "
    "the same trick.\n\n"
    "What this demands is a certain humility about what a number is. It is a compressed description, "
    "and compression always discards. The question worth asking of any published figure is not whether "
    "it is accurate, which it usually is, but what it has been built to leave out, and who benefits "
    "from the omission."
)

P2 = (
    "The word 'archive' once carried the sense of a place: a building, a room, a cabinet with a lock. "
    "To consult the archive was to make a journey and to submit to a gatekeeper. Digitisation was "
    "supposed to dissolve the gate. In one respect it has: a student in a small town can now read what "
    "was, forty years ago, available only to those who could travel to a capital. But the dissolution of "
    "the gate has been accompanied by something less often noticed, which is the disappearance of the "
    "edge.\n\n"
    "An archive with a door has a boundary. The person who uses it knows, and is reminded at every step, "
    "that what is inside is a selection made by someone for some purpose, and that a great deal lies "
    "outside. A search box has no such reminder. It returns what it returns, ranked by a logic the user "
    "cannot inspect, and presents the result as though the question had been 'what is there?' rather "
    "than 'what is there that someone once thought worth keeping, that has since been photographed, and "
    "that this particular index has chosen to rank highly?' The absence of the doorway produces the "
    "impression of completeness.\n\n"
    "This matters most where the historical record is thinnest. Collections assembled by states and "
    "institutions, and later digitised by them, inherit the priorities of the institutions that made "
    "them. What was never written down, or written down and allowed to rot, does not appear in the "
    "search results, and its absence is silent. The researcher who works only from the screen does not "
    "encounter a gap; she encounters nothing, which is a different experience, and one that is much "
    "harder to notice. A gap is something you can see and choose to investigate. Nothing is simply the "
    "shape of the world.\n\n"
    "None of this is an argument for returning to the reading room. It is an argument for carrying the "
    "doorway into the screen, for building interfaces that say, as a catalogue drawer once said by its "
    "mere existence, that this is a selection and not the whole. The most useful thing a digital archive "
    "can display may be its own limits, stated before the first result rather than buried in a note on "
    "method."
)

ITEMS = [
    # ===== RC on P1 (Q1-Q6) =====
    dict(
        id="fl3-va-01", section="varc", qtype="mcq", topic="Reading Comprehension",
        difficulty="Hard", passage=P1,
        prompt="The author's attitude to the practice of publishing numbers is best described as",
        options=[
            "qualified acceptance: the practice is sound, but measures must be designed against gaming",
            "outright rejection: numbers inevitably mislead those who read them",
            "indifference: measurement neither helps nor harms the organisations that adopt it",
            "enthusiasm: a published figure is always an improvement on an opinion",
        ],
        answer=0,
        explanation=(
            "The writer says the numbers are 'not lies' and that the alternative to counting is a private "
            "number in the hands of whoever can keep it private — that is acceptance.\n"
            "But paragraph 2 shows how a published figure gets gamed, and paragraph 3 asks for a second, "
            "hard-to-move measure. That is the qualification.\n"
            "Outright rejection is explicitly refused ('That conclusion does not follow'), and enthusiasm "
            "ignores paragraph 2.\n"
            "Answer: qualified acceptance."
        ),
        shortcut=(
            "Locate the sentence where the author refuses the strongest criticism. A 'does not follow' "
            "usually marks the point at which the author accepts the evidence but rejects the conclusion."
        ),
        trap="Choosing outright rejection because paragraph 2 is vivid, and mistaking the vividness of criticism for the author's own position.",
    ),
    dict(
        id="fl3-va-02", section="varc", qtype="mcq", topic="Reading Comprehension",
        difficulty="Hard", passage=P1,
        prompt=(
            "The phrase 'The number has been improved and the world has not' is used to make the point that"
        ),
        options=[
            "a measured quantity can be moved without any change in what it was meant to measure",
            "organisations always prefer cheap methods to effective ones",
            "the staff who start the clock later are acting dishonestly",
            "waiting times are an intrinsically bad measure of hospital performance",
        ],
        answer=0,
        explanation=(
            "The sentence follows the two methods of shortening waiting times and the observation that "
            "the second leaves every patient 'in exactly the same condition as before'. What improved was "
            "the figure, not the care.\n"
            "The passage explicitly denies dishonesty ('This is not fraud'), so the third option is "
            "contradicted. The second overstates one example into a rule about all organisations.\n"
            "Answer: a measured quantity can be moved without change in what it measures."
        ),
        shortcut="When a sentence is offered as an interpretation, check it against the two sentences before it — the example there is the intended referent.",
        trap="Reading it as an accusation of dishonesty, which the passage rules out two sentences earlier.",
    ),
    dict(
        id="fl3-va-03", section="varc", qtype="mcq", topic="Reading Comprehension",
        difficulty="Medium", passage=P1,
        prompt=(
            "According to the passage, the reason organisations build 'a wall of numbers' is that"
        ),
        options=[
            "a claim without a figure is treated as a mere opinion and cannot be defended",
            "numbers are difficult for outsiders to argue with",
            "regulation obliges them to publish performance statistics",
            "publication guarantees that performance will improve",
        ],
        answer=0,
        explanation=(
            "The first paragraph gives the reason directly: 'a claim without a number sounds like an "
            "opinion, and an opinion cannot be defended in a meeting'.\n"
            "Difficulty of argument is offered as a consequence ('That is what makes them so difficult to "
            "argue with'), not the motive. Regulation is never mentioned. The passage denies that "
            "publication guarantees improvement.\n"
            "Answer: a claim without a figure is treated as an opinion and cannot be defended."
        ),
        shortcut="Separate motive from consequence. The passage often states the motive with 'because' and the consequence with 'that is what makes'.",
        trap="Choosing 'difficult to argue with' because the phrase appears near the start, when the question asks why the wall is built.",
    ),
    dict(
        id="fl3-va-04", section="varc", qtype="mcq", topic="Reading Comprehension",
        difficulty="Hard", passage=P1,
        prompt=(
            "The author's argument about publishing a second measure depends on the assumption that"
        ),
        options=[
            "the second measure is not easy to move by the same method that moves the first",
            "the second measure is more accurate than the first",
            "patients return within a month only when care has been adequate",
            "one measure is never sufficient for any purpose",
        ],
        answer=0,
        explanation=(
            "The text says the second measure should be chosen 'because it is hard to move in the same "
            "direction as the first', and that the two together make gaming expensive. That is exactly "
            "the assumption: the measures must not be gameable by one trick.\n"
            "Accuracy is not offered as the criterion, and the return-rate example is illustrative rather "
            "than a claim about patients. The fourth option is stronger than anything claimed.\n"
            "Answer: the second measure is not easy to move by the same method."
        ),
        shortcut="An assumption question asks what must be true for the stated reason to work. Here the stated reason has a 'because' clause in it — use it.",
        trap="Choosing the example (patients returning) rather than the principle the example illustrates.",
    ),
    dict(
        id="fl3-va-05", section="varc", qtype="mcq", topic="Reading Comprehension",
        difficulty="Medium", passage=P1,
        prompt="All of the following are said in the passage EXCEPT:",
        options=[
            "the alternatives to a published number include a private number held by the powerful",
            "a figure that everyone can see will be manipulated by someone",
            "the most accurate measure is the one least likely to be gamed",
            "a published figure is a compressed description that discards information",
        ],
        answer=2,
        explanation=(
            "The passage says a measure is gamed, that the alternative to publishing is a private number, "
            "and that a number is 'a compressed description, and compression always discards'.\n"
            "It never claims accuracy and resistance to gaming run together; in fact paragraph 2 describes "
            "a number that is perfectly accurate and completely gameable.\n"
            "Answer: the assertion that the most accurate measure is the least gameable."
        ),
        shortcut="In EXCEPT questions, look for the option that quietly merges two qualities the passage keeps apart.",
        trap="Accepting the accuracy option because the passage calls numbers accurate; it never links accuracy to resistance to gaming.",
    ),
    dict(
        id="fl3-va-06", section="varc", qtype="mcq", topic="Reading Comprehension",
        difficulty="Hard", passage=P1,
        prompt=(
            "The final paragraph suggests that the most useful question to ask of a published figure is"
        ),
        options=[
            "what it was constructed to leave out, and who gains from that omission",
            "how the figure was calculated and by which department",
            "whether the figure has been independently audited",
            "how the figure compares with the figures of similar organisations",
        ],
        answer=0,
        explanation=(
            "The closing sentence is explicit: 'not whether it is accurate ... but what it has been built "
            "to leave out, and who benefits from the omission'.\n"
            "The other three are reasonable questions in general, but the passage contrasts them with its "
            "own preferred question — accuracy in particular is set aside.\n"
            "Answer: what it was constructed to leave out, and who gains from that omission."
        ),
        shortcut="A 'suggests' question at the end of a passage usually points at the last sentence, where the author states the moral directly.",
        trap="Choosing the audit option because it sounds like good practice, when the passage explicitly sets accuracy aside.",
    ),

    # ===== RC on P2 (Q7-Q12) =====
    dict(
        id="fl3-va-07", section="varc", qtype="mcq", topic="Reading Comprehension",
        difficulty="Medium", passage=P2,
        prompt="The 'disappearance of the edge' refers to the loss of",
        options=[
            "the visible boundary that reminded users the collection was a selection",
            "physical access to buildings and reading rooms",
            "the gatekeeper who decided who might consult the archive",
            "any record of who assembled the collection and why",
        ],
        answer=0,
        explanation=(
            "Paragraph 2 says an archive with a door has a boundary that reminds the user 'that what is "
            "inside is a selection made by someone for some purpose, and that a great deal lies outside'. "
            "A search box has no such reminder.\n"
            "Physical access has widened, which the passage welcomes. The gatekeeper is what digitisation "
            "removed, but the edge is the boundary of the collection, not the person guarding it.\n"
            "Answer: the visible boundary that marked the collection as a selection."
        ),
        shortcut="Find the sentence that uses the same metaphor (door, boundary, edge) and paraphrase it; the answer is usually in that sentence, not in the surrounding argument.",
        trap="Confusing the removal of the gatekeeper with the removal of the boundary — the passage treats them as two different losses.",
    ),
    dict(
        id="fl3-va-08", section="varc", qtype="mcq", topic="Reading Comprehension",
        difficulty="Hard", passage=P2,
        prompt=(
            "The distinction the author draws between a 'gap' and 'nothing' is that"
        ),
        options=[
            "a gap can be seen and investigated, whereas nothing is mistaken for the shape of the world",
            "a gap is an error in the catalogue, whereas nothing is an error in the researcher",
            "a gap occurs in physical archives, whereas nothing occurs in digital ones",
            "a gap is caused by neglect, whereas nothing is caused by censorship",
        ],
        answer=0,
        explanation=(
            "The passage says: 'A gap is something you can see and choose to investigate. Nothing is "
            "simply the shape of the world.'\n"
            "The contrast is about perceptibility and its consequence for the researcher, not about "
            "causes or about physical versus digital archives — the point applies to any screen-only "
            "researcher.\n"
            "Answer: a gap is visible and investigable; nothing passes for the shape of the world."
        ),
        shortcut="When two abstractions are contrasted, look for the sentence that pairs them in one construction; the second half usually carries the consequence.",
        trap="Importing a cause — neglect, censorship — that the passage discusses separately and does not use to define either term.",
    ),
    dict(
        id="fl3-va-09", section="varc", qtype="mcq", topic="Reading Comprehension",
        difficulty="Medium", passage=P2,
        prompt="According to the passage, digitised collections assembled by institutions",
        options=[
            "carry forward the priorities of the institutions that assembled them",
            "tend to include material the institutions once suppressed",
            "are more complete than the physical collections they replace",
            "correct the biases of earlier collectors by adding missing material",
        ],
        answer=0,
        explanation=(
            "Paragraph 3 states that such collections 'inherit the priorities of the institutions that "
            "made them'.\n"
            "The passage says the opposite of completeness, and nothing about correcting bias — that is "
            "what the author wants interfaces to do, not what archives currently do.\n"
            "Answer: they carry forward the priorities of the institutions that assembled them."
        ),
        shortcut="Distinguish what the passage says archives do from what the author wishes they did. Both appear, in that order.",
        trap="Choosing the 'correct the biases' option because it echoes the author's own wish later in the passage.",
    ),
    dict(
        id="fl3-va-10", section="varc", qtype="mcq", topic="Reading Comprehension",
        difficulty="Hard", passage=P2,
        prompt="The author's proposal in the final paragraph is that digital archives should",
        options=[
            "state their limits before presenting any results",
            "return to the practice of requiring users to visit in person",
            "restore the gatekeeper in the form of a login",
            "publish the ranking logic used by their search engines",
        ],
        answer=0,
        explanation=(
            "The last sentence asks for interfaces that say 'this is a selection and not the whole', with "
            "the archive's limits 'stated before the first result rather than buried in a note on method'.\n"
            "The passage opens the final paragraph by refusing a return to the reading room. Ranking logic "
            "is mentioned as something the user cannot inspect, but the proposal is about disclosing "
            "limits, not algorithms.\n"
            "Answer: state their limits before presenting any results."
        ),
        shortcut="Read the sentence after 'It is an argument for' — that clause contains the proposal.",
        trap="Choosing the ranking-logic option, which is a plausible improvement but not the one the final sentence describes.",
    ),
    dict(
        id="fl3-va-11", section="varc", qtype="mcq", topic="Reading Comprehension",
        difficulty="Hard", passage=P2,
        prompt=(
            "Which of the following, if true, would most weaken the author's argument?"
        ),
        options=[
            "Search interfaces that display a prominent statement of the collection's limits are ignored by most users",
            "Physical archives were also assembled selectively by institutions",
            "Digitisation has made rare material available to students in small towns",
            "Search engines rank results by a logic that users find intuitive",
        ],
        answer=0,
        explanation=(
            "The author's proposal rests on the interface's disclosure having an effect on the researcher. "
            "If users ignore such statements, the doorway carried into the screen does no work and the "
            "remedy fails.\n"
            "The second option strengthens the argument, since it extends the point about inherited "
            "priorities. The third is conceded by the author. The fourth concerns ease of use, not the "
            "impression of completeness.\n"
            "Answer: users ignore prominent statements of a collection's limits."
        ),
        shortcut="To weaken a proposal, attack the mechanism it relies on working — here, that a disclosure would actually be noticed.",
        trap="Choosing the option about physical archives, which agrees with the author and therefore strengthens rather than weakens.",
    ),
    dict(
        id="fl3-va-12", section="varc", qtype="mcq", topic="Reading Comprehension",
        difficulty="Medium", passage=P2,
        prompt="The tone of the passage can best be described as",
        options=[
            "measured advocacy",
            "nostalgic lament",
            "neutral description",
            "satirical",
        ],
        answer=0,
        explanation=(
            "The author accepts the benefits of digitisation ('In one respect it has'), refuses a return "
            "to the reading room, and still presses a specific reform. That is advocacy tempered by "
            "concession.\n"
            "There is no lament for the lost reading room, no pretence of neutrality given the repeated "
            "recommendations, and no mockery.\n"
            "Answer: measured advocacy."
        ),
        shortcut="Tone questions turn on concession words. 'None of this is an argument for returning' signals a writer defending a position, not mourning one.",
        trap="Choosing nostalgic lament because the passage dwells on what has been lost — but the author explicitly rejects going back.",
    ),

    # ===== Vocabulary and idiom, 7 =====
    dict(
        id="fl3-va-13", section="varc", qtype="mcq", topic="Vocabulary in Context",
        difficulty="Medium",
        prompt=(
            "The committee's report was _____: it accused the firm of misconduct in a single sentence and "
            "then spent forty pages praising it."
        ),
        options=["inconsonant", "inconsequent", "inconsistent", "inconspicuous"],
        answer=2,
        explanation=(
            "The sentence describes a report that contradicts itself, so the word needed means "
            "self-contradictory: inconsistent.\n"
            "Inconsequent means lacking logical connection or relevance, not self-contradiction. "
            "Inconsonant means not in harmony with something else, which requires a stated second thing. "
            "Inconspicuous means not noticeable, which is the opposite of what a forty-page report is.\n"
            "Answer: inconsistent."
        ),
        shortcut="Test each candidate against the colon: whatever follows the colon must be an example of the blank.",
        trap="Choosing inconsequent because it begins with the same letters and appears in the same register.",
    ),
    dict(
        id="fl3-va-14", section="varc", qtype="mcq", topic="Idioms",
        difficulty="Medium",
        prompt=(
            "When the auditor asked for the missing invoices, the manager ____ and admitted the records had "
            "never been kept."
        ),
        options=[
            "threw in the towel",
            "bit the bullet",
            "buried the hatchet",
            "let the cat out of the bag",
        ],
        answer=0,
        explanation=(
            "'Threw in the towel' means to admit defeat and stop resisting, which fits a manager who stops "
            "defending the records and admits they were never kept.\n"
            "'Bit the bullet' means to endure something painful that must be faced; it fits the facing but "
            "not the admission of defeat. 'Buried the hatchet' means to end a quarrel. 'Let the cat out of "
            "the bag' means to reveal a secret accidentally, which does not fit an admission under direct "
            "questioning.\n"
            "Answer: threw in the towel."
        ),
        shortcut="Match the idiom to the grammatical shape of the sentence: here the manager is surrendering, not revealing.",
        trap="Choosing 'let the cat out of the bag' because an admission sounds like a revelation; the admission was not accidental.",
    ),
    dict(
        id="fl3-va-15", section="varc", qtype="mcq", topic="Vocabulary in Context",
        difficulty="Hard",
        prompt=(
            "The critic's review was so _____ that even the film's defenders quoted it, since it granted "
            "the director's skill while demolishing his judgment."
        ),
        options=["vituperative", "trenchant", "sycophantic", "desultory"],
        answer=1,
        explanation=(
            "The review is quoted even by defenders and is said to grant one thing while demolishing "
            "another: it is incisive and discriminating. Trenchant means vigorous and incisive, "
            "especially of criticism.\n"
            "Vituperative means abusive, which defenders would not quote. Sycophantic means flattering, "
            "which contradicts 'demolishing'. Desultory means lacking a plan, which does not fit a review "
            "careful enough to separate skill from judgment.\n"
            "Answer: trenchant."
        ),
        shortcut="When the sentence supplies a contrast pair (grants X while demolishing Y), the blank must describe precision, not intensity.",
        trap="Choosing vituperative because the review is negative; but abuse would not be quoted by the film's defenders.",
    ),
    dict(
        id="fl3-va-16", section="varc", qtype="mcq", topic="Vocabulary in Context",
        difficulty="Hard",
        prompt=(
            "Her scholarship was ____: she could date a manuscript to within a decade from the pattern of "
            "water damage alone."
        ),
        options=["pedantic", "meticulous", "profligate", "perfunctory"],
        answer=1,
        explanation=(
            "The colon gives the evidence: dating a manuscript from water damage alone requires extreme "
            "care over detail, which is meticulous.\n"
            "Pedantic means over-attentive to formal rules, which is a criticism and does not fit the "
            "admiring example. Profligate means recklessly wasteful. Perfunctory means done without care, "
            "the opposite of the example.\n"
            "Answer: meticulous."
        ),
        shortcut="After a colon, the example decides: pick the word the example is evidence for, not the word it merely resembles.",
        trap="Choosing pedantic because it also concerns detail, but it carries a negative judgement the sentence does not.",
    ),
    dict(
        id="fl3-va-17", section="varc", qtype="mcq", topic="Idioms",
        difficulty="Medium",
        prompt=(
            "The two departments had argued for years, but the joint project forced them to ____ and share "
            "a single budget."
        ),
        options=[
            "bury the hatchet",
            "beat around the bush",
            "cut corners",
            "sit on the fence",
        ],
        answer=0,
        explanation=(
            "'Bury the hatchet' means to end a quarrel and make peace, which is what a joint project after "
            "years of argument requires.\n"
            "To beat around the bush is to avoid the point. To cut corners is to economise improperly. To "
            "sit on the fence is to avoid taking sides. None of these fits ending a dispute in order to "
            "cooperate.\n"
            "Answer: bury the hatchet."
        ),
        shortcut="The sentence gives both the state before (arguing for years) and the action after (sharing a budget); the idiom must bridge them.",
        trap="Choosing 'sit on the fence' because both departments must now agree, but the sentence describes reconciliation, not neutrality.",
    ),
    dict(
        id="fl3-va-18", section="varc", qtype="mcq", topic="Vocabulary in Context",
        difficulty="Hard",
        prompt=(
            "The professor's remarks were ____, offering no conclusion and wandering from anecdote to "
            "anecdote without ever reaching a point."
        ),
        options=["discursive", "discerning", "discrete", "discreet"],
        answer=0,
        explanation=(
            "The sentence describes talk that wanders and never reaches a point: discursive, meaning "
            "digressive and covering a wide field.\n"
            "Discerning means showing good judgement. Discrete means separate and distinct. Discreet means "
            "tactful. None of the three describes rambling.\n"
            "Answer: discursive."
        ),
        shortcut="Four near-identical words: separate them by meaning first, then by fit. Only one means 'rambling'.",
        trap="Choosing discrete because the talk moved from anecdote to anecdote, which sounds like separate items; discrete describes things, not a style of speech.",
    ),
    dict(
        id="fl3-va-19", section="varc", qtype="mcq", topic="Vocabulary in Context",
        difficulty="Hard",
        prompt=(
            "Far from being ____, the new policy was ____: it settled the question so thoroughly that no "
            "one raised it again for a decade."
        ),
        options=[
            "provisional ... decisive",
            "decisive ... provisional",
            "controversial ... contentious",
            "tentative ... equivocal",
        ],
        answer=0,
        explanation=(
            "'Far from being X, it was Y' sets X against Y, and the clause after the colon describes a "
            "settlement so complete that the question died. So Y means conclusive and X means the "
            "opposite: provisional against decisive.\n"
            "The second option reverses them. The third gives two words of similar meaning, which cannot "
            "be set against each other. The fourth gives two words that both mean tentative.\n"
            "Answer: provisional ... decisive."
        ),
        shortcut="In a 'far from being X, it was Y' construction, X and Y must be opposites, and the evidence clause tells you which one Y is.",
        trap="Choosing a pair that is merely negative in tone; both words must oppose each other, not just sound critical.",
    ),

    # ===== Error correction, 5 =====
    dict(
        id="fl3-va-20", section="varc", qtype="mcq", topic="Grammar — Error Correction",
        difficulty="Medium",
        prompt=(
            "Identify the part of the sentence that contains an error. If there is no error, choose "
            "'No error'.\n"
            "(a) Neither the manager nor the clerks / (b) were aware that the file / (c) had been moved to "
            "another department / (d) the previous week. / (e) No error."
        ),
        options=[
            "(e) No error",
            "(b)",
            "(a)",
            "(c)",
        ],
        answer=0,
        explanation=(
            "With 'neither ... nor', the verb agrees with the subject nearer to it. Here that subject is "
            "'the clerks', which is plural, so 'were' is in fact correct.\n"
            "Re-reading the whole sentence, every part is grammatical, so the right choice is 'No error'.\n"
            "Answer: (e) No error."
        ),
        shortcut="For neither/nor and either/or sentences, check the verb against the nearer subject before marking anything wrong.",
        trap="Marking (b) because 'neither' looks singular at the front of the sentence, which is the classic proximity trap.",
    ),
    dict(
        id="fl3-va-21", section="varc", qtype="mcq", topic="Grammar — Error Correction",
        difficulty="Medium",
        prompt=(
            "Identify the part that contains an error. If there is none, choose 'No error'.\n"
            "(a) The report, along with the appendices, / (b) were submitted to the board / (c) before the "
            "deadline / (d) was announced. / (e) No error."
        ),
        options=[
            "(b)",
            "(a)",
            "(c)",
            "(e)",
        ],
        answer=0,
        explanation=(
            "The subject of the sentence is 'The report', which is singular. 'Along with the appendices' "
            "is a parenthetical phrase and does not change the number of the subject, so the verb must be "
            "'was', not 'were'.\n"
            "Answer: (b) — 'were submitted' should be 'was submitted'."
        ),
        shortcut="Phrases such as 'along with', 'as well as' and 'together with' never make a singular subject plural.",
        trap="Making the verb agree with 'appendices', the nearest noun, rather than with 'report', the subject.",
    ),
    dict(
        id="fl3-va-22", section="varc", qtype="mcq", topic="Grammar — Error Correction",
        difficulty="Hard",
        prompt=(
            "Identify the part that contains an error. If there is none, choose 'No error'.\n"
            "(a) Hardly had the results been announced / (b) when the students started / (c) to debate "
            "loudly about / (d) what the pass mark ought to be. / (e) No error."
        ),
        options=[
            "(e) No error",
            "(a)",
            "(b)",
            "(c)",
        ],
        answer=0,
        explanation=(
            "'Hardly had ... when ...' is the correct frame, with the auxiliary inverted before the "
            "subject: 'Hardly had the results been announced when ...'. That is exactly what the sentence "
            "does.\n"
            "The infinitive 'to debate' follows 'started' correctly, and 'what the pass mark ought to be' "
            "is a well-formed clause.\n"
            "Answer: (e) No error."
        ),
        shortcut="Negative openers (hardly, scarcely, no sooner) require inversion — check that first; if it is correct, look for a genuine second error rather than inventing one.",
        trap="Marking (b) by expecting 'than' after 'hardly'; 'than' belongs to 'no sooner', while 'hardly' takes 'when'.",
    ),
    dict(
        id="fl3-va-23", section="varc", qtype="mcq", topic="Grammar — Error Correction",
        difficulty="Hard",
        prompt=(
            "Identify the part that contains an error. If there is none, choose 'No error'.\n"
            "(a) The committee has decided / (b) that the proposal should be reviewed / (c) by an "
            "independent body / (d) before it is being implemented. / (e) No error."
        ),
        options=[
            "(d)",
            "(b)",
            "(c)",
            "(a)",
        ],
        answer=0,
        explanation=(
            "'Before' already places the implementation in the future relative to the review, so the "
            "present simple is required: 'before it is implemented'. The progressive 'is being "
            "implemented' describes something already in progress, which contradicts 'before'.\n"
            "The collective noun 'committee' takes a singular verb in this formal register, so (a) is "
            "correct as written.\n"
            "Answer: (d)."
        ),
        shortcut="Time conjunctions (before, after, when, until) take the present simple for future events, never the progressive.",
        trap="Marking (a) by treating 'committee' as plural, which is possible in British usage but not an error in formal writing.",
    ),
    dict(
        id="fl3-va-24", section="varc", qtype="mcq", topic="Grammar — Error Correction",
        difficulty="Medium",
        prompt=(
            "Identify the part that contains an error. If there is none, choose 'No error'.\n"
            "(a) One of the reasons / (b) for the delay in the project / (c) were the shortage of "
            "cement / (d) during the monsoon. / (e) No error."
        ),
        options=[
            "(c)",
            "(a)",
            "(b)",
            "(e)",
        ],
        answer=0,
        explanation=(
            "The subject is 'One', which is singular. 'Of the reasons' modifies it without changing its "
            "number, so the verb must be 'was'.\n"
            "Answer: (c) — 'were' should be 'was'."
        ),
        shortcut="'One of the ...' takes a singular verb. The plural noun after 'of' is never the subject.",
        trap="Making the verb agree with 'reasons', which sits immediately before it.",
    ),

    # ===== Paragraph completion, 4 =====
    dict(
        id="fl3-va-25", section="varc", qtype="mcq", topic="Paragraph Completion",
        difficulty="Medium",
        prompt=(
            "Choose the sentence that best completes the paragraph.\n"
            "'For thirty years the town's water came from a single well, and for thirty years nobody "
            "questioned its quality. Then a new housing estate was built upstream, and the tests began. "
            "The results were unremarkable for two years. In the third year the nitrate reading crossed "
            "the permitted limit. ______ The council's response was to commission a second laboratory to "
            "repeat the test."
        ),
        options=[
            "What followed was not a decision about water but an argument about whose measurement was correct.",
            "The well was immediately closed and bottled water was supplied to every household.",
            "Nitrates in groundwater are commonly associated with agricultural runoff and septic systems.",
            "Residents had long complained about the taste of the water in summer.",
        ],
        answer=0,
        explanation=(
            "The sentence after the blank describes the council commissioning a second laboratory to "
            "repeat the test, so the blank must set up a dispute about the reliability of the reading.\n"
            "The second option has the well closed, which contradicts the next sentence. The third is "
            "general background that interrupts the narrative. The fourth concerns taste, not the nitrate "
            "reading.\n"
            "Answer: the first option, which recasts the event as an argument about measurement."
        ),
        shortcut="Read the sentence AFTER the blank first. It shows what kind of sentence the gap must set up.",
        trap="Choosing the option that sounds most consequential — closing the well — which the following sentence then contradicts.",
    ),
    dict(
        id="fl3-va-26", section="varc", qtype="mcq", topic="Paragraph Completion",
        difficulty="Hard",
        prompt=(
            "Choose the sentence that best completes the paragraph.\n"
            "'Most of us believe that we read a news report and then form a view. The sequence feels "
            "obvious because that is the order in which the experience presents itself. ______ A reader "
            "who already believes the minister incompetent will find the paragraph about the delayed file "
            "decisive, and will skim the paragraph about the successful appeal."
        ),
        options=[
            "But attention is not distributed evenly across a page, and it is not distributed by the text.",
            "Newspapers have therefore always had a political affiliation of one kind or another.",
            "Reading, unlike listening, allows the reader to pause and reflect.",
            "The same is true of the way we listen to speeches and radio interviews.",
        ],
        answer=0,
        explanation=(
            "The paragraph contrasts the supposed order (read, then judge) with what actually happens, and "
            "the examples show attention going where the reader's prior belief points. The blank must "
            "introduce that selective attention.\n"
            "The second option shifts to editorial politics, which the examples do not illustrate. The "
            "third contradicts the paragraph's emphasis on skimming. The fourth widens the claim in a way "
            "the following sentence cannot support, since the examples are both about reading.\n"
            "Answer: the first option."
        ),
        shortcut="The examples after the gap tell you what the gap must generalise. Both examples are about unequal attention.",
        trap="Choosing the option about pausing to reflect, which reverses the passage's picture of skimming.",
    ),
    dict(
        id="fl3-va-27", section="varc", qtype="mcq", topic="Paragraph Completion",
        difficulty="Hard",
        prompt=(
            "Choose the sentence that best completes the paragraph.\n"
            "'The museum's new wing was designed to be invisible from the street: a low concrete shell "
            "that lets the older building keep its silhouette. Visitors enter through a door cut into the "
            "hillside and find themselves underground, in a gallery lit entirely by wells. ______ The "
            "architecture makes a claim about what a museum is for, and the claim is that it is not for "
            "being seen.'"
        ),
        options=[
            "The effect is disorienting at first, and then strangely liberating.",
            "The wing cost considerably more than originally budgeted.",
            "Many critics have praised the building's energy efficiency.",
            "The older building, by contrast, is a Victorian pile of considerable confidence.",
        ],
        answer=0,
        explanation=(
            "The paragraph moves from description to interpretation: the last sentence reads the "
            "architecture as a claim. The blank must describe the visitor's experience so that the "
            "interpretation lands.\n"
            "Cost and energy efficiency are unrelated to the argument about visibility. The fourth option "
            "returns to description after the visitor has already been placed inside, and it pre-empts the "
            "contrast the final sentence draws.\n"
            "Answer: the first option."
        ),
        shortcut="Identify the paragraph's movement — description, then experience, then interpretation. Start the gap where description has ended.",
        trap="Choosing the Victorian building contrast, which is a real contrast but one the final sentence has already drawn for itself.",
    ),
    dict(
        id="fl3-va-28", section="varc", qtype="mcq", topic="Paragraph Completion",
        difficulty="Medium",
        prompt=(
            "Choose the sentence that best completes the paragraph.\n"
            "'The proposal to ban mobile phones in classrooms is popular with teachers and unpopular with "
            "students, which is a poor guide to whether it will work. The evidence from schools that have "
            "tried it is mixed and comes mostly from schools that wanted it to work. ______ What is "
            "missing is not enthusiasm but a comparison: a school that tried the ban and a school that did "
            "not, measured the same way over the same year.'"
        ),
        options=[
            "The enthusiasm, in other words, has run well ahead of the evidence.",
            "Most parents support the ban as well, according to recent surveys.",
            "Phones are also a distraction during breaks and at mealtimes.",
            "Some schools have found that a partial ban works better than a total one.",
        ],
        answer=0,
        explanation=(
            "The paragraph argues that popularity is a bad guide and that the evidence is one-sided. The "
            "next sentence says the gap is a comparison, not enthusiasm — so the blank should name the "
            "imbalance between enthusiasm and evidence.\n"
            "The second option adds another popularity claim, which repeats the objection rather than "
            "moving past it. The third widens the issue to breaks, which the paragraph is not discussing. "
            "The fourth introduces a design variant before the paragraph has said what the evidence lacks.\n"
            "Answer: the first option."
        ),
        shortcut="Use the 'What is missing is not X but Y' sentence as a calibration: the gap must set up X (enthusiasm) so the next sentence can contrast it with Y.",
        trap="Choosing the partial-ban option, which is a plausible point in the wider debate but arrives before the paragraph has established its evidence claim.",
    ),

    # ===== Multi-blank completion, 6 =====
    dict(
        id="fl3-va-29", section="varc", qtype="mcq", topic="Multi-Blank Completion",
        difficulty="Medium",
        prompt=(
            "Choose the pair of words that best fills the two blanks.\n"
            "'The committee's report was ____ in tone but ____ in substance: it flattered everyone it "
            "mentioned and recommended nothing that would cost anything.'"
        ),
        options=[
            "conciliatory ... negligible",
            "hostile ... substantial",
            "cautious ... radical",
            "generous ... burdensome",
        ],
        answer=0,
        explanation=(
            "The colon explains the two adjectives: flattering everyone gives a conciliatory tone, and "
            "recommending nothing costly gives a negligible substance.\n"
            "The other pairs contradict the evidence: 'hostile' clashes with flattery, 'radical' clashes "
            "with a report that costs nothing, and 'burdensome' is the opposite of costless.\n"
            "Answer: conciliatory ... negligible."
        ),
        shortcut="Treat the colon as the answer key: both adjectives must be examples of what the colon describes.",
        trap="Choosing 'generous ... burdensome' because generous fits flattery, then discovering burdensome contradicts 'nothing that would cost anything'.",
    ),
    dict(
        id="fl3-va-30", section="varc", qtype="mcq", topic="Multi-Blank Completion",
        difficulty="Hard",
        prompt=(
            "Choose the pair of words that best fills the two blanks.\n"
            "'Far from being ____ by the criticism, the author seemed ____ by it: each attack gave her a "
            "fresh occasion to restate and sharpen her argument.'"
        ),
        options=[
            "deterred ... energised",
            "encouraged ... deflated",
            "irritated ... silenced",
            "deflated ... deterred",
        ],
        answer=0,
        explanation=(
            "'Far from being X, she seemed Y', and the clause after the colon says each attack helped her "
            "restate and sharpen her argument — so Y is energised and X is its opposite, deterred.\n"
            "The second pair reverses the logic; the third would have her both irritated and silenced, "
            "which the colon contradicts; the fourth gives two words of similar meaning, which cannot be "
            "set against each other.\n"
            "Answer: deterred ... energised."
        ),
        shortcut="In 'far from X, Y' the two words must oppose each other. Check the opposition first, then check the fit.",
        trap="Choosing the pair that sounds earnest — 'deflated ... deterred' — without noticing that the two words mean the same thing.",
    ),
    dict(
        id="fl3-va-31", section="varc", qtype="mcq", topic="Multi-Blank Completion",
        difficulty="Hard",
        prompt=(
            "Choose the pair of words that best fills the two blanks.\n"
            "'The scheme was ____ in design and ____ in execution: the plan itself was elegant, but the "
            "people running it had neither the money nor the authority to carry it out.'"
        ),
        options=[
            "sound ... deficient",
            "flawed ... excellent",
            "ambitious ... cautious",
            "modest ... extravagant",
        ],
        answer=0,
        explanation=(
            "The colon sets up the contrast: the plan was elegant, but the execution lacked money and "
            "authority. So the design was sound and the execution deficient.\n"
            "The second pair inverts the contrast; the third pairs ambition with caution, neither of which "
            "the colon supports; the fourth contradicts 'elegant' and 'neither the money'.\n"
            "Answer: sound ... deficient."
        ),
        shortcut="Map the two clauses after the colon onto the two blanks in the same order: elegance to design, lack of resources to execution.",
        trap="Choosing 'ambitious ... cautious' because a plan with money problems sounds over-ambitious, though the passage praises the design.",
    ),
    dict(
        id="fl3-va-32", section="varc", qtype="mcq", topic="Multi-Blank Completion",
        difficulty="Medium",
        prompt=(
            "Choose the pair of words that best fills the two blanks.\n"
            "'The historian is ____ about her sources precisely because she is ____ about her "
            "conclusions: the more careful she is with the evidence, the more willing she is to state what "
            "it shows.'"
        ),
        options=[
            "fastidious ... confident",
            "careless ... doubtful",
            "dismissive ... certain",
            "anxious ... hesitant",
        ],
        answer=0,
        explanation=(
            "The clause after the colon says that care with evidence produces willingness to state "
            "conclusions. So the first blank means scrupulous (fastidious) and the second means "
            "confident.\n"
            "'Careless' contradicts 'precisely because'. 'Dismissive ... certain' pairs certainty with "
            "contempt for evidence, which is the opposite of the claim. 'Anxious ... hesitant' makes care "
            "produce hesitation, which reverses the colon.\n"
            "Answer: fastidious ... confident."
        ),
        shortcut="The 'precisely because' construction tells you the two blanks are causally linked in the direction the colon states.",
        trap="Choosing 'anxious ... hesitant' because both sound scholar-like, while reversing the causal claim.",
    ),
    dict(
        id="fl3-va-33", section="varc", qtype="mcq", topic="Multi-Blank Completion",
        difficulty="Hard",
        prompt=(
            "Choose the pair of words that best fills the two blanks.\n"
            "'The evidence was ____ rather than ____: it did not settle the question, but it narrowed the "
            "range of answers that could sensibly be given.'"
        ),
        options=[
            "suggestive ... conclusive",
            "conclusive ... suggestive",
            "spurious ... reliable",
            "copious ... scattered",
        ],
        answer=0,
        explanation=(
            "The colon says the evidence did not settle the question but narrowed the possibilities. That "
            "is suggestive rather than conclusive.\n"
            "The second pair inverts the two. 'Spurious ... reliable' makes the evidence worthless, which "
            "contradicts the narrowing. 'Copious ... scattered' describes quantity and arrangement, not "
            "the power to settle.\n"
            "Answer: suggestive ... conclusive."
        ),
        shortcut="Where the colon gives what the thing is NOT, the blank order is fixed: the first word takes the weaker role the colon describes.",
        trap="Choosing the inverted pair by reading 'rather than' as if it preserved the original order.",
    ),
    dict(
        id="fl3-va-34", section="varc", qtype="mcq", topic="Multi-Blank Completion",
        difficulty="Medium",
        prompt=(
            "Choose the pair of words that best fills the two blanks.\n"
            "'Her style is ____ to the point of ____: every subordinate clause is cut, and the reader is "
            "left to supply the connections.'"
        ),
        options=[
            "spare ... austerity",
            "ornate ... excess",
            "plain ... clarity",
            "terse ... verbosity",
        ],
        answer=0,
        explanation=(
            "Cutting every subordinate clause produces a spare style, and taking it to an extreme is "
            "austerity. The second word must follow from the first to an extreme degree.\n"
            "'Ornate' contradicts the cutting. 'Plain ... clarity' does not describe an extreme at all. "
            "'Terse ... verbosity' pairs a word with its own opposite.\n"
            "Answer: spare ... austerity."
        ),
        shortcut="'To the point of X' requires X to be the same quality carried to excess, not a different quality.",
        trap="Choosing 'terse ... verbosity' by liking 'terse' and missing that the second word reverses it.",
    ),

    # ===== Conversation analysis, 6, on one shared caselet =====
    dict(
        id="fl3-va-35", section="varc", qtype="mcq", topic="Conversation Analysis",
        difficulty="Hard",
        passage=(
            "The following exchange is between two members of a school's admissions committee.\n\n"
            "Meera: We have four hundred applications for sixty places and three weeks to read them. I "
            "propose we score each file on the two criteria we agreed in March and ignore everything else.\n"
            "Arun: That is exactly what worries me. The criteria we agreed in March were designed for a "
            "shortlist of a hundred, not for cutting four hundred down to sixty.\n"
            "Meera: They are the same criteria. Whether you apply them to four hundred or a hundred, they "
            "measure the same things.\n"
            "Arun: They measure the same things, yes. But at four hundred the marginal file decides whether "
            "it is read carefully at all. We will be deciding which files to read with the time we have "
            "left, and that decision is not in the criteria.\n"
            "Meera: Then we should read in a fixed order and stop when the places are filled.\n"
            "Arun: A fixed order by what? By surname? Every year we would be favouring one part of the "
            "alphabet. By date of receipt? We would favour the cautious. There is no neutral order.\n"
            "Meera: There is no neutral order, agreed. But there is a transparent one, and a transparent "
            "one can be defended.\n"
            "Arun: Defended to whom? A family whose file was never opened will not be comforted by our "
            "transparency about why.\n"
            "Meera: They will be less comforted by our silence, and silence is what we will have if we "
            "pretend the criteria can do work they cannot."
        ),
        prompt=(
            "The disagreement between Meera and Arun is fundamentally about"
        ),
        options=[
            "whether the criteria agreed in March are suitable when the number of files is large",
            "whether the school should admit sixty students or a different number",
            "whether surname is a fairer ordering than date of receipt",
            "whether transparency matters in admissions at all",
        ],
        answer=0,
        explanation=(
            "Arun's objection is that criteria designed for a shortlist of a hundred do different work "
            "when cutting four hundred to sixty, because the marginal file decides whether it is read. "
            "Meera insists the criteria measure the same things either way.\n"
            "The number of places is fixed at sixty and never disputed. The ordering method is raised "
            "only as evidence within Arun's argument. Both speakers value transparency; they disagree "
            "about what it achieves.\n"
            "Answer: whether the criteria are suitable when the number of files is large."
        ),
        shortcut="Identify what each speaker is defending and what each is attacking; the disagreement is the intersection, not either speaker's pet point.",
        trap="Choosing the surname question, which is vivid but is an example Arun uses, not the subject of the dispute.",
    ),
    dict(
        id="fl3-va-36", section="varc", qtype="mcq", topic="Conversation Analysis",
        difficulty="Hard",
        passage=(
            "The following exchange is between two members of a school's admissions committee.\n\n"
            "Meera: We have four hundred applications for sixty places and three weeks to read them. I "
            "propose we score each file on the two criteria we agreed in March and ignore everything else.\n"
            "Arun: That is exactly what worries me. The criteria we agreed in March were designed for a "
            "shortlist of a hundred, not for cutting four hundred down to sixty.\n"
            "Meera: They are the same criteria. Whether you apply them to four hundred or a hundred, they "
            "measure the same things.\n"
            "Arun: They measure the same things, yes. But at four hundred the marginal file decides whether "
            "it is read carefully at all. We will be deciding which files to read with the time we have "
            "left, and that decision is not in the criteria.\n"
            "Meera: Then we should read in a fixed order and stop when the places are filled.\n"
            "Arun: A fixed order by what? By surname? Every year we would be favouring one part of the "
            "alphabet. By date of receipt? We would favour the cautious. There is no neutral order.\n"
            "Meera: There is no neutral order, agreed. But there is a transparent one, and a transparent "
            "one can be defended.\n"
            "Arun: Defended to whom? A family whose file was never opened will not be comforted by our "
            "transparency about why.\n"
            "Meera: They will be less comforted by our silence, and silence is what we will have if we "
            "pretend the criteria can do work they cannot."
        ),
        prompt=(
            "Arun's remark 'that decision is not in the criteria' is best understood as claiming that"
        ),
        options=[
            "the act of deciding which files to read carefully is itself a selection that the criteria do not govern",
            "the criteria contain an error that should be corrected before they are used",
            "the committee should abandon the criteria altogether and use intuition",
            "the criteria were never formally agreed and so cannot be relied on",
        ],
        answer=0,
        explanation=(
            "Arun concedes that the criteria measure the same things, then points out that with four "
            "hundred files the committee must also decide how much attention each file receives — a "
            "decision the criteria do not address.\n"
            "He does not allege an error, propose abandoning the criteria, or dispute that they were agreed "
            "in March.\n"
            "Answer: the allocation of attention is itself a selection the criteria do not govern."
        ),
        shortcut="When a speaker concedes a point before making an objection ('They measure the same things, yes. But ...'), the objection is the argument.",
        trap="Reading the sentence as an attack on the criteria's accuracy, when Arun has just accepted that they measure the same things.",
    ),
    dict(
        id="fl3-va-37", section="varc", qtype="mcq", topic="Conversation Analysis",
        difficulty="Medium",
        passage=(
            "The following exchange is between two members of a school's admissions committee.\n\n"
            "Meera: We have four hundred applications for sixty places and three weeks to read them. I "
            "propose we score each file on the two criteria we agreed in March and ignore everything else.\n"
            "Arun: That is exactly what worries me. The criteria we agreed in March were designed for a "
            "shortlist of a hundred, not for cutting four hundred down to sixty.\n"
            "Meera: They are the same criteria. Whether you apply them to four hundred or a hundred, they "
            "measure the same things.\n"
            "Arun: They measure the same things, yes. But at four hundred the marginal file decides whether "
            "it is read carefully at all. We will be deciding which files to read with the time we have "
            "left, and that decision is not in the criteria.\n"
            "Meera: Then we should read in a fixed order and stop when the places are filled.\n"
            "Arun: A fixed order by what? By surname? Every year we would be favouring one part of the "
            "alphabet. By date of receipt? We would favour the cautious. There is no neutral order.\n"
            "Meera: There is no neutral order, agreed. But there is a transparent one, and a transparent "
            "one can be defended.\n"
            "Arun: Defended to whom? A family whose file was never opened will not be comforted by our "
            "transparency about why.\n"
            "Meera: They will be less comforted by our silence, and silence is what we will have if we "
            "pretend the criteria can do work they cannot."
        ),
        prompt="Meera's final remark concedes that Arun is right about which point?",
        options=[
            "that there is no neutral order in which the files can be read",
            "that the criteria were designed for a shortlist of a hundred",
            "that a family whose file was never read cannot be comforted",
            "that transparency is not worth defending",
        ],
        answer=0,
        explanation=(
            "Her words are 'There is no neutral order, agreed'. That is the concession, made before she "
            "turns to the defence she prefers: a transparent order.\n"
            "She never accepts that the criteria were designed for a hundred files, or that unread "
            "families can be comforted. She argues transparency is worth defending, so the last option is "
            "the opposite of her position.\n"
            "Answer: that there is no neutral order."
        ),
        shortcut="A concession is signalled by 'agreed', 'granted', 'true' or a corrected restatement. Locate the explicit marker.",
        trap="Treating her whole final speech as a concession, when only its first clause concedes and the rest argues.",
    ),
    dict(
        id="fl3-va-38", section="varc", qtype="mcq", topic="Conversation Analysis",
        difficulty="Medium",
        passage=(
            "The following exchange is between two members of a school's admissions committee.\n\n"
            "Meera: We have four hundred applications for sixty places and three weeks to read them. I "
            "propose we score each file on the two criteria we agreed in March and ignore everything else.\n"
            "Arun: That is exactly what worries me. The criteria we agreed in March were designed for a "
            "shortlist of a hundred, not for cutting four hundred down to sixty.\n"
            "Meera: They are the same criteria. Whether you apply them to four hundred or a hundred, they "
            "measure the same things.\n"
            "Arun: They measure the same things, yes. But at four hundred the marginal file decides whether "
            "it is read carefully at all. We will be deciding which files to read with the time we have "
            "left, and that decision is not in the criteria.\n"
            "Meera: Then we should read in a fixed order and stop when the places are filled.\n"
            "Arun: A fixed order by what? By surname? Every year we would be favouring one part of the "
            "alphabet. By date of receipt? We would favour the cautious. There is no neutral order.\n"
            "Meera: There is no neutral order, agreed. But there is a transparent one, and a transparent "
            "one can be defended.\n"
            "Arun: Defended to whom? A family whose file was never opened will not be comforted by our "
            "transparency about why.\n"
            "Meera: They will be less comforted by our silence, and silence is what we will have if we "
            "pretend the criteria can do work they cannot."
        ),
        prompt="Which pair best describes the two speakers' underlying assumptions?",
        options=[
            "Meera assumes disclosed procedure is legitimate; Arun assumes legitimacy depends on the outcome for each family",
            "Meera assumes criteria are unnecessary; Arun assumes they are essential",
            "Both assume the criteria were badly designed in March",
            "Meera assumes families read the school's procedures; Arun assumes they do not",
        ],
        answer=0,
        explanation=(
            "Meera defends a transparent order on the ground that it can be defended to people, which "
            "treats disclosure as the source of legitimacy. Arun answers 'Defended to whom?' and points at "
            "the family whose file was never opened, which measures legitimacy by what each family "
            "actually received.\n"
            "Meera treats the criteria as valuable, so the second option is reversed. Neither says the "
            "criteria were badly designed — Arun's point is about scale. Nothing is said about whether "
            "families read procedures.\n"
            "Answer: the first option."
        ),
        shortcut="For an assumptions question on a dialogue, ask what each speaker treats as the final court of appeal — procedure or consequence.",
        trap="Choosing the option about the criteria being badly designed, which was Arun's opening worry but not his settled position.",
    ),
    dict(
        id="fl3-va-39", section="varc", qtype="mcq", topic="Conversation Analysis",
        difficulty="Hard",
        passage=(
            "The following exchange is between two members of a school's admissions committee.\n\n"
            "Meera: We have four hundred applications for sixty places and three weeks to read them. I "
            "propose we score each file on the two criteria we agreed in March and ignore everything else.\n"
            "Arun: That is exactly what worries me. The criteria we agreed in March were designed for a "
            "shortlist of a hundred, not for cutting four hundred down to sixty.\n"
            "Meera: They are the same criteria. Whether you apply them to four hundred or a hundred, they "
            "measure the same things.\n"
            "Arun: They measure the same things, yes. But at four hundred the marginal file decides whether "
            "it is read carefully at all. We will be deciding which files to read with the time we have "
            "left, and that decision is not in the criteria.\n"
            "Meera: Then we should read in a fixed order and stop when the places are filled.\n"
            "Arun: A fixed order by what? By surname? Every year we would be favouring one part of the "
            "alphabet. By date of receipt? We would favour the cautious. There is no neutral order.\n"
            "Meera: There is no neutral order, agreed. But there is a transparent one, and a transparent "
            "one can be defended.\n"
            "Arun: Defended to whom? A family whose file was never opened will not be comforted by our "
            "transparency about why.\n"
            "Meera: They will be less comforted by our silence, and silence is what we will have if we "
            "pretend the criteria can do work they cannot."
        ),
        prompt=(
            "Which of the following would Meera most likely accept as a criticism of her position?"
        ),
        options=[
            "A transparent order does not by itself make the selection it produces fair to those it excludes",
            "Reading four hundred files in three weeks is impossible",
            "The criteria agreed in March should be revised",
            "Selection committees should not exist",
        ],
        answer=0,
        explanation=(
            "Meera's own final sentence distinguishes transparency from doing the criteria' work, and she "
            "defends transparency as the best available thing rather than as fairness itself. She would "
            "therefore have to accept that transparency alone does not settle fairness — that is Arun's "
            "point in substance.\n"
            "She has committed to reading the files, so she cannot concede impossibility. She never says "
            "the criteria should not be revised. Abolishing committees is outside the argument.\n"
            "Answer: the first option."
        ),
        shortcut="To find what a speaker would concede, look for the position they defend most weakly — usually an aspiration they state without evidence.",
        trap="Choosing the option about revising the criteria, which sounds conciliatory but contradicts her insistence that the criteria are serviceable.",
    ),
    dict(
        id="fl3-va-40", section="varc", qtype="mcq", topic="Conversation Analysis",
        difficulty="Medium",
        passage=(
            "The following exchange is between two members of a school's admissions committee.\n\n"
            "Meera: We have four hundred applications for sixty places and three weeks to read them. I "
            "propose we score each file on the two criteria we agreed in March and ignore everything else.\n"
            "Arun: That is exactly what worries me. The criteria we agreed in March were designed for a "
            "shortlist of a hundred, not for cutting four hundred down to sixty.\n"
            "Meera: They are the same criteria. Whether you apply them to four hundred or a hundred, they "
            "measure the same things.\n"
            "Arun: They measure the same things, yes. But at four hundred the marginal file decides whether "
            "it is read carefully at all. We will be deciding which files to read with the time we have "
            "left, and that decision is not in the criteria.\n"
            "Meera: Then we should read in a fixed order and stop when the places are filled.\n"
            "Arun: A fixed order by what? By surname? Every year we would be favouring one part of the "
            "alphabet. By date of receipt? We would favour the cautious. There is no neutral order.\n"
            "Meera: There is no neutral order, agreed. But there is a transparent one, and a transparent "
            "one can be defended.\n"
            "Arun: Defended to whom? A family whose file was never opened will not be comforted by our "
            "transparency about why.\n"
            "Meera: They will be less comforted by our silence, and silence is what we will have if we "
            "pretend the criteria can do work they cannot."
        ),
        prompt="The exchange as a whole is best summarised as",
        options=[
            "a disagreement that narrows to the question of what transparency can accomplish",
            "a disagreement resolved in Meera's favour by her final remark",
            "an agreement that the criteria are adequate, followed by a discussion of ordering",
            "a debate about whether sixty places is the right number",
        ],
        answer=0,
        explanation=(
            "The two begin far apart — Meera wanting to apply the criteria, Arun worried about scale. "
            "Arun's objection forces Meera to propose an ordering, Arun shows no ordering is neutral, "
            "Meera concedes and falls back on transparency, and the final exchange is about what "
            "transparency achieves. The area of dispute has narrowed.\n"
            "Nothing is resolved in her favour; Arun's last line is a question, not a concession. The "
            "criteria's adequacy is never agreed. The number sixty is never discussed.\n"
            "Answer: the first option."
        ),
        shortcut="Track the topic at the start and the topic at the end. A summary must describe the movement between them.",
        trap="Choosing the 'resolved in Meera's favour' option, because she speaks last; speaking last is not winning.",
    ),

    # ===== Para jumbles, 5, typed =====
    dict(
        id="fl3-va-41", section="varc", qtype="sa", topic="Para Jumble",
        difficulty="Hard",
        prompt=(
            "The five sentences below form a paragraph when arranged in the correct order. Type the order as "
            "a string of digits, for example 21435.\n"
            "(1) The consequence is that the person who is best at the test is not always the person best "
            "at the job.\n"
            "(2) A test measures whatever it is possible to measure in a room, at a fixed time, with a "
            "pencil.\n"
            "(3) This is not a scandal; it is a property of every instrument.\n"
            "(4) Most employers know this, and most use the test anyway, because the alternative is an "
            "interview.\n"
            "(5) What is possible to measure in a room is a narrow slice of what the job requires."
        ),
        answerText="25413",
        explanation=(
            "Sentence 2 introduces the test and what it measures, and sentence 5 names the limitation of "
            "that. Sentence 4 draws the consequence, and 'This is not a scandal' in 3 refers back to that "
            "consequence.\n"
            "Sentence 1 then generalises from the whole argument to the mismatch between test performance "
            "and job performance — but note that 1 must follow 4, since 4's 'the test anyway' needs the "
            "test to have been established as imperfect.\n"
            "Reading the order 2, 5, 4, 1, 3: the test, its limit, why it is used, the consequence, and the "
            "refusal to call that a scandal.\n"
            "Answer: 25413."
        ),
        shortcut=(
            "Find the sentence that must come last: 3 is a defensive aside ('This is not a scandal') that "
            "closes a line of argument rather than opening one."
        ),
        trap="Putting 1 immediately after 5, since both are about the narrowness of the test — but 1's "
              "'consequence' needs the decision described in 4.",
    ),
    dict(
        id="fl3-va-42", section="varc", qtype="sa", topic="Para Jumble",
        difficulty="Hard",
        prompt=(
            "The five sentences below form a paragraph when arranged in the correct order. Type the order as "
            "a string of digits, for example 21435.\n"
            "(1) A map that showed every street would be unusable at the scale of a country.\n"
            "(2) Cartographers call this generalisation, and it is not a defect.\n"
            "(3) Every map, of necessity, leaves things out.\n"
            "(4) The skill lies in choosing what to leave out, and in saying so on the map itself.\n"
            "(5) It is a condition of the map being read at all."
        ),
        answerText="31254",
        explanation=(
            "Sentence 3 is the general claim that opens the paragraph. Sentence 1 gives the illustration "
            "of it, and sentence 2 names the practice the illustration has just shown.\n"
            "Sentence 5 explains why 2 says it is not a defect — it is a condition of legibility. "
            "Sentence 4 then moves to the practical conclusion about skill and disclosure.\n"
            "The order is 3, 1, 2, 5, 4.\n"
            "Answer: 31254."
        ),
        shortcut=(
            "'It' in 5 and 'this' in 2 both need a preceding noun phrase: 2's 'generalisation' and the "
            "omission it describes must already be on the page."
        ),
        trap="Putting 4 before 5, which strands the explanation of why generalisation is necessary.",
    ),
    dict(
        id="fl3-va-43", section="varc", qtype="sa", topic="Para Jumble",
        difficulty="Medium",
        prompt=(
            "The five sentences below form a paragraph when arranged in the correct order. Type the order as "
            "a string of digits, for example 21435.\n"
            "(1) The library extended its hours and the complaints fell by half.\n"
            "(2) Nobody had asked the students what they wanted.\n"
            "(3) When they were finally asked, the answer was not longer hours but quieter ones.\n"
            "(4) The improvement was real enough, and it was measured carefully.\n"
            "(5) It was also, in a sense, an answer to a question nobody had put to the people it "
            "concerned."
        ),
        answerText="14253",
        explanation=(
            "Sentence 1 reports the change and its effect. Sentence 4 comments that the effect was real "
            "and measured, and sentence 5 adds the reservation with 'It was also'.\n"
            "Sentence 2 states what had not been done, and sentence 3 gives what the students actually "
            "said when asked — which must follow 2, since 'finally asked' depends on 'nobody had asked'.\n"
            "The order is 1, 4, 2, 5, 3 — with 5's 'a question nobody had put' leading naturally into 2's "
            "statement that nobody had asked.\n"
            "Answer: 14253."
        ),
        shortcut=(
            "Pairs with a tight lexical link go together: 'nobody had asked' (2) and 'finally asked' (3); "
            "'it was also' (5) and the evaluation in 4."
        ),
        trap="Opening with 2, which reads like a topic sentence but leaves 'finally asked' and 'the "
              "improvement' without antecedents.",
    ),
    dict(
        id="fl3-va-44", section="varc", qtype="sa", topic="Para Jumble",
        difficulty="Medium",
        prompt=(
            "The five sentences below form a paragraph when arranged in the correct order. Type the order as "
            "a string of digits, for example 21435.\n"
            "(1) A prediction that cannot fail is not a prediction.\n"
            "(2) The theory was defended so flexibly that every observation confirmed it.\n"
            "(3) This is why the most persuasive theories are sometimes the least useful.\n"
            "(4) When a result went against it, an auxiliary assumption was adjusted until it did not.\n"
            "(5) Persuasion and testability, it turns out, pull in opposite directions here."
        ),
        answerText="24153",
        explanation=(
            "Sentence 2 states the situation and sentence 4 gives the mechanism ('When a result went "
            "against it...'), which must follow it.\n"
            "Sentence 1 draws the principle from that example, and sentence 5 extends the principle to the "
            "tension between persuasion and testability. Sentence 3 closes by applying it.\n"
            "The order is 2, 4, 1, 5, 3.\n"
            "Answer: 24153."
        ),
        shortcut=(
            "An abstract principle (1) normally follows the concrete example (2, 4) that motivates it, not "
            "the other way round."
        ),
        trap="Opening with 1, the general principle, which then has nothing to explain.",
    ),
    dict(
        id="fl3-va-45", section="varc", qtype="sa", topic="Para Jumble",
        difficulty="Hard",
        prompt=(
            "The five sentences below form a paragraph when arranged in the correct order. Type the order as "
            "a string of digits, for example 21435.\n"
            "(1) Two colleagues disagree about a figure and spend an hour reconciling their spreadsheets.\n"
            "(2) They discover that they were measuring different things, and the disagreement dissolves.\n"
            "(3) Most disputes about numbers are not disputes about arithmetic.\n"
            "(4) The hour was not wasted, but it was not spent on the problem either.\n"
            "(5) It was spent discovering what the problem was."
        ),
        answerText="31245",
        explanation=(
            "Sentence 3 states the claim the rest illustrates. Sentences 1 and 2 give the anecdote that "
            "demonstrates it. Sentence 4 comments on the hour, and sentence 5 completes 4's contrast with "
            "'It was spent ...'.\n"
            "The order is 3, 1, 2, 4, 5.\n"
            "Answer: 31245."
        ),
        shortcut=(
            "4 and 5 form a fixed pair: 'not X, but Y' with 'It was spent' continuing the same sentence "
            "structure. Find that pair and the rest follows."
        ),
        trap="Putting 4 straight after 1, before the resolution in 2 — but 4's 'the hour' refers to the "
              "hour that ends with the discovery.",
    ),
]

WITHDRAWN = set()


# Option order is permuted by _opts (salt 10) so no slot is favoured,
# and the positional wording inside each explanation is rewritten to match.
ITEMS = [
    dict(
        id='fl3-va-01',
        section='varc',
        qtype='mcq',
        topic='Reading Comprehension',
        difficulty='Hard',
        passage='Every organisation that wishes to be taken seriously eventually builds a wall of numbers. The numbers are not lies. That is what makes them so difficult to argue with. A hospital that reports its waiting times, a school that publishes its results, a police force that counts its stop-and-search incidents: each has chosen something real to measure, and each has thereby chosen everything else to ignore. The wall is not built to deceive the public. It is built because a claim without a number sounds like an opinion, and an opinion cannot be defended in a meeting.\n\nThe trouble begins when the number stops being a description and becomes a target. A figure that everyone can see is a figure that everyone will try to move, and the cheapest way to move it is rarely the way that improves the thing being measured. Waiting times can be shortened by hiring more staff; they can also be shortened by starting the clock later, when the patient has already been seen by a triage nurse. The second method is faster, cheaper, and leaves every patient in exactly the same condition as before. This is not fraud. Nobody has written down a false entry. The number has been improved and the world has not.\n\nCritics of measurement often conclude from this that we should measure less. That conclusion does not follow. The choice is not between counting and not counting; it is between counting something and counting nothing, and the alternatives to a published number are not innocence but a private number held by whoever has the power to keep it private. The honest response to a corrupted measure is a second measure, chosen because it is hard to move in the same direction as the first. A hospital that publishes waiting times and also publishes the proportion of patients who return within a month has made gaming expensive, because the two numbers cannot be improved together by the same trick.\n\nWhat this demands is a certain humility about what a number is. It is a compressed description, and compression always discards. The question worth asking of any published figure is not whether it is accurate, which it usually is, but what it has been built to leave out, and who benefits from the omission.',
        prompt="The author's attitude to the practice of publishing numbers is best described as",
        options=['outright rejection: numbers inevitably mislead those who read them', 'indifference: measurement neither helps nor harms the organisations that adopt it', 'enthusiasm: a published figure is always an improvement on an opinion', 'qualified acceptance: the practice is sound, but measures must be designed against gaming'],
        answer=3,
        explanation="The writer says the numbers are 'not lies' and that the alternative to counting is a private number in the hands of whoever can keep it private — that is acceptance.\nBut paragraph 2 shows how a published figure gets gamed, and paragraph 3 asks for a second, hard-to-move measure. That is the qualification.\nOutright rejection is explicitly refused ('That conclusion does not follow'), and enthusiasm ignores paragraph 2.\nAnswer: qualified acceptance.",
        shortcut="Locate the sentence where the author refuses the strongest criticism. A 'does not follow' usually marks the point at which the author accepts the evidence but rejects the conclusion.",
        trap="Choosing outright rejection because paragraph 2 is vivid, and mistaking the vividness of criticism for the author's own position.",
    ),
    dict(
        id='fl3-va-02',
        section='varc',
        qtype='mcq',
        topic='Reading Comprehension',
        difficulty='Hard',
        passage='Every organisation that wishes to be taken seriously eventually builds a wall of numbers. The numbers are not lies. That is what makes them so difficult to argue with. A hospital that reports its waiting times, a school that publishes its results, a police force that counts its stop-and-search incidents: each has chosen something real to measure, and each has thereby chosen everything else to ignore. The wall is not built to deceive the public. It is built because a claim without a number sounds like an opinion, and an opinion cannot be defended in a meeting.\n\nThe trouble begins when the number stops being a description and becomes a target. A figure that everyone can see is a figure that everyone will try to move, and the cheapest way to move it is rarely the way that improves the thing being measured. Waiting times can be shortened by hiring more staff; they can also be shortened by starting the clock later, when the patient has already been seen by a triage nurse. The second method is faster, cheaper, and leaves every patient in exactly the same condition as before. This is not fraud. Nobody has written down a false entry. The number has been improved and the world has not.\n\nCritics of measurement often conclude from this that we should measure less. That conclusion does not follow. The choice is not between counting and not counting; it is between counting something and counting nothing, and the alternatives to a published number are not innocence but a private number held by whoever has the power to keep it private. The honest response to a corrupted measure is a second measure, chosen because it is hard to move in the same direction as the first. A hospital that publishes waiting times and also publishes the proportion of patients who return within a month has made gaming expensive, because the two numbers cannot be improved together by the same trick.\n\nWhat this demands is a certain humility about what a number is. It is a compressed description, and compression always discards. The question worth asking of any published figure is not whether it is accurate, which it usually is, but what it has been built to leave out, and who benefits from the omission.',
        prompt="The phrase 'The number has been improved and the world has not' is used to make the point that",
        options=['the staff who start the clock later are acting dishonestly', 'a measured quantity can be moved without any change in what it was meant to measure', 'waiting times are an intrinsically bad measure of hospital performance', 'organisations always prefer cheap methods to effective ones'],
        answer=1,
        explanation="The sentence follows the two methods of shortening waiting times and the observation that the second leaves every patient 'in exactly the same condition as before'. What improved was the figure, not the care.\nThe passage explicitly denies dishonesty ('This is not fraud'), so the first option is contradicted. The second overstates one example into a rule about all organisations.\nAnswer: a measured quantity can be moved without change in what it measures.",
        shortcut='When a sentence is offered as an interpretation, check it against the two sentences before it — the example there is the intended referent.',
        trap='Reading it as an accusation of dishonesty, which the passage rules out two sentences earlier.',
    ),
    dict(
        id='fl3-va-03',
        section='varc',
        qtype='mcq',
        topic='Reading Comprehension',
        difficulty='Medium',
        passage='Every organisation that wishes to be taken seriously eventually builds a wall of numbers. The numbers are not lies. That is what makes them so difficult to argue with. A hospital that reports its waiting times, a school that publishes its results, a police force that counts its stop-and-search incidents: each has chosen something real to measure, and each has thereby chosen everything else to ignore. The wall is not built to deceive the public. It is built because a claim without a number sounds like an opinion, and an opinion cannot be defended in a meeting.\n\nThe trouble begins when the number stops being a description and becomes a target. A figure that everyone can see is a figure that everyone will try to move, and the cheapest way to move it is rarely the way that improves the thing being measured. Waiting times can be shortened by hiring more staff; they can also be shortened by starting the clock later, when the patient has already been seen by a triage nurse. The second method is faster, cheaper, and leaves every patient in exactly the same condition as before. This is not fraud. Nobody has written down a false entry. The number has been improved and the world has not.\n\nCritics of measurement often conclude from this that we should measure less. That conclusion does not follow. The choice is not between counting and not counting; it is between counting something and counting nothing, and the alternatives to a published number are not innocence but a private number held by whoever has the power to keep it private. The honest response to a corrupted measure is a second measure, chosen because it is hard to move in the same direction as the first. A hospital that publishes waiting times and also publishes the proportion of patients who return within a month has made gaming expensive, because the two numbers cannot be improved together by the same trick.\n\nWhat this demands is a certain humility about what a number is. It is a compressed description, and compression always discards. The question worth asking of any published figure is not whether it is accurate, which it usually is, but what it has been built to leave out, and who benefits from the omission.',
        prompt="According to the passage, the reason organisations build 'a wall of numbers' is that",
        options=['numbers are difficult for outsiders to argue with', 'a claim without a figure is treated as a mere opinion and cannot be defended', 'regulation obliges them to publish performance statistics', 'publication guarantees that performance will improve'],
        answer=1,
        explanation="The first paragraph gives the reason directly: 'a claim without a number sounds like an opinion, and an opinion cannot be defended in a meeting'.\nDifficulty of argument is offered as a consequence ('That is what makes them so difficult to argue with'), not the motive. Regulation is never mentioned. The passage denies that publication guarantees improvement.\nAnswer: a claim without a figure is treated as an opinion and cannot be defended.",
        shortcut="Separate motive from consequence. The passage often states the motive with 'because' and the consequence with 'that is what makes'.",
        trap="Choosing 'difficult to argue with' because the phrase appears near the start, when the question asks why the wall is built.",
    ),
    dict(
        id='fl3-va-04',
        section='varc',
        qtype='mcq',
        topic='Reading Comprehension',
        difficulty='Hard',
        passage='Every organisation that wishes to be taken seriously eventually builds a wall of numbers. The numbers are not lies. That is what makes them so difficult to argue with. A hospital that reports its waiting times, a school that publishes its results, a police force that counts its stop-and-search incidents: each has chosen something real to measure, and each has thereby chosen everything else to ignore. The wall is not built to deceive the public. It is built because a claim without a number sounds like an opinion, and an opinion cannot be defended in a meeting.\n\nThe trouble begins when the number stops being a description and becomes a target. A figure that everyone can see is a figure that everyone will try to move, and the cheapest way to move it is rarely the way that improves the thing being measured. Waiting times can be shortened by hiring more staff; they can also be shortened by starting the clock later, when the patient has already been seen by a triage nurse. The second method is faster, cheaper, and leaves every patient in exactly the same condition as before. This is not fraud. Nobody has written down a false entry. The number has been improved and the world has not.\n\nCritics of measurement often conclude from this that we should measure less. That conclusion does not follow. The choice is not between counting and not counting; it is between counting something and counting nothing, and the alternatives to a published number are not innocence but a private number held by whoever has the power to keep it private. The honest response to a corrupted measure is a second measure, chosen because it is hard to move in the same direction as the first. A hospital that publishes waiting times and also publishes the proportion of patients who return within a month has made gaming expensive, because the two numbers cannot be improved together by the same trick.\n\nWhat this demands is a certain humility about what a number is. It is a compressed description, and compression always discards. The question worth asking of any published figure is not whether it is accurate, which it usually is, but what it has been built to leave out, and who benefits from the omission.',
        prompt="The author's argument about publishing a second measure depends on the assumption that",
        options=['one measure is never sufficient for any purpose', 'the second measure is not easy to move by the same method that moves the first', 'the second measure is more accurate than the first', 'patients return within a month only when care has been adequate'],
        answer=1,
        explanation="The text says the second measure should be chosen 'because it is hard to move in the same direction as the first', and that the two together make gaming expensive. That is exactly the assumption: the measures must not be gameable by one trick.\nAccuracy is not offered as the criterion, and the return-rate example is illustrative rather than a claim about patients. The first option is stronger than anything claimed.\nAnswer: the second measure is not easy to move by the same method.",
        shortcut="An assumption question asks what must be true for the stated reason to work. Here the stated reason has a 'because' clause in it — use it.",
        trap='Choosing the example (patients returning) rather than the principle the example illustrates.',
    ),
    dict(
        id='fl3-va-05',
        section='varc',
        qtype='mcq',
        topic='Reading Comprehension',
        difficulty='Medium',
        passage='Every organisation that wishes to be taken seriously eventually builds a wall of numbers. The numbers are not lies. That is what makes them so difficult to argue with. A hospital that reports its waiting times, a school that publishes its results, a police force that counts its stop-and-search incidents: each has chosen something real to measure, and each has thereby chosen everything else to ignore. The wall is not built to deceive the public. It is built because a claim without a number sounds like an opinion, and an opinion cannot be defended in a meeting.\n\nThe trouble begins when the number stops being a description and becomes a target. A figure that everyone can see is a figure that everyone will try to move, and the cheapest way to move it is rarely the way that improves the thing being measured. Waiting times can be shortened by hiring more staff; they can also be shortened by starting the clock later, when the patient has already been seen by a triage nurse. The second method is faster, cheaper, and leaves every patient in exactly the same condition as before. This is not fraud. Nobody has written down a false entry. The number has been improved and the world has not.\n\nCritics of measurement often conclude from this that we should measure less. That conclusion does not follow. The choice is not between counting and not counting; it is between counting something and counting nothing, and the alternatives to a published number are not innocence but a private number held by whoever has the power to keep it private. The honest response to a corrupted measure is a second measure, chosen because it is hard to move in the same direction as the first. A hospital that publishes waiting times and also publishes the proportion of patients who return within a month has made gaming expensive, because the two numbers cannot be improved together by the same trick.\n\nWhat this demands is a certain humility about what a number is. It is a compressed description, and compression always discards. The question worth asking of any published figure is not whether it is accurate, which it usually is, but what it has been built to leave out, and who benefits from the omission.',
        prompt='All of the following are said in the passage EXCEPT:',
        options=['the most accurate measure is the one least likely to be gamed', 'the alternatives to a published number include a private number held by the powerful', 'a figure that everyone can see will be manipulated by someone', 'a published figure is a compressed description that discards information'],
        answer=0,
        explanation="The passage says a measure is gamed, that the alternative to publishing is a private number, and that a number is 'a compressed description, and compression always discards'.\nIt never claims accuracy and resistance to gaming run together; in fact paragraph 2 describes a number that is perfectly accurate and completely gameable.\nAnswer: the assertion that the most accurate measure is the least gameable.",
        shortcut='In EXCEPT questions, look for the option that quietly merges two qualities the passage keeps apart.',
        trap='Accepting the accuracy option because the passage calls numbers accurate; it never links accuracy to resistance to gaming.',
    ),
    dict(
        id='fl3-va-06',
        section='varc',
        qtype='mcq',
        topic='Reading Comprehension',
        difficulty='Hard',
        passage='Every organisation that wishes to be taken seriously eventually builds a wall of numbers. The numbers are not lies. That is what makes them so difficult to argue with. A hospital that reports its waiting times, a school that publishes its results, a police force that counts its stop-and-search incidents: each has chosen something real to measure, and each has thereby chosen everything else to ignore. The wall is not built to deceive the public. It is built because a claim without a number sounds like an opinion, and an opinion cannot be defended in a meeting.\n\nThe trouble begins when the number stops being a description and becomes a target. A figure that everyone can see is a figure that everyone will try to move, and the cheapest way to move it is rarely the way that improves the thing being measured. Waiting times can be shortened by hiring more staff; they can also be shortened by starting the clock later, when the patient has already been seen by a triage nurse. The second method is faster, cheaper, and leaves every patient in exactly the same condition as before. This is not fraud. Nobody has written down a false entry. The number has been improved and the world has not.\n\nCritics of measurement often conclude from this that we should measure less. That conclusion does not follow. The choice is not between counting and not counting; it is between counting something and counting nothing, and the alternatives to a published number are not innocence but a private number held by whoever has the power to keep it private. The honest response to a corrupted measure is a second measure, chosen because it is hard to move in the same direction as the first. A hospital that publishes waiting times and also publishes the proportion of patients who return within a month has made gaming expensive, because the two numbers cannot be improved together by the same trick.\n\nWhat this demands is a certain humility about what a number is. It is a compressed description, and compression always discards. The question worth asking of any published figure is not whether it is accurate, which it usually is, but what it has been built to leave out, and who benefits from the omission.',
        prompt='The final paragraph suggests that the most useful question to ask of a published figure is',
        options=['what it was constructed to leave out, and who gains from that omission', 'how the figure was calculated and by which department', 'whether the figure has been independently audited', 'how the figure compares with the figures of similar organisations'],
        answer=0,
        explanation="The closing sentence is explicit: 'not whether it is accurate ... but what it has been built to leave out, and who benefits from the omission'.\nThe other three are reasonable questions in general, but the passage contrasts them with its own preferred question — accuracy in particular is set aside.\nAnswer: what it was constructed to leave out, and who gains from that omission.",
        shortcut="A 'suggests' question at the end of a passage usually points at the last sentence, where the author states the moral directly.",
        trap='Choosing the audit option because it sounds like good practice, when the passage explicitly sets accuracy aside.',
    ),
    dict(
        id='fl3-va-07',
        section='varc',
        qtype='mcq',
        topic='Reading Comprehension',
        difficulty='Medium',
        passage="The word 'archive' once carried the sense of a place: a building, a room, a cabinet with a lock. To consult the archive was to make a journey and to submit to a gatekeeper. Digitisation was supposed to dissolve the gate. In one respect it has: a student in a small town can now read what was, forty years ago, available only to those who could travel to a capital. But the dissolution of the gate has been accompanied by something less often noticed, which is the disappearance of the edge.\n\nAn archive with a door has a boundary. The person who uses it knows, and is reminded at every step, that what is inside is a selection made by someone for some purpose, and that a great deal lies outside. A search box has no such reminder. It returns what it returns, ranked by a logic the user cannot inspect, and presents the result as though the question had been 'what is there?' rather than 'what is there that someone once thought worth keeping, that has since been photographed, and that this particular index has chosen to rank highly?' The absence of the doorway produces the impression of completeness.\n\nThis matters most where the historical record is thinnest. Collections assembled by states and institutions, and later digitised by them, inherit the priorities of the institutions that made them. What was never written down, or written down and allowed to rot, does not appear in the search results, and its absence is silent. The researcher who works only from the screen does not encounter a gap; she encounters nothing, which is a different experience, and one that is much harder to notice. A gap is something you can see and choose to investigate. Nothing is simply the shape of the world.\n\nNone of this is an argument for returning to the reading room. It is an argument for carrying the doorway into the screen, for building interfaces that say, as a catalogue drawer once said by its mere existence, that this is a selection and not the whole. The most useful thing a digital archive can display may be its own limits, stated before the first result rather than buried in a note on method.",
        prompt="The 'disappearance of the edge' refers to the loss of",
        options=['the visible boundary that reminded users the collection was a selection', 'physical access to buildings and reading rooms', 'any record of who assembled the collection and why', 'the gatekeeper who decided who might consult the archive'],
        answer=0,
        explanation="Paragraph 2 says an archive with a door has a boundary that reminds the user 'that what is inside is a selection made by someone for some purpose, and that a great deal lies outside'. A search box has no such reminder.\nPhysical access has widened, which the passage welcomes. The gatekeeper is what digitisation removed, but the edge is the boundary of the collection, not the person guarding it.\nAnswer: the visible boundary that marked the collection as a selection.",
        shortcut='Find the sentence that uses the same metaphor (door, boundary, edge) and paraphrase it; the answer is usually in that sentence, not in the surrounding argument.',
        trap='Confusing the removal of the gatekeeper with the removal of the boundary — the passage treats them as two different losses.',
    ),
    dict(
        id='fl3-va-08',
        section='varc',
        qtype='mcq',
        topic='Reading Comprehension',
        difficulty='Hard',
        passage="The word 'archive' once carried the sense of a place: a building, a room, a cabinet with a lock. To consult the archive was to make a journey and to submit to a gatekeeper. Digitisation was supposed to dissolve the gate. In one respect it has: a student in a small town can now read what was, forty years ago, available only to those who could travel to a capital. But the dissolution of the gate has been accompanied by something less often noticed, which is the disappearance of the edge.\n\nAn archive with a door has a boundary. The person who uses it knows, and is reminded at every step, that what is inside is a selection made by someone for some purpose, and that a great deal lies outside. A search box has no such reminder. It returns what it returns, ranked by a logic the user cannot inspect, and presents the result as though the question had been 'what is there?' rather than 'what is there that someone once thought worth keeping, that has since been photographed, and that this particular index has chosen to rank highly?' The absence of the doorway produces the impression of completeness.\n\nThis matters most where the historical record is thinnest. Collections assembled by states and institutions, and later digitised by them, inherit the priorities of the institutions that made them. What was never written down, or written down and allowed to rot, does not appear in the search results, and its absence is silent. The researcher who works only from the screen does not encounter a gap; she encounters nothing, which is a different experience, and one that is much harder to notice. A gap is something you can see and choose to investigate. Nothing is simply the shape of the world.\n\nNone of this is an argument for returning to the reading room. It is an argument for carrying the doorway into the screen, for building interfaces that say, as a catalogue drawer once said by its mere existence, that this is a selection and not the whole. The most useful thing a digital archive can display may be its own limits, stated before the first result rather than buried in a note on method.",
        prompt="The distinction the author draws between a 'gap' and 'nothing' is that",
        options=['a gap occurs in physical archives, whereas nothing occurs in digital ones', 'a gap is an error in the catalogue, whereas nothing is an error in the researcher', 'a gap is caused by neglect, whereas nothing is caused by censorship', 'a gap can be seen and investigated, whereas nothing is mistaken for the shape of the world'],
        answer=3,
        explanation="The passage says: 'A gap is something you can see and choose to investigate. Nothing is simply the shape of the world.'\nThe contrast is about perceptibility and its consequence for the researcher, not about causes or about physical versus digital archives — the point applies to any screen-only researcher.\nAnswer: a gap is visible and investigable; nothing passes for the shape of the world.",
        shortcut='When two abstractions are contrasted, look for the sentence that pairs them in one construction; the second half usually carries the consequence.',
        trap='Importing a cause — neglect, censorship — that the passage discusses separately and does not use to define either term.',
    ),
    dict(
        id='fl3-va-09',
        section='varc',
        qtype='mcq',
        topic='Reading Comprehension',
        difficulty='Medium',
        passage="The word 'archive' once carried the sense of a place: a building, a room, a cabinet with a lock. To consult the archive was to make a journey and to submit to a gatekeeper. Digitisation was supposed to dissolve the gate. In one respect it has: a student in a small town can now read what was, forty years ago, available only to those who could travel to a capital. But the dissolution of the gate has been accompanied by something less often noticed, which is the disappearance of the edge.\n\nAn archive with a door has a boundary. The person who uses it knows, and is reminded at every step, that what is inside is a selection made by someone for some purpose, and that a great deal lies outside. A search box has no such reminder. It returns what it returns, ranked by a logic the user cannot inspect, and presents the result as though the question had been 'what is there?' rather than 'what is there that someone once thought worth keeping, that has since been photographed, and that this particular index has chosen to rank highly?' The absence of the doorway produces the impression of completeness.\n\nThis matters most where the historical record is thinnest. Collections assembled by states and institutions, and later digitised by them, inherit the priorities of the institutions that made them. What was never written down, or written down and allowed to rot, does not appear in the search results, and its absence is silent. The researcher who works only from the screen does not encounter a gap; she encounters nothing, which is a different experience, and one that is much harder to notice. A gap is something you can see and choose to investigate. Nothing is simply the shape of the world.\n\nNone of this is an argument for returning to the reading room. It is an argument for carrying the doorway into the screen, for building interfaces that say, as a catalogue drawer once said by its mere existence, that this is a selection and not the whole. The most useful thing a digital archive can display may be its own limits, stated before the first result rather than buried in a note on method.",
        prompt='According to the passage, digitised collections assembled by institutions',
        options=['carry forward the priorities of the institutions that assembled them', 'tend to include material the institutions once suppressed', 'are more complete than the physical collections they replace', 'correct the biases of earlier collectors by adding missing material'],
        answer=0,
        explanation="Paragraph 3 states that such collections 'inherit the priorities of the institutions that made them'.\nThe passage says the opposite of completeness, and nothing about correcting bias — that is what the author wants interfaces to do, not what archives currently do.\nAnswer: they carry forward the priorities of the institutions that assembled them.",
        shortcut='Distinguish what the passage says archives do from what the author wishes they did. Both appear, in that order.',
        trap="Choosing the 'correct the biases' option because it echoes the author's own wish later in the passage.",
    ),
    dict(
        id='fl3-va-10',
        section='varc',
        qtype='mcq',
        topic='Reading Comprehension',
        difficulty='Hard',
        passage="The word 'archive' once carried the sense of a place: a building, a room, a cabinet with a lock. To consult the archive was to make a journey and to submit to a gatekeeper. Digitisation was supposed to dissolve the gate. In one respect it has: a student in a small town can now read what was, forty years ago, available only to those who could travel to a capital. But the dissolution of the gate has been accompanied by something less often noticed, which is the disappearance of the edge.\n\nAn archive with a door has a boundary. The person who uses it knows, and is reminded at every step, that what is inside is a selection made by someone for some purpose, and that a great deal lies outside. A search box has no such reminder. It returns what it returns, ranked by a logic the user cannot inspect, and presents the result as though the question had been 'what is there?' rather than 'what is there that someone once thought worth keeping, that has since been photographed, and that this particular index has chosen to rank highly?' The absence of the doorway produces the impression of completeness.\n\nThis matters most where the historical record is thinnest. Collections assembled by states and institutions, and later digitised by them, inherit the priorities of the institutions that made them. What was never written down, or written down and allowed to rot, does not appear in the search results, and its absence is silent. The researcher who works only from the screen does not encounter a gap; she encounters nothing, which is a different experience, and one that is much harder to notice. A gap is something you can see and choose to investigate. Nothing is simply the shape of the world.\n\nNone of this is an argument for returning to the reading room. It is an argument for carrying the doorway into the screen, for building interfaces that say, as a catalogue drawer once said by its mere existence, that this is a selection and not the whole. The most useful thing a digital archive can display may be its own limits, stated before the first result rather than buried in a note on method.",
        prompt="The author's proposal in the final paragraph is that digital archives should",
        options=['return to the practice of requiring users to visit in person', 'state their limits before presenting any results', 'restore the gatekeeper in the form of a login', 'publish the ranking logic used by their search engines'],
        answer=1,
        explanation="The last sentence asks for interfaces that say 'this is a selection and not the whole', with the archive's limits 'stated before the first result rather than buried in a note on method'.\nThe passage opens the final paragraph by refusing a return to the reading room. Ranking logic is mentioned as something the user cannot inspect, but the proposal is about disclosing limits, not algorithms.\nAnswer: state their limits before presenting any results.",
        shortcut="Read the sentence after 'It is an argument for' — that clause contains the proposal.",
        trap='Choosing the ranking-logic option, which is a plausible improvement but not the one the final sentence describes.',
    ),
    dict(
        id='fl3-va-11',
        section='varc',
        qtype='mcq',
        topic='Reading Comprehension',
        difficulty='Hard',
        passage="The word 'archive' once carried the sense of a place: a building, a room, a cabinet with a lock. To consult the archive was to make a journey and to submit to a gatekeeper. Digitisation was supposed to dissolve the gate. In one respect it has: a student in a small town can now read what was, forty years ago, available only to those who could travel to a capital. But the dissolution of the gate has been accompanied by something less often noticed, which is the disappearance of the edge.\n\nAn archive with a door has a boundary. The person who uses it knows, and is reminded at every step, that what is inside is a selection made by someone for some purpose, and that a great deal lies outside. A search box has no such reminder. It returns what it returns, ranked by a logic the user cannot inspect, and presents the result as though the question had been 'what is there?' rather than 'what is there that someone once thought worth keeping, that has since been photographed, and that this particular index has chosen to rank highly?' The absence of the doorway produces the impression of completeness.\n\nThis matters most where the historical record is thinnest. Collections assembled by states and institutions, and later digitised by them, inherit the priorities of the institutions that made them. What was never written down, or written down and allowed to rot, does not appear in the search results, and its absence is silent. The researcher who works only from the screen does not encounter a gap; she encounters nothing, which is a different experience, and one that is much harder to notice. A gap is something you can see and choose to investigate. Nothing is simply the shape of the world.\n\nNone of this is an argument for returning to the reading room. It is an argument for carrying the doorway into the screen, for building interfaces that say, as a catalogue drawer once said by its mere existence, that this is a selection and not the whole. The most useful thing a digital archive can display may be its own limits, stated before the first result rather than buried in a note on method.",
        prompt="Which of the following, if true, would most weaken the author's argument?",
        options=['Physical archives were also assembled selectively by institutions', 'Digitisation has made rare material available to students in small towns', 'Search engines rank results by a logic that users find intuitive', "Search interfaces that display a prominent statement of the collection's limits are ignored by most users"],
        answer=3,
        explanation="The author's proposal rests on the interface's disclosure having an effect on the researcher. If users ignore such statements, the doorway carried into the screen does no work and the remedy fails.\nThe first option strengthens the argument, since it extends the point about inherited priorities. The third is conceded by the author. The fourth concerns ease of use, not the impression of completeness.\nAnswer: users ignore prominent statements of a collection's limits.",
        shortcut='To weaken a proposal, attack the mechanism it relies on working — here, that a disclosure would actually be noticed.',
        trap='Choosing the option about physical archives, which agrees with the author and therefore strengthens rather than weakens.',
    ),
    dict(
        id='fl3-va-12',
        section='varc',
        qtype='mcq',
        topic='Reading Comprehension',
        difficulty='Medium',
        passage="The word 'archive' once carried the sense of a place: a building, a room, a cabinet with a lock. To consult the archive was to make a journey and to submit to a gatekeeper. Digitisation was supposed to dissolve the gate. In one respect it has: a student in a small town can now read what was, forty years ago, available only to those who could travel to a capital. But the dissolution of the gate has been accompanied by something less often noticed, which is the disappearance of the edge.\n\nAn archive with a door has a boundary. The person who uses it knows, and is reminded at every step, that what is inside is a selection made by someone for some purpose, and that a great deal lies outside. A search box has no such reminder. It returns what it returns, ranked by a logic the user cannot inspect, and presents the result as though the question had been 'what is there?' rather than 'what is there that someone once thought worth keeping, that has since been photographed, and that this particular index has chosen to rank highly?' The absence of the doorway produces the impression of completeness.\n\nThis matters most where the historical record is thinnest. Collections assembled by states and institutions, and later digitised by them, inherit the priorities of the institutions that made them. What was never written down, or written down and allowed to rot, does not appear in the search results, and its absence is silent. The researcher who works only from the screen does not encounter a gap; she encounters nothing, which is a different experience, and one that is much harder to notice. A gap is something you can see and choose to investigate. Nothing is simply the shape of the world.\n\nNone of this is an argument for returning to the reading room. It is an argument for carrying the doorway into the screen, for building interfaces that say, as a catalogue drawer once said by its mere existence, that this is a selection and not the whole. The most useful thing a digital archive can display may be its own limits, stated before the first result rather than buried in a note on method.",
        prompt='The tone of the passage can best be described as',
        options=['measured advocacy', 'neutral description', 'nostalgic lament', 'satirical'],
        answer=0,
        explanation="The author accepts the benefits of digitisation ('In one respect it has'), refuses a return to the reading room, and still presses a specific reform. That is advocacy tempered by concession.\nThere is no lament for the lost reading room, no pretence of neutrality given the repeated recommendations, and no mockery.\nAnswer: measured advocacy.",
        shortcut="Tone questions turn on concession words. 'None of this is an argument for returning' signals a writer defending a position, not mourning one.",
        trap='Choosing nostalgic lament because the passage dwells on what has been lost — but the author explicitly rejects going back.',
    ),
    dict(
        id='fl3-va-13',
        section='varc',
        qtype='mcq',
        topic='Vocabulary in Context',
        difficulty='Medium',
        prompt="The committee's report was _____: it accused the firm of misconduct in a single sentence and then spent forty pages praising it.",
        options=['inconsequent', 'inconspicuous', 'inconsistent', 'inconsonant'],
        answer=2,
        explanation='The sentence describes a report that contradicts itself, so the word needed means self-contradictory: inconsistent.\nInconsequent means lacking logical connection or relevance, not self-contradiction. Inconsonant means not in harmony with something else, which requires a stated second thing. Inconspicuous means not noticeable, which is the opposite of what a forty-page report is.\nAnswer: inconsistent.',
        shortcut='Test each candidate against the colon: whatever follows the colon must be an example of the blank.',
        trap='Choosing inconsequent because it begins with the same letters and appears in the same register.',
    ),
    dict(
        id='fl3-va-14',
        section='varc',
        qtype='mcq',
        topic='Idioms',
        difficulty='Medium',
        prompt='When the auditor asked for the missing invoices, the manager ____ and admitted the records had never been kept.',
        options=['threw in the towel', 'let the cat out of the bag', 'buried the hatchet', 'bit the bullet'],
        answer=0,
        explanation="'Threw in the towel' means to admit defeat and stop resisting, which fits a manager who stops defending the records and admits they were never kept.\n'Bit the bullet' means to endure something painful that must be faced; it fits the facing but not the admission of defeat. 'Buried the hatchet' means to end a quarrel. 'Let the cat out of the bag' means to reveal a secret accidentally, which does not fit an admission under direct questioning.\nAnswer: threw in the towel.",
        shortcut='Match the idiom to the grammatical shape of the sentence: here the manager is surrendering, not revealing.',
        trap="Choosing 'let the cat out of the bag' because an admission sounds like a revelation; the admission was not accidental.",
    ),
    dict(
        id='fl3-va-15',
        section='varc',
        qtype='mcq',
        topic='Vocabulary in Context',
        difficulty='Hard',
        prompt="The critic's review was so _____ that even the film's defenders quoted it, since it granted the director's skill while demolishing his judgment.",
        options=['sycophantic', 'trenchant', 'desultory', 'vituperative'],
        answer=1,
        explanation="The review is quoted even by defenders and is said to grant one thing while demolishing another: it is incisive and discriminating. Trenchant means vigorous and incisive, especially of criticism.\nVituperative means abusive, which defenders would not quote. Sycophantic means flattering, which contradicts 'demolishing'. Desultory means lacking a plan, which does not fit a review careful enough to separate skill from judgment.\nAnswer: trenchant.",
        shortcut='When the sentence supplies a contrast pair (grants X while demolishing Y), the blank must describe precision, not intensity.',
        trap="Choosing vituperative because the review is negative; but abuse would not be quoted by the film's defenders.",
    ),
    dict(
        id='fl3-va-16',
        section='varc',
        qtype='mcq',
        topic='Vocabulary in Context',
        difficulty='Hard',
        prompt='Her scholarship was ____: she could date a manuscript to within a decade from the pattern of water damage alone.',
        options=['profligate', 'perfunctory', 'pedantic', 'meticulous'],
        answer=3,
        explanation='The colon gives the evidence: dating a manuscript from water damage alone requires extreme care over detail, which is meticulous.\nPedantic means over-attentive to formal rules, which is a criticism and does not fit the admiring example. Profligate means recklessly wasteful. Perfunctory means done without care, the opposite of the example.\nAnswer: meticulous.',
        shortcut='After a colon, the example decides: pick the word the example is evidence for, not the word it merely resembles.',
        trap='Choosing pedantic because it also concerns detail, but it carries a negative judgement the sentence does not.',
    ),
    dict(
        id='fl3-va-17',
        section='varc',
        qtype='mcq',
        topic='Idioms',
        difficulty='Medium',
        prompt='The two departments had argued for years, but the joint project forced them to ____ and share a single budget.',
        options=['cut corners', 'beat around the bush', 'bury the hatchet', 'sit on the fence'],
        answer=2,
        explanation="'Bury the hatchet' means to end a quarrel and make peace, which is what a joint project after years of argument requires.\nTo beat around the bush is to avoid the point. To cut corners is to economise improperly. To sit on the fence is to avoid taking sides. None of these fits ending a dispute in order to cooperate.\nAnswer: bury the hatchet.",
        shortcut='The sentence gives both the state before (arguing for years) and the action after (sharing a budget); the idiom must bridge them.',
        trap="Choosing 'sit on the fence' because both departments must now agree, but the sentence describes reconciliation, not neutrality.",
    ),
    dict(
        id='fl3-va-18',
        section='varc',
        qtype='mcq',
        topic='Vocabulary in Context',
        difficulty='Hard',
        prompt="The professor's remarks were ____, offering no conclusion and wandering from anecdote to anecdote without ever reaching a point.",
        options=['discursive', 'discreet', 'discrete', 'discerning'],
        answer=0,
        explanation='The sentence describes talk that wanders and never reaches a point: discursive, meaning digressive and covering a wide field.\nDiscerning means showing good judgement. Discrete means separate and distinct. Discreet means tactful. None of the three describes rambling.\nAnswer: discursive.',
        shortcut="Four near-identical words: separate them by meaning first, then by fit. Only one means 'rambling'.",
        trap='Choosing discrete because the talk moved from anecdote to anecdote, which sounds like separate items; discrete describes things, not a style of speech.',
    ),
    dict(
        id='fl3-va-19',
        section='varc',
        qtype='mcq',
        topic='Vocabulary in Context',
        difficulty='Hard',
        prompt='Far from being ____, the new policy was ____: it settled the question so thoroughly that no one raised it again for a decade.',
        options=['tentative ... equivocal', 'decisive ... provisional', 'controversial ... contentious', 'provisional ... decisive'],
        answer=3,
        explanation="'Far from being X, it was Y' sets X against Y, and the clause after the colon describes a settlement so complete that the question died. So Y means conclusive and X means the opposite: provisional against decisive.\nThe second option reverses them. The third gives two words of similar meaning, which cannot be set against each other. The fourth gives two words that both mean tentative.\nAnswer: provisional ... decisive.",
        shortcut="In a 'far from being X, it was Y' construction, X and Y must be opposites, and the evidence clause tells you which one Y is.",
        trap='Choosing a pair that is merely negative in tone; both words must oppose each other, not just sound critical.',
    ),
    dict(
        id='fl3-va-20',
        section='varc',
        qtype='mcq',
        topic='Grammar — Error Correction',
        difficulty='Medium',
        prompt="Identify the part of the sentence that contains an error. If there is no error, choose 'No error'.\n(a) Neither the manager nor the clerks / (b) were aware that the file / (c) had been moved to another department / (d) the previous week. / (e) No error.",
        options=['(b)', '(e) No error', '(a)', '(c)'],
        answer=1,
        explanation="With 'neither ... nor', the verb agrees with the subject nearer to it. Here that subject is 'the clerks', which is plural, so 'were' is in fact correct.\nRe-reading the whole sentence, every part is grammatical, so the right choice is 'No error'.\nAnswer: (e) No error.",
        shortcut='For neither/nor and either/or sentences, check the verb against the nearer subject before marking anything wrong.',
        trap="Marking (b) because 'neither' looks singular at the front of the sentence, which is the classic proximity trap.",
    ),
    dict(
        id='fl3-va-21',
        section='varc',
        qtype='mcq',
        topic='Grammar — Error Correction',
        difficulty='Medium',
        prompt="Identify the part that contains an error. If there is none, choose 'No error'.\n(a) The report, along with the appendices, / (b) were submitted to the board / (c) before the deadline / (d) was announced. / (e) No error.",
        options=['(e)', '(c)', '(a)', '(b)'],
        answer=3,
        explanation="The subject of the sentence is 'The report', which is singular. 'Along with the appendices' is a parenthetical phrase and does not change the number of the subject, so the verb must be 'was', not 'were'.\nAnswer: (b) — 'were submitted' should be 'was submitted'.",
        shortcut="Phrases such as 'along with', 'as well as' and 'together with' never make a singular subject plural.",
        trap="Making the verb agree with 'appendices', the nearest noun, rather than with 'report', the subject.",
    ),
    dict(
        id='fl3-va-22',
        section='varc',
        qtype='mcq',
        topic='Grammar — Error Correction',
        difficulty='Hard',
        prompt="Identify the part that contains an error. If there is none, choose 'No error'.\n(a) Hardly had the results been announced / (b) when the students started / (c) to debate loudly about / (d) what the pass mark ought to be. / (e) No error.",
        options=['(b)', '(c)', '(e) No error', '(a)'],
        answer=2,
        explanation="'Hardly had ... when ...' is the correct frame, with the auxiliary inverted before the subject: 'Hardly had the results been announced when ...'. That is exactly what the sentence does.\nThe infinitive 'to debate' follows 'started' correctly, and 'what the pass mark ought to be' is a well-formed clause.\nAnswer: (e) No error.",
        shortcut='Negative openers (hardly, scarcely, no sooner) require inversion — check that first; if it is correct, look for a genuine second error rather than inventing one.',
        trap="Marking (b) by expecting 'than' after 'hardly'; 'than' belongs to 'no sooner', while 'hardly' takes 'when'.",
    ),
    dict(
        id='fl3-va-23',
        section='varc',
        qtype='mcq',
        topic='Grammar — Error Correction',
        difficulty='Hard',
        prompt="Identify the part that contains an error. If there is none, choose 'No error'.\n(a) The committee has decided / (b) that the proposal should be reviewed / (c) by an independent body / (d) before it is being implemented. / (e) No error.",
        options=['(a)', '(c)', '(b)', '(d)'],
        answer=3,
        explanation="'Before' already places the implementation in the future relative to the review, so the present simple is required: 'before it is implemented'. The progressive 'is being implemented' describes something already in progress, which contradicts 'before'.\nThe collective noun 'committee' takes a singular verb in this formal register, so (a) is correct as written.\nAnswer: (d).",
        shortcut='Time conjunctions (before, after, when, until) take the present simple for future events, never the progressive.',
        trap="Marking (a) by treating 'committee' as plural, which is possible in British usage but not an error in formal writing.",
    ),
    dict(
        id='fl3-va-24',
        section='varc',
        qtype='mcq',
        topic='Grammar — Error Correction',
        difficulty='Medium',
        prompt="Identify the part that contains an error. If there is none, choose 'No error'.\n(a) One of the reasons / (b) for the delay in the project / (c) were the shortage of cement / (d) during the monsoon. / (e) No error.",
        options=['(b)', '(a)', '(c)', '(e)'],
        answer=2,
        explanation="The subject is 'One', which is singular. 'Of the reasons' modifies it without changing its number, so the verb must be 'was'.\nAnswer: (c) — 'were' should be 'was'.",
        shortcut="'One of the ...' takes a singular verb. The plural noun after 'of' is never the subject.",
        trap="Making the verb agree with 'reasons', which sits immediately before it.",
    ),
    dict(
        id='fl3-va-25',
        section='varc',
        qtype='mcq',
        topic='Paragraph Completion',
        difficulty='Medium',
        prompt="Choose the sentence that best completes the paragraph.\n'For thirty years the town's water came from a single well, and for thirty years nobody questioned its quality. Then a new housing estate was built upstream, and the tests began. The results were unremarkable for two years. In the third year the nitrate reading crossed the permitted limit. ______ The council's response was to commission a second laboratory to repeat the test.",
        options=['Residents had long complained about the taste of the water in summer.', 'The well was immediately closed and bottled water was supplied to every household.', 'Nitrates in groundwater are commonly associated with agricultural runoff and septic systems.', 'What followed was not a decision about water but an argument about whose measurement was correct.'],
        answer=3,
        explanation='The sentence after the blank describes the council commissioning a second laboratory to repeat the test, so the blank must set up a dispute about the reliability of the reading.\nThe second option has the well closed, which contradicts the next sentence. The third is general background that interrupts the narrative. The fourth concerns taste, not the nitrate reading.\nAnswer: the fourth option, which recasts the event as an argument about measurement.',
        shortcut='Read the sentence AFTER the blank first. It shows what kind of sentence the gap must set up.',
        trap='Choosing the option that sounds most consequential — closing the well — which the following sentence then contradicts.',
    ),
    dict(
        id='fl3-va-26',
        section='varc',
        qtype='mcq',
        topic='Paragraph Completion',
        difficulty='Hard',
        prompt="Choose the sentence that best completes the paragraph.\n'Most of us believe that we read a news report and then form a view. The sequence feels obvious because that is the order in which the experience presents itself. ______ A reader who already believes the minister incompetent will find the paragraph about the delayed file decisive, and will skim the paragraph about the successful appeal.",
        options=['The same is true of the way we listen to speeches and radio interviews.', 'But attention is not distributed evenly across a page, and it is not distributed by the text.', 'Newspapers have therefore always had a political affiliation of one kind or another.', 'Reading, unlike listening, allows the reader to pause and reflect.'],
        answer=1,
        explanation="The paragraph contrasts the supposed order (read, then judge) with what actually happens, and the examples show attention going where the reader's prior belief points. The blank must introduce that selective attention.\nThe third option shifts to editorial politics, which the examples do not illustrate. The third contradicts the paragraph's emphasis on skimming. The fourth widens the claim in a way the following sentence cannot support, since the examples are both about reading.\nAnswer: the second option.",
        shortcut='The examples after the gap tell you what the gap must generalise. Both examples are about unequal attention.',
        trap="Choosing the option about pausing to reflect, which reverses the passage's picture of skimming.",
    ),
    dict(
        id='fl3-va-27',
        section='varc',
        qtype='mcq',
        topic='Paragraph Completion',
        difficulty='Hard',
        prompt="Choose the sentence that best completes the paragraph.\n'The museum's new wing was designed to be invisible from the street: a low concrete shell that lets the older building keep its silhouette. Visitors enter through a door cut into the hillside and find themselves underground, in a gallery lit entirely by wells. ______ The architecture makes a claim about what a museum is for, and the claim is that it is not for being seen.'",
        options=["Many critics have praised the building's energy efficiency.", 'The wing cost considerably more than originally budgeted.', 'The effect is disorienting at first, and then strangely liberating.', 'The older building, by contrast, is a Victorian pile of considerable confidence.'],
        answer=2,
        explanation="The paragraph moves from description to interpretation: the last sentence reads the architecture as a claim. The blank must describe the visitor's experience so that the interpretation lands.\nCost and energy efficiency are unrelated to the argument about visibility. The fourth option returns to description after the visitor has already been placed inside, and it pre-empts the contrast the final sentence draws.\nAnswer: the third option.",
        shortcut="Identify the paragraph's movement — description, then experience, then interpretation. Start the gap where description has ended.",
        trap='Choosing the Victorian building contrast, which is a real contrast but one the final sentence has already drawn for itself.',
    ),
    dict(
        id='fl3-va-28',
        section='varc',
        qtype='mcq',
        topic='Paragraph Completion',
        difficulty='Medium',
        prompt="Choose the sentence that best completes the paragraph.\n'The proposal to ban mobile phones in classrooms is popular with teachers and unpopular with students, which is a poor guide to whether it will work. The evidence from schools that have tried it is mixed and comes mostly from schools that wanted it to work. ______ What is missing is not enthusiasm but a comparison: a school that tried the ban and a school that did not, measured the same way over the same year.'",
        options=['The enthusiasm, in other words, has run well ahead of the evidence.', 'Some schools have found that a partial ban works better than a total one.', 'Most parents support the ban as well, according to recent surveys.', 'Phones are also a distraction during breaks and at mealtimes.'],
        answer=0,
        explanation='The paragraph argues that popularity is a bad guide and that the evidence is one-sided. The next sentence says the gap is a comparison, not enthusiasm — so the blank should name the imbalance between enthusiasm and evidence.\nThe third option adds another popularity claim, which repeats the objection rather than moving past it. The third widens the issue to breaks, which the paragraph is not discussing. The fourth introduces a design variant before the paragraph has said what the evidence lacks.\nAnswer: the first option.',
        shortcut="Use the 'What is missing is not X but Y' sentence as a calibration: the gap must set up X (enthusiasm) so the next sentence can contrast it with Y.",
        trap='Choosing the partial-ban option, which is a plausible point in the wider debate but arrives before the paragraph has established its evidence claim.',
    ),
    dict(
        id='fl3-va-29',
        section='varc',
        qtype='mcq',
        topic='Multi-Blank Completion',
        difficulty='Medium',
        prompt="Choose the pair of words that best fills the two blanks.\n'The committee's report was ____ in tone but ____ in substance: it flattered everyone it mentioned and recommended nothing that would cost anything.'",
        options=['generous ... burdensome', 'cautious ... radical', 'hostile ... substantial', 'conciliatory ... negligible'],
        answer=3,
        explanation="The colon explains the two adjectives: flattering everyone gives a conciliatory tone, and recommending nothing costly gives a negligible substance.\nThe other pairs contradict the evidence: 'hostile' clashes with flattery, 'radical' clashes with a report that costs nothing, and 'burdensome' is the opposite of costless.\nAnswer: conciliatory ... negligible.",
        shortcut='Treat the colon as the answer key: both adjectives must be examples of what the colon describes.',
        trap="Choosing 'generous ... burdensome' because generous fits flattery, then discovering burdensome contradicts 'nothing that would cost anything'.",
    ),
    dict(
        id='fl3-va-30',
        section='varc',
        qtype='mcq',
        topic='Multi-Blank Completion',
        difficulty='Hard',
        prompt="Choose the pair of words that best fills the two blanks.\n'Far from being ____ by the criticism, the author seemed ____ by it: each attack gave her a fresh occasion to restate and sharpen her argument.'",
        options=['encouraged ... deflated', 'irritated ... silenced', 'deterred ... energised', 'deflated ... deterred'],
        answer=2,
        explanation="'Far from being X, she seemed Y', and the clause after the colon says each attack helped her restate and sharpen her argument — so Y is energised and X is its opposite, deterred.\nThe second pair reverses the logic; the third would have her both irritated and silenced, which the colon contradicts; the fourth gives two words of similar meaning, which cannot be set against each other.\nAnswer: deterred ... energised.",
        shortcut="In 'far from X, Y' the two words must oppose each other. Check the opposition first, then check the fit.",
        trap="Choosing the pair that sounds earnest — 'deflated ... deterred' — without noticing that the two words mean the same thing.",
    ),
    dict(
        id='fl3-va-31',
        section='varc',
        qtype='mcq',
        topic='Multi-Blank Completion',
        difficulty='Hard',
        prompt="Choose the pair of words that best fills the two blanks.\n'The scheme was ____ in design and ____ in execution: the plan itself was elegant, but the people running it had neither the money nor the authority to carry it out.'",
        options=['ambitious ... cautious', 'modest ... extravagant', 'sound ... deficient', 'flawed ... excellent'],
        answer=2,
        explanation="The colon sets up the contrast: the plan was elegant, but the execution lacked money and authority. So the design was sound and the execution deficient.\nThe second pair inverts the contrast; the third pairs ambition with caution, neither of which the colon supports; the fourth contradicts 'elegant' and 'neither the money'.\nAnswer: sound ... deficient.",
        shortcut='Map the two clauses after the colon onto the two blanks in the same order: elegance to design, lack of resources to execution.',
        trap="Choosing 'ambitious ... cautious' because a plan with money problems sounds over-ambitious, though the passage praises the design.",
    ),
    dict(
        id='fl3-va-32',
        section='varc',
        qtype='mcq',
        topic='Multi-Blank Completion',
        difficulty='Medium',
        prompt="Choose the pair of words that best fills the two blanks.\n'The historian is ____ about her sources precisely because she is ____ about her conclusions: the more careful she is with the evidence, the more willing she is to state what it shows.'",
        options=['careless ... doubtful', 'fastidious ... confident', 'anxious ... hesitant', 'dismissive ... certain'],
        answer=1,
        explanation="The clause after the colon says that care with evidence produces willingness to state conclusions. So the first blank means scrupulous (fastidious) and the second means confident.\n'Careless' contradicts 'precisely because'. 'Dismissive ... certain' pairs certainty with contempt for evidence, which is the opposite of the claim. 'Anxious ... hesitant' makes care produce hesitation, which reverses the colon.\nAnswer: fastidious ... confident.",
        shortcut="The 'precisely because' construction tells you the two blanks are causally linked in the direction the colon states.",
        trap="Choosing 'anxious ... hesitant' because both sound scholar-like, while reversing the causal claim.",
    ),
    dict(
        id='fl3-va-33',
        section='varc',
        qtype='mcq',
        topic='Multi-Blank Completion',
        difficulty='Hard',
        prompt="Choose the pair of words that best fills the two blanks.\n'The evidence was ____ rather than ____: it did not settle the question, but it narrowed the range of answers that could sensibly be given.'",
        options=['suggestive ... conclusive', 'spurious ... reliable', 'conclusive ... suggestive', 'copious ... scattered'],
        answer=0,
        explanation="The colon says the evidence did not settle the question but narrowed the possibilities. That is suggestive rather than conclusive.\nThe second pair inverts the two. 'Spurious ... reliable' makes the evidence worthless, which contradicts the narrowing. 'Copious ... scattered' describes quantity and arrangement, not the power to settle.\nAnswer: suggestive ... conclusive.",
        shortcut='Where the colon gives what the thing is NOT, the blank order is fixed: the first word takes the weaker role the colon describes.',
        trap="Choosing the inverted pair by reading 'rather than' as if it preserved the original order.",
    ),
    dict(
        id='fl3-va-34',
        section='varc',
        qtype='mcq',
        topic='Multi-Blank Completion',
        difficulty='Medium',
        prompt="Choose the pair of words that best fills the two blanks.\n'Her style is ____ to the point of ____: every subordinate clause is cut, and the reader is left to supply the connections.'",
        options=['ornate ... excess', 'plain ... clarity', 'terse ... verbosity', 'spare ... austerity'],
        answer=3,
        explanation="Cutting every subordinate clause produces a spare style, and taking it to an extreme is austerity. The second word must follow from the first to an extreme degree.\n'Ornate' contradicts the cutting. 'Plain ... clarity' does not describe an extreme at all. 'Terse ... verbosity' pairs a word with its own opposite.\nAnswer: spare ... austerity.",
        shortcut="'To the point of X' requires X to be the same quality carried to excess, not a different quality.",
        trap="Choosing 'terse ... verbosity' by liking 'terse' and missing that the second word reverses it.",
    ),
    dict(
        id='fl3-va-35',
        section='varc',
        qtype='mcq',
        topic='Conversation Analysis',
        difficulty='Hard',
        passage="The following exchange is between two members of a school's admissions committee.\n\nMeera: We have four hundred applications for sixty places and three weeks to read them. I propose we score each file on the two criteria we agreed in March and ignore everything else.\nArun: That is exactly what worries me. The criteria we agreed in March were designed for a shortlist of a hundred, not for cutting four hundred down to sixty.\nMeera: They are the same criteria. Whether you apply them to four hundred or a hundred, they measure the same things.\nArun: They measure the same things, yes. But at four hundred the marginal file decides whether it is read carefully at all. We will be deciding which files to read with the time we have left, and that decision is not in the criteria.\nMeera: Then we should read in a fixed order and stop when the places are filled.\nArun: A fixed order by what? By surname? Every year we would be favouring one part of the alphabet. By date of receipt? We would favour the cautious. There is no neutral order.\nMeera: There is no neutral order, agreed. But there is a transparent one, and a transparent one can be defended.\nArun: Defended to whom? A family whose file was never opened will not be comforted by our transparency about why.\nMeera: They will be less comforted by our silence, and silence is what we will have if we pretend the criteria can do work they cannot.",
        prompt='The disagreement between Meera and Arun is fundamentally about',
        options=['whether the criteria agreed in March are suitable when the number of files is large', 'whether transparency matters in admissions at all', 'whether surname is a fairer ordering than date of receipt', 'whether the school should admit sixty students or a different number'],
        answer=0,
        explanation="Arun's objection is that criteria designed for a shortlist of a hundred do different work when cutting four hundred to sixty, because the marginal file decides whether it is read. Meera insists the criteria measure the same things either way.\nThe number of places is fixed at sixty and never disputed. The ordering method is raised only as evidence within Arun's argument. Both speakers value transparency; they disagree about what it achieves.\nAnswer: whether the criteria are suitable when the number of files is large.",
        shortcut="Identify what each speaker is defending and what each is attacking; the disagreement is the intersection, not either speaker's pet point.",
        trap='Choosing the surname question, which is vivid but is an example Arun uses, not the subject of the dispute.',
    ),
    dict(
        id='fl3-va-36',
        section='varc',
        qtype='mcq',
        topic='Conversation Analysis',
        difficulty='Hard',
        passage="The following exchange is between two members of a school's admissions committee.\n\nMeera: We have four hundred applications for sixty places and three weeks to read them. I propose we score each file on the two criteria we agreed in March and ignore everything else.\nArun: That is exactly what worries me. The criteria we agreed in March were designed for a shortlist of a hundred, not for cutting four hundred down to sixty.\nMeera: They are the same criteria. Whether you apply them to four hundred or a hundred, they measure the same things.\nArun: They measure the same things, yes. But at four hundred the marginal file decides whether it is read carefully at all. We will be deciding which files to read with the time we have left, and that decision is not in the criteria.\nMeera: Then we should read in a fixed order and stop when the places are filled.\nArun: A fixed order by what? By surname? Every year we would be favouring one part of the alphabet. By date of receipt? We would favour the cautious. There is no neutral order.\nMeera: There is no neutral order, agreed. But there is a transparent one, and a transparent one can be defended.\nArun: Defended to whom? A family whose file was never opened will not be comforted by our transparency about why.\nMeera: They will be less comforted by our silence, and silence is what we will have if we pretend the criteria can do work they cannot.",
        prompt="Arun's remark 'that decision is not in the criteria' is best understood as claiming that",
        options=['the criteria contain an error that should be corrected before they are used', 'the act of deciding which files to read carefully is itself a selection that the criteria do not govern', 'the committee should abandon the criteria altogether and use intuition', 'the criteria were never formally agreed and so cannot be relied on'],
        answer=1,
        explanation='Arun concedes that the criteria measure the same things, then points out that with four hundred files the committee must also decide how much attention each file receives — a decision the criteria do not address.\nHe does not allege an error, propose abandoning the criteria, or dispute that they were agreed in March.\nAnswer: the allocation of attention is itself a selection the criteria do not govern.',
        shortcut="When a speaker concedes a point before making an objection ('They measure the same things, yes. But ...'), the objection is the argument.",
        trap="Reading the sentence as an attack on the criteria's accuracy, when Arun has just accepted that they measure the same things.",
    ),
    dict(
        id='fl3-va-37',
        section='varc',
        qtype='mcq',
        topic='Conversation Analysis',
        difficulty='Medium',
        passage="The following exchange is between two members of a school's admissions committee.\n\nMeera: We have four hundred applications for sixty places and three weeks to read them. I propose we score each file on the two criteria we agreed in March and ignore everything else.\nArun: That is exactly what worries me. The criteria we agreed in March were designed for a shortlist of a hundred, not for cutting four hundred down to sixty.\nMeera: They are the same criteria. Whether you apply them to four hundred or a hundred, they measure the same things.\nArun: They measure the same things, yes. But at four hundred the marginal file decides whether it is read carefully at all. We will be deciding which files to read with the time we have left, and that decision is not in the criteria.\nMeera: Then we should read in a fixed order and stop when the places are filled.\nArun: A fixed order by what? By surname? Every year we would be favouring one part of the alphabet. By date of receipt? We would favour the cautious. There is no neutral order.\nMeera: There is no neutral order, agreed. But there is a transparent one, and a transparent one can be defended.\nArun: Defended to whom? A family whose file was never opened will not be comforted by our transparency about why.\nMeera: They will be less comforted by our silence, and silence is what we will have if we pretend the criteria can do work they cannot.",
        prompt="Meera's final remark concedes that Arun is right about which point?",
        options=['that the criteria were designed for a shortlist of a hundred', 'that a family whose file was never read cannot be comforted', 'that there is no neutral order in which the files can be read', 'that transparency is not worth defending'],
        answer=2,
        explanation="Her words are 'There is no neutral order, agreed'. That is the concession, made before she turns to the defence she prefers: a transparent order.\nShe never accepts that the criteria were designed for a hundred files, or that unread families can be comforted. She argues transparency is worth defending, so the last option is the opposite of her position.\nAnswer: that there is no neutral order.",
        shortcut="A concession is signalled by 'agreed', 'granted', 'true' or a corrected restatement. Locate the explicit marker.",
        trap='Treating her whole final speech as a concession, when only its first clause concedes and the rest argues.',
    ),
    dict(
        id='fl3-va-38',
        section='varc',
        qtype='mcq',
        topic='Conversation Analysis',
        difficulty='Medium',
        passage="The following exchange is between two members of a school's admissions committee.\n\nMeera: We have four hundred applications for sixty places and three weeks to read them. I propose we score each file on the two criteria we agreed in March and ignore everything else.\nArun: That is exactly what worries me. The criteria we agreed in March were designed for a shortlist of a hundred, not for cutting four hundred down to sixty.\nMeera: They are the same criteria. Whether you apply them to four hundred or a hundred, they measure the same things.\nArun: They measure the same things, yes. But at four hundred the marginal file decides whether it is read carefully at all. We will be deciding which files to read with the time we have left, and that decision is not in the criteria.\nMeera: Then we should read in a fixed order and stop when the places are filled.\nArun: A fixed order by what? By surname? Every year we would be favouring one part of the alphabet. By date of receipt? We would favour the cautious. There is no neutral order.\nMeera: There is no neutral order, agreed. But there is a transparent one, and a transparent one can be defended.\nArun: Defended to whom? A family whose file was never opened will not be comforted by our transparency about why.\nMeera: They will be less comforted by our silence, and silence is what we will have if we pretend the criteria can do work they cannot.",
        prompt="Which pair best describes the two speakers' underlying assumptions?",
        options=["Meera assumes families read the school's procedures; Arun assumes they do not", 'Meera assumes criteria are unnecessary; Arun assumes they are essential', 'Both assume the criteria were badly designed in March', 'Meera assumes disclosed procedure is legitimate; Arun assumes legitimacy depends on the outcome for each family'],
        answer=3,
        explanation="Meera defends a transparent order on the ground that it can be defended to people, which treats disclosure as the source of legitimacy. Arun answers 'Defended to whom?' and points at the family whose file was never opened, which measures legitimacy by what each family actually received.\nMeera treats the criteria as valuable, so the second option is reversed. Neither says the criteria were badly designed — Arun's point is about scale. Nothing is said about whether families read procedures.\nAnswer: the fourth option.",
        shortcut='For an assumptions question on a dialogue, ask what each speaker treats as the final court of appeal — procedure or consequence.',
        trap="Choosing the option about the criteria being badly designed, which was Arun's opening worry but not his settled position.",
    ),
    dict(
        id='fl3-va-39',
        section='varc',
        qtype='mcq',
        topic='Conversation Analysis',
        difficulty='Hard',
        passage="The following exchange is between two members of a school's admissions committee.\n\nMeera: We have four hundred applications for sixty places and three weeks to read them. I propose we score each file on the two criteria we agreed in March and ignore everything else.\nArun: That is exactly what worries me. The criteria we agreed in March were designed for a shortlist of a hundred, not for cutting four hundred down to sixty.\nMeera: They are the same criteria. Whether you apply them to four hundred or a hundred, they measure the same things.\nArun: They measure the same things, yes. But at four hundred the marginal file decides whether it is read carefully at all. We will be deciding which files to read with the time we have left, and that decision is not in the criteria.\nMeera: Then we should read in a fixed order and stop when the places are filled.\nArun: A fixed order by what? By surname? Every year we would be favouring one part of the alphabet. By date of receipt? We would favour the cautious. There is no neutral order.\nMeera: There is no neutral order, agreed. But there is a transparent one, and a transparent one can be defended.\nArun: Defended to whom? A family whose file was never opened will not be comforted by our transparency about why.\nMeera: They will be less comforted by our silence, and silence is what we will have if we pretend the criteria can do work they cannot.",
        prompt='Which of the following would Meera most likely accept as a criticism of her position?',
        options=['The criteria agreed in March should be revised', 'A transparent order does not by itself make the selection it produces fair to those it excludes', 'Selection committees should not exist', 'Reading four hundred files in three weeks is impossible'],
        answer=1,
        explanation="Meera's own final sentence distinguishes transparency from doing the criteria' work, and she defends transparency as the best available thing rather than as fairness itself. She would therefore have to accept that transparency alone does not settle fairness — that is Arun's point in substance.\nShe has committed to reading the files, so she cannot concede impossibility. She never says the criteria should not be revised. Abolishing committees is outside the argument.\nAnswer: the second option.",
        shortcut='To find what a speaker would concede, look for the position they defend most weakly — usually an aspiration they state without evidence.',
        trap='Choosing the option about revising the criteria, which sounds conciliatory but contradicts her insistence that the criteria are serviceable.',
    ),
    dict(
        id='fl3-va-40',
        section='varc',
        qtype='mcq',
        topic='Conversation Analysis',
        difficulty='Medium',
        passage="The following exchange is between two members of a school's admissions committee.\n\nMeera: We have four hundred applications for sixty places and three weeks to read them. I propose we score each file on the two criteria we agreed in March and ignore everything else.\nArun: That is exactly what worries me. The criteria we agreed in March were designed for a shortlist of a hundred, not for cutting four hundred down to sixty.\nMeera: They are the same criteria. Whether you apply them to four hundred or a hundred, they measure the same things.\nArun: They measure the same things, yes. But at four hundred the marginal file decides whether it is read carefully at all. We will be deciding which files to read with the time we have left, and that decision is not in the criteria.\nMeera: Then we should read in a fixed order and stop when the places are filled.\nArun: A fixed order by what? By surname? Every year we would be favouring one part of the alphabet. By date of receipt? We would favour the cautious. There is no neutral order.\nMeera: There is no neutral order, agreed. But there is a transparent one, and a transparent one can be defended.\nArun: Defended to whom? A family whose file was never opened will not be comforted by our transparency about why.\nMeera: They will be less comforted by our silence, and silence is what we will have if we pretend the criteria can do work they cannot.",
        prompt='The exchange as a whole is best summarised as',
        options=['a disagreement that narrows to the question of what transparency can accomplish', 'an agreement that the criteria are adequate, followed by a discussion of ordering', 'a debate about whether sixty places is the right number', "a disagreement resolved in Meera's favour by her final remark"],
        answer=0,
        explanation="The two begin far apart — Meera wanting to apply the criteria, Arun worried about scale. Arun's objection forces Meera to propose an ordering, Arun shows no ordering is neutral, Meera concedes and falls back on transparency, and the final exchange is about what transparency achieves. The area of dispute has narrowed.\nNothing is resolved in her favour; Arun's last line is a question, not a concession. The criteria's adequacy is never agreed. The number sixty is never discussed.\nAnswer: the first option.",
        shortcut='Track the topic at the start and the topic at the end. A summary must describe the movement between them.',
        trap="Choosing the 'resolved in Meera's favour' option, because she speaks last; speaking last is not winning.",
    ),
    dict(
        id='fl3-va-41',
        section='varc',
        qtype='sa',
        topic='Para Jumble',
        difficulty='Hard',
        prompt='The five sentences below form a paragraph when arranged in the correct order. Type the order as a string of digits, for example 21435.\n(1) The consequence is that the person who is best at the test is not always the person best at the job.\n(2) A test measures whatever it is possible to measure in a room, at a fixed time, with a pencil.\n(3) This is not a scandal; it is a property of every instrument.\n(4) Most employers know this, and most use the test anyway, because the alternative is an interview.\n(5) What is possible to measure in a room is a narrow slice of what the job requires.',
        answerText='25413',
        explanation="Sentence 2 introduces the test and what it measures, and sentence 5 names the limitation of that. Sentence 4 draws the consequence, and 'This is not a scandal' in 3 refers back to that consequence.\nSentence 1 then generalises from the whole argument to the mismatch between test performance and job performance — but note that 1 must follow 4, since 4's 'the test anyway' needs the test to have been established as imperfect.\nReading the order 2, 5, 4, 1, 3: the test, its limit, why it is used, the consequence, and the refusal to call that a scandal.\nAnswer: 25413.",
        shortcut="Find the sentence that must come last: 3 is a defensive aside ('This is not a scandal') that closes a line of argument rather than opening one.",
        trap="Putting 1 immediately after 5, since both are about the narrowness of the test — but 1's 'consequence' needs the decision described in 4.",
    ),
    dict(
        id='fl3-va-42',
        section='varc',
        qtype='sa',
        topic='Para Jumble',
        difficulty='Hard',
        prompt='The five sentences below form a paragraph when arranged in the correct order. Type the order as a string of digits, for example 21435.\n(1) A map that showed every street would be unusable at the scale of a country.\n(2) Cartographers call this generalisation, and it is not a defect.\n(3) Every map, of necessity, leaves things out.\n(4) The skill lies in choosing what to leave out, and in saying so on the map itself.\n(5) It is a condition of the map being read at all.',
        answerText='31254',
        explanation='Sentence 3 is the general claim that opens the paragraph. Sentence 1 gives the illustration of it, and sentence 2 names the practice the illustration has just shown.\nSentence 5 explains why 2 says it is not a defect — it is a condition of legibility. Sentence 4 then moves to the practical conclusion about skill and disclosure.\nThe order is 3, 1, 2, 5, 4.\nAnswer: 31254.',
        shortcut="'It' in 5 and 'this' in 2 both need a preceding noun phrase: 2's 'generalisation' and the omission it describes must already be on the page.",
        trap='Putting 4 before 5, which strands the explanation of why generalisation is necessary.',
    ),
    dict(
        id='fl3-va-43',
        section='varc',
        qtype='sa',
        topic='Para Jumble',
        difficulty='Medium',
        prompt='The five sentences below form a paragraph when arranged in the correct order. Type the order as a string of digits, for example 21435.\n(1) The library extended its hours and the complaints fell by half.\n(2) Nobody had asked the students what they wanted.\n(3) When they were finally asked, the answer was not longer hours but quieter ones.\n(4) The improvement was real enough, and it was measured carefully.\n(5) It was also, in a sense, an answer to a question nobody had put to the people it concerned.',
        answerText='14253',
        explanation="Sentence 1 reports the change and its effect. Sentence 4 comments that the effect was real and measured, and sentence 5 adds the reservation with 'It was also'.\nSentence 2 states what had not been done, and sentence 3 gives what the students actually said when asked — which must follow 2, since 'finally asked' depends on 'nobody had asked'.\nThe order is 1, 4, 2, 5, 3 — with 5's 'a question nobody had put' leading naturally into 2's statement that nobody had asked.\nAnswer: 14253.",
        shortcut="Pairs with a tight lexical link go together: 'nobody had asked' (2) and 'finally asked' (3); 'it was also' (5) and the evaluation in 4.",
        trap="Opening with 2, which reads like a topic sentence but leaves 'finally asked' and 'the improvement' without antecedents.",
    ),
    dict(
        id='fl3-va-44',
        section='varc',
        qtype='sa',
        topic='Para Jumble',
        difficulty='Medium',
        prompt='The five sentences below form a paragraph when arranged in the correct order. Type the order as a string of digits, for example 21435.\n(1) A prediction that cannot fail is not a prediction.\n(2) The theory was defended so flexibly that every observation confirmed it.\n(3) This is why the most persuasive theories are sometimes the least useful.\n(4) When a result went against it, an auxiliary assumption was adjusted until it did not.\n(5) Persuasion and testability, it turns out, pull in opposite directions here.',
        answerText='24153',
        explanation="Sentence 2 states the situation and sentence 4 gives the mechanism ('When a result went against it...'), which must follow it.\nSentence 1 draws the principle from that example, and sentence 5 extends the principle to the tension between persuasion and testability. Sentence 3 closes by applying it.\nThe order is 2, 4, 1, 5, 3.\nAnswer: 24153.",
        shortcut='An abstract principle (1) normally follows the concrete example (2, 4) that motivates it, not the other way round.',
        trap='Opening with 1, the general principle, which then has nothing to explain.',
    ),
    dict(
        id='fl3-va-45',
        section='varc',
        qtype='sa',
        topic='Para Jumble',
        difficulty='Hard',
        prompt='The five sentences below form a paragraph when arranged in the correct order. Type the order as a string of digits, for example 21435.\n(1) Two colleagues disagree about a figure and spend an hour reconciling their spreadsheets.\n(2) They discover that they were measuring different things, and the disagreement dissolves.\n(3) Most disputes about numbers are not disputes about arithmetic.\n(4) The hour was not wasted, but it was not spent on the problem either.\n(5) It was spent discovering what the problem was.',
        answerText='31245',
        explanation="Sentence 3 states the claim the rest illustrates. Sentences 1 and 2 give the anecdote that demonstrates it. Sentence 4 comments on the hour, and sentence 5 completes 4's contrast with 'It was spent ...'.\nThe order is 3, 1, 2, 4, 5.\nAnswer: 31245.",
        shortcut="4 and 5 form a fixed pair: 'not X, but Y' with 'It was spent' continuing the same sentence structure. Find that pair and the rest follows.",
        trap="Putting 4 straight after 1, before the resolution in 2 — but 4's 'the hour' refers to the hour that ends with the discovery.",
    ),
]
