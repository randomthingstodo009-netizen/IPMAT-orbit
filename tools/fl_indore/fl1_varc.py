"""IPMAT Indore pattern, Full Length Exam Mock 01 — Verbal Ability (45).

Block order and counts are those of the real 2025 and 2026 papers:
  RC 12 (two passages of six) · vocab and idiom in context 7 · error correction 5
  paragraph completion 4 · multi-blank completion 6 · conversation analysis 6
  typed paragraph jumbles 5 (last).

The jumbles are type-in, as in the real paper: the answer is the order of the
sentences, entered as digits.
"""

P1 = (
    "The case for open data is usually made in the language of accountability, and the language is "
    "accurate but incomplete. Publication does make an institution answerable, and it makes it "
    "answerable to whoever is equipped to read what has been published. That qualification does most "
    "of the work. A budget released as a spreadsheet of four thousand lines answers to an accountant "
    "and to almost nobody else. The information is not secret; it is simply unusable by the people "
    "whose interest it is supposed to protect.\n\n"
    "The usual remedy proposed is a summary, and a summary is an act of interpretation performed by "
    "the publisher. Someone decides which four numbers out of four thousand are the ones that matter, "
    "and that decision is exactly the judgement the publication was meant to expose to scrutiny. A "
    "civic group that produces its own reading is doing something different: it is not asking the "
    "institution to interpret itself, it is demonstrating that interpretation is possible. The "
    "distinction matters because the two things are usually counted as the same contribution.\n\n"
    "None of this is an argument against publishing. It is an argument against expecting publication "
    "to do a job that only intermediaries have ever done. Where those intermediaries are weak or "
    "absent, more data does not create scrutiny; it creates the appearance of it, which is worse than "
    "nothing because it is harder to complain about."
)

P2 = (
    "Every large organisation contains a group whose job is to say no. The group is usually described "
    "as an obstacle by the people it refuses, and the description is unfair and accurate at the same "
    "time. It is unfair because the refusals are not arbitrary; they are the accumulated memory of "
    "things that went wrong when they were not made. It is accurate because, from the position of a "
    "person trying to get something done, an obstacle is what the group is.\n\n"
    "The difficulty is one of visibility. A refusal produces a record; a disaster that never happened "
    "produces nothing at all. So the group's successful work is invisible by construction, and only "
    "its failures are ever counted. This is not a reason to exempt it from criticism. It is a reason "
    "to be suspicious of the accounting, and in particular of any claim that compares the cost of a "
    "review with the cost of the delay it causes, without also counting what the review prevented.\n\n"
    "There is a second-order effect that is easier to miss. A group that is measured only on the "
    "delays it causes will shorten its reviews, and shorter reviews refuse less. The organisation "
    "then reports an improvement in speed, and it is a real improvement, and the thing that made the "
    "speed possible is no longer there."
)

CONV = (
    "HOST: You argue that the printing press was not primarily a technology of ideas but a technology "
    "of standardisation. That is a surprising way to put it.\n\n"
    "GUEST: It is surprising only because we remember the Reformation and forget the workshop. Before "
    "movable type, a copied text drifted. Every scribe introduced small variations, and after a "
    "hundred copies you had a hundred texts that were cousins rather than identical twins. Print "
    "stopped the drift, not because printers were careful, but because a single setting of type could "
    "produce a thousand identical pages.\n\n"
    "HOST: So the change was in the copies rather than in the content.\n\n"
    "GUEST: Exactly. And standardisation is a precondition for the things we now treat as separate. A "
    "map is useful only if the same symbol means the same thing on every copy. A legal code is "
    "enforceable only if the judge in one town is reading the same words as the judge in the next. "
    "Anatomical illustration became cumulative only when an image could be reproduced without being "
    "redrawn. Each of those looks like an intellectual achievement, and each rested on a mechanical "
    "guarantee that two readers held the same object.\n\n"
    "HOST: Then what did the press do to disagreement?\n\n"
    "GUEST: It sharpened it, and it is worth being precise about how. When texts drift, two people "
    "who disagree can usually be shown to be reading different versions, and the dispute dissolves "
    "into a question about the copy. Print removes that escape. Two readers now hold the same words, "
    "so a disagreement is about the words. That is a harder and more productive kind of argument, and "
    "it is also the reason the period after the press is so quarrelsome.\n\n"
    "HOST: Some historians would say you are giving the machine too much credit.\n\n"
    "GUEST: I would say the machine is being given credit for the wrong thing. Nobody claims the press "
    "had opinions. The claim is narrower: it removed a certain kind of excuse, and arguments that could "
    "no longer be resolved by blaming the copy had to be conducted on their merits. That is a small "
    "mechanical fact with a large consequence, which is the ordinary shape of these stories."
)

ITEMS = [
    # ---------------- RC, passage 1 (6) ----------------
    dict(id="fl1-va-01", section="varc", qtype="mcq", topic="Reading Comprehension", passage=P1,
         difficulty="Medium",
         prompt="The author's main point about publishing data is that",
         options=[
            "institutions should stop publishing data that the public cannot interpret.",
            "publication creates accountability only where someone is able to read the data.",
            "summaries produced by institutions are more useful than raw data.",
            "open data has failed as a policy because the data is usually inaccurate.",
         ],
         answer=1,
         explanation=(
            "The first paragraph concedes that publication makes an institution answerable, then adds "
            "'to whoever is equipped to read what has been published', and says that qualification does "
            "most of the work. The whole piece is an elaboration of that qualification.\n"
            "Option 1 is stronger than the author's position: the third paragraph says explicitly that "
            "this is not an argument against publishing. Option 3 is rejected in the second paragraph. "
            "Option 4 misreads the complaint as one about accuracy.\nAnswer: publication creates accountability only where someone is able to read the data.")),
    dict(id="fl1-va-02", section="varc", qtype="mcq", topic="Reading Comprehension", passage=P1,
         difficulty="Hard",
         prompt="The author objects to institutional summaries because",
         options=[
            "they are usually inaccurate.",
            "they replace the data rather than explain it.",
            "the choice of what matters is the very judgement that publication was meant to expose.",
            "they are too expensive for most institutions to produce.",
         ],
         answer=2,
         explanation=(
            "The second paragraph says that someone decides which four numbers out of four thousand "
            "matter, and that 'that decision is exactly the judgement the publication was meant to "
            "expose to scrutiny'.\n"
            "Option 1 adds a charge of inaccuracy the passage never makes. Option 2 describes a different "
            "complaint. Option 4 is not mentioned at all.\nAnswer: the choice of what matters is the very judgement that publication was meant to expose.")),
    dict(id="fl1-va-03", section="varc", qtype="mcq", topic="Reading Comprehension", passage=P1,
         difficulty="Medium",
         prompt="A civic group producing its own reading of the data is described as different from an "
                "institutional summary because the group",
         options=[
            "has more expertise than the institution.",
            "demonstrates that interpretation is possible instead of performing it on the institution's behalf.",
            "publishes more data than the institution does.",
            "is independent and therefore unbiased.",
         ],
         answer=1,
         explanation=(
            "The passage contrasts asking the institution to interpret itself with demonstrating that "
            "interpretation is possible.\n"
            "Option 1 is not claimed and is contrary to the tone. Option 3 confuses interpretation with "
            "volume. Option 4 introduces a claim of neutrality that the passage never makes.\nAnswer: it demonstrates that interpretation is possible instead of performing it on the institution's behalf.")),
    dict(id="fl1-va-04", section="varc", qtype="mcq", topic="Reading Comprehension", passage=P1,
         difficulty="Medium",
         prompt="'It creates the appearance of it, which is worse than nothing because it is harder to "
                "complain about.' The word 'it' in 'the appearance of it' refers to",
         options=["publication", "interpretation", "scrutiny", "complaint"],
         answer=2,
         explanation=(
            "The sentence before is about more data not creating scrutiny; the appearance is the "
            "appearance of scrutiny.\n"
            "The clause 'harder to complain about' works because a visible data portal is taken as "
            "evidence that scrutiny exists, so a complaint that scrutiny is missing sounds unreasonable.\nAnswer: scrutiny.")),
    dict(id="fl1-va-05", section="varc", qtype="mcq", topic="Reading Comprehension", passage=P1,
         difficulty="Hard",
         prompt="Which of the following would the author be most likely to support?",
         options=[
            "Funding intermediaries who can read published data, in addition to publishing it.",
            "Requiring institutions to publish plain-language summaries alongside their data.",
            "Restricting publication to datasets that the public can already understand.",
            "Publishing less data, but of higher quality.",
         ],
         answer=0,
         explanation=(
            "The closing paragraph says publication cannot do a job that only intermediaries have ever "
            "done, and that where intermediaries are weak, more data creates the appearance of scrutiny.\n"
            "Option 2 is the institutional summary the author has just criticised. Options 3 and 4 both "
            "cut against the explicit statement that none of this is an argument against publishing.\nAnswer: funding intermediaries who can read published data, in addition to publishing it.")),
    dict(id="fl1-va-06", section="varc", qtype="mcq", topic="Reading Comprehension", passage=P1,
         difficulty="Medium",
         prompt="The author's attitude towards open data as a policy is best described as",
         options=["hostile", "supportive but doubtful of its sufficiency", "indifferent", "enthusiastic"],
         answer=1,
         explanation=(
            "The author defends publication twice and confines the criticism to what publication alone "
            "can achieve.\n"
            "That is support with a stated limit, not hostility, indifference or enthusiasm.\nAnswer: supportive but doubtful of its sufficiency.")),
    # ---------------- RC, passage 2 (6) ----------------
    dict(id="fl1-va-07", section="varc", qtype="mcq", topic="Reading Comprehension", passage=P2,
         difficulty="Medium",
         prompt="The description of the group as an obstacle is called both unfair and accurate because",
         options=[
            "the group refuses requests, but only for good reasons that are never explained.",
            "its refusals are not arbitrary, but from the position of the person asking it does block progress.",
            "it prevents disasters, but also causes delays that are never measured.",
            "the description is accurate about the group's intentions and unfair about its effects.",
         ],
         answer=1,
         explanation=(
            "The passage gives both halves directly: the refusals are accumulated memory rather than "
            "arbitrary, and to a person trying to get something done an obstacle is what the group is.\n"
            "Option 1 adds 'never explained', which is not stated. Option 3 reverses the passage's point "
            "about what goes unmeasured. Option 4 misplaces which half is which.\nAnswer: its refusals are not arbitrary, but from the position of the person asking it does block progress.")),
    dict(id="fl1-va-08", section="varc", qtype="mcq", topic="Reading Comprehension", passage=P2,
         difficulty="Hard",
         prompt="The author says the accounting is suspect when it compares the cost of a review with "
                "the cost of delay because such a comparison",
         options=[
            "undervalues the time of the people conducting the review.",
            "ignores the disasters that the review prevented.",
            "counts only the reviews that ended in refusal.",
            "assumes the review could have been shorter.",
         ],
         answer=1,
         explanation=(
            "The second paragraph rests on the asymmetry between a refusal, which produces a record, and "
            "a disaster that never happened, which produces nothing, and then names the comparison that "
            "counts the delay but not what was prevented.\n"
            "The other options describe objections the passage does not make.\nAnswer: it ignores the disasters that the review prevented.")),
    dict(id="fl1-va-09", section="varc", qtype="mcq", topic="Reading Comprehension", passage=P2,
         difficulty="Medium",
         prompt="'Shorter reviews refuse less.' This observation supports the claim that",
         options=[
            "short reviews are more efficient and should be encouraged.",
            "a measured improvement in speed can be the removal of the thing that produced the safety.",
            "the group should be judged on the number of refusals it issues.",
            "delays are the main cost that the group imposes on an organisation.",
         ],
         answer=1,
         explanation=(
            "The third paragraph says the organisation reports a real improvement in speed, and that the "
            "thing which made the speed possible is no longer there.\n"
            "Option 1 takes the sentence at face value and inverts the author's point. Option 3 is the "
            "measure the passage is criticising. Option 4 is the premise the passage disputes.\nAnswer: a measured improvement in speed can be the removal of the thing that produced the safety.")),
    dict(id="fl1-va-10", section="varc", qtype="mcq", topic="Reading Comprehension", passage=P2,
         difficulty="Medium",
         prompt="The phrase 'invisible by construction' means that the group's successful work",
         options=[
            "is deliberately concealed by the organisation.",
            "is not recorded because nothing happens when it succeeds.",
            "is impossible for the group itself to observe.",
            "takes place outside the organisation's formal processes.",
         ],
         answer=1,
         explanation=(
            "The sentence explains the phrase: a refusal produces a record, a disaster that never "
            "happened produces nothing at all.\n"
            "The word 'construction' points to how the record is made, not to concealment, which is "
            "option 1.\nAnswer: it is not recorded because nothing happens when it succeeds.")),
    dict(id="fl1-va-11", section="varc", qtype="mcq", topic="Reading Comprehension", passage=P2,
         difficulty="Hard",
         prompt="Which of the following best states the author's position?",
         options=[
            "The group should be abolished because its contribution cannot be measured.",
            "The group's value is real but systematically understated by the records available.",
            "The group is a necessary obstacle and should be exempt from criticism.",
            "The group's delays are justified by the seriousness of the risks it manages.",
         ],
         answer=1,
         explanation=(
            "The passage defends the value of the group while explaining why the available records "
            "understate it, and it explicitly refuses to exempt the group from criticism.\n"
            "Option 3 is rejected in as many words. Options 1 and 4 go beyond anything stated.\nAnswer: the group's value is real but systematically understated by the records available.")),
    dict(id="fl1-va-12", section="varc", qtype="mcq", topic="Reading Comprehension", passage=P2,
         difficulty="Medium",
         prompt="In describing the group, the author writes in a tone that is",
         options=["sympathetic but not uncritical", "openly hostile", "purely technical", "dismissive"],
         answer=0,
         explanation=(
            "The author explains the group's value, corrects the accounting against it, and still says "
            "that this is not a reason to exempt it from criticism. That is sympathy with a limit.\nAnswer: sympathetic but not uncritical.")),
    # ---------------- vocab and idiom in context (7) ----------------
    dict(id="fl1-va-13", section="varc", qtype="mcq", topic="Vocabulary & Idiom", difficulty="Medium",
         prompt=(
            "Choose the word that best completes the sentence.\n"
            "The committee's report was so ____ that even its supporters could not say what it "
            "recommended."
         ),
         options=["circumspect", "anodyne", "equivocal", "perfunctory"],
         answer=2,
         explanation=(
            "Equivocal means open to more than one reading, which is why nobody could say what was "
            "recommended.\n"
            "Anodyne means bland and inoffensive: a bland report can still be clear. Circumspect means "
            "cautious. Perfunctory means done without care, which describes the effort rather than the "
            "meaning.\nAnswer: equivocal.")),
    dict(id="fl1-va-14", section="varc", qtype="mcq", topic="Vocabulary & Idiom", difficulty="Medium",
         prompt=(
            "Select the pair of words that best completes the sentence.\n"
            "The two accounts of the meeting are not ____: one describes a decision that was taken, the "
            "other a decision that was deferred."
         ),
         options=["complementary", "commensurate", "compatible", "comparative"],
         answer=2,
         explanation=(
            "Two accounts that cannot both be true are incompatible.\n"
            "Complementary means each supplies what the other lacks, which is the opposite relation. "
            "Commensurate means proportionate, and comparative means involving comparison; neither fits "
            "a claim about whether two statements can both stand.\nAnswer: compatible.")),
    dict(id="fl1-va-15", section="varc", qtype="mcq", topic="Vocabulary & Idiom", difficulty="Easy",
         prompt=(
            "Pick the option closest in meaning to the required sense.\n"
            "The minister was asked to ____ the allegations rather than leave them to be answered by "
            "officials who had not been in the room."
         ),
         options=["rebut", "rebuff", "refute", "repudiate"],
         answer=0,
         explanation=(
            "To rebut an allegation is to answer it with argument, which is what the sentence asks for.\n"
            "To refute is to prove it false, which is stronger than answering it. To rebuff is to reject "
            "an approach or offer, not an allegation. To repudiate is to refuse to be associated with "
            "something.\nAnswer: rebut.")),
    dict(id="fl1-va-16", section="varc", qtype="mcq", topic="Vocabulary & Idiom", difficulty="Hard",
         prompt=(
            "Fill the gap with the word the sentence requires.\n"
            "The inquiry's findings were ____: they were based on documents whose authenticity nobody had "
            "tested."
         ),
         options=["provisional", "untenable", "speculative", "uncorroborated"],
         answer=3,
         explanation=(
            "Findings resting on untested documents are uncorroborated: nothing independent supports them.\n"
            "Provisional means temporary, which is about duration rather than support. Speculative means "
            "resting on conjecture, but documents are evidence rather than conjecture. Untenable means "
            "impossible to defend, which is a conclusion about the findings rather than a description of "
            "how they were reached.\nAnswer: uncorroborated.")),
    dict(id="fl1-va-17", section="varc", qtype="mcq", topic="Vocabulary & Idiom", difficulty="Medium",
         prompt=(
            "The board agreed to ____ the decision until the auditor's report had been received."
         ),
         options=["defer", "deter", "defer to", "dilate"],
         answer=0,
         explanation=(
            "To defer a decision is to postpone it.\n"
            "To defer to is to yield to another person's judgement, which needs a person as its object. "
            "To deter is to discourage. To dilate is to expand or to speak at length.\nAnswer: defer.")),
    dict(id="fl1-va-18", section="varc", qtype="mcq", topic="Vocabulary & Idiom", difficulty="Medium",
         prompt=(
            "Her objection was ____ rather than substantive: she accepted that the scheme was sound and "
            "asked only that its start be put back a year."
         ),
         options=["procedural", "principled", "pedantic", "perverse"],
         answer=0,
         explanation=(
            "A procedural objection goes to how something is done rather than whether it should be done.\n"
            "Principled would mean an objection of substance, which the sentence denies. Pedantic means "
            "over-attentive to small distinctions, and perverse means deliberately contrary; neither is "
            "established by the evidence given.\nAnswer: procedural.")),
    dict(id="fl1-va-19", section="varc", qtype="mcq", topic="Vocabulary & Idiom", difficulty="Easy",
         prompt=(
            "The scheme was quietly ____ after the first audit found that half its assumptions did not "
            "hold."
         ),
         options=["wound up", "put off", "held over", "stood in"],
         answer=0,
         explanation=(
            "To wind up a scheme is to bring it to an end, which is what an audit that destroys its basis "
            "produces.\n"
            "To put off and to hold over both mean to postpone. To stand in is to substitute for someone.\nAnswer: wound up.")),
    # ---------------- error correction (5) ----------------
    dict(id="fl1-va-20", section="varc", qtype="mcq", topic="Grammar — Error Correction", difficulty="Medium",
         prompt=(
            "Choose the best version of the sentence: 'Neither the chair nor the members was willing to "
            "fund it.'"
         ),
         options=[
            "Neither the chair nor the members was willing to fund it.",
            "Neither the chair or the members was willing to fund it.",
            "Neither the chair nor the members were willing to fund it.",
            "Neither the chair nor the members being willing to fund it.",
         ],
         answer=2,
         explanation=(
            "With neither ... nor the verb agrees with the nearer subject, which here is the plural "
            "'members', so the verb must be 'were'.\n"
            "Option 1 takes the verb from the singular chair. Option 2 pairs neither with or. Option 4 "
            "leaves the clause without a finite verb.\nAnswer: Neither the chair nor the members were willing to fund it.")),
    dict(id="fl1-va-21", section="varc", qtype="mcq", topic="Grammar — Error Correction", difficulty="Hard",
         prompt=(
            "Choose the option that corrects the error: 'No sooner had the auditor left the building "
            "when the files were moved to the basement.'"
         ),
         options=[
            "No sooner had the auditor left the building than the files were moved to the basement.",
            "No sooner had the auditor left the building but the files were moved to the basement.",
            "No sooner had the auditor left the building and the files were moved to the basement.",
            "No sooner the auditor had left the building when the files were moved to the basement.",
         ],
         answer=0,
         explanation=(
            "No sooner is paired with than, never with when.\n"
            "Option 4 also breaks the inversion, which is required after a negative adverbial at the "
            "start of a clause: 'had the auditor left', not 'the auditor had left'.\nAnswer: No sooner had the auditor left the building than the files were moved to the basement.")),
    dict(id="fl1-va-22", section="varc", qtype="mcq", topic="Grammar — Error Correction", difficulty="Medium",
         prompt=(
            "The sentence may be correct as printed. Choose the version that is best: 'The report having "
            "been circulated to members, they were asked to comment within a fortnight.'"
         ),
         options=[
            "Having circulated to members, the report asked them to comment within a fortnight.",
            "The report having been circulated to members, they were asked to comment within a fortnight.",
            "The report having circulated the members, they were asked to comment within a fortnight.",
            "Having been circulated to members, the report asked them to comment within a fortnight.",
         ],
         answer=1,
         explanation=(
            "The sentence as printed is correct. 'The report having been circulated' is an absolute "
            "construction: the report is the subject of the participial phrase and 'they' is the subject "
            "of the main clause, and the two are different, which is exactly what an absolute "
            "construction is for.\n"
            "Option 1 makes the report the subject of 'asked', so the report asks. Option 3 gives the "
            "report an active verb it cannot have. Option 4 leaves the main clause without a subject.\nAnswer: The report having been circulated to members, they were asked to comment within a fortnight.")),
    dict(id="fl1-va-23", section="varc", qtype="mcq", topic="Grammar — Error Correction", difficulty="Medium",
         prompt=(
            "Which version of the sentence is grammatically correct? 'One of the reasons cited for the "
            "delay were a shortage of inspectors.'"
         ),
         options=[
            "One of the reasons cited for the delay were a shortage of inspectors.",
            "One of the reasons cited for the delay was a shortage of inspectors.",
            "One of the reason cited for the delay was a shortage of inspectors.",
            "One of the reasons cited for the delay have been a shortage of inspectors.",
         ],
         answer=1,
         explanation=(
            "The subject is 'one', not 'reasons', so the verb is singular: 'was'.\n"
            "Option 3 also drops the plural on 'reasons', which the phrase 'one of the' requires.\nAnswer: One of the reasons cited for the delay was a shortage of inspectors.")),
    dict(id="fl1-va-24", section="varc", qtype="mcq", topic="Grammar — Error Correction", difficulty="Hard",
         prompt=(
            "Pick the correct version of the sentence: 'Had the President known that his allies would let "
            "him down, he would have handled them with greater care.'"
         ),
         options=[
            "If the President knew that his allies would let him down, he would have handled them with "
            "greater care.",
            "Had the President known that his allies would let him down, he would have handled them with "
            "greater care.",
            "If the President would have known that his allies would let him down, he would have handled "
            "them with greater care.",
            "Had the President knew that his allies would let him down, he would have handled them with "
            "greater care.",
         ],
         answer=1,
         explanation=(
            "The sentence as printed is correct: a past unreal condition uses the past perfect in the "
            "if-clause and would have in the main clause, and the inverted form 'Had the President known' "
            "is the literary equivalent of 'If the President had known'.\n"
            "Option 1 mixes a past simple condition with a past unreal result. Option 3 puts would have "
            "in the if-clause. Option 4 uses the past simple after had.\nAnswer: Had the President known that his allies would let him down, he would have handled them with greater care.")),
    # ---------------- paragraph completion (4) ----------------
    dict(id="fl1-va-25", section="varc", qtype="mcq", topic="Paragraph Completion", difficulty="Medium",
         prompt=(
            "Most arguments about remote work turn on productivity, and the productivity evidence is "
            "weaker than either side admits: the studies measure different tasks, over different "
            "periods, with different definitions of output. _____. A firm that has decided the question "
            "in advance will find a study to support its decision, and so will its critics."
         ),
         options=[
            "Remote work is therefore more productive than office work.",
            "What the evidence supports is not a verdict but a range of outcomes that depend on the task.",
            "Productivity is the wrong thing to measure in the first place.",
            "Office work has been in decline for twenty years.",
         ],
         answer=1,
         explanation=(
            "The blank must follow from the weakness of the evidence, and the next sentence says that "
            "whoever has decided the question can find a study for it.\n"
            "Option 1 asserts a verdict the sentence has just undermined. Option 3 changes the subject "
            "rather than completing the thought. Option 4 has no connection to the paragraph.\nAnswer: what the evidence supports is not a verdict but a range of outcomes that depend on the task.")),
    dict(id="fl1-va-26", section="varc", qtype="mcq", topic="Paragraph Completion", difficulty="Medium",
         prompt=(
            "Standards are usually written as floors: a minimum wage, a minimum staffing ratio, a maximum "
            "waiting time. A floor is enforceable because it names a number that can be checked. _____. "
            "The difficulty is that a floor which is met becomes the level at which the thing is done."
         ),
         options=[
            "Numbers cannot capture what matters in a public service.",
            "That is what makes floors popular with regulators and unpopular with the regulated.",
            "The same feature makes a floor a target, and a target is a ceiling in practice.",
            "Most public services have more than one standard of this kind.",
         ],
         answer=2,
         explanation=(
            "The next sentence says the difficulty is that a met floor becomes the level at which the "
            "thing is done, so the blank must introduce that turn — the floor becoming a ceiling.\n"
            "Option 1 denies the premise the paragraph has just accepted. Options 2 and 4 are true of "
            "floors but do not lead into the sentence that follows.\nAnswer: the same feature makes a floor a target, and a target is a ceiling in practice.")),
    dict(id="fl1-va-27", section="varc", qtype="mcq", topic="Paragraph Completion", difficulty="Hard",
         prompt=(
            "Appeals against planning decisions are defended as a check on arbitrary power, and as a "
            "check they are expensive and rarely successful. _____. An appeal forces the original "
            "decision to be written down in a form that can be tested, and a decision that must survive "
            "that test is made differently in the first place."
         ),
         options=[
            "Their real function is different and easier to defend.",
            "Most appeals fail, which shows that the original decisions were sound.",
            "They should therefore be abolished.",
            "Planning decisions are made by local authorities.",
         ],
         answer=0,
         explanation=(
            "The sentence after the blank introduces a different function, so the blank must announce "
            "that the function usually claimed is not the important one.\n"
            "Option 2 draws a conclusion the paragraph does not draw. Option 3 contradicts the "
            "paragraph's defence of appeals. Option 4 is background that leads nowhere.\nAnswer: their real function is different and easier to defend.")),
    dict(id="fl1-va-28", section="varc", qtype="mcq", topic="Paragraph Completion", difficulty="Medium",
         prompt=(
            "A city's night-time economy is usually discussed in terms of noise, and the discussion is "
            "conducted as though the parties were residents and venues. _____. The insurer who prices the "
            "block, the employer who needs staff to work late, and the hospital that treats the "
            "aftermath all have an interest in the outcome and none of them is at the meeting."
         ),
         options=[
            "Residents are usually represented by a tenants' association.",
            "Noise complaints have risen in every city that has liberalised licensing.",
            "The parties with the strongest interest are mostly not in the room.",
            "Licensing committees are required to consider the public interest.",
         ],
         answer=2,
         explanation=(
            "The next sentence lists three affected parties and says none of them is at the meeting, so "
            "the blank must state that absence.\n"
            "Options 1 and 4 add institutional detail without completing the argument. Option 2 is a "
            "claim about trends that the paragraph never uses.\nAnswer: the parties with the strongest interest are mostly not in the room.")),
    # ---------------- multi-blank completion (6) ----------------
    dict(id="fl1-va-29", section="varc", qtype="mcq", topic="Vocabulary — Multi-blank", difficulty="Medium",
         prompt=(
            "The evidence was ____ but not ____: it established that the funds had moved, and settled "
            "nothing about who had authorised the movement."
         ),
         options=["circumstantial / conclusive", "tenuous / material", "documentary / relevant",
                  "hearsay / admissible"],
         answer=0,
         explanation=(
            "The colon separates what the evidence did from what it did not do, so the pair must be "
            "compatible rather than opposed: evidence that establishes a fact but not its author is "
            "circumstantial without being conclusive.\n"
            "Option 2 makes the evidence both weak and immaterial, which contradicts 'it established'. "
            "Options 3 and 4 pair words that do not contrast in the way the sentence needs.\nAnswer: circumstantial / conclusive.")),
    dict(id="fl1-va-30", section="varc", qtype="mcq", topic="Vocabulary — Multi-blank", difficulty="Medium",
         prompt=(
            "The reforms were ____ in intention and ____ in effect, which is why both their authors and "
            "their critics can claim vindication."
         ),
         options=["radical / negligible", "modest / ambitious", "sweeping / sweeping",
                  "prudent / reckless"],
         answer=0,
         explanation=(
            "Both sides can claim vindication only if the intention and the effect pull in opposite "
            "directions: large ambition, small consequence.\n"
            "Option 2 inverts that. Option 3 makes them the same, which would give nobody a separate "
            "claim. Option 4 describes a contradiction in character rather than in scale.\nAnswer: radical / negligible.")),
    dict(id="fl1-va-31", section="varc", qtype="mcq", topic="Vocabulary — Multi-blank", difficulty="Hard",
         prompt=(
            "The two explanations are not ____: the first is about incentives and the second about "
            "information, and both can be ____ at once."
         ),
         options=["exclusive / true", "plausible / dismissed", "consistent / rejected",
                  "comparable / measured"],
         answer=0,
         explanation=(
            "Explanations that can both hold at once are not mutually exclusive, so the first blank needs "
            "a word that the second clause denies.\n"
            "Option 1 supplies exactly that and then says both can be true. Options 2 and 3 contradict "
            "the second clause. Option 4 gives a pair that does not fit the grammar of 'not comparable' "
            "with 'measured at once'.\nAnswer: exclusive / true.")),
    dict(id="fl1-va-32", section="varc", qtype="mcq", topic="Vocabulary — Multi-blank", difficulty="Medium",
         prompt=(
            "The report is ____ rather than ____: it lists every complaint it received and offers no view "
            "about which of them are justified."
         ),
         options=["exhaustive / evaluative", "cursory / thorough", "tentative / conclusive",
                  "partisan / balanced"],
         answer=0,
         explanation=(
            "The colon describes complete coverage with no judgement, which is exhaustive without being "
            "evaluative.\n"
            "Option 2 says the opposite of the colon. Options 3 and 4 describe axes the sentence does not "
            "mention.\nAnswer: exhaustive / evaluative.")),
    dict(id="fl1-va-33", section="varc", qtype="mcq", topic="Vocabulary — Multi-blank", difficulty="Medium",
         prompt=(
            "So ____ was the committee's remit that its recommendations were necessarily ____: it could "
            "not examine the cause without examining the ministry."
         ),
         options=["circumscribed / constrained", "broad / anodyne", "vague / ambitious",
                  "narrow / exhaustive"],
         answer=0,
         explanation=(
            "The colon gives the evidence of a limit, and the recommendations inherit that limit.\n"
            "Option 2 pairs breadth with blandness, which does not follow. Option 3 pairs vagueness with "
            "ambition, the opposite relation. Option 4 pairs narrowness with exhaustiveness, which "
            "contradicts itself.\nAnswer: circumscribed / constrained.")),
    dict(id="fl1-va-34", section="varc", qtype="mcq", topic="Vocabulary — Multi-blank", difficulty="Hard",
         prompt=(
            "The account is ____ without being ____: it reports what was said in the room and omits "
            "everything that was said in the corridor."
         ),
         options=["accurate / complete", "complete / accurate", "detailed / honest",
                  "truthful / selective"],
         answer=0,
         explanation=(
            "The colon describes a report that is right about what it covers and silent about the rest, "
            "which is accuracy without completeness.\n"
            "Option 2 reverses the pair. Options 3 and 4 use words whose second half is not what the "
            "colon describes.\nAnswer: accurate / complete.")),
    # ---------------- conversation analysis (6) ----------------
    dict(id="fl1-va-35", section="varc", qtype="mcq", topic="Conversation Analysis", passage=CONV,
         difficulty="Medium",
         prompt="The guest's central claim about the printing press is that it",
         options=[
            "made copied texts identical rather than merely similar.",
            "spread new ideas faster than any earlier technology.",
            "made texts cheaper and therefore more widely read.",
            "allowed printers to correct errors that scribes had introduced.",
         ],
         answer=0,
         explanation=(
            "The guest says print stopped the drift because a single setting of type produced a thousand "
            "identical pages.\n"
            "Option 4 is the tempting near-miss: the passage says the stoppage was not because printers "
            "were careful.\nAnswer: it made copied texts identical rather than merely similar.")),
    dict(id="fl1-va-36", section="varc", qtype="mcq", topic="Conversation Analysis", passage=CONV,
         difficulty="Medium",
         prompt="According to the guest, standardisation was a precondition for",
         options=[
            "the Reformation.",
            "maps, legal codes and anatomical illustration.",
            "cheaper books.",
            "the decline of scribal copying.",
         ],
         answer=1,
         explanation=(
            "The guest lists exactly those three, each as something that works only if two readers hold "
            "the same object.\n"
            "Option 1 is the thing the guest says we remember instead of the workshop, not the thing "
            "standardisation enabled.\nAnswer: maps, legal codes and anatomical illustration.")),
    dict(id="fl1-va-37", section="varc", qtype="mcq", topic="Conversation Analysis", passage=CONV,
         difficulty="Hard",
         prompt="When the host says the guest may be giving the machine too much credit, the guest's "
                "reply amounts to the claim that",
         options=[
            "the press had no effect and historians have exaggerated it.",
            "the claim is narrow: the press removed a kind of excuse, not that it formed opinions.",
            "historians are wrong to study technology rather than ideas.",
            "the press mattered because printers held particular views.",
         ],
         answer=1,
         explanation=(
            "The guest says nobody claims the press had opinions, and that the claim is narrower: it "
            "removed a certain kind of excuse.\n"
            "Option 1 overstates the reply into a denial of any effect. Option 4 is what the guest "
            "explicitly disowns.\nAnswer: the claim is narrow: the press removed a kind of excuse, not that it formed opinions.")),
    dict(id="fl1-va-38", section="varc", qtype="mcq", topic="Conversation Analysis", passage=CONV,
         difficulty="Medium",
         prompt="'It sharpened it' — the word 'it' refers to",
         options=["the press", "disagreement", "standardisation", "the escape"],
         answer=1,
         explanation=(
            "The question was what the press did to disagreement, and the answer begins 'It sharpened "
            "it', so the object is the disagreement.\n"
            "The rest of the answer explains how: the dispute can no longer dissolve into a question "
            "about the copy.\nAnswer: disagreement.")),
    dict(id="fl1-va-39", section="varc", qtype="mcq", topic="Conversation Analysis", passage=CONV,
         difficulty="Medium",
         prompt="The guest describes the period after the press as quarrelsome because",
         options=[
            "printed texts contained more errors than copied ones.",
            "readers could no longer blame differences on the version they held.",
            "printing made books available to people who disagreed with each other.",
            "printers took sides in religious disputes.",
         ],
         answer=1,
         explanation=(
            "The guest says print removes the escape of blaming the copy, so a disagreement is now about "
            "the words.\n"
            "Option 3 is plausible in general and unsupported here; the argument is about the mechanism, "
            "not the audience.\nAnswer: readers could no longer blame differences on the version they held.")),
    dict(id="fl1-va-40", section="varc", qtype="mcq", topic="Conversation Analysis", passage=CONV,
         difficulty="Hard",
         prompt="Which of the following best summarises the guest's view of the press's importance?",
         options=[
            "A large consequence followed from a small mechanical fact.",
            "A small consequence followed from a large intellectual change.",
            "The press was important mainly as a symbol of the new learning.",
            "The press mattered less than the Reformation that followed it.",
         ],
         answer=0,
         explanation=(
            "The guest's last sentence is 'a small mechanical fact with a large consequence, which is the "
            "ordinary shape of these stories'.\n"
            "The other options invert or replace that formulation.\nAnswer: a large consequence followed from a small mechanical fact.")),
    # ---------------- typed paragraph jumbles (5) ----------------
    dict(id="fl1-va-41", section="varc", qtype="sa", topic="Para-jumbles", difficulty="Medium",
         prompt=(
            "Arrange the sentences into a coherent paragraph. Type the order as four digits, for example "
            "1 2 3 4.\n\n"
            "1. A target that is met every year is not evidence of good management; it is evidence that "
            "the target was set at a level that could be met.\n"
            "2. What a met target tells you is that one number moved, and nothing about what moved with "
            "it or what was left behind.\n"
            "3. This is not an argument against targets, which remain the cheapest way to make an "
            "organisation move in a direction somebody chose.\n"
            "4. It is an argument about what a met target can be read as, and the answer is: very "
            "little, on its own."
         ),
         answerText="2143",
         explanation=(
            "2 makes the claim and gives the reason, so it opens. 1 continues the same thought by "
            "spelling out what follows for management. 4 then names what the argument is about, which "
            "requires the claim to be on the table. 3 concedes the opposite case and must come last, "
            "because 'this' refers to the argument just made.\nAnswer: 2143.")),
    dict(id="fl1-va-42", section="varc", qtype="sa", topic="Para-jumbles", difficulty="Medium",
         prompt=(
            "Arrange the sentences into a coherent paragraph. Type the order as five digits, for example "
            "1 2 3 4 5.\n\n"
            "1. The result is a report that is longer than the decision it describes.\n"
            "2. An inquiry is asked to establish what happened, and the pressure on it is to be complete.\n"
            "3. Nobody is asked whether the account can be read by the people who will have to act on it.\n"
            "4. Completeness is easier to demonstrate than usefulness, and it is easier to measure.\n"
            "5. So the inquiry collects everything, and the everything is what gets published."
         ),
         answerText="24513",
         explanation=(
            "2 introduces the inquiry and the pressure. 4 gives the reason that pressure wins. 5 states "
            "the consequence. 1 gives the concrete form of that consequence. 3 closes by naming what is "
            "never asked, which only makes sense once the report exists.\nAnswer: 24513.")),
    dict(id="fl1-va-43", section="varc", qtype="sa", topic="Para-jumbles", difficulty="Hard",
         prompt=(
            "Arrange the sentences into a coherent paragraph. Type the order as four digits, for example "
            "1 2 3 4.\n\n"
            "1. The same argument was made about the telephone, and about the novel, and about the "
            "comic book.\n"
            "2. Every new medium arrives with a claim that it will shorten attention and coarsen "
            "argument.\n"
            "3. What is different this time is not the claim but the measurement: the medium can now "
            "observe the attention it is accused of shortening.\n"
            "4. The claim has been wrong often enough that its repetition is itself worth explaining."
         ),
         answerText="2143",
         explanation=(
            "2 states the claim. 1 gives the historical evidence for it. 4 draws the conclusion that the "
            "repetition needs explaining. 3 then marks the contrast with the present, and it must come "
            "last because 'this time' needs a past to contrast with.\nAnswer: 2143.")),
    dict(id="fl1-va-44", section="varc", qtype="sa", topic="Para-jumbles", difficulty="Medium",
         prompt=(
            "Arrange the sentences into a coherent paragraph. Type the order as four digits, for example "
            "1 2 3 4.\n\n"
            "1. Most of them fail, and the ones that succeed do so for reasons that were not in the plan.\n"
            "2. A pilot programme is recommended because it tests a policy at small scale before it is "
            "adopted everywhere.\n"
            "3. The recommendation misunderstands what a pilot tests: it tests whether a policy can be "
            "delivered under unusual scrutiny, not whether it will work.\n"
            "4. That is a useful thing to know, and it is not the thing the recommendation claims."
         ),
         answerText="2314",
         explanation=(
            "2 introduces the recommendation. 3 states the misunderstanding, which is the paragraph's "
            "point. 1 gives the evidence about pilots. 4 closes by granting the value of what a pilot "
            "does establish while denying the claim made for it.\nAnswer: 2314.")),
    dict(id="fl1-va-45", section="varc", qtype="sa", topic="Para-jumbles", difficulty="Hard",
         prompt=(
            "Arrange the sentences into a coherent paragraph. Type the order as five digits, for example "
            "1 2 3 4 5.\n\n"
            "1. It is a mistake to read that as indifference to evidence.\n"
            "2. A court deciding a case at speed is deciding which facts it can afford to establish.\n"
            "3. The choice is a judgement about cost, and it is made by the same people who will be "
            "judged on the outcome.\n"
            "4. What looks like a legal principle is often a budget in disguise.\n"
            "5. Speed is therefore not a neutral feature of a system but a substantive decision about "
            "which questions get asked."
         ),
         answerText="21354",
         explanation=(
            "2 makes the claim about courts. 1 guards it against the obvious misreading, which must "
            "follow the claim it defends. 3 explains the cost judgement. 5 draws out what that means for "
            "speed. 4 closes with the general formulation, which needs all of it to have been said.\nAnswer: 21354.")),
]

WITHDRAWN: set[str] = set()
